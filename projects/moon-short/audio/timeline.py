# Picture timeline of "The Pig War", mirrored (read-only) from SHOTS.md: 30 fps, TOTAL = 1650 f = 55.000 s.
# Every frame number below is a locked picture event from the shot list; times are frame / 30.
# Events SHOTS.md does not pin to a frame are chosen here (mostly inside measured narration gaps) and listed in cues.md.
import json
import os

FPS = 30
TOTAL = 1650
DUR = TOTAL / FPS            # 55.0 s exactly
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fr(f):
    return f / FPS


# id: (first frame, end frame, set, light)
SHOTS = {
    1: (0, 147, "bay hook", "bright"), 2: (147, 310, "pig CU / island map", "bright"), 3: (310, 475, "potato garden", "morning"),
    4: (475, 590, "Hudson's Bay post", "afternoon"), 5: (590, 770, "beach / bay / marines", "bright"),
    6: (770, 866, "standoff", "late afternoon"), 7: (866, 1030, "funeral / surveyor", "golden hour"),
    8: (1030, 1210, "twelve years", "seasons"), 9: (1210, 1410, "Kaiser study / bay", "warm"), 10: (1410, TOTAL, "monument", "golden hour"),
}
XF = [1030, 1210]                    # 5-frame anchored dissolves (shots 3, 5, 8, 9 also start with soft dissolves in the picture)

# locked picture events (frames)
FLASH = 147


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
