import sys;sys.path.insert(0,'/tmp/claude-0/five/cv')
import subprocess,numpy as np,cv2
cv2.setNumThreads(1);W,H=540,960
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13));K9=np.ones((11,11),np.uint8)
gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
def warp(src,dst):   # src seen from dst
    f=dis.calc(dst[0],src[0],None); mx,my=gx+f[...,0],gy+f[...,1]
    g=cv2.remap(src[0],mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0); ok=(np.abs(cv2.blur(g,(25,25)).astype(int)-cv2.blur(dst[0],(25,25)))<14)
    return cv2.erode(g,K9),ok,f
def comps(m):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8); r=[]
    for i in range(1,n):
        x,y,w,h,a=s[i]; L=max(w,h)
        if L>=30 and a<L*7: r.append((int(x*2),int(y*2),int(w*2),int(h*2)))
    return r
p=sys.argv[1];P=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-vf','scale=540:960:flags=area','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE);b=[];n=-1;tot=0
while True:
    r=P.stdout.read(W*H)
    if len(r)<W*H: break
    g=np.frombuffer(r,np.uint8).reshape(H,W); bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,K); b=(b+[(g,bh)])[-3:]; n+=1
    if len(b)==3:
        A,ok1,_=warp(b[0],b[1]);C,ok2,_=warp(b[2],b[1]); on=(b[1][1]>45)&(b[1][0]<100)&(A.astype(int)-b[1][0]>40)&(C.astype(int)-b[1][0]>40)&ok1&ok2
        c=comps(on)
        if c: tot+=1; print(p.split('/')[-1][:9],n-1,c[:4],flush=True)
print(p.split('/')[-1],'frames with hits',tot)
