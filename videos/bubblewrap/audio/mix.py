# Bubble wrap short: voice (one constant gain, always on top) + quiet original hop-and-pop tune + short effects.
# Needs numpy + scipy. Run:  python3 videos/bubblewrap/audio/mix.py   -> final_mix.wav (48 kHz stereo, 1100 frames) + a self-check.
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../taxi/audio'))
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from scipy.signal import resample_poly
from dsp import (SR, TAU, ns, dbg, rng, lp, hp, bp, reson, colored, modal, phase, fades, pan, st, place, curve,
                 make_ir, convolve_st, kfilt, integrated, true_peak, read_wav, write_wav)
from instruments import pluck, brush, m2f

# ------------------------------------------------------------------ CUES: nudge timings here, nothing else needs touching
# frame = when the sound STARTS (30 fps, whole video); hits sound at once, puffs and slides swell for a frame or two.
# gain = dB against the voice's loud syllables (0 = as loud as the voice). pan: -1 left .. 1 right.
CUES = [
    # frame, sound,          gain, pan      (from the finished pictures)
    (3, 'pop1', -9., -.2), (13, 'pop2', -8., .2), (20, 'pop1', -10., -.2), (27, 'pop3', -9., 0.), (33, 'pop2', -11., .3), (38, 'pop1', -9., .1), (43, 'pop3', -10., -.3),
    (49, 'creak', -14., .2), (54, 'steps', -16., 0.), (62, 'peel', -14., .1), (72, 'whoosh_in', -14., .1), (82, 'flump', -8., .1), (95, 'pop2', -8., .1),
    (113, 'curtain', -14., -.2), (121, 'curtain', -14., .2), (166, 'curtain', -14., 0.), (170, 'giggle', -15., -.1),
    (183, 'crank', -15., -.2), (197, 'crank', -16., -.2), (211, 'crank', -15., -.2), (225, 'crank', -16., -.2), (189, 'steam', -18., .3), (217, 'steam', -18., .3),
    (240, 'balloon', -13., 0.), (249, 'thunk', -11., 0.), (257, 'groan', -14., 0.), (270, 'rattle', -16., .1), (278, 'groan', -14., 0.), (290, 'bigpop', -5., 0.),
    (298, 'crank', -16., -.2), (304, 'patter', -14., .1), (312, 'crank', -17., -.2), (320, 'patter', -15., 0.), (330, 'patter', -16., -.1),
    (354, 'whoosh_in', -14., 0.), (364, 'thump', -13., 0.), (373, 'giggle', -14., .1),
    (405, 'rope_yank', -14., -.3), (408, 'curtain', -12., 0.), (425, 'tada', -13., 0.),
    (431, 'pop1', -10., -.3), (433, 'pop3', -11., -.2), (435, 'rip', -10., .2), (437, 'pop2', -11., -.2), (440, 'pop1', -11., -.1), (443, 'dash', -13., .2), (447, 'dash', -13., -.2),
    (453, 'thump', -14., -.2), (459, 'thump', -14., .2), (456, 'peel', -14., 0.), (466, 'whoosh_in', -13., 0.), (475, 'flump', -7., 0.), (478, 'pop1', -14., -.1), (481, 'creak', -14., 0.),
    (490, 'heave', -14., -.2), (502, 'heave2', -14., .2), (514, 'heave', -13., 0.), (527, 'pats', -14., .25), (532, 'pats', -14., -.25), (545, 'tada', -14., 0.),
    (556, 'rub', -13., 0.), (566, 'slide', -12., 0.), (574, 'flump', -5., 0.), (578, 'patter', -14., 0.), (585, 'pop_in', -11., 0.), (591, 'hmph', -13., 0.),
    (600, 'squeak', -15., -.3), (609, 'squeak', -15., .3), (619, 'relay', -16., .1), (630, 'unroll', -13., .2), (642, 'boing', -13., .2), (668, 'boop', -10., -.1),
    (671, 'rattle', -14., 0.), (675, 'pop_in', -14., -.1), (685, 'rattle', -16., 0.), (691, 'screw', -12., 0.),
    (703, 'putt', -15., .2), (714, 'thud', -9., -.1), (726, 'thud', -11., .1), (737, 'thud', -11., -.1), (747, 'crash', -7., 0.), (752, 'screw', -15., .2), (763, 'thud', -10., .1), (775, 'thud', -11., -.1),
    (782, 'steps', -14., .2), (786, 'patter', -14., 0.), (799, 'flump', -11., 0.), (803, 'soft_ding', -14., .1), (811, 'softbump', -16., 0.), (822, 'softbump', -16., 0.),
    (834, 'rub', -13., 0.), (849, 'rub2', -13., 0.), (857, 'rub', -13., 0.), (865, 'rub2', -12., 0.), (877, 'whoosh_in', -15., 0.), (881, 'rubroll', -13., 0.), (888, 'rubroll', -13., 0.),
    (899, 'whoosh_in', -14., 0.), (909, 'boing', -10., 0.), (920, 'dull', -9., 0.),
    (931, 'hmph', -14., -.3), (946, 'hey', -13., -.3), (950, 'hey2', -13., .3), (956, 'hey', -13., .1), (958, 'steam', -14., 0.), (963, 'hey2', -13., -.2),
    (979, 'flaps', -12., 0.), (988, 'sparkle', -14., .1), (1008, 'whoosh_in', -13., .2), (1014, 'patter', -15., 0.), (1027, 'softbump', -14., -.2), (1036, 'aah', -14., 0.), (1056, 'patter', -16., 0.),
    (1066, 'pop1', -14., -.2), (1069, 'pop3', -14., .2), (1072, 'pop2', -12., 0.), (1076, 'pop1', -9., .3), (1079, 'pop3', -9., -.3), (1082, 'pop2', -7., .1),
]
# music steps back further here: (from frame, to frame, dB)
MUSIC_DIPS = [(80, 92, -4.0), (288, 296, -5.0), (474, 486, -5.0), (745, 754, -3.0), (918, 932, -8.0)]
MUSIC_BELOW_VOICE = 17.0   # LU, before ducking
MUSIC_DUCK_DB = 4.0        # extra dip of the music while words are spoken
FX_DUCK_DB = 3.0           # effects dip a little under words too
VOICE_GAIN_DB = -0.7    # constant for the whole voice; the mix should land near -15 LUFS
VOICE_CEILING_DB = -1.1    # safety only: at this gain the voice never reaches it
CEILING_DB = -1.1          # true peak of the mix; here only music and effects give way

