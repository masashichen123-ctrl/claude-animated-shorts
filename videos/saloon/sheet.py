import sys, glob
from PIL import Image
fs = sorted(glob.glob(sys.argv[1] + '/*.png')); out = sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 3
ims = [Image.open(f).convert('RGB') for f in fs]; w, h = ims[0].size; s = 360 / w
ims = [i.resize((360, int(h * s))) for i in ims]; rows = (len(ims) + cols - 1) // cols
S = Image.new('RGB', (360 * cols, ims[0].size[1] * rows))
for k, i in enumerate(ims): S.paste(i, ((k % cols) * 360, (k // cols) * i.size[1]))
S.save(out, quality=90)
