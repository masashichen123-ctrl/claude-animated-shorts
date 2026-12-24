# measures per still: median HSV saturation, luma p5 / median (0..1)
import sys
from PIL import Image
import numpy as np
for f in sys.argv[1:]:
    a=np.asarray(Image.open(f).convert('RGB')).astype(float)/255; mx,mn=a.max(2),a.min(2); s=(mx-mn)/np.maximum(mx,1e-6); y=a@[.2126,.7152,.0722]
    print(f.split('_')[-1], 'sat %.2f  p5 %.2f  med %.2f'%(np.median(s),np.percentile(y,5),np.median(y)))
