# Tennis ball short: voice (one constant gain, always on top) + quiet original back-and-forth tune + short effects.
# Needs numpy + scipy. Run:  python3 videos/tennis/audio/mix.py   -> final_mix.wav (48 kHz stereo, 1100 frames) + a self-check.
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
    (23, 'catch', -13., -.1), (31, 'squeak', -13., .1), (42, 'catch', -14., -.2), (75, 'whoosh_in', -14., -.1),
    (86, 'remote', -12., -.2), (92, 'pock', -12., .1), (95, 'screen_pop', -11., 0.), (101, 'bonk', -7., .1),
    (103, 'popcorn', -14., 0.), (105, 'yowl', -14., -.1),
    (119, 'bounce_', -14., -.2), (126, 'pock', -11., -.25), (138, 'bounce_', -14., .2), (145, 'pock', -11., .25), (157, 'bounce_', -14., -.2),
    (164, 'catch', -13., -.2), (177, 'pop_in', -14., -.1), (186, 'whoosh_in', -16., .1), (192, 'low_pop', -12., .1),
    (210, 'bounce_', -14., .1), (217, 'pock', -11., 0.), (230, 'slurp', -14., 0.), (243, 'pock', -9., 0.), (246, 'claps', -17., .2), (260, 'pock', -11., 0.),
    (268, 'static_', -20., 0.), (281, 'knob', -11., .1), (292, 'tinny', -15., .1), (306, 'tinny_b', -17., 0.), (312, 'tinny', -15., -.1),
    (320, 'knob', -12., .1), (322, 'tada', -13., 0.), (334, 'thump', -15., -.2), (343, 'thump', -15., .1),
    (368, 'vanish', -12., 0.), (391, 'screen_pop', -13., 0.), (406, 'bounce_', -13., 0.), (413, 'swish', -13., -.1), (422, 'vanish', -13., 0.), (435, 'pop_in', -14., 0.),
    (454, 'swish', -15., -.3), (463, 'swish', -15., .3), (473, 'swish', -15., -.3), (483, 'boing', -12., 0.), (496, 'thump', -9., 0.), (503, 'tiny_ting', -15., .1),
    (519, 'catch', -13., -.1), (533, 'ratchet', -13., -.2), (540, 'cannon', -8., .1), (557, 'bounce_', -13., .2), (559, 'nope', -14., 0.),
    (563, 'cannon', -13., -.3), (579, 'bounce_', -14., .2), (581, 'nope', -14., 0.), (584, 'cannon', -13., -.3), (590, 'bonk', -8., 0.), (595, 'nope', -14., 0.),
    (604, 'cannon', -11., -.3), (606, 'whoosh_in', -15., 0.), (622, 'idea_ding', -13., .1), (625, 'bounce_', -14., .3),
    (643, 'rope_yank', -15., 0.), (660, 'slam', -6., 0.), (668, 'bounce_', -14., -.3), (674, 'bounce_', -14., .3), (680, 'bounce_', -15., 0.),
    (683, 'claps', -16., 0.), (687, 'thump', -15., -.3), (692, 'bounce_', -15., .1), (697, 'thump', -15., .3), (702, 'bounce_', -15., -.1), (707, 'thump', -15., -.2), (712, 'bounce_', -15., .2),
    (728, 'catch', -13., 0.), (750, 'hmph', -13., 0.), (786, 'clack', -14., 0.), (788, 'slam', -8., 0.),
    (795, 'board', -15., .1), (831, 'web_snap', -12., .1), (853, 'hops', -14., .1),
    (864, 'hey', -14., -.3), (872, 'hey2', -14., .3), (879, 'hey', -14., -.3), (887, 'hey2', -14., .3), (894, 'hey', -14., -.3),
    (915, 'slam', -7., 0.), (917, 'rise', -16., 0.), (930, 'catch', -9., 0.), (950, 'soft_ding', -14., .1),
    (980, 'tinny', -15., .2), (995, 'tinny', -15., -.2), (1010, 'tinny', -15., .2), (991, 'tinny_b', -17., 0.), (1006, 'tinny_b', -17., 0.),
    (1026, 'idea_ding', -14., 0.), (1047, 'pock', -11., 0.), (1048, 'screen_pop', -13., 0.), (1068, 'thump', -14., 0.),
    (1073, 'creak', -13., 0.), (1080, 'gulp', -7., 0.), (1086, 'soft_ding', -11., 0.),
]
# music steps back further here: (from frame, to frame, dB)
MUSIC_DIPS = [(99, 110, -4.0), (658, 668, -3.0), (913, 930, -5.0)]
MUSIC_BELOW_VOICE = 17.0   # LU, before ducking
MUSIC_DUCK_DB = 4.0        # extra dip of the music while words are spoken
FX_DUCK_DB = 3.0           # effects dip a little under words too
VOICE_GAIN_DB = -0.1    # constant for the whole voice; the mix should land near -15 LUFS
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

