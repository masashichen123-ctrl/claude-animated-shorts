# paints two expressions in the shared face style (run once; the results are committed): pt2_rage = furious, gritted teeth; pt2_yell = furious, shouting
import os, sys, math
_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../barber3d"); sys.path.insert(0, _F)
from faces import *
for nm in ("pc2_rage", "pc2_yell"):
    for bl in (0, 1, 2):
        for lk in (-1, 0, 1):
            im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); sx = .09 * lk + .02
            for s, x in ((-1, -.25 + sx), (1, .25 + sx)):
                if bl == 0: eye_wide(d, x, -.06, lk, r=.20, pr=.062, ring=.05)
                elif bl == 1: eye_closed(d, x, -.04)
                else: eye_squeeze(d, x, -.06, s)
                d.line([P(x - s * .23, -.17), P(x + s * .25, -.42)], fill=INK, width=int(U(.095)) if callable(U) else 40)
                for q in ((x - s * .23, -.17), (x + s * .25, -.42)): ell(d, q[0], q[1], .047, .047)
            if nm.endswith("rage"): teeth_box(d, .10 * lk + .03, .47, .40, .20, cols=5, rows=2)
            else: open_mouth(im, .10 * lk + .03, .28, .36, .36, teeth=.09)
            im.resize((S, S), Image.LANCZOS).save(os.path.join(_F, f"faces/{nm}_{bl}_{lk + 1}.png"))
