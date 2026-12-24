# cues_coins.py: word timings (videos/coins/voice/words.json) -> src/coin/cues.ts; without a recording it uses an estimate
import json, os, re
D='../coins/voice/'; txt=open(D+'script.txt').read().split()
if os.path.exists(D+'words.json'):
    w=json.load(open(D+'words.json')); W=[(x['w'],x['s'],x['e']) for x in w]; end=W[-1][2]
else:
    W=[(t,i*.305,i*.305+.28) for i,t in enumerate(txt)]; end=W[-1][2]
n=lambda t: 'eight' if t.strip('.,')=='8' else re.sub(r'[^a-z]','',t.lower())
L=[n(x[0]) for x in W]
want=dict(why='why 1',coins='coins 1',tiny='tiny 1',grip='grip 1',nope='nope 1',they='theyre 1',stop='stop 1',thieves='thieves 1',old='coins 2',silver='silver 1',so='so 1',shaved='shaved 1',edge='edge 1',spent='spent 1',kept='kept 1',shave2='shave 1',coins3='coins 3',whole='whole 1',lump='lump 1',who='who 1',slightly='slightly 1',nobody='nobody 1',mint='mint 1',clever='clever 1',pressed='pressed 1',around='around 1',shave3='shave 2',edge2='edge 2',gone='gone 1',busted='busted 1',england='england 1',man='man 1',crooks='crooks 1',isaac='isaac 1',yes='yes 1',gravity='gravity 1',but='but 1',pennies='pennies 1',smooth='smooth 1',nobody2='nobody 2',rob='rob 1',today='today 1',quarters='quarters 1',no='no 1',silver3='silver 3',but2='but 2',stayed='stayed 1',all='all 2',go='go 1',count='count 1',wait='wait 1')
out={}
for k,v in want.items():
    t,o=v.split(); idx=[i for i,x in enumerate(L) if x==t]
    if len(idx)<int(o): raise SystemExit(f'missing {v}: {idx}')
    out[k]=round(W[idx[int(o)-1]][1]*30)
total=round((end+0.55)*30)
open('src/coin/cues.ts','w').write('// made by cues_coins.py from the voice timing: first frame of each cue word\nexport const TOTAL = %d;\nexport const C = %s;\n'%(total,json.dumps(out).replace('"','')))
print(total,out)
