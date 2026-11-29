# Picture timeline of "Project Pigeon", mirrored (read-only) from SHOTS.md: 30 fps, TOTAL = 1770 f = 59.000 s.
# Every frame number below is a locked picture event from the shot list; times are frame / 30.
# Events SHOTS.md does not pin to a frame are chosen here (mostly inside measured narration gaps) and listed in cues.md.
import json
import os

FPS = 30
TOTAL = 1770
DUR = TOTAL / FPS            # 59.0 s exactly
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fr(f):
    return f / FPS


# id: (first frame, end frame, set, light)
SHOTS = {
    1: (0, 168, "1940s lab hook", "warm"), 2: (168, 285, "chalkboard", "warm"), 3: (285, 362, "training box", "warm"),
    4: (362, 503, "nose cutaway", "warm"), 5: (503, 655, "screens POV / sky", "bright"), 6: (655, 803, "lab mistakes / rule", "warm"),
    7: (803, 856, "ballot box", "warm"), 8: (856, 943, "funding office", "warm"), 9: (943, 1066, "loft / cancel", "golden"),
    10: (1066, 1184, "radar room", "cool"), 11: (1184, 1375, "Navy office", "day"), 12: (1375, 1570, "electronics lab", "cool"),
    13: (1570, TOTAL, "modern office / ledge", "bright"),
}
XF = [1184, 1570]                    # 5-frame anchored dissolves

# locked picture events (frames)
HATCH = 121                # hatch pops open; pigeons peek @125 / 139 / 154
PEEKS = [125, 139, 154]
FLASH = 166                # white flash + plink
CHALK = (184, 265)
PECKS = [309, 324, 336]    # pellet pings @312 / 324 / 336
SCREENS = (406, 426)
HOPS = [438, 454, 470]     # three pigeons hop into seats (to 482)
DING = 571
STEER = (607, 632)
WRONG = 676
RULE = 728
AYE = (748, 782)
BALLOT = (818, 836)
CASH = (866, 890)
LOFT = (959, 984)
STAMP = 1002
PAGE = 1021
RADAR = (1111, 1135)
FOLDER = 1237
EMBLEM = (1286, 1337)
DRAWER = 1375
YEARS = (1408, 1429)
ELEC = (1481, 1539)
HOOK = 1525
OOH = (1604, 1627)
PUFF = (1688, 1730)
WINK = 1750

# chosen here (not pinned in SHOTS.md), mostly inside the measured narration gaps
SLAP = 690                 # Skinner's face-palm slap (gap after 'mistakes,' 22.98-23.26)
CHING = 934                # the cha-ching, in the gap after 'start.' (31.00-31.44)
SALUTE = 1172              # the salute (gap after 'birds.' 38.98-39.48)


def shot_t(i):
    a, b = SHOTS[i][:2]
    return fr(a), fr(b)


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
