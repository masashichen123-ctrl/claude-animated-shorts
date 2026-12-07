# char-level alignment of the script words to whisper word times -> voice/captions.json
import json, re, difflib
SCRIPT = "Why do golf balls have hundreds of tiny dimples instead of being smooth? Meet Willie, a 19th-century Scottish golfer who couldn't afford brand-new gear. Every time he played with a smooth, fresh gutta-percha ball, it dropped out of the sky way too early. One day, Willie grabbed an old, scuffed-up ball covered in deep nicks and dents. He swung—and watched it soar twice as far as a new one. Those dents trapped a thin layer of turbulent air around the ball, slashing aerodynamic drag in half. Ball makers immediately started carving patterns into every ball they sold. Today, a smooth golf ball flies only half as far—meaning a beat-up ball literally invented modern golf."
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
