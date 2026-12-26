import subprocess,numpy as np,sys,re
from PIL import Image,ImageFilter
W,H=540,960
def mn(a,r=21): return np.asarray(Image.fromarray(a).filter(ImageFilter.MinFilter(r))).astype(np.int16)
def runs(m):   # longest run allowing small gaps along rows, tolerant of slope: OR of 3 neighbours
    q=m|np.roll(m,1,0)|np.roll(m,-1,0); best=(0,0,0)
    ys=np.where(q.sum(1)>=25)[0]
    for y in ys:
        r=q[y].astype(int); d=np.diff(np.r_[0,r,0]); s=np.where(d==1)[0]; e=np.where(d==-1)[0]
        if len(s):
            k=(e-s).argmax()
            if e[k]-s[k]>best[0]: best=(int(e[k]-s[k]),int(y*2),int(s[k]*2))
    return best
for p in sys.argv[1:]:
    a=int(re.findall(r'_(\d+)_\d+\.mkv',p)[0]); P=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-vf','format=gray,erosion,scale=540:960:flags=neighbor','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE); b=[];n=a-1;out=[]
    while True:
        r=P.stdout.read(W*H)
        if len(r)<W*H: break
        f=np.frombuffer(r,np.uint8).reshape(H,W); b.append((f.astype(np.int16),mn(f))); b=b[-3:]; n+=1
        if len(b)==3:
            m=np.minimum(b[0][1],b[2][1])-b[1][0]>30; h=runs(m); v=runs(m.T)
            if h[0]>=25: out.append((n-1,'H',)+h)
            if v[0]>=25: out.append((n-1,'V',v[0],v[2],v[1]))
    print(p.split('/')[-1],len(out),out[:30],flush=True)
