# cues_keys.py: word timings (videos/keyboard/voice/words.json) -> src/keys/cues.ts; without a recording it uses an estimate
import json, os, re
D='../keyboard/voice/'; txt=open(D+'script.txt').read().split()
if os.path.exists(D+'words.json'):
    w=json.load(open(D+'words.json')); W=[(x['w'],x['s'],x['e']) for x in w]; end=W[-1][2]
else:
    W=[(t,i*.305,i*.305+.28) for i,t in enumerate(txt)]; end=W[-1][2]
n=lambda t: 'eight' if t.strip('.,')=='8' else re.sub(r'[^a-z]','',t.lower())
L=[n(x[0]) for x in W]
want=dict(why='why 1',keyboards='keyboards 1',abc='abc 1',used='used 1',first='first 1',typewriters='typewriters 1',letters='letters 1',almost='almost 1',inside='inside 1',every='every 1',little='little 1',arm='arm 1',type='type 1',fast='fast 1',arms='arms 1',crashed='crashed 1',stuck='stuck 1',so='so 1',story='story 1',shuffled='shuffled 1',stop='stop 1',jams='jams 1',but='but 2',another='another 1',some='some 1',telegraph='telegraph 1',operators='operators 1',typed='typed 1',beeps='beeps 1',old='old 1',slowed='slowed 1',down='down 1',letters3='letters 3',moving='moving 1',until='until 1',worked='worked 1',then='then 1',sold='sold 1',everybody='everybody 1',learned='learned 1',even='even 1',inventor='inventor 1',new='new 1',layouts='layouts 1',too='too 2',late='late 1',today='today 1',no='no 1',metal='metal 2',nothing='nothing 1',jam='jam 1',but3='but 3',phone='phone 1',still='still 1',top='top 1',spell='spell 1',one='one 1',long='long 1',word='word 1',typewriter='typewriter 1',go='go 1',tryit='try 1')
out={}
for k,v in want.items():
    t,o=v.split(); idx=[i for i,x in enumerate(L) if x==t]
    if len(idx)<int(o): raise SystemExit(f'missing {v}: {idx}')
    out[k]=round(W[idx[int(o)-1]][1]*30)
total=round((end+0.55)*30)
open('src/keys/cues.ts','w').write('// made by cues_keys.py from the voice timing: first frame of each cue word\nexport const TOTAL = %d;\nexport const C = %s;\n'%(total,json.dumps(out).replace('"','')))
print(total,out)
