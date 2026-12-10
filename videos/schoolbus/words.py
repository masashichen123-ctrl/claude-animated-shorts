# word timings for a wav: python words.py in.wav out.json
import sys, json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
a, sr = sf.read(sys.argv[1], dtype='float32')
if a.ndim > 1: a = a.mean(1)
a16 = resample_poly(a, 16000, sr).astype(np.float32)
m = WhisperModel('small.en', device='cpu', compute_type='int8')
segs, _ = m.transcribe(a16, word_timestamps=True, language='en')
W = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)} for s in segs for w in s.words]
json.dump(W, open(sys.argv[2], 'w'), indent=0)
print(' '.join(f"{x['w']}@{x['s']}" for x in W))
