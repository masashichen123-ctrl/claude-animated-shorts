# makes the one new expression of this Short: "cr_peek", asleep with one eye open (put together from two shared faces)
import os; from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../barber3d/faces")
for l in range(3):
    a = Image.open(f"{D}/smug_1_{l}.png").convert("RGBA"); b = Image.open(f"{D}/ip_sly_0_{l}.png").convert("RGBA"); w, h = a.size; o = a.copy(); box = (w // 2, 0, w, int(h * .585)); o.paste(b.crop(box), box)
    for k in (0, 1): o.save(f"{D}/cr_peek_{k}_{l}.png")