FPS, FRAMES = 30, 1100
N = FRAMES * SR // FPS
T = lambda f: f / FPS

# ------------------------------------------------------------------ effects (all synthesized, all short, all start and end at zero)
def ex(n, tau): return np.exp(-np.arange(n) / SR / tau)
def soft(y, a=.002): return y * np.minimum(1, np.arange(len(y)) / SR / a)      # rounds off the very first samples
def body(d, f0, f1, tau, r, dirt=0.4):
    n = ns(d); t = np.arange(n) / SR
    return np.sin(phase(f1 + (f0 - f1) * np.exp(-t / 0.03))) * ex(n, tau) + lp(r.standard_normal(n), 600) * ex(n, tau * .5) * dirt
def add(*parts):
    """(offset seconds, gain, mono) -> one mono sound"""
    y = np.zeros(max(ns(o) + len(x) for o, g, x in parts))
    for o, g, x in parts: y[ns(o):ns(o) + len(x)] += g * x
    return y
def wood(f, r, d=.09):   # small dry stick
    return modal(d, [(f, 1, .013), (f * 2.62, .55, .008), (f * 4.9, .25, .004)], r) + bp(r.standard_normal(ns(d)), 1500, 6000) * ex(ns(d), .002) * .5
def tin(f, r, tau=.022, d=.14):   # thin sheet metal, damped by the hand holding it
    return soft(modal(d, [(f, 1, tau), (f * 1.58, .7, tau * .8), (f * 2.41, .5, tau * .6), (f * 3.77, .25, tau * .4)], r), .0008)
def sweep(d, f0, f1, r, q=1.1, peak=.45):
    """breath of air whose colour glides from f0 to f1 (crossfaded bands, so no zipper noise)"""
    n = ns(d); k = np.linspace(0, 1, n); g = colored(n, r, .3); y = np.zeros(n); M = 7
    for i in range(M): y += reson(g, f0 * (f1 / f0) ** (i / (M - 1)), q) * np.clip(1 - np.abs(k * (M - 1) - i), 0, 1)
    return y * np.where(k < peak, np.sin(np.pi / 2 * k / peak) ** 2, np.cos(np.pi / 2 * (k - peak) / (1 - peak)) ** 2)
def bub(f, d, up):   # one bubble: a short rising blip
    n = ns(d); t = np.arange(n) / SR; return soft(np.sin(phase(f * (1 + up * t / d))) * ex(n, d / 4), .005)
def snap(lo, hi, tau, r, d=.08): return soft(bp(r.standard_normal(ns(d)), lo, hi) * ex(ns(d), tau))

def swell(d, a=.25): k = np.linspace(0, 1, ns(d)); return np.where(k < a, np.sin(np.pi / 2 * k / a) ** 2, np.cos(np.pi / 2 * (k - a) / (1 - a)) ** 2)
def glass(f, r, tau=.03, d=.16): return soft(modal(d, [(f, 1, tau), (f * 2.32, .4, tau * .6), (f * 4.25, .15, tau * .35)], r), .001)
def coil(f0, d, tau, wob=17):   # small coil spring: wobbling pitch
    n = ns(d); t = np.arange(n) / SR; f = f0 * (1 + .25 * np.sin(TAU * wob * t) * np.exp(-t / .12))
    return soft((np.sin(phase(f)) + .35 * np.sin(phase(f * 2.01))) * ex(n, tau), .004)
