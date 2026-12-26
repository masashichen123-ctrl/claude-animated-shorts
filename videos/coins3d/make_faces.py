# paints the thief's eye mask under the shared faces: faces/th_<expression>_<blink>_<look>.png (run once; the results are committed)
import os, glob
from PIL import Image, ImageDraw
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../barber3d/faces"); USE = "smug grin laugh angry pt_scream pt_huh pt_fear dl_joy ck_dizzy ck_strain bs_beg happy bored worried nervous gr_awe bs_huh smile rm_adore tn_cross".split()
for e in USE:
    for p in glob.glob(f"{F}/{e}_?_?.png"):
        im = Image.open(p).convert("RGBA"); S = im.size[0]; k = S / 150 * 2; m = Image.new("RGBA", (S * 2, S * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(m); c = (74, 52, 138, 255); i = (36, 23, 38, 255)
        d.rectangle((0, 49.5 * k, 150 * k, 97.5 * k), fill=i); d.rectangle((0, 52 * k, 150 * k, 95 * k), fill=c); d.polygon([(66 * k, 99 * k), (76 * k, 84 * k), (86 * k, 99 * k)], fill=i); d.polygon([(69 * k, 99.5 * k), (76 * k, 88 * k), (83 * k, 99.5 * k)], fill=(0, 0, 0, 0)); d.rectangle((60 * k, 97.6 * k, 92 * k, 104 * k), fill=(0, 0, 0, 0))
        for x in (56.5, 95.5):
            for r, q in ((21.5, i), (19, (251, 248, 244, 255))): d.ellipse(((x - r) * k, (74 - r * .98) * k, (x + r) * k, (74 + r * .98) * k), fill=q)
        m = m.resize((S, S), Image.LANCZOS); m.alpha_composite(im); m.save(f"{F}/th_{os.path.basename(p)}")
print(len(glob.glob(F + "/th_*.png")))
