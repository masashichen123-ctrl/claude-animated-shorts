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
res, i = [], 0
for x in raw:
    if x["w"] == "300":
        mid = (x["s"] + x["e"]) / 2
        res += [{"w": toks[i], "s": x["s"], "e": mid}, {"w": toks[i+1], "s": mid, "e": x["e"]}]; i += 2; continue
    if norm(toks[i]) != norm(x["w"]): print("fix:", x["w"], "->", toks[i], x["s"])
    res.append({"w": toks[i], "s": x["s"], "e": x["e"]}); i += 1
assert i == len(toks), (i, len(toks))
json.dump(res, open(out, "w"), indent=0)
print(len(res), "words, last end", res[-1]["e"])
