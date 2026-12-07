# char-level alignment of the script words to whisper word times -> voice/captions.json
import json, re, difflib
SCRIPT = "Why does every airplane window have a tiny hole in it? Meet Tom, a 1950s aerospace engineer designing the first high-altitude passenger jets. Back then, windows were blowing out mid-flight from massive air pressure differences. Tom needed a way to keep the outer window from taking all the stress at 35,000 feet. So he drilled a 0.02-inch bleed hole into the middle plastic pane. Now, cabin air slowly equalizes between the panes, making the outer glass carry the pressure while the inner pane stays safe. Even if the outer window cracks, that inner pane holds the cabin together. That tiny hole isn't a defect—it's the reason you don't get sucked out at cruising altitude."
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
