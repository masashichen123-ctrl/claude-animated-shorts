import glob, os; import numpy as np; from PIL import Image
for p in sorted(glob.glob("/tmp/zprev/ord/*/f*.png")):
    q = p.replace("/ord/", "/all/"); a, b = (np.asarray(Image.open(x).convert("RGB").resize((270, 480), Image.BOX), "f4") for x in (p, q)); d = np.abs(a - b).max(2); print(p[-20:], "mean %.2f  changed %.2f %%" % (d.mean(), 100 * (d > 40).mean()), "  <-----" if (d > 40).mean() > .002 else "")
