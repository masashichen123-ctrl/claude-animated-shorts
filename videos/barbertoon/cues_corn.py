# cues_corn.py: word timings (videos/popcorn/voice/words.json) -> src/corn/cues.ts; without a recording it uses an estimate
import json, os, re
D='../popcorn/voice/'; txt=open(D+'script.txt').read().split()
if os.path.exists(D+'words.json'):
    w=json.load(open(D+'words.json')); W=[(x['w'],x['s'],x['e']) for x in w]; end=W[-1][2]
else:
    W=[(t,i*.305,i*.305+.28) for i,t in enumerate(txt)]; end=W[-1][2]
n=lambda t: 'eight' if t.strip('.,')=='8' else re.sub(r'[^a-z]','',t.lower())
L=[n(x[0]) for x in W]
want=dict(why='why 1',because='because 1',lost='lost 1',fight='fight 1',early='early 1',fancy='fancy 1',thick='thick 1',silent='silent 1',nocr='no 1',crunch='crunching 1',some='some 1',leave='leave 1',coats='coats 1',but='but 1',outside='outside 1',sellers='sellers 1',machines='machines 1',wheels='wheels 1',follow='follow 1',crowd='crowd 1',anywhere='anywhere 1',so='so 1',parked='parked 1',door='door 1',then='then 1',sound='sound 1',now='now 1',nobody='nobody 1',hear='hear 1',chew='chew 1',and2='and 2',hard='hard 1',money='money 1',gone='gone 1',bag='bag 1',cost='cost 1',cents='cents 1',theaters3='theaters 3',struggling='struggling 1',whil='while 1',seller='seller 1',great='great 1',so2='so 2',owners='owners 1',gave='gave 1',up='up 1',first='first 1',rented='rented 1',spot='spot 1',lobby='lobby 1',then3='then 3',bought='bought 1',own='own 1',machine='machine 1',and3='and 3',snacks='snacks 1',lights='lights 1',so3='so 3',tried='tried 1',out='out 1',save='save 1',movies3='movies 3',pas='pass 1',corn='popcorn 5')
out={}
for k,v in want.items():
    t,o=v.split(); idx=[i for i,x in enumerate(L) if x==t]
    if len(idx)<int(o): raise SystemExit(f'missing {v}: {idx}')
    out[k]=round(W[idx[int(o)-1]][1]*30)
total=round((end+0.55)*30)
open('src/corn/cues.ts','w').write('// made by cues_corn.py from the voice timing: first frame of each cue word\nexport const TOTAL = %d;\nexport const C = %s;\n'%(total,json.dumps(out).replace('"','')))
print(total,out)
