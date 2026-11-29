# Frame QA of a finished video. usage: python3 tools/qa.py <video.mp4>   (needs opencv-python, numpy)
# Prints: black frames (luma<12), white frames (>235: only the FLASH frame is allowed), frozen runs (>=8 frames with no change),
# and "spikes" = frames whose difference from the previous frame is huge (should be only planned cuts/impacts: compare with SHOTS.md).
import cv2,numpy as np,sys
cap=cv2.VideoCapture(sys.argv[1]);prev=None;i=0;L=[];D=[]
while True:
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(f,(270,480)),cv2.COLOR_BGR2GRAY).astype(np.float32)
    L.append(g.mean()); D.append(0 if prev is None else np.abs(g-prev).mean()); prev=g; i+=1
L=np.array(L);D=np.array(D)
print("frames",i,"luma min/max",L.min().round(1),L.max().round(1))
print("black(<12):",np.where(L<12)[0].tolist(),"white(>235):",np.where(L>235)[0].tolist())
print("frozen run>=8:",[j for j in range(8,i) if D[j-7:j+1].max()<0.05][:10])
med=np.median(D); print("median diff",round(med,2))
sp=np.where(D>max(8*med,12))[0]; print("spikes:",[(int(j),round(float(D[j]),1)) for j in sp])
