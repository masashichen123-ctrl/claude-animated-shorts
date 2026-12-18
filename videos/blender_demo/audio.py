# 5 s demo bed: light pluck/glock groove, brushes, footsteps synced to the walk, a soft car pass.
import sys, numpy as np
sys.path.insert(0, '../taxi/audio')
from dsp import SR, ns, rng, lp, hp, place, pan, dbg, integrated, write_wav
from instruments import pluck, glock, brush, m2f
from limiter import master
r = rng(11); DUR = 5.0; N = ns(DUR); mus = np.zeros((2, N)); sfx = np.zeros((2, N))
env = lambda n, tau: np.exp(-np.arange(n) / SR / tau)
B = 60 / 118
bass = [48, 48, 53, 55, 48, 48, 53, 55, 57, 57]
mel = [72, 76, 79, 76, 77, 76, 74, 72, 74, 76, 79, 81, 79, 76, 77, 79, 76, 72, 74, 72]
for i, m in enumerate(bass):
    place(mus, pan(pluck(m2f(m - 12), 0.7, r, 0.5, 0.3) * 0.55, 0), i * B)
for i, m in enumerate(mel):
    t = i * B / 2
    if t < DUR - 0.2: place(mus, pan(pluck(m2f(m), 0.55, r, 0.45, 0.6) * 0.35, -0.2 if i % 2 else 0.2), t)
for i in range(0, 10, 2): place(mus, pan(glock(m2f([84, 88, 91, 88, 86][i // 2]), 0.5, r, 1.0) * 0.12, 0.3), i * B)
for i in range(10): place(mus, pan(brush(0.5 if i % 2 else 0.35, r) * 0.3, 0), i * B + B / 2)
t = 0.1  # footsteps: walk cycle 0.95 Hz -> a step every 0.526 s
while t < DUR:
    n = ns(0.06); place(sfx, pan(lp(r.standard_normal(n), 1500) * env(n, 0.014) * 0.10, 0.25), t); t += 1 / 1.9
n = ns(1.6); tt = np.arange(n) / SR; car = lp(r.standard_normal(n), 700) * np.sin(np.pi * tt / 1.6) ** 2 * 0.12
place(sfx, np.stack([car * 1.0, car * 0.5]), 3.2)
mus *= dbg(-20) / max(1e-9, np.abs(mus).max()) * 3.0
mix = mus + sfx
fade = np.ones(N); k = ns(0.4); fade[-k:] = np.linspace(1, 0, k); mix *= fade
mix *= 0.9 / np.abs(mix).max(); mix *= dbg(integrated(mix) * 0 - 19 - integrated(mix))
write_wav('out/demo_audio.wav', mix); print('LUFS', round(integrated(mix), 1))