def lamp_click(r): return add((0, .5, wood(1050, r, .05)), (.028, 1, wood(720, r, .07)), (.028, .5, body(.07, 240, 170, .015, r, .4)))
def donut_plop(r): return add((0, 1, soft(body(.16, 230, 120, .035, r, .2), .003)), (.05, .45, bub(420, .09, 1.1)))
def uh_oh(r): return add((0, 1, marimba(58, 1, r)), (.16, 1, marimba(52, 1, r)))
def scale_thump(r): return add((0, 1, body(.14, 200, 110, .03, r, .5)), (0, .4, wood(520, r)), (.03, .35, tin(1180, r, .035, .22)), (.12, .2, tin(1420, r, .03, .2)))
def bread_pat(r): return add((0, 1, soft(body(.12, 260, 150, .022, r, .7), .002)), (0, .35, snap(400, 1500, .012, r)))
def soft_ding(r): return soft(modal(.45, [(1046.5, 1, .10), (1046.5 * 2.76, .2, .04)], r), .002)
def tick_(r): return add((0, 1, wood(1250, r, .05)), (.004, .3, tin(1900, r, .02, .1)))
def boing(r): return add((0, .8, coil(300, .34, .09)), (0, .5, bp(sweep(.2, 600, 2200, r, 1.0, .5), 400, 3000)), (.05, .5, body(.12, 180, 110, .03, r, .4)))
def gotcha(r): return add((0, .8, body(.2, 170, 90, .05, r, .5)), *[(.004 * i, .4, pluck(m2f(n), .8, r, .22, .5)) for i, n in enumerate((50, 57, 62, 65))])
def rope_yank(r): return add((0, .5, bp(sweep(.14, 500, 1500, r, 1.6, .8), 350, 2400)), (.12, 1, body(.14, 190, 110, .03, r, .5)))
def sled_jerk(r): return add((0, .9, body(.14, 180, 100, .03, r, .6)), (.04, .6, bp(r.standard_normal(ns(.30)), 300, 1300) * swell(.30, .3)), (.02, .4, wood(380, r)))
def cobble_bump(r): return add((0, 1, body(.12, 200, 120, .025, r, .6)), (.01, .6, wood(430, r)), (.07, .4, wood(520, r)))
def board_slam(r): return add((0, 1, body(.24, 180, 80, .05, r, .7)), (0, .8, wood(330, r)), (.015, .5, wood(470, r)), (.06, .25, tin(900, r, .03, .16)))
def flutter(r): return add(*[(.045 * i, .9 ** i, bp(r.standard_normal(ns(.05)), 500, 2200) * swell(.05, .3)) for i in range(6)])
def egg_splat(r): return add((0, .8, snap(900, 3500, .006, r)), (.004, 1, body(.12, 260, 130, .022, r, .9)), (.05, .35, bub(300, .08, -.4)), (.12, .2, bub(360, .07, -.4)))
def whoosh_in(r): return bp(sweep(.30, 400, 1500, r, .9, .6), 250, 2600)
def shrink(r):   # small slide down, like air leaving a dough ball
    n = ns(.42); t = np.arange(n) / SR; return lp(np.sin(phase(620 * (1 - .55 * ss_(t / .42)) * (1 + .02 * np.sin(TAU * 11 * t)))), 2200) * swell(.42, .15)
def ss_(u): u = np.clip(u, 0, 1); return u * u * (3 - 2 * u)
def idea_ding(r): return add((0, .7, marimba(77, 1, r)), (.09, 1, marimba(84, 1, r)))
def pat_pat(r): return add(*[(o, g, snap(600, 2200, .008, r)) for o, g in ((0, 1), (.23, .8), (.47, .6))])
def flick(r): return add((0, 1, bub(700, .05, .8)), (.05, .7, bub(860, .05, .8)))
def pop_in(r): return add((0, 1, bub(300, .10, 1.7)), (.07, .5, marimba(74, 1, r)), (.13, .5, marimba(79, 1, r)))
def knees(r): return add((0, 1, body(.12, 190, 110, .025, r, .5)), (.09, .8, body(.12, 175, 100, .025, r, .5)))
def ratchet(r): return add(*[(.034 * i, .55 + .09 * i, wood(1500 + 60 * i, r, .04)) for i in range(6)])
def tin_clang(r): return add((0, 1, tin(620, r, .05, .3)), (0, .5, snap(900, 3500, .005, r)))
def whoom(r): return add((0, 1, soft(body(.34, 120, 72, .10, r, .3), .02)), (0, .3, lp(sweep(.34, 900, 250, r, 1., .3), 1200)))
def stake(r): return add((0, 1, body(.24, 190, 80, .05, r, .9)), (0, .7, wood(360, r)), (.02, .4, snap(300, 1300, .02, r)))
def stone(r): return add((0, 1, wood(980, r, .06)), (0, .5, wood(1630, r, .05)))
def gear_clonk(r): return add((0, .9, body(.12, 210, 130, .025, r, .4)), (0, .6, tin(880, r, .035, .22)), (.05, .5, wood(1150, r)))
def cork(r): return add((0, 1, bub(240, .10, 1.9)), (.0, .5, snap(400, 1800, .012, r)), (.02, .5, body(.12, 180, 100, .03, r, .8)))
def bite(r): return add((0, 1, snap(700, 2600, .007, r)), (.0, .6, wood(520, r)), (.07, .35, marimba(84, 1, r)), (.13, .35, marimba(88, 1, r)))
def arrow(r): return add((0, .8, bp(sweep(.32, 500, 1900, r, 1.1, .7), 350, 2800)), (.28, .5, marimba(81, 1, r)))
def roll(r): return add(*[(.085 * i, .7 + .05 * i, body(.12, 130, 85, .035, r, .7)) for i in range(5)])
def flip(r): return add((0, 1, bp(sweep(.34, 350, 1500, r, .9, .4), 250, 2600)), (.26, .5, bp(sweep(.22, 500, 1100, r, .9, .4), 250, 2200)), (.45, .3, bp(sweep(.2, 500, 900, r, .9, .4), 250, 2000)))
def tok(r): return add((0, 1, wood(640, r, .08)), (0, .5, wood(1010, r, .06)))
def button(r):   # "b-dmp": woodblock, then a rubbery low pluck, all over in 0.12 s
    n = ns(.085); t = np.arange(n) / SR
    return add((0, .5, wood(900, r, .04)), (.033, 1, soft((np.sin(phase(150 + 130 * np.exp(-t / .02))) + .35 * np.sin(phase(300 + 260 * np.exp(-t / .02)))) * ex(n, .026))))