# ------------------------------------------------------------------ original music: a bouncy tune in C whose melody jumps high-low like a rally
def marimba(m, v, r):
    f = m2f(m); y = modal(.45, [(f, 1, .13), (f * 3.93, .2, .035), (f * 9.2, .04, .01)], r); return y * np.minimum(1, np.arange(len(y)) / 90) * v
def clarinet(m, d, v, r):   # small hollow reed: odd harmonics, soft tongue
    n = ns(d + .05); t = np.arange(n) / SR; p = phase(m2f(m) * (1 + .003 * np.clip((t - .15) / .1, 0, 1) * np.sin(TAU * 5.3 * t)))
    y = np.sin(p) + .05 * np.sin(2 * p) + .28 * np.sin(3 * p) + .12 * np.sin(5 * p) + .05 * np.sin(7 * p)
    return y * np.minimum(1, t / .022) * np.clip((d + .05 - t) / .05, 0, 1) * v
def tap(v, r, d=.05): return snap(1500, 5200, .011, r, d) * v      # brush tip on the snare: a dot, never a hiss

C, F, G, AM, DM, EM = (36, [60, 64, 67]), (41, [60, 65, 69]), (43, [59, 62, 67]), (45, [60, 64, 69]), (38, [57, 62, 65]), (40, [59, 64, 67])
SWING = .60    # where the second half of a beat falls
END = 1072     # last chord, right after "couch"
# (first frame, last frame, lead, one chord per beat, tune). The beats fill the section exactly, so every place starts on a beat.
# tune: two swung halves per beat, 0 = let the note before ring on
HOOK = [79, 0, 67, 0, 76, 0, 67, 72, 77, 0, 69, 0, 74, 76, 74, 71]
SECTIONS = [
    (0,    112,  'pluck', [C, C, C, AM, F, DM, G, G], HOOK),
    (112,  265,  'reed',  [C, G, AM, EM, F, C, DM, G, C, DM, G], [76, 0, 74, 0, 72, 0, 71, 0, 69, 72, 76, 0, 74, 77, 74, 71, 72, 0, 74, 0, 71, 0]),
    (265,  514,  'pluck', [AM, AM, F, C, F, C, DM, G, C, C, C, AM, F, DM, G, G, AM, G], [69, 0, 76, 0, 77, 0, 79, 0, 81, 79, 77, 76, 74, 0, 79, 0] + HOOK + [76, 72, 71, 0]),
    (514,  717,  'pluck', [F, F, C, C, G, G, C, AM, F, G, C, C, F, DM, G], [77, 0, 69, 0, 76, 0, 67, 0, 74, 0, 67, 0, 76, 74, 72, 0, 81, 0, 79, 77, 79, 0, 67, 72, 81, 0, 77, 0, 74, 71]),
    (717,  977,  'reed',  [AM, EM, F, C, DM, AM, G, G, C, C, F, C, AM, EM, F, C, DM, G, G], [69, 0, 71, 0, 72, 0, 67, 0, 65, 69, 72, 0, 71, 0, 74, 0, 79, 0, 76, 0, 81, 0, 79, 0, 72, 76, 71, 74, 69, 72, 76, 0, 74, 0, 71, 0, 74, 0]),
    (977,  END,  'pluck', [C, C, C, AM, F, DM, G], HOOK[:14]),
]
def music():
    r = rng(1972); m = np.zeros((2, N))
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
