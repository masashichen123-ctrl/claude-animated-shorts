# Picture timeline of "The War of the Bucket", mirrored (read-only) from SHOTS.md: 30 fps, TOTAL = 1440 f = 48.000 s.
# Every frame number below is a locked picture event from the shot list; times are frame / 30.
# Events SHOTS.md does not pin to a frame are chosen here (mostly inside measured narration gaps) and listed in cues.md.
import json
import os

FPS = 30
TOTAL = 1440
DUR = TOTAL / FPS            # 48.0 s exactly
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fr(f):
    return f / FPS


# id: (first frame, end frame, set, light)
SHOTS = {
    1: (0, 248, "battlefield + city well (hook)", "bright to golden"), 2: (248, 355, "two hill-top cities", "golden"),
    3: (355, 500, "Bologna's gate, marching army", "bright"), 4: (500, 630, "the battlefield", "bright then stormy"),
    5: (630, 755, "the well in Bologna's square", "warm"), 6: (755, 872, "Modena's cathedral tower", "golden"),
    7: (872, 1030, "hilltop castle, poet's desk", "warm"), 8: (1030, 1170, "the poet's page", "warm then bright"),
    9: (1170, 1235, "little opera house", "warm"), 10: (1235, TOTAL, "battlefield at dusk, the bucket", "golden to warm"),
}
XF = [872, 1235]                     # 5-frame anchored dissolves

# locked picture events (frames)
FLASH = 238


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
