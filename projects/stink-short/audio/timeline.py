# Picture timeline of "The Great Stink" (London 1858), mirrored (read-only) from SHOTS.md: 30 fps, TOTAL = 1650 f = 55.000 s.
# Every frame number below is a locked picture event from the shot list; times are frame / 30.
# Where a locked event sits on a key narration word, the bright / sustained / voice-like part of its sound is moved into the
# nearest measured narration gap (the frame stays the visual sync point, and a dark short part of the sound sits on the
# frame); those choices are marked "gap" here and listed in cues.md.
import json
import os

FPS = 30
TOTAL = 1650
DUR = TOTAL / FPS            # 55.0 s exactly = 2,640,000 samples
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fr(f):
    return f / FPS


# id: (first frame, end frame, set, light)
SHOTS = {
    1: (0, 131, "Parliament on the Thames + debating chamber", "hot hazy"), 2: (131, 280, "riverside street, the toilets", "hot"),
    3: (280, 368, "heat wave, the cauldron river", "blazing"), 4: (368, 501, "Parliament riverbank", "hot"),
    5: (501, 646, "Parliament window, the curtains", "hot"), 6: (646, 775, "debating chamber, Disraeli", "hot"),
    7: (775, 915, "street + hospital ward", "dull"), 8: (915, 1111, "Parliament again", "bright"),
    9: (1111, 1279, "treasury + map", "bright"), 10: (1279, 1530, "Bazalgette, the sewer, the pumping station", "warm-cool"),
    11: (1530, TOTAL, "the clean Thames, the terrace", "sunny"),
}
XF = [775, 1279, 1530]                # 5-frame anchored dissolves

# locked picture events (frames, SHOTS.md)
CLOUD = (68, 99)
PEGS = 99
GAVEL = 118
FLASH = 131
FLUSH = 203
BLOOP = (233, 257)
SUN = (280, 299)
THERMO = 299
CAULDRON = (316, 348)
LADLE = (326, 348)
SWELL = (426, 473)
SNIFF = 473
DUNK = (515, 552)
HANG = (563, 577)
TICKLE = 600
HATPOP = 612
STYGIAN = (694, 706)
MONSTERS = (743, 761)
CAL1 = (798, 815)
TUT1 = 853
WARD = 840
YAWN = 915
PAPER = 940
STAMPEDE = (954, 967)
RIFFLE = 994
STAMP = 1023
COINS = (1043, 1060)
KACHING = (1127, 1162)
MAPUN = 1195
PICK = (1225, 1253)
STEPS = 1284
UNROLL = (1306, 1348)
TUNNEL = 1375
CHUFF = 1466
BIRDS = (1487, 1499)
INHALE = 1554
HATTIP = 1568
FISH_SNIFF = 1593
WINK = 1610

# chosen here (moved into measured narration gaps; voice activity at -40 dB, see cues.md)
# measured gaps: 0.14- ; 1.80-2.15 4.29-4.93 6.47-6.78 8.92-9.36 10.41-10.66 11.87-12.28 14.62-15.04 16.12-16.72 18.94-19.16
# 19.69-19.99 21.04-21.45 23.92-24.29 26.07-26.48 27.55-27.86 30.14-30.44 31.24-31.65 32.67-33.13 36.58-37.01 38.95-39.29
# 39.75-39.96 42.14-42.71 44.14-44.35 45.53-45.86 47.48-47.79 50.25-50.87 52.80-53.12 54.03-55.0
GAVEL_CRACK = 4.31         # the gavel's bright 'tok' in the gap after 'act.' (frame 118 = 3.93: a dark thump sits on the frame)
FLASH_T = fr(FLASH)        # 4.367 inside the 4.29-4.93 gap, on frame
PEG_FISH = 9.00            # the tiny peg 'snap' on the fish in the gap after 'it.'
THERMO_TING = 10.43        # the thermometer's glass 'ting' in the gap after 'wave,' (the dark 'pop' sits on 299)
CAULDRON_BLORP = 11.90     # the ladle's big blorp in the gap after 'cook.'
SNIFF_T = 16.14            # the MP's sniff + run-off in the gap after 'in.' (frame 473 = 15.77)
TADA_T = 19.70             # the curtains' 'ta-da' in the gap after 'block it.'
HAT_LAND = 21.06           # the hat landing + boing in the gap after 'much.'
CLINK_T = 23.95            # the lantern clink in the gap after 'pool,' (frame 706 = 23.53)
GASP_T = 26.08             # the MPs' gasp in the gap after 'horrors.'
FLIP_T = 26.14             # the calendar page flips begin in the gap before 'five'
TUT_T = 30.16              # the doctor's tut in the gap after 'Londoners.'
FLAP_T = 31.26             # the newspaper flap in the gap after 'rushed,'
STAMPEDE_TAIL = 32.69      # the hats flapping + boots tail in the gap after 'Parliament.'
RIFFLE_T = 32.72           # the calendar riffle runs through the gap before 'Within weeks' (frame 994 = 33.13)
CHINKS_T = 36.60           # coins settling in the gap after 'river.'
KACHING_T = 38.96          # the bright 'ching' of the till in the gap after 'money.' (frame 1127 = 37.57)
MAP_T = 39.76              # the map unrolls from the gap after 'Unluckily,'
GULP_T = 42.16             # the worker's gulp in the gap after 'city.'
PAPER_FLOP = 44.15         # the drawing flopping flat in the gap after 'Bazalgette' ... 'named Joseph'
DRIP_T = 45.58             # tunnel drip + echo in the gap before the cut
BIRD_T = 50.28             # the countryside birds in the gap after 'London.'
TEA_T = 52.82              # the tea-cup clink in the gap after 'act.'
WINK_T = 54.06             # the wink 'ting' in the gap after 'could.' (frame 1610 = 53.67)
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
