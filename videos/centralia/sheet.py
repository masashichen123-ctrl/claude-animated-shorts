import sys, glob
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + '/*.jpg')); out = sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4; tw = 480
ims = []
for f in fs: im = Image.open(f).convert('RGB').resize((tw, tw * 9 // 16)); ImageDraw.Draw(im).text((6, 6), f.split('/f')[-1][:-4] + ' / ' + f"{int(f.split('/f')[-1][:-4]) / 30:.1f}s", fill=(255, 40, 40)); ims.append(im)
rows = (len(ims) + cols - 1) // cols; S = Image.new('RGB', (tw * cols, tw * 9 // 16 * rows))
for k, i in enumerate(ims): S.paste(i, ((k % cols) * tw, (k // cols) * (tw * 9 // 16)))
S.save(out, quality=88)
