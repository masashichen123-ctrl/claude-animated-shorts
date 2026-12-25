# joins every part into one 1248-frame video by streaming raw frames (no unpacking to disk)
import subprocess, glob, os, re, sys
C='/tmp/claude-0/p4/clips/'; P='/home/user/claude-animated-shorts/videos/popcorn3d/'; W=1080; H=1920; N=W*H*3
clips=[]
for f in glob.glob(C+'*.mkv'):
    a,b=map(int,re.search(r'_(\d+)_(\d+)\.mkv',f).groups()); clips.append((a,b,f))
plan=[]
OV={(668,711):C+'street_668_711.mkv'}
f=0
base=[c for c in clips if (c[0],c[1]) not in OV]
def png(n):
    for p in (f'/tmp/claude-0/p4/wall/f{n:05d}.png', f'/tmp/claude-0/p3/full/all/a{n:05d}.png' if 62<=n<=136 else ''):
        if p and os.path.exists(p): return p
src={}
for a,b,p in base:
    for n in range(a,b+1): src.setdefault(n,(p,n-a))
for (a,b),p in OV.items():
    for n in range(a,b+1): src[n]=(p,n-a)
for n in range(1248):
    if png(n): src[n]=(png(n),None)
miss=[n for n in range(1248) if n not in src]
print('missing',len(miss),miss[:1],miss[-1:])
if miss or len(sys.argv)<2: sys.exit()
os.makedirs(P+'out',exist_ok=True)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',P+'full_mix.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
cur=None; pr=None; pos=0
def read1(p):
    return subprocess.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
for n in range(1248):
    p,k=src[n]
    if k is None: d=read1(p)
    else:
        if p!=cur or pos>k:
            if pr: pr.kill()
            pr=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); cur=p; pos=0
        while pos<=k: d=pr.stdout.read(N); pos+=1
    assert len(d)==N,(n,p,len(d)); enc.stdin.write(d)
enc.stdin.close(); print('enc',enc.wait())
