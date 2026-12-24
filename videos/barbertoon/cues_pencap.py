# cues_pencap.py: word timings (videos/pencap/voice/words.json) -> src/pencap/cues.ts; without a recording it uses an estimate
import json, os, re
D='../pencap/voice/'; txt=open(D+'script.txt').read().split()
if os.path.exists(D+'words.json'):
    w=json.load(open(D+'words.json')); W=[(x['w'],x['s'],x['e']) for x in w]; end=W[-1][2]
else:
    W=[(t,i*.305,i*.305+.28) for i,t in enumerate(txt)]; end=W[-1][2]
n=lambda t: 'eight' if t.strip('.,')=='8' else re.sub(r'[^a-z]','',t.lower())
L=[n(x[0]) for x in W]
want=dict(hole='hole 1',guess='usual 1',ink='ink 1',breathe='breathe 1',nice='nice 1',wrong='wrong 1',hole2='hole 2',real='real 1',us='us 1',chew='chew 1',klass='class 1',meet='meetings 1',allday='all 1',once='once 1',somebody='somebody 1',breathes='breathes 1',moment='moment 1',goes='goes 1',pipe='pipe 1',makers='makers 1',hole3='hole 3',stuck='stuck 1',squeeze='squeeze 1',through='through 1',standard='standard 1',much='much 1',eight='eight 1',minute='minute 1',buys='buys 1',doctor='doctor 1',ink2='ink 2',look='look 1',side='side 1',many='many 2',tiny='tiny 1',too='too 1',one='one 1',pen2='pen 5',other='other 1',you='you 1')
out={}
for k,v in want.items():
    t,o=v.split(); idx=[i for i,x in enumerate(L) if x==t]
    if len(idx)<int(o): raise SystemExit(f'missing {v}: {idx}')
    out[k]=round(W[idx[int(o)-1]][1]*30)
total=round((end+0.55)*30)
open('src/pencap/cues.ts','w').write('// made by cues_pencap.py from the voice timing: first frame of each cue word\nexport const TOTAL = %d;\nexport const C = %s;\n'%(total,json.dumps(out).replace('"','')))
print(total,out)
