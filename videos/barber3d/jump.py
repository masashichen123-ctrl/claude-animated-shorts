# frame-to-frame difference scan: python jump.py dir  -> prints outliers (pop / missing / black)
import sys,glob,numpy as np
from PIL import Image
from multiprocessing import Pool
def L(p): return np.asarray(Image.open(p).convert("RGB").resize((108,192),Image.BOX),float)
if __name__=="__main__":
    fs=sorted(glob.glob(sys.argv[1]+"/f?????.png"))
    with Pool(2) as P: A=P.map(L,fs)
    n=[int(f[-9:-4]) for f in fs]; d=np.array([np.abs(a-b).mean() for a,b in zip(A,A[1:])])
    for i in range(len(d)):
        w=np.median(d[max(0,i-4):i+5])
        if d[i]>2.2*w+0.6 or n[i+1]!=n[i]+1: print(n[i],"->",n[i+1],round(d[i],2),"local",round(w,2))
    print(len(fs),"frames, mean lum min",round(min(a.mean() for a in A),1),"max diff",d.max().round(2),"min diff",d.min().round(3))
