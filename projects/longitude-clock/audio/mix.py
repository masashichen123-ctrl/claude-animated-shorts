"""Sound mix: narration + licensed score (ducked) + ambience beds + SFX hits, all placed from
scenes/timeline.json and audio/voice/words.json.  usage: python3 audio/mix.py  -> audio/mix.wav (48 kHz stereo)"""
import json, subprocess, re, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SR = 48000
tl = json.load(open(f"{ROOT}/scenes/timeline.json")); words = json.load(open(f"{HERE}/voice/words.json"))
cues = json.load(open(f"{HERE}/cues.json"))
DUR = tl["duration"]; N = int(round(DUR * SR)); VO = tl["vo"]
def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
db = lambda g: 10 ** (g / 20)
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def word_t(spec):
    w, n = (spec.split("#") + ["1"])[:2]; k = 0
    for x in words:
        if norm(x["w"]) == norm(w):
            k += 1
            if k == int(n): return x["s"] + VO
    raise KeyError(spec)
shots = tl["shots"]
def shot_span(i): return shots[i]["t0"], (shots[i + 1]["t0"] if i + 1 < len(shots) else DUR)
def resolve(at):
    kind, v = at.split(":", 1)
    if kind == "w": return word_t(v)
    if kind == "s": return next(s["t0"] for s in shots if s["id"] == v)
    if kind == "x": return next(x["at"] for x in tl["transitions"] if x["to"] == v)
def fade(n, a, b):
    e = np.ones(n, np.float32); a = min(a, n // 2); b = min(b, n // 2)
    if a: e[:a] = np.linspace(0, 1, a)
    if b: e[-b:] = np.linspace(1, 0, b)
    return e
mix = np.zeros((N, 2), np.float32); stems = {k: np.zeros((N, 2), np.float32) for k in ["voice", "music", "amb", "sfx"]}
cache = {}
def get(f):
    if f not in cache: cache[f] = load(f"{HERE}/{f}")
    return cache[f]
# --- narration (unchanged level, normalised later as part of the whole) ---
v = get("voice/voice.wav"); i0 = int(VO * SR); n = min(len(v), N - i0)
stems["voice"][i0:i0 + n] += v[:n]
# --- ambience beds: on during the listed sets/shots, 0.4 s crossfades ---
SETS = {"sea": [s["id"] for s in shots if s["fn"].startswith("sea_")]}
for b in cues["beds"]:
    ids = b.get("shots") or [i for st in b["sets"] for i in SETS[st]]
    src = get(b["file"]); off = int(b.get("src_off", 0) * SR)
    env = np.zeros(N, np.float32)
    for i, s in enumerate(shots):
        if s["id"] in ids:
            a, e = shot_span(i); env[int(a * SR):int(e * SR)] = 1
    k = int(0.4 * SR); env = np.convolve(env, np.ones(k) / k, mode="same")
    loop = np.concatenate([src[off:], src[:off]] * (N // max(1, len(src)) + 2))[:N]
    stems["amb"] += loop * env[:, None] * db(b["gain"])
# --- SFX hits ---
for h in cues["hits"]:
    src = get(h["file"]); so = int(h.get("src_off", 0) * SR)
    seg = src[so:so + int(h["len"] * SR)] if "len" in h else src[so:]
    seg = seg * fade(len(seg), int(0.005 * SR), int(0.12 * SR))[:, None]
    t = resolve(h["at"]) + h.get("off", 0); a = int(max(0, t) * SR); n = min(len(seg), N - a)
    if n > 0: stems["sfx"][a:a + n] += seg[:n] * db(h["gain"])
# --- music, ducked under the voice ---
mc = cues["music"]; m = get(mc["file"])[:N]
if len(m) < N: m = np.concatenate([m, np.zeros((N - len(m), 2), np.float32)])
vm = np.abs(stems["voice"]).mean(1); w = int(0.05 * SR)
envv = np.sqrt(np.convolve(vm ** 2, np.ones(w) / w, mode="same"))
act = (envv > 0.01).astype(np.float32)
att, rel = int(0.08 * SR), int(0.45 * SR)       # smooth: fast-ish attack, slow release
sm = np.convolve(act, np.ones(att) / att, mode="same"); sm = np.maximum.accumulate if False else sm
from scipy.ndimage import maximum_filter1d, uniform_filter1d
sm = uniform_filter1d(maximum_filter1d(act, size=rel), size=rel)
duck = db(mc["duck_db"] * np.clip(sm, 0, 1))
fo = int(mc["fade_out"] * SR); fenv = np.ones(N, np.float32); fenv[-fo:] = np.linspace(1, 0, fo)
fi = int(0.3 * SR); fenv[:fi] = np.linspace(0, 1, fi)
stems["music"] = m * (duck * fenv)[:, None] * db(mc["gain"])
for k in stems: mix += stems[k]
# end fade with the picture
fe = int(0.7 * SR); mix[-fe:] *= np.linspace(1, 0, fe)[:, None]
os.makedirs(f"{HERE}/stems", exist_ok=True)
def write(path, x):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", path], stdin=subprocess.PIPE)
    p.stdin.write(x.astype(np.float32).tobytes()); p.stdin.close(); p.wait()
for k, x in stems.items(): write(f"{HERE}/stems/{k}.wav", x)
write(f"{HERE}/mix_raw.wav", mix)
# loudness: -14 LUFS integrated, -1.5 dBTP (two-pass loudnorm, linear)
meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{HERE}/mix_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{HERE}/mix_raw.wav", "-af", af, "-ar", str(SR), "-c:a", "pcm_s24le", f"{HERE}/mix.wav"], check=True)
print("mix written", DUR, "s; raw", j["input_i"], "LUFS")