# ---- tennis sounds
def pock(r): return add((0, 1, body(.10, 330, 210, .016, r, .5)), (0, .8, wood(760, r, .06)), (0, .35, snap(1200, 4200, .004, r)), (.004, .25, soft(modal(.12, [(1240, 1, .02), (1890, .5, .014)], r))))
def bounce_(r): return add((0, 1, body(.10, 240, 150, .02, r, .5)), (0, .35, snap(500, 2200, .005, r)))
def catch(r): return add((0, 1, body(.09, 230, 150, .016, r, .8)), (0, .6, snap(500, 2600, .008, r)))
def thump(r): return add((0, 1, soft(body(.18, 150, 80, .04, r, .6), .003)), (0, .25, snap(200, 900, .02, r)))
def bonk(r): return add((0, 1, body(.18, 420, 190, .035, r, .2)), (0, .7, wood(560, r, .1)), (.03, .5, coil(420, .26, .06, 22)))
def slam(r): return add((0, 1, body(.26, 170, 70, .06, r, .9)), (0, .7, wood(300, r)), (.012, .5, wood(440, r)), (.05, .25, wood(620, r)))
def cannon(r): return add((0, 1, body(.18, 260, 90, .04, r, .9)), (0, .7, bub(210, .12, 1.4)), (.01, .4, bp(sweep(.2, 1500, 500, r, 1., .15), 300, 3000)))
def low_pop(r): return add((0, 1, bub(170, .12, 1.3)), (.07, .5, marimba(60, 1, r)))
def screen_pop(r): return add((0, 1, bub(320, .1, 1.8)), *[(.02 + .022 * i, .35 * .8 ** i, glass(1500 + 420 * ((i * 3) % 5), r, .02, .1)) for i in range(5)], (0, .5, bp(sweep(.24, 600, 2200, r, 1., .5), 350, 3200)))
def vanish(r): return add((0, .8, bub(900, .09, -.6)), (.03, .5, bp(sweep(.16, 2000, 600, r, 1., .2), 400, 3000)))
def swish(r): return bp(sweep(.17, 700, 2200, r, 1., .5), 400, 3400)
def knob(r): return add((0, 1, wood(520, r, .07)), (.02, .7, wood(880, r, .05)), (0, .4, body(.07, 220, 160, .015, r, .4)))
def remote(r): return add((0, 1, wood(1500, r, .04)), (.05, .6, wood(1200, r, .04)))
def static_(r): return bp(r.standard_normal(ns(.32)), 1200, 4200) * swell(.32, .2)
def tinny(r): return bp(pock(r), 800, 3200)
def tinny_b(r): return bp(bounce_(r), 500, 2400)
def tada(r): return add(*[(o, g, marimba(n, 1, r)) for o, n, g in ((0, 72, .7), (.09, 76, .7), (.18, 79, .8), (.27, 84, 1))])
def tiny_ting(r): return glass(2100, r, .05, .25)
def nope(r): return add((0, 1, marimba(55, 1, r)), (.09, 1, marimba(51, 1, r)))
def squeak(r):
    n = ns(.13); u = np.linspace(0, 1, n); return lp(np.sin(phase(760 + 420 * np.sin(np.pi * u))) + .3 * np.sin(phase(1520 + 840 * np.sin(np.pi * u))), 3500) * swell(.13, .3)
def popcorn(r): return add(*[(o, g, snap(900, 3200, .004, r)) for o, g in ((0, 1), (.04, .7), (.07, .9), (.12, .6), (.15, .8), (.21, .5), (.27, .4))])
def throat(d, f, form, r):
    """little cartoon voice: buzzy pitch curve f through one gliding mouth resonance"""
    n = ns(d); p = phase(f(np.linspace(0, 1, n)) * (1 + .008 * np.sin(TAU * 6 * np.arange(n) / SR))); y = sum(np.sin(k * p) / k for k in range(1, 9))
    return (reson(y, form, 2.) + .25 * reson(y, form * 2.4, 3.)) * swell(d, .2)
