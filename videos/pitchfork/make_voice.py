# narration: one Kokoro take per sentence, trimmed and joined with short gaps -> voice/voice.wav + sentences.txt
from kokoro_onnx import Kokoro
import soundfile as sf, numpy as np, re
k = Kokoro('/home/user/models/kokoro-v1.0.onnx', '/home/user/models/voices-v1.0.bin')
lines = open('../SCRIPT.md').read().split('## Script\n')[1].strip().split('\n')
sents = [s for l in lines for s in re.split(r'(?<=[.?!])\s+', l.strip()) if s]
SAY = {'1783': 'seventeen eighty-three', 'marquis': 'markee'}
def trim(a, th=0.01):
    i = np.where(np.abs(a) > th)[0]; return a[max(0, i[0] - 240): i[-1] + 600]
out, marks, t = [], [], 0.0
for i, s in enumerate(sents):
    say = s
    for a_, b_ in SAY.items(): say = say.replace(a_, b_)
    a, sr = k.create(say, voice='am_michael', speed=1.12, lang='en-us'); a = trim(a)
    gap = 0.32 if s.endswith('?') else (0.22 if i == 0 else 0.14)
    marks.append((round(t, 3), s)); out += [a, np.zeros(int(sr * gap))]; t += len(a) / sr + gap
full = np.concatenate(out); sf.write('voice.wav', full, sr)
open('sentences.txt', 'w').write('\n'.join(f'{a}\t{b}' for a, b in marks))
print('dur', round(len(full) / sr, 2))
