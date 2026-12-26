# fit a fresh voice take to a finished film: fit.py <short> <take.mp3> <out.wav>
import sys,json,re,subprocess as sp,numpy as np,soundfile as sf
from scipy.optimize import minimize
from difflib import SequenceMatcher
R='/home/user/claude-animated-shorts/videos/';x,take,out=sys.argv[1:]
N={'coins':1086,'pencap':1026,'piggybank':1069,'keyboard':1187,'elevator':1038}[x]/30
norm=lambda w:re.sub(r'[^a-z0-9]','',w.lower().replace('’',"'"))
txt=open(R+x+'/voice/script.txt').read().split()
old=json.load(open(R+x+'/voice/words.json'))
sr=48000
y=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',take,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=1)
s,_=m.transcribe(resample_poly(y,1,3).astype('f4'),word_timestamps=True,condition_on_previous_text=False)
new=[{'w':q.word.strip(),'s':q.start,'e':q.end} for p in s for q in p.words]
print('HEARD:',' '.join(q['w'] for q in new))
def times(W):                       # start/end per script word (interpolated where unmatched)
    A=[norm(t) for t in txt];B=[norm(q['w']) for q in W];S=[None]*len(A);E=[None]*len(A)
    for a,b,n in SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for k in range(n):S[a+k],E[a+k]=W[b+k]['s'],W[b+k]['e']
    i=[k for k in range(len(A)) if S[k] is not None]
    miss=[txt[k] for k in range(len(A)) if S[k] is None]
    return np.interp(range(len(A)),i,[S[k] for k in i]),np.interp(range(len(A)),i,[E[k] for k in i]),miss
oS,oE,m1=times(old);nS,nE,m2=times(new);print('unmatched old',m1,'new',m2)
# loudness envelope and silences of the take
h=480;n=len(y)//h;env=20*np.log10(np.sqrt((y[:n*h].reshape(n,h)**2).mean(1))+1e-9);q=env<np.percentile(env,95)-32
gaps=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]:j+=1
        if j-i>=6:gaps.append((i*h/sr,j*h/sr))
        i=j
    else:i+=1
first=[0];cut=[(0,next((b for a,b in gaps if a<.05),0))]
for k in range(1,len(txt)):
    stop=txt[k-1][-1] in '.?!:';comma=txt[k-1][-1]==',' and oS[k]-oE[k-1]>.1
    if not(stop or comma):continue
    c=(nE[k-1]+nS[k])/2;cand=[g for g in gaps if g[0]>cut[-1][1]+.12]
    g=min(cand,key=lambda g:max(g[0]-c,c-g[1],0)) if cand else (9e9,9e9)
    if max(g[0]-c,c-g[1],0)>(.35 if stop else .15):
        if comma:continue
        lo=int(max(c-.3,cut[-1][1]+.2)*100);z=lo+int(np.argmin(np.convolve(env[lo:int((c+.3)*100)],np.ones(3)/3,'same')));g=(z/100-.01,z/100+.03);print('quiet point before',txt[k],round(z/100,2))
    first.append(k);cut.append(g)
end=[c[0] for c in cut[1:]]+[gaps[-1][0] if gaps[-1][1]>len(y)/sr-.1 else len(y)/sr]
a=np.array([max(c[1]-.03,0) for c in cut]);b=np.minimum(np.array(end)+.07,len(y)/sr);
P=[]
for k in range(len(a)):                 # tighten long pauses inside a sentence
    p=[];c=a[k]
    for g0,g1 in gaps:
        if g0>a[k]+.15 and g1<b[k]-.15 and g1-g0>.17:p.append((c,g0+.06));c=g1-.06
    p.append((c,b[k]));P.append(p)
d=np.array([sum(q-p for p,q in S) for S in P])
def piece(S):
    o=np.zeros(0);n=int(.008*sr)
    for p,q in S:
        z=y[int(p*sr):int(q*sr)].copy()
        if len(o):z[:n]*=np.linspace(0,1,n);o[-n:]*=np.linspace(1,0,n);o[-n:]+=z[:n];z=z[n:]
        o=np.append(o,z)
    return o
srcpos=lambda S,x:sum(max(0,min(x,q)-p) for p,q in S)
T=np.array([oS[k] for k in first]);T[0]=0;K=len(T);g=.05
f=lambda v:((v[K:]/.24)**8).sum()+(((v[:K]-T)/.12)**2).sum()+((v[K:]/.10)**2).sum()+((np.diff(v[K:])/.10)**2).sum()*.5
con=[{'type':'ineq','fun':lambda v:np.append(v[1:K],N-.10)-v[:K]-d*np.exp(-v[K:])-g}]
v0=np.append(T,np.full(K,.2));r=minimize(f,v0,constraints=con,bounds=[(0,None)]*K+[(-.08,.5)]*K,method='SLSQP',options={'maxiter':900})
t=r.x[:K];rate=np.exp(r.x[K:]);print('ok',r.success,'average speed %.3f max %.3f | shift max %.2fs'%(d.sum()/(d/rate).sum(),rate.max(),abs(t-T).max()))
O=np.zeros(int(round(N*sr)))
for k in range(K):
    p=piece(P[k]);fd=int(.012*sr);p[:fd]*=np.linspace(0,1,fd);p[-fd*3:]*=np.linspace(1,0,fd*3)
    if abs(rate[k]-1)>.004:p=np.frombuffer(sp.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','atempo=%.5f'%rate[k],'-f','f32le','-'],input=p.astype('f4').tobytes(),capture_output=True).stdout,'f4')
    i=int(t[k]*sr);p=p[:len(O)-i];O[i:i+len(p)]+=p
    last=first[k+1] if k+1<K else len(txt)
    err=max(abs(t[k]+srcpos(P[k],nS[j])/rate[k]-oS[j]) for j in range(first[k],last))
    print('%5.2f x%.2f shift %+.2f word-drift %.2f %s %s'%(t[k],rate[k],t[k]-T[k],err,'%.1f syl/s'%(sum(max(1,len(re.findall('[aeiouy]+',re.sub('e$','',norm(w))))) for w in txt[first[k]:last])*rate[k]/d[k]),' '.join(txt[first[k]:last])[:46]))
sf.write('/tmp/fit_tmp_%s.wav'%x,O,sr,subtype='FLOAT')
def L(f):
    e=sp.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-700:]
    return float(re.search(r'I:\s+(-[\d.]+)',e)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',e)[1])
want=L(R+x+'/voice/voice.wav')[0];have,pk=L('/tmp/fit_tmp_%s.wav'%x);G=10**((want-have)/20)
O=np.tanh(O*G/.97)*.97 if pk+want-have>-.5 else O*G
sf.write(out,O,sr,subtype='PCM_24');print('loudness',have,'->',L(out))
