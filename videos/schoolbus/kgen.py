# word-cue frames for shots.js: voice/captions.json -> src/k.js  (K.<word>[n] = first frame of nth occurrence)
import json, re, sys
caps = json.load(open('voice/captions.json')); K = {}; seen = {}
for c in caps:
    for part in re.split(r'[—–-]', c['w']):
        k = re.sub(r'[^a-z0-9]', '', part.lower())
        if not k: continue
        seen[k] = seen.get(k, 0) + 1; key = k if seen[k] == 1 else f'{k}{seen[k]}'
        if key[0].isdigit(): key = 'n' + key
        K[key] = round(c['s'] * 30)
dur = round((caps[-1]['e'] + 1.2) * 30)
open('src/k.js', 'w').write(f'export const K = {json.dumps(K)};\nexport const DUR = {dur};\n'); print(len(K), 'cues, DUR', dur)
