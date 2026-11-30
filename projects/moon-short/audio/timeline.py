# Picture timeline of "The Great Moon Hoax", mirrored (read-only) from SHOTS.md: 30 fps, TOTAL = 1530 f = 51.000 s.
# Every frame number below is a locked picture event from the shot list; times are frame / 30.
# Events SHOTS.md does not pin to a frame are chosen here (mostly inside measured narration gaps) and listed in cues.md.
import json
import os

FPS = 30
TOTAL = 1530
DUR = TOTAL / FPS            # 51.0 s exactly
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fr(f):
    return f / FPS


# id: (first frame, end frame, set, light)
SHOTS = {
    1: (0, 227, "New York street + Moon (hook)", "blue to gold"), 2: (227, 365, "printing press room", "warm"),
    3: (365, 530, "Cape observatory + telescope", "golden hour"), 4: (530, 660, "eyepiece view, lunar landscape", "bright fantasy"),
    5: (660, 776, "editor's desk (Locke)", "warm"), 6: (776, 874, "street, newspaper stand", "bright"),
    7: (874, 1017, "press room / observatory", "golden"), 8: (1017, 1085, "Herschel's study", "warm"),
    9: (1085, 1198, "newspaper office", "warm"), 10: (1198, TOTAL, "phone, 1835 street, the Moon", "bright to starry"),
}
XF = [365, 1198]                     # 5-frame anchored dissolves

# locked picture events (frames)
FLASH = 224


def shot_t(i):
    a, b = SHOTS[i][:2]
    return fr(a), fr(b)


def shot_at(t):
    f = t * FPS
    for i, (a, b, *_r) in SHOTS.items():
        if a <= f < b:
            return i
    return 10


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
