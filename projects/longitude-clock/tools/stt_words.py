"""Word timings from the actual narration (faster-whisper small.en), then aligned to the
approved script text (fixes ASR spellings like 'floor'->'flaw', '300'->'Three hundred').
usage: python3 tools/stt_words.py audio/voice/voice.wav audio/voice/narration_final.txt audio/voice/words.json"""
import sys, json, re, subprocess, numpy as np
from faster_whisper import WhisperModel
wav, txt, out = sys.argv[1:4]
pcm = subprocess.run(["ffmpeg","-v","error","-i",wav,"-ar","16000","-ac","1","-f","s16le","-"],capture_output=True).stdout
audio = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768
m = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = m.transcribe(audio, word_timestamps=True, beam_size=5)
raw = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
json.dump(raw, open(out.replace(".json", "_raw.json"), "w"), indent=0)
toks = open(txt).read().split()
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
import difflib
A = [norm(t) for t in toks]; B = [norm(x["w"]) for x in raw]
res = [None] * len(toks)
for tag, a0, a1, b0, b1 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if tag == "equal":
        for k in range(a1 - a0): res[a0+k] = {"w": toks[a0+k], "s": raw[b0+k]["s"], "e": raw[b0+k]["e"]}
    elif b1 > b0:   # replace: spread the ASR span over the script words
        s0, e0 = raw[b0]["s"], raw[b1-1]["e"]; n = a1 - a0
        print("fix:", " ".join(x["w"] for x in raw[b0:b1]), "->", " ".join(toks[a0:a1]))
        for k in range(n): res[a0+k] = {"w": toks[a0+k], "s": round(s0+(e0-s0)*k/n, 3), "e": round(s0+(e0-s0)*(k+1)/n, 3)}
for k in range(len(res)):   # words the ASR missed entirely: squeeze between neighbours
    if res[k] is None:
        print("missing:", toks[k]); pe = res[k-1]["e"] if k else 0
        res[k] = {"w": toks[k], "s": pe, "e": pe + 0.2}
json.dump(res, open(out, "w"), indent=0)
print(len(res), "words, last end", res[-1]["e"])
