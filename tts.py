"""Local narrator voice with F5-TTS (CPU).

Usage:
  /home/user/tools/f5env/bin/python tts.py script.txt out.mp3 [--seed 7] [--speed 1.0] [--nfe 32]

The script is split into sentences, voiced one at a time with the same seed and
the narrator reference clip in voices/, then joined with short natural pauses.
Output: 48 kHz mono (wav or mp3 by extension), ready for the usual voice prep.
"""
import argparse, hashlib, re, subprocess, sys, time, tempfile, os
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('script'); ap.add_argument('out')
ap.add_argument('--ref', default=os.path.join(HERE, 'voices/narrator_ref.wav'))
ap.add_argument('--seed', type=int, default=7); ap.add_argument('--speed', type=float, default=1.0); ap.add_argument('--nfe', type=int, default=32)
a = ap.parse_args()

text = open(a.script).read().strip() if os.path.exists(a.script) else a.script
ref_text = open(os.path.splitext(a.ref)[0] + '.txt').read().strip()
# sentence chunks; merge very short ones so prosody stays natural
parts = [p.strip() for p in re.split(r'(?<=[.?!])\s+', text) if p.strip()]
chunks = []
for p in parts:
    if chunks and len(chunks[-1].split()) < 6: chunks[-1] += ' ' + p
    else: chunks.append(p)

import torch, torchaudio; torch.set_num_threads(int(os.environ.get("TTS_THREADS", os.cpu_count())))
def _load(path, *a, **k):  # torchaudio's torchcodec backend doesn't load in this env; soundfile does the same job
    d, sr = sf.read(path, dtype='float32', always_2d=True); return torch.from_numpy(d.T.copy()), sr
torchaudio.load = _load
from f5_tts.api import F5TTS
tts = F5TTS(device='cpu')
CACHE = os.path.join(tempfile.gettempdir(), 'tts_parts'); os.makedirs(CACHE, exist_ok=True)
SR = 24000; out = []; t0 = time.time()
for i, c in enumerate(chunks):
    key = hashlib.sha1(repr((a.ref, ref_text, c, a.seed, a.speed, a.nfe)).encode()).hexdigest()[:16]; part = os.path.join(CACHE, key + '.wav')      # every finished sentence is kept, so a stopped run carries on
    if os.path.exists(part): wav, sr = sf.read(part, dtype='float32')
    else:
        wav, sr, _ = tts.infer(a.ref, ref_text, c, seed=a.seed, speed=a.speed, nfe_step=a.nfe, show_info=lambda *x: None)
        wav = np.asarray(wav, dtype=np.float32); sf.write(part + '.tmp', wav, sr, subtype='FLOAT', format='WAV'); os.replace(part + '.tmp', part)
    SR = sr
    out.append(wav); out.append(np.zeros(int(sr * (0.32 if c.endswith('?') else 0.24)), np.float32))
    print(f'[{i + 1}/{len(chunks)}] {time.time() - t0:.0f}s  {c[:60]}', flush=True)
y = np.concatenate(out[:-1]); y = y / max(1e-6, np.abs(y).max()) * 0.89
tmp = tempfile.mktemp(suffix='.wav'); sf.write(tmp, y, SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-ac', '1', '-ar', '48000', *(['-b:a', '192k'] if a.out.endswith('.mp3') else []), a.out], check=True)
os.remove(tmp); print(f'wrote {a.out}  {len(y) / SR:.1f}s  in {time.time() - t0:.0f}s')
