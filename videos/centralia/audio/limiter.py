import numpy as np
from scipy.ndimage import maximum_filter1d
from dsp import SR, dbg, true_peak
def limit(x, ceiling_db=-1.9, look_ms=5, rel_ms=80):
    c = dbg(ceiling_db); pk = np.abs(x).max(0)
    need = np.minimum(1.0, c / np.maximum(pk, 1e-9))
    L = int(SR * look_ms / 1000); g = -maximum_filter1d(-need, size=2 * L + 1)  # windowed min
    a = np.exp(-1 / (SR * rel_ms / 1000)); out = np.empty_like(g); s = 1.0
    for i in range(len(g)):  # instant attack, smooth release
        s = g[i] if g[i] < s else a * s + (1 - a) * g[i]; out[i] = s
    return x * out[None, :]
def master(x, lufs_fn, target=-14.0):
    for _ in range(4):
        x = x * dbg(target - lufs_fn(x)); x = limit(x)
    return x
