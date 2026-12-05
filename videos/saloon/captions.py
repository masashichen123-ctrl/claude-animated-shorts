# one-word captions from the script, timed by the whisper word times -> out/captions.ass
import json, re, difflib
SCRIPT = """Why is the food at a bar always so salty?
Chicago, 1900. A saloon keeper has a problem.
His beer costs a nickel, and one beer a man is not a living.
So he puts out a free lunch.
Salted herring. Salty ham. Cheese. Crackers. Pretzels.
Every bite built to make you thirsty.
You eat. You drink. You eat again. You order another. And another.
Then he hires a bouncer — not for the drunks. For the men who eat too much.
It worked so well that in 1913 Chicago moved to ban it. Only one saloonkeeper showed up to defend the free lunch.
Here's the twist. The food was never the gift.
The salt was the sale.
He wasn't feeding you. He was seasoning you."""
disp = [t for t in SCRIPT.replace('—', ' ').split() if re.sub(r'[^\w]', '', t)]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
W = json.load(open('voice/words.json'))
a = [norm(t) for t in disp]; b = [norm(x['w']) for x in W]
times = [None] * len(disp)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        for k in range(i2 - i1): times[i1 + k] = (W[j1 + k]['s'], W[j1 + k]['e'])
    elif i2 > i1 and j2 > j1:  # replace: spread the script words over the heard span
        s, e = W[j1]['s'], W[j2 - 1]['e']
        for k in range(i2 - i1): times[i1 + k] = (s + (e - s) * k / (i2 - i1), s + (e - s) * (k + 1) / (i2 - i1))
for k, t in enumerate(times):  # any leftovers: interpolate between neighbours
    if t is None: p = times[k - 1]; times[k] = (p[1], p[1] + 0.25)
def ts(x): x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h}:{m:02d}:{s:05.2f}"
lines = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "",
  "[V4+ Styles]", "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
  "Style: Word,Inter Display,112,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,1,0,1,8,4,2,60,60,520,1", "",
  "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
END = 1417 / 30
for k, (word, (s, e)) in enumerate(zip(disp, times)):
    nxt = times[k + 1][0] if k + 1 < len(times) else END
    end = nxt if nxt - s < 0.9 else min(e + 0.25, nxt)
    txt = re.sub(r'[.,]+$', '', word)
    lines.append(f"Dialogue: 0,{ts(s)},{ts(max(end, s + 0.12))},Word,,0,0,0,,{{\\fscx118\\fscy118\\t(0,90,\\fscx100\\fscy100)}}{txt}")
open('out/captions.ass', 'w').write('\n'.join(lines) + '\n')
print(len(disp), 'words;', ' '.join(f"{d}@{t[0]:.2f}" for d, t in list(zip(disp, times))[60:75]))
