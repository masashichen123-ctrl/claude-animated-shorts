# cues_manhole.py: word timings (videos/manhole/voice/words.json) -> src/manhole/cues.ts; without a recording it uses an estimate
import json, os, re
D='../manhole/voice/'; txt=open(D+'script.txt').read().split()
if os.path.exists(D+'words.json'):
    w=json.load(open(D+'words.json')); W=[(x['w'],x['s'],x['e']) for x in w]; end=W[-1][2]
else:
    W=[(t,i*.305,i*.305+.28) for i,t in enumerate(txt)]; end=W[-1][2]
n=lambda t: 'eight' if t.strip('.,')=='8' else re.sub(r'[^a-z]','',t.lower())
L=[n(x[0]) for x in W]
want=dict(round='round 1',looks='looks 1',style='style 1',isnt='isnt 1',try1='try 1',square='square 1',wider='wider 1',corner='corner 1',side='side 1',lift='lift 1',turn='turn 1',drops='drops 1',hole='hole 1',somebody='somebody 1',below='below 1',great='great 1',now='now 1',circle='circle 1',same='same 1',every='every 1',so='so 2',fall='fall 1',own='own 1',weigh='weigh 1',pounds='pounds 1',good='good 1',carrying='carrying 1',but='but 1',roll='roll 1',back='back 1',any='any 1',fits='fits 1',no='not 2',one='one 2',used='used 1',triangles='triangles 1',pointing='pointing 1',flows='flows 1',but2='but 2',job='job 1',stay='stay 1',there='there 1',down='down 2',here='here 1')
out={}
for k,v in want.items():
    t,o=v.split(); idx=[i for i,x in enumerate(L) if x==t]
    if len(idx)<int(o): raise SystemExit(f'missing {v}: {idx}')
    out[k]=round(W[idx[int(o)-1]][1]*30)
total=round((end+0.55)*30)
open('src/manhole/cues.ts','w').write('// made by cues_manhole.py from the voice timing: first frame of each cue word\nexport const TOTAL = %d;\nexport const C = %s;\n'%(total,json.dumps(out).replace('"','')))
print(total,out)