def yowl(r): return throat(.30, lambda u: 520 + 330 * np.sin(np.pi * u ** .7), 1300, r)
def hey(r): return throat(.15, lambda u: 210 + 60 * u, 750, r)
def hey2(r): return throat(.15, lambda u: 290 - 60 * u, 900, r)
def hmph(r): return add((0, 1, throat(.16, lambda u: 150 - 20 * u, 420, r)), (.24, 1, throat(.22, lambda u: 125 - 25 * u, 380, r)))
def slurp(r): n = ns(.30); return bp(sweep(.30, 700, 2100, r, 2., .7), 500, 2800) * (1 + .5 * np.sin(TAU * 24 * np.arange(n) / SR))
def claps(r): return add(*[(max(0, .085 * i + r.uniform(-.02, .02)), r.uniform(.5, 1), snap(700, 2600, .007, r)) for i in range(9)])
def clack(r): return add((0, 1, wood(700, r)), (.03, .6, wood(540, r)))
def board(r): return add(*[(.077 * i, .6 + .03 * i, wood(980 + 40 * (i % 3), r, .04)) for i in range(13)])
def web_snap(r): return add((0, 1, wood(1100, r)), (0, .8, snap(800, 3000, .006, r)), (.05, .6, marimba(79, 1, r)))
def hops(r): return add((0, 1, body(.12, 180, 110, .025, r, .5)), (.26, .9, body(.12, 180, 110, .025, r, .5)))
def rise(r): n = ns(.40); return lp(np.sin(phase(480 + 700 * np.linspace(0, 1, n) ** 1.4)), 2500) * swell(.40, .7)
def creak(r): n = ns(.24); u = np.linspace(0, 1, n); return bp(np.sign(np.sin(phase(38 + 45 * u))) * r.uniform(.8, 1, n), 350, 1600) * swell(.24, .5)
def gulp(r): return add((0, 1, bub(330, .11, -.5)), (.09, 1, bub(190, .12, 1.5)), (.0, .4, body(.14, 170, 100, .03, r, .3)))

# ---- bubble wrap sounds
def popw(f, r): return add((0, 1, snap(700, 3800, .005, r)), (0, .9, body(.09, f * 1.7, f, .014, r, .5)), (.004, .5, bub(f * 2, .06, 1.4)))
def pop1(r): return popw(260, r)
def pop2(r): return popw(210, r)
def pop3(r): return popw(320, r)
def bigpop(r): return add((0, 1, body(.26, 260, 75, .05, r, .9)), (0, .7, snap(400, 2600, .014, r)), (.02, .4, bp(sweep(.3, 1700, 400, r, 1., .12), 300, 2600)), *[(.06 + .035 * i, .35 * .85 ** i, popw(300 + 60 * (i % 3), r)) for i in range(6)])
def patter(r): return add(*[(.035 * i + r.uniform(0, .015), r.uniform(.4, 1), bub(r.uniform(380, 760), .06, 1.2)) for i in range(9)])
def flump(r): return add((0, 1, soft(body(.24, 150, 75, .05, r, 1.), .004)), (0, .5, bp(sweep(.24, 900, 350, r, .9, .15), 200, 1800)), (.05, .3, popw(300, r)), (.09, .25, popw(360, r)))
def dull(r): return add((0, 1, soft(body(.22, 130, 80, .045, r, .9), .004)), (.02, .3, bp(sweep(.2, 700, 300, r, 1., .2), 200, 1400)))
def softbump(r): return lp(add((0, 1, soft(body(.2, 140, 90, .04, r, .5), .008))), 700)
def thunk(r): return add((0, 1, body(.12, 220, 130, .025, r, .6)), (0, .6, wood(420, r)), (.05, .4, bp(sweep(.2, 500, 1500, r, 1., .3), 300, 2600)))
def thud(r): return add((0, 1, body(.18, 160, 80, .04, r, .8)), (.01, .5, wood(330, r)), (.06, .3, tin(760, r, .02, .12)))
def crash(r): return add((0, 1, body(.24, 170, 70, .05, r, .9)), (0, .6, wood(280, r)), (.02, .5, tin(620, r, .04, .25)), (.07, .35, tin(980, r, .03, .2)), (.13, .25, wood(620, r)))
def rattle(r): return add(*[(.038 * i, .6 + .4 * (i % 2), tin(1100 + 160 * (i % 3), r, .012, .07)) for i in range(8)])
def screw(r): return add(*[(o, g, glass(2300, r, .02, .12)) for o, g in ((0, 1), (.13, .6), (.21, .4), (.26, .25))])
def relay(r): return add(*[(o, g, wood(1700, r, .04)) for o, g in ((0, 1), (.09, .7), (.24, .9), (.30, .6))])
def putt(r): return add(*[(.075 * i, .7 + .1 * (i % 2), body(.08, 120, 85, .02, r, .8)) for i in range(5)])
def boop(r): return add((0, 1, marimba(76, 1, r)), (0, .6, bub(330, .09, .8)))
def unroll(r): return add((0, .8, bp(sweep(.36, 500, 2200, r, 1.1, .7), 350, 3200)), *[(.05 * i, .25 + .03 * i, wood(1300 + 40 * i, r, .03)) for i in range(7)])
def curtain(r): return add((0, .8, bp(sweep(.26, 600, 1700, r, .9, .4), 300, 3000)), *[(.025 * i, .22, glass(2600 + 180 * (i % 3), r, .01, .05)) for i in range(7)])
def crank(r): return add(*[(.085 * i, 1 - .2 * (i % 2), wood(620 + 160 * (i % 2), r, .05)) for i in range(4)], (.02, .25, bp(rubber(.16, 300, 420), 300, 1800)))
def steam(r): return bp(sweep(.26, 1500, 900, r, .8, .25), 500, 3400)
def peel(r):
    n = ns(.34); k = np.maximum(0, np.sin(phase(np.linspace(34, 60, n)))) ** 6; return bp(r.standard_normal(n) * k, 500, 2800) * swell(.34, .7)
