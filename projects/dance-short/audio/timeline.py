# Picture timeline of "The Dancing Plague" (Strasbourg 1518), mirrored (read-only) from SHOTS.md: 30 fps, TOTAL = 1740 f = 58.000 s.
# Every frame number below is a locked picture event from the shot list; times are frame / 30.
# Where a locked event sits on a key narration word, the bright / sustained / voice-like part of its sound is moved into the
# nearest measured narration gap (the frame stays the visual sync point, and a dark short part of the sound sits on the
# frame); those choices are marked "gap" here and listed in cues.md.
import json
import os

FPS = 30
TOTAL = 1740
DUR = TOTAL / FPS            # 58.0 s exactly = 2,784,000 samples
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fr(f):
    return f / FPS


# id: (first frame, end frame, set, light)
SHOTS = {
    1: (0, 165, "Strasbourg market square, the council chief and the band", "bright summer"), 2: (165, 370, "narrow street, Frau Troffea", "July morning"),
    3: (370, 518, "square, the dancers join", "morning to noon"), 4: (518, 662, "council chamber, doctors", "warm interior"),
    5: (662, 808, "council chamber, the scroll", "bright"), 6: (808, 940, "guildhall, stage, musicians", "golden"),
    7: (940, 1100, "the square, chaos and collapse", "hot afternoon"), 8: (1100, 1290, "council steps, ban, stage torn down", "dusk"),
    9: (1290, 1385, "country road, the shrine", "golden hour"), 10: (1385, 1540, "university library, historian", "warm interior"),
    11: (1540, TOTAL, "dusk square, the stage in miniature", "warm gold"),
}
XF = [1385, 1540]                # 5-frame anchored dissolves

# locked picture events (frames, SHOTS.md)
CITY = 70
PURSE = 134
BAND = 149
FLASH = 165
CAL = 198
SPIRE = 217
DOOR = 247
HEELS = (336, 350)
LOAF = 416
JOLTS = (425, 433, 443)
SWELL = (472, 494)
PLEAD = 538
BEARDS = 557
CHART = (596, 619)
JIG = (648, 661)
SCROLL = (703, 718)
GULP = (755, 775)
DOORS = (809, 826)
HAMMER = (848, 857)
TUNING = (883, 893)
FLOURISH = (914, 928)
FRANTIC = (958, 976)
FLOPS = (1015, 1075)
SIGH = (1138, 1159)
XSTAMP = 1197
PLANKS = (1216, 1235)
NAILS = (1249, 1278)
WAGON = (1310, 1336)
CHAPEL = (1349, 1363)
POINTER = 1415
BOWL = 1484
COUGH = 1504
STEAM = (1520, 1533)
FOOT = 1574
SWAY = (1590, 1606)
PALM = (1651, 1670)
SHRUG = 1676
WINK = 1700

# chosen here (moved into measured narration gaps; voice activity at -40 dB, see cues.md)
# measured gaps: 1.91-2.24 5.28-5.94 7.87-8.24 12.13-12.46 13.37-13.72 15.46-15.72 16.93-17.28 19.56-19.86 21.01-21.31 22.32-22.96
# 24.26-24.56 26.26-26.70 28.05-28.26 29.01-29.24 31.58-31.94 32.97-33.28 36.34-36.78 39.12-39.40 40.26-40.52 43.13-43.56 45.67-46.27 54.62-54.86
FLASH_T = fr(FLASH)        # 5.5 inside the 5.28-5.94 gap, on frame
DOOR_T = 8.0               # the door creak runs through the 7.87-8.24 gap (frame 247 = 8.23)
SLAP_T = 39.27             # the slap of the X in the gap before 'banned' (frame 1182 = 39.4)
GULP_T = 26.34             # the freeze-gulp in the gap after 'dancing.' (frame 775 = 25.83)
WINK_T = fr(WINK)          # 56.667 (the voice has ended at 56.2)
MID_GAPS = []


def shot_t(i):
    a, b = SHOTS[i][:2]
    return fr(a), fr(b)


def shot_at(t):
    f = t * FPS
    for i, (a, b, *_r) in SHOTS.items():
        if a <= f < b:
            return i
    return 11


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
