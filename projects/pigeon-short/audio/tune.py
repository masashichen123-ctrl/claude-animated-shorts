# quick SFX-only masking tuner (not part of the build): renders the SFX stem, applies the mix's duck, and lists every word
# whose speech-band voice-minus-SFX margin is < 12 dB, with the cues overlapping it.
import sys, time
import numpy as np
import mix, sfx, timeline as T
from dsp import ns, dbg, integrated, SR

v = mix.load_voice()
spans = mix.key_spans(v)
v_ref = integrated(v)
ev = []
def on(c, x, t0):
    ev.append((c.name, t0, t0 + x.shape[1] / SR, c))
t = time.time()
s_raw, C = sfx.render(v_ref, on)
s = s_raw * dbg(mix.duck_curve(spans, mix.SFX_DUCK_DB, att=0.03, rel=0.25))[None, :]
z = np.zeros_like(s)
rows = mix.word_margins(v, z + 1e-9, s)
thr = float(sys.argv[1]) if len(sys.argv) > 1 else 12.0
print(f"render {time.time()-t:.0f}s; sfx {mix.lufs(s):.1f} LUFS")
for r in rows:
    if r[3] < thr or r[4] < thr - 3:
        a, b = r[1], r[2] + 0.1
        ov = [f"{n}@{t0:.2f}" for n, t0, t1, c in ev if c.kind == "event" and t0 < b and t1 > a]
        print(f"{r[0]:<13}{r[1]:6.2f} mean {r[3]:5.1f} worst {r[4]:5.1f}  <- {', '.join(ov)}")
