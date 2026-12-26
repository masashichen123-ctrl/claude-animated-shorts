import sys,os
import os;x,v,out=sys.argv[1:]; R=os.environ.get('ROOT','/home/user/claude-animated-shorts')+'/videos/%s3d/mix_full.py'%x; s=open(R).read()
s=s.replace('os.path.abspath(__file__)',repr(R),1).replace('out = os.path.join(H, "full_mix.wav")','out = %r'%out)
s=s.replace('g = {"__name__": "mixfull"}','S = S.replace("os.path.join(HERE, \'../voice/voice.wav\')", %r)\ng = {"__name__": "mixfull"}'%repr(os.path.abspath(v)),1)
exec(compile(s,'m','exec'))
