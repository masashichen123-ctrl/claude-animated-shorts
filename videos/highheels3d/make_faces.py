# paints the "star eyes" expression in the shared face style: barber3d/faces/hh_star_<blink>_<look>.png (run once; the results are committed)
import os, sys, math
_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../barber3d"); sys.path.insert(0, _F)
from faces import *
def star_(d, x, y, r, col): d.polygon([P(x + (r if i % 2 == 0 else r * .50) * math.sin(math.pi * i / 5), y - (r if i % 2 == 0 else r * .50) * math.cos(math.pi * i / 5)) for i in range(10)], fill=col)
for bl in (0, 1, 2):
    for lk in (-1, 0, 1):
        im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); sx = .09 * lk + .02; r = (.285, .255, .285)[bl]
        for s, x in ((-1, -.27 + sx), (1, .27 + sx)): star_(d, x, .0, r + .085, INK); star_(d, x, .0, r, (255, 206, 40, 255)); ell(d, x - .055, -.045, .042, .055, fill=WHITE); brow(d, x, -.44, s, .02, .06, .05)
        open_mouth(im, .11 * lk + .03, .33, .24, .27, teeth=.075); im.resize((S, S), Image.LANCZOS).save(os.path.join(_F, f"faces/hh_star_{bl}_{lk + 1}.png"))