def rip(r):
    n = ns(.2); k = np.maximum(0, np.sin(phase(np.linspace(60, 120, n)))) ** 4; return add((0, 1, bp(r.standard_normal(n) * k, 600, 3400) * swell(.2, .5)), (.18, .8, bub(420, .08, 1.5)))
def dash(r): return add((0, .8, bp(sweep(.26, 500, 1900, r, 1., .6), 300, 2800)), *[(.05 * i, .5, body(.05, 210, 140, .01, r, .5)) for i in range(5)])
def steps(r): return add(*[(.14 * i, 1 - .1 * (i % 2), body(.08, 200, 130, .015, r, .5)) for i in range(3)])
def flaps(r): return add((0, 1, bp(sweep(.16, 400, 1500, r, .9, .6), 250, 2200)), (.10, .9, body(.1, 230, 140, .02, r, .8)), (.2, .7, body(.1, 210, 130, .02, r, .8)))
def sparkle(r): return add(*[(.06 * i, .9 - .15 * i, marimba(n, 1, r)) for i, n in enumerate((84, 88, 91, 96))])
def rubber(d, a, b):   # a finger sliding on something rubbery
    n = ns(d); u = np.linspace(0, 1, n); p = phase(a + (b - a) * u + 14 * np.sin(TAU * 21 * u * d)); return (np.sin(p) + .45 * np.sin(2 * p) + .25 * np.sin(3 * p)) * swell(d, .35)
def rub(r): return lp(add((0, 1, rubber(.18, 420, 610))), 2600)
def rub2(r): return lp(add((0, 1, rubber(.20, 560, 380))), 2600)
def rubroll(r): return lp(add((0, 1, rubber(.12, 380, 520)), (.12, .9, rubber(.12, 540, 400))), 2600)
def balloon(r): return lp(rubber(.30, 260, 620), 2400)
def groan(r): return lp(rubber(.34, 210, 150), 1500)
def giggle(r): return add(*[(.10 * i, 1 - .12 * i, throat(.08, lambda u, i=i: 330 - 22 * i - 40 * u, 900, r)) for i in range(4)])
def aah(r): return add((0, 1, throat(.42, lambda u: 300 - 70 * u, 800, r)), (.02, .6, throat(.42, lambda u: 225 - 50 * u, 700, r)))
def heave(r): return add((0, 1, throat(.15, lambda u: 190 - 40 * u, 500, r)), (.05, .7, bp(sweep(.24, 500, 1300, r, 1., .5), 300, 2400)))
def heave2(r): return add((0, 1, throat(.15, lambda u: 235 - 50 * u, 620, r)), (.05, .7, bp(sweep(.24, 500, 1300, r, 1., .5), 300, 2400)))
def pats(r): return add(*[(.13 * i, 1 - .1 * i, add((0, 1, body(.08, 230, 150, .014, r, .5)), (0, .5, popw(380, r)))) for i in range(3)])
def slide(r): return add((0, 1, bp(sweep(.28, 400, 1700, r, 1., .75), 300, 2800)), (0, .35, lp(rubber(.26, 640, 260), 2400)))

# ------------------------------------------------------------------ original music: a hopping tune in C with small gaps, like popping bubbles
def marimba(m, v, r):
    f = m2f(m); y = modal(.45, [(f, 1, .13), (f * 3.93, .2, .035), (f * 9.2, .04, .01)], r); return y * np.minimum(1, np.arange(len(y)) / 90) * v
def clarinet(m, d, v, r):   # small hollow reed: odd harmonics, soft tongue
    n = ns(d + .05); t = np.arange(n) / SR; p = phase(m2f(m) * (1 + .003 * np.clip((t - .15) / .1, 0, 1) * np.sin(TAU * 5.3 * t)))
    y = np.sin(p) + .05 * np.sin(2 * p) + .28 * np.sin(3 * p) + .12 * np.sin(5 * p) + .05 * np.sin(7 * p)
    return y * np.minimum(1, t / .022) * np.clip((d + .05 - t) / .05, 0, 1) * v
def tap(v, r, d=.05): return snap(1500, 5200, .011, r, d) * v      # brush tip on the snare: a dot, never a hiss

