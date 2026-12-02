# Picture timeline of "The Pastry War", mirrored (read-only) from SHOTS.md: 30 fps, TOTAL = 1380 f = 46.000 s.
# Every frame number below is a locked picture event from the shot list; times are frame / 30.
# Events SHOTS.md does not pin to a frame are chosen here (mostly inside measured narration gaps) and listed in cues.md.
import json
import os

FPS = 30
TOTAL = 1380
DUR = TOTAL / FPS            # 46.0 s exactly
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fr(f):
    return f / FPS


# id: (first frame, end frame, set, light)
SHOTS = {
    1: (0, 176, "French frigate at sea, then the pastry tray (hook)", "bright"), 2: (176, 400, "pastry shop, Mexico City street", "warm"),
    3: (400, 535, "shop interior, then the king's court", "warm to formal"), 4: (535, 690, "council room with the giant bill", "formal"),
    5: (690, 795, "Mexican balcony, then the blockaded harbour", "bright"), 6: (795, 960, "the fortress on the reef, then the lone rowboat", "golden"),
    7: (960, 1045, "the fortress under bombardment", "dusk"), 8: (1045, 1175, "the British diplomat's tea table", "warm"),
    9: (1175, TOTAL, "montage, then Remontel's shop and the cake", "warm and bright"),
}
XF = [535, 1175]                     # 5-frame anchored dissolves

# locked picture events (frames)
FLASH = 176


def shot_t(i):
    a, b = SHOTS[i][:2]
    return fr(a), fr(b)


def shot_at(t):
    f = t * FPS
    for i, (a, b, *_r) in SHOTS.items():
        if a <= f < b:
            return i
    return 9


def words():
    return json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def lines():
    return json.load(open(os.path.join(ROOT, "voice", "lines.json"), encoding="utf-8"))


def speech_spans(merge=0.25):
    """spoken spans keyed from words.json (s, e); merged when the gap is < merge s"""
    sp = []
    for w in words():
        s, e = float(w["s"]), max(float(w["e"]), float(w["s"]) + 0.12)
        if sp and s - sp[-1][1] < merge:
            sp[-1][1] = max(sp[-1][1], e)
        else:
            sp.append([s, e])
    return sp
