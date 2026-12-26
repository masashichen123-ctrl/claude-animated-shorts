import subprocess,numpy as np,sys
from PIL import Image,ImageFilter
W,H=1080,1920
def frames(p,s):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'select=gte(n\\,{s})','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
def close_v(g,r=5):
    s=[np.roll(g,k,0) for k in range(-r,r+1)]; d=np.max(s,0); return np.min([np.roll(d,k,0) for k in range(-r,r+1)],0)
if __name__=='__main__':
    F=frames('clips/elevator3d/night_868_946.mkv',44)
    for i,f in enumerate(F):
        g=f.min(2).astype(np.int16)+0; l=f.astype(np.int16).sum(2)
        m=(close_v(l)-l)>90; rows=m.sum(1); ys=np.where(rows>=18)[0]
        out=[]; 
        for y in ys:
            if not out or y-out[-1][1]>3: out.append([int(y),int(y),int(rows[y])])
            else: out[-1][1]=int(y); out[-1][2]=max(out[-1][2],int(rows[y]))
        print(912+i,out[:12])
