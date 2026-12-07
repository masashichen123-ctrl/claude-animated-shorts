# char-level alignment of the script words to whisper word times -> voice/captions.json
import json, re, difflib
SCRIPT = "Why are fire trucks painted bright red? Meet Arthur, a broke volunteer fire captain in the early 1900s. Back then, horses pulled wooden fire wagons, and there were no siren laws or flashing LED lights. Arthur needed drivers to spot his crew barreling down crowded city streets fast. Every car on the road was painted black because Henry Ford’s black paint dried the quickest. So Arthur marched into a hardware store and bought the loudest, cheapest paint on the shelf—bright red. Suddenly, his wagon stood out like a flare against a sea of black Model Ts. Even though lime-yellow is actually easier for human eyes to see at night, Arthur’s budget paint job became the permanent uniform of firefighting."
W = json.load(open('voice/words.json'))
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
# split script into display words; keep hyphen/dash compounds split on em dash only
words = [x for x in re.split(r'\s+|—', SCRIPT) if x]
sc, sidx = '', []
for i, x in enumerate(words):
    for ch in norm(x): sc += ch; sidx.append(i)
wc, widx = '', []
for i, x in enumerate(W):
    for ch in norm(x['w']): wc += ch; widx.append(i)
sm = difflib.SequenceMatcher(None, sc, wc, autojunk=False)
m = {}
for a, b, n in sm.get_matching_blocks():
    for k in range(n): m.setdefault(sidx[a + k], []).append(widx[b + k])
out = []
for i, x in enumerate(words):
    ws = m.get(i)
    if ws: s, e = W[min(ws)]['s'], W[max(ws)]['e']
    else: s = out[-1]['e'] if out else 0; e = s + 0.2
    disp = x.strip('.,?')
    out.append({'w': disp.upper() if False else disp, 's': s, 'e': e})
for i in range(len(out) - 1):
    nx = out[i + 1]['s']
    out[i]['e'] = nx if nx - out[i]['e'] < 0.5 else out[i]['e'] + 0.25
out[-1]['e'] += 0.4
out[0]['s'] = 0
json.dump(out, open('voice/captions.json', 'w'), indent=0)
print(len(out), [ (o['w'], round(o['s'],2)) for o in out if any(c.isdigit() for c in o['w']) or '-' in o['w']])
print(out[-3:])
