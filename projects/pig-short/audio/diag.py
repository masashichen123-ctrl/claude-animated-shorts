# Diagnostic: for every spoken word whose SFX margin (300-5000 Hz, worst 50 ms of the word body) is below a threshold, list
# the SFX cues that overlap it with their individual margins. Run after `python3 audio/mix.py`:  python3 audio/diag.py [dB]
import sys, numpy as np
sys.path.insert(0, ".")
import mix, sfx, timeline as T
from dsp import ns, bp, dbg, SR, read_wav, rng

thr = float(sys.argv[1]) if len(sys.argv) > 1 else 14.0
gv, _ = read_wav("out/stem_voice.wav"); gs, _ = read_wav("out/stem_sfx.wav"); gm, _ = read_wav("out/stem_music.wav")
v = mix.load_voice(); spans = mix.key_spans(v)
duck = dbg(mix.duck_curve(spans, mix.SFX_DUCK_DB, att=0.03, rel=0.25))
band = lambda x: bp(x.mean(0), 300, 5000, 2)
V = band(gv); S = band(gs); M = band(gm)
# per cue renders
holder = []
def on_event(c, x, t0):
    holder.append((c, x, t0))
sfx.render(mix.integrated(v), on_event)
Gs = np.sqrt(np.mean(gs ** 2)) / (np.sqrt(np.mean(sfx_raw ** 2)) if False else 1)
# gain between raw cue sum and the stem: estimate from the whole-stem ratio is unreliable -> use master gain from loudness.json-free route
import json
words = T.words()
rows = []
h = ns(0.05)
for w in words:
    a, b = ns(float(w["s"])), ns(float(w["e"]) + 0.1)
    ks = list(range(a, max(a + 1, b - h + 1), ns(0.01)))
    ev = [float(np.mean(V[k:k + h] ** 2)) + 1e-20 for k in ks]
    worst, wk = 99, None
    for k, e in zip(ks, ev):
        if e > 10 ** -1.5 * max(ev):
            m = 10 * np.log10(e / (float(np.mean(S[k:k + h] ** 2)) + 1e-20))
            if m < worst:
                worst, wk = m, k
    mus = 10 * np.log10(float(np.mean(V[a:b] ** 2)) / (float(np.mean(M[a:b] ** 2)) + 1e-20))
    rows.append((w["w"], float(w["s"]), float(w["e"]), worst, wk, mus))
# per-cue contribution scale: fit so the sum of cue renders matches the stem in loud regions -> use ratio of rms of a long segment
raw = np.zeros((2, mix.N))
for c, x, t0 in holder:
    from dsp import place
    place(raw, x, t0)
raw_d = raw * duck[None, :]
ratio = np.sqrt(np.mean(gs[:, ns(1):] ** 2) / np.mean(raw_d[:, ns(1):] ** 2))
print(f"gain raw->stem {20*np.log10(ratio):.2f} dB")
for wd, s, e, worst, wk, mus in rows:
    if worst < thr or mus < 10:
        t = wk / SR if wk else s
        act = []
        for c, x, t0 in holder:
            xt0, xt1 = t0, t0 + x.shape[1] / SR
            if xt0 < t + 0.05 and xt1 > t:
                k = ns(t - t0)
                seg = x[:, max(0, k): k + h]
                if seg.shape[1] > 0:
                    lev = 10 * np.log10(float(np.mean(bp(seg.mean(0), 300, 5000, 1) ** 2)) + 1e-20) + 20 * np.log10(ratio) + 20 * np.log10(duck[min(len(duck) - 1, wk or 0)] + 1e-9)
                    vl = 10 * np.log10(float(np.mean(V[wk: wk + h] ** 2)) + 1e-20)
                    act.append(f"{c.name}({vl - lev:.0f})")
        print(f"{wd:<12} {s:6.2f}-{e:5.2f} worst {worst:5.1f} @ {t:6.2f}  v-music {mus:5.1f}  cues: {' '.join(act)}")
