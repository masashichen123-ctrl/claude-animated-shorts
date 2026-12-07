# shorten long pauses: silent runs > 0.18 s become 0.14 s (RMS, 10 ms hops, 4 ms fades)
import numpy as np, soundfile as sf
a, sr = sf.read('voice/raw.wav'); hop = sr // 100
rms = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
thr = max(10 ** (-45 / 20), rms.max() * 10 ** (-38 / 20)); sil = rms < thr
keep = np.ones(len(a), bool); i = 0
while i < len(sil):
    if sil[i]:
        j = i
        while j < len(sil) and sil[j]: j += 1
        if (j - i) * hop > 0.18 * sr:
            a0 = i * hop + int(0.07 * sr); a1 = j * hop - int(0.07 * sr)
            if i == 0: a0 = max(0, j * hop - int(0.06 * sr)); a0, a1 = 0, a0
            keep[a0:a1] = False
        i = j
    else: i += 1
# fades at the joins
out = a[keep]; edges = np.where(np.diff(keep.astype(int)) != 0)[0]
f = int(0.004 * sr); pos = np.cumsum(keep) - 1
for e in edges:
    p = pos[e] if keep[e] else pos[e + 1]
    lo, hi = max(0, p - f), min(len(out), p + f); w = np.abs(np.arange(lo, hi) - p) / f; out[lo:hi] *= np.clip(w, 0, 1) * 0.0 + np.clip(0.3 + 0.7 * w, 0, 1)
end = len(out)
while end > 0 and abs(out[end - 1]) < 1e-3: end -= 1
out = out[:end + int(0.05 * sr)]
sf.write('voice/voice.wav', out, sr, subtype='PCM_24'); print(len(a) / sr, '->', len(out) / sr)