C, F, G, AM, DM, EM = (36, [60, 64, 67]), (41, [60, 65, 69]), (43, [59, 62, 67]), (45, [60, 64, 69]), (38, [57, 62, 65]), (40, [59, 64, 67])
SWING = .62    # where the second half of a beat falls
END = 1085     # last chord, right after "package" and the last pop
# (first frame, last frame, lead, one chord per beat, tune). The beats fill the section exactly, so every place starts on a beat.
# tune: two swung halves per beat, 0 = let the note before ring on
HOOK = [72, 76, 0, 79, 0, 76, 72, 0, 74, 77, 0, 81, 0, 79, 77, 74]
HC = [C, C, C, AM, DM, F, G, G]
SECTIONS = [
    (0,    105,  'pluck', HC, HOOK),
    (105,  391,  'reed',  [C, G, AM, F, C, G, F, G, AM, AM, DM, DM, F, F, G, G, C, F, G, C], [76, 0, 74, 71, 72, 0, 69, 72, 67, 0, 71, 74, 77, 0, 74, 0, 69, 72, 76, 0, 74, 69, 77, 0, 72, 77, 81, 0, 79, 77, 74, 0, 76, 79, 81, 77, 79, 74, 72, 0]),
    (391,  490,  'pluck', [C, C, F, G, AM, DM, G], [79, 0, 76, 72, 77, 0, 74, 71, 72, 0, 69, 0, 67, 0]),
    (490,  596,  'reed',  [AM, EM, F, C, DM, AM, G, G], [76, 0, 71, 0, 72, 0, 67, 0, 69, 74, 72, 0, 71, 0, 67, 71]),
    (596,  824,  'pluck', [C, C, F, C, AM, F, G, G, AM, AM, DM, G, G, C, F, C], [72, 76, 79, 0, 77, 81, 79, 0, 76, 72, 69, 0, 71, 74, 79, 0, 69, 0, 72, 0, 74, 0, 71, 0, 74, 77, 79, 0, 81, 0, 84, 79]),
    (824,  END,  'pluck', [AM, EM, F, C, DM, G, C, G, AM, AM, G] + HC, [69, 0, 71, 0, 72, 0, 76, 0, 74, 0, 71, 74, 72, 0, 67, 0, 69, 0, 72, 0, 74, 77] + HOOK),
]
def music():
    r = rng(1957); m = np.zeros((2, N))
    P = lambda y, t, p=0.: place(m, pan(y, p), t)
    for f0, f1, lead, chords, tune in SECTIONS:
        q = T(f1 - f0) / len(chords); assert len(tune) == 2 * len(chords)
        at = lambda i: T(f0) + (i // 2 + SWING * (i % 2)) * q
        for k, (root, tri) in enumerate(chords):
            t = at(2 * k); odd = k % 2
            bass = root + (7 if odd and chords[k - 1][0] == root else 0)
            P(pluck(m2f(bass if bass > 40 else bass + 12), .5 if not odd else .42, r, .36, .3), t)
            for o, v in ((0, .10), (.31, .05), (SWING, .20), (.84, .07)): P(tap(v, r), t + o * q, .3)      # "CHUG-a-chug-a"
            P(wood(1180 if not odd else 860, r, .05) * .10, t, .1 if odd else -.1)                      # tick, tock
            P(body(.12, 150, 95, .03, r, .25) * (.16 if not odd else .09), t, -.2)                         # hand drum
            if odd: P(brush(.08, r, .09), t, .25)
            for j, nn in enumerate(tri): P(pluck(m2f(nn), .16, r, .16, .45), t + SWING * q + .004 * j, -.3 + .1 * j)
        for i, nn in enumerate(tune):
            if not nn: continue
            j = next((j for j in range(i + 1, min(i + 4, len(tune))) if tune[j]), min(i + 4, len(tune))); d = at(j) - at(i)
            if lead == 'reed': P(clarinet(nn, min(d * .85, .55), .085, r), at(i), .15)
            else: P(pluck(m2f(nn), .36, r, .4, .5), at(i), .2); P(marimba(nn, .10, r), at(i), .2)
    for j, nn in enumerate((48, 60, 64, 72)): P(pluck(m2f(nn), .34 if j else .5, r, .3, .45), T(END) + .006 * j, -.3 + .2 * j)
    P(tap(.2, r), T(END), .3)
    return m

# ------------------------------------------------------------------ assembly
def loud(x, w=.05):
    """K-weighted running level (dB, 50 ms) of a stereo signal"""
    return 10 * np.log10(uniform_filter1d((kfilt(x) ** 2).sum(0), ns(w), mode='constant') + 1e-12)
up4 = lambda x: resample_poly(x, 4, 1, axis=-1)
def smooth_min(need, sec):
    """gain curve that reaches every requested dip in time, with ramps instead of steps"""
    w = ns(sec); return uniform_filter1d(minimum_filter1d(need, 2 * w + 1), w)

def build():
    v, sr = read_wav(os.path.join(HERE, '../voice/voice.wav')); assert sr == SR
    voice = np.zeros((2, N)); n = min(N, v.shape[1]); voice[:, :n] = st(v)[:, :n] * dbg(VOICE_GAIN_DB)
    pk = np.abs(up4(voice)).max(0).reshape(N, 4).max(1)
    vg = smooth_min(np.minimum(1, dbg(VOICE_CEILING_DB) / np.maximum(pk, 1e-9)), .004)
    voice = fades(voice * vg, 0, .006)
    vl = loud(voice); ref = np.percentile(vl[::480], 90)
    speak = uniform_filter1d(np.clip((vl - (ref - 24)) / 14, 0, 1), ns(.06))           # 0 silent .. 1 talking, 30 ms ahead

    fx = np.zeros((2, N)); ir = make_ir(.5, 5, pre=.006, hf=1.4)
    for i, (frame, name, gain, p) in enumerate(CUES):
        y = fades(hp(globals()[name](rng(300 + i)), 35), .0012, .02)
        y = np.concatenate([y, np.zeros(ns(.6))]); s = pan(y, p)
        s = fades(s + convolve_st(y, ir) * dbg(-18), 0, .15)
        place(fx, s * dbg(ref + gain - loud(np.pad(s, ((0, 0), (ns(.1), ns(.1))))).max()), T(frame))
    fx *= dbg(-FX_DUCK_DB * speak)[None]

    mus = lp(hp(music(), 45), 9000)
    slow = uniform_filter1d(speak, ns(.25))
    mus *= dbg(integrated(voice) - MUSIC_BELOW_VOICE - integrated(mus)) * dbg(-MUSIC_DUCK_DB * slow)[None]
    for a, b, g in MUSIC_DIPS: mus *= curve(N, [(T(a) - .12, 1), (T(a), dbg(g)), (T(b), dbg(g)), (T(b) + .35, 1)])[None]
    bed = fades(np.stack([fx, mus]), .003, .03); fx, mus = bed; bed = fx + mus

    # peak safety: where voice + bed would pass the ceiling, only the bed dips (3 ms ramps)
    V, B = up4(voice), up4(bed); c = dbg(CEILING_DB)
    need = np.where(np.abs(V + B) > c, np.clip((c - np.abs(V)) / np.maximum(np.abs(B), 1e-9), 0, 1), 1).min(0).reshape(N, 4).min(1)
    g = smooth_min(need, .003)
    return voice, fx * g, mus * g, voice + bed * g, g, vg

def check(path, voice, fx, mus, mix, g, vg):
    out, sr = read_wav(path); tp = true_peak(out)      # measured on the written file
    assert out.shape == (2, N) and tp < -1 and np.abs(out).max() < .999
    print(f'LUFS {integrated(out):.2f} (voice alone {integrated(voice):.2f}), true peak {tp:.2f} dB, clipped samples {int((np.abs(out) >= .999).sum())}, '
          f'samples {out.shape[1]} = {out.shape[1] / sr:.4f} s = {out.shape[1] / sr * FPS:g} frames, {sr} Hz x{out.shape[0]}')
    print(f'music {integrated(mus) - integrated(voice):+.1f} LU vs voice, deepest bed dip {20 * np.log10(g.min() + 1e-9):.1f} dB; '
          f'voice peaks rounded by at most {-20 * np.log10(vg.min()):.2f} dB, touched {100 * (vg < .999).mean():.1f} % of the time')
    words = json.load(open(os.path.join(HERE, '../voice/words.json'))); bands = [(250, 700), (700, 1800), (1800, 5000)]
    e = lambda x, lo, hi: (bp(x, lo, hi) ** 2).sum(0)
    lv = loud(voice, .03); talk = lv > np.percentile(lv[::240], 90) - 20               # only where the word is really sounding
    V, F, M = ([e(x, *b) for b in bands] for x in (voice, fx, mus)); rows = []
    db = lambda p, q: 10 * np.log10((p + 1e-9) / (q + 1e-9))
    for w in words:
        a, b = ns(w['s']), min(N, ns(w['e'])); k = talk[a:b]
        sv, sf, sm = ([x[a:b][k].sum() for x in X] for X in (V, F, M))
        rows.append((db(sum(sv), sum(sf)), w['w'], round(w['s'] * FPS), [round(float(db(p, q))) for p, q in zip(sv, sf)], db(sum(sv), sum(sm))))
    print(f'voice over effects, all {len(rows)} words: lowest {min(x[0] for x in rows):.1f} dB; least clear (total; low/mid/high band):')
    for x in sorted(rows, key=lambda x: x[0])[:10]: print(f'  {x[0]:5.1f}  {x[1]:10s} frame {x[2]:4d}  {x[3]}')
    print('voice over music, lowest words:', ', '.join(f'{x[1]}@{x[2]} {x[4]:.1f} dB' for x in sorted(rows, key=lambda x: x[4])[:4]))
    lf, lm, ref = loud(fx), loud(mus), np.percentile(loud(voice)[::480], 90)
    print('each effect: frame, name, peak vs voice / vs music / vs voice at that moment (dB), length above -30 dB (s)')
    for f, name, *_ in CUES:
        a = ns(T(f)); s = slice(a, min(N, a + ns(.35))); k = a + int(lf[s].argmax()); y = globals()[name](rng(1)); lo = np.abs(y) > np.abs(y).max() * dbg(-30)
        print(f'  {f:4d} {name:13s} {lf[k] - ref:6.1f} {lf[k] - lm[k]:6.1f} {lf[k] - loud_at(voice, k):6.1f}  {np.nonzero(lo)[0][-1] / SR:.2f}')
    jump = lambda x: np.abs(np.diff(hp(x, 9000), axis=1)).max(0)
    for nm, x in (('music', mus), ('effects', fx)):      # a click = a sudden jump far above its own surroundings
        j = jump(x); k = int(j.argmax()); print(f'biggest high-frequency step in {nm}: {j[k]:.4f} at frame {k / SR * FPS:.1f}')
    print(f'level of the last 3 frames {20 * np.log10(np.abs(out[:, -ns(.1):]).max() + 1e-9):.1f} dB peak')
    print(f'first/last sample {np.abs(out[:, 0]).max():.5f} {np.abs(out[:, -1]).max():.5f}')
_vl = {}
def loud_at(x, k):
    if id(x) not in _vl: _vl[id(x)] = loud(x)
    return _vl[id(x)][k]

if __name__ == '__main__':
    parts = build(); out = os.path.join(HERE, 'final_mix.wav'); write_wav(out, parts[3]); check(out, *parts)
