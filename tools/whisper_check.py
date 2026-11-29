#!/usr/bin/python3
# Narration intelligibility check on a FINISHED video/mix: transcribes each script line's time window and flags lines
# whose words are not recovered (music/SFX masking, bad TTS pronunciation).
# usage: /usr/bin/python3 tools/whisper_check.py <video-or-wav> <project>/voice/lines.json [threshold=0.85]
# Needs faster-whisper (system python) and ffmpeg. Feeds raw float32 PCM (avoids the av 'metadata_errors' bug).
import json, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

media, lines_path = sys.argv[1], sys.argv[2]
thr = float(sys.argv[3]) if len(sys.argv) > 3 else 0.85

def words(t):
    t = t.lower().replace("-", " ")
    return [w for w in re.findall(r"[a-z0-9']+", t)]

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", media, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
model = WhisperModel("small.en", device="cpu", compute_type="int8")
bad = 0
for l in json.load(open(lines_path)):
    a, b = max(l["s"] - 0.3, 0), l["e"] + 0.3
    seg = audio[int(a * 16000):int(b * 16000)]
    heard = " ".join(s.text for s in model.transcribe(seg, word_timestamps=False)[0])
    want, got = words(l["text"]), set(words(heard))
    hit = sum(w in got for w in want) / max(len(want), 1)
    flag = "  <-- CHECK" if hit < thr else ""
    bad += hit < thr
    print(f"{hit:4.0%} [{l['s']:6.2f}] {l['text']}{flag}\n       heard: {heard.strip()}")
print(f"\n{bad} line(s) below {thr:.0%}. Numbers/spellings can false-flag ('ten' vs '10'): listen to flagged lines.")
