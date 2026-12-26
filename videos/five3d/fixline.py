import subprocess,numpy as np
from line import frames,close_v,W,H
src='clips/elevator3d/night_868_946.mkv'; F=frames(src,0).copy(); assert len(F)==79
for i in range(917-868,79):
    Y=480; f=F[i][:Y+40].astype(np.int16); p=np.pad(f,((20,0),(0,0),(0,0)),mode='edge')
    c=np.stack([close_v(p[...,k],9) for k in range(3)],-1)[20:]; l=f.sum(2); m=(c.sum(2)-l>40)
    m[:, 480:600]&=(868+i>920); m[Y:]=False; m[:, :0]=False
    rows=m.sum(1); f[m]=c[m]; F[i][:Y+40]=f.astype(np.uint8); print(868+i,int(m.sum()),end=' | ')
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264rgb','-crf','8','-preset','medium','night_fixed.mkv'],stdin=subprocess.PIPE); p.communicate(F.tobytes()); print(p.returncode)
