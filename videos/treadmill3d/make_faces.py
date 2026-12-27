# paints two expressions in the shared face style: tm_pant (huge eyes, tongue hanging out) and tm_yawn (eyes shut, big yawn). Run once; the results are committed.
import os, sys
_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../barber3d"); sys.path.insert(0, _F)
from faces import *
def eye(d, x, y, lk): ell(d, x, y, .235, .245, fill=WHITE, outline=INK, width=.05); ell(d, x + .055 * lk, y + .02, .078, .088); ell(d, x + .055 * lk - .028, y - .015, .024, .028, fill=WHITE)
def tongue(d, cx, y0, y1, w): poly(d, [(cx - w - .045, y0)] + [(cx + (w + .045) * math.cos(math.radians(180 - a)), y1 + (w + .045) * math.sin(math.radians(a))) for a in range(0, 181, 10)] + [(cx + w + .045, y0)], INK); poly(d, [(cx - w, y0)] + [(cx + w * math.cos(math.radians(180 - a)), y1 + w * math.sin(math.radians(a))) for a in range(0, 181, 10)] + [(cx + w, y0)], TONGUE); stroke(d, [(cx, y0 + .02), (cx + .004, (y0 + y1) / 2), (cx, y1 - .01)], .028, col=(180, 66, 84, 255))
for bl in (0, 1, 2):
    for lk in (-1, 0, 1):
        im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); sx = .09 * lk + .02
        for s, x in ((-1, -.27 + sx), (1, .27 + sx)):
            eye_closed(d, x, -.02) if bl else eye(d, x, -.03, lk); brow(d, x, -.44, s, -.05, .05, .05)
        cx = .11 * lk + .03; open_mouth(im, cx, .33, .24, .20, teeth=.06, tongue=False); d = ImageDraw.Draw(im); tongue(d, cx + .05, .44, .66, .105); sweat(d, -.62 + sx, -.40)
        im.resize((S, S), Image.LANCZOS).save(os.path.join(_F, f"faces/tm_pant_{bl}_{lk + 1}.png"))
        im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for s, x in ((-1, -.27 + sx), (1, .27 + sx)): eye_closed(d, x, -.06, .16, .04); brow(d, x, -.42, s, -.04, .06, .05)
        ell(d, cx, .44, .215, .275); ell(d, cx, .44, .165, .225, fill=MOUTH); m = Image.new("L", im.size, 0); ell(ImageDraw.Draw(m), cx, .44, .165, .225, fill=255); lay = Image.new("RGBA", im.size, TONGUE); lm = Image.new("L", im.size, 0); ell(ImageDraw.Draw(lm), cx, .66, .15, .11, fill=255); from PIL import ImageChops; im.paste(lay, (0, 0), ImageChops.multiply(m, lm))
        im.resize((S, S), Image.LANCZOS).save(os.path.join(_F, f"faces/tm_yawn_{bl}_{lk + 1}.png"))
