# sound of the full Short (1531 frames): the coin mixer (voice always on top, ducking, limiter, effects) with this Short's voice, its own clockwork tune in A (its beat runs with the ball) and its own cues.   python3 mix_full.py -> full_mix.wav   (needs numpy + scipy)
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1531
CUES = [
    (4, 'boop', -17., .1), (44, 'sparkle', -15., 0.), (84, 'whoosh_in', -18., 0.), (100, 'tiptoe', -19., .1), (128, 'dash', -14., .1), (138, 'slam', -10., 0.), (146, 'aah', -17., -.2), (160, 'rattle', -19., -.2), (200, 'whoosh_in', -18., .2), (249, 'pop_in', -14., .2), (262, 'whoosh_in', -17., 0.), (273, 'tink', -14., -.2), (281, 'tink', -15., .2), (322, 'whoosh_in', -19., 0.), (343, 'boop', -16., 0.),
    (371, 'tok', -15., -.35), (385, 'tok', -15., .35), (398, 'tok', -15., -.35), (412, 'tok', -15., .35), (419, 'wah', -21., 0.),
    (427, 'slurp', -20., -.2), (434, 'nope', -17., .2), (443, 'uh_oh', -14., .2), (463, 'shrink', -10., .2), (466, 'steam', -16., .2), (474, 'whoosh_in', -15., .2), (488, 'crank', -17., 0.), (498, 'crank', -17., 0.), (503, 'ratchet', -16., -.2), (511, 'ratchet', -17., 0.), (518, 'clunk', -15., .1), (524, 'tada', -13., 0.), (541, 'whoosh_in', -17., 0.),
    (558, 'hmph', -17., -.2), (577, 'whoosh_in', -14., .2), (604, 'lamp_on', -11., 0.), (607, 'sparkle', -15., 0.), (611, 'whoosh_in', -14., .2), (629, 'hello', -15., -.2), (637, 'hello', -18., -.2), (646, 'whoosh_in', -14., .2), (661, 'putter', -15., -.3), (672, 'putter', -14., 0.), (683, 'putter', -17., .3), (688, 'whoosh_in', -17., 0.),
    (712, 'whoosh_in', -18., 0.), (722, 'pop_in', -14., -.2), (731, 'pop_in', -14., 0.), (738, 'pop_in', -14., .2), (767, 'popw3', -10., 0.), (772, 'hmph', -17., .1), (790, 'whoosh_in', -17., .3), (808, 'creak', -14., .1), (822, 'clunk', -16., .1), (846, 'nope', -15., 0.), (864, 'flutter', -12., .1), (874, 'flutter', -16., .1), (882, 'whoosh_in', -17., -.3),
    (911, 'tok', -13., -.2), (920, 'thunk', -10., -.2), (930, 'steps', -18., .3), (946, 'saw_', -18., .2), (962, 'saw_', -17., .2), (972, 'pop_in', -18., 0.), (985, 'uh_oh', -13., 0.), (999, 'groan', -14., 0.), (1009, 'boop', -18., .3),
    (1029, 'whoosh_in', -19., 0.), (1040, 'giggle', -21., -.1), (1064, 'tiptoe', -20., 0.), (1100, 'steps', -20., 0.), (1150, 'whoosh_in', -18., 0.), (1174, 'softbump', -11., 0.), (1190, 'yawn_', -17., -.1), (1206, 'creak', -16., -.1), (1229, 'aah', -17., 0.), (1244, 'sigh_', -13., 0.), (1258, 'tiptoe', -19., .1), (1274, 'sparkle', -14., 0.),
    (1339, 'whoosh_in', -19., 0.), (1349, 'tink', -13., .2), (1359, 'tink', -13., .3), (1382, 'whoosh_in', -18., 0.), (1394, 'hmph', -16., -.2), (1431, 'scratch', -16., 0.), (1443, 'scratch', -18., .1), (1466, 'whoosh_in', -17., 0.), (1503, 'sparkle', -16., 0.)]
MUSIC_DIPS = [(136, 158, -5.), (443, 474, -8.), (766, 790, -7.), (862, 874, -5.), (984, 1016, -9.), (1172, 1204, -11.), (1240, 1252, -7.), (1299, 1338, -70.), (1340, 1392, -6.)]""" + S[k2:]
# a new tune: clockwork stroll in A; one bar = four strokes of the ball (54.68 frames), eight notes to a chord
a = S.index("SECTIONS = ["); b = S.index("\n]\n", a) + 3
S = S[:a] + """BAR = FRAMES / 28.; END = 1.98 + 27.5 * BAR
AA, FSM, DD_, EE, BMI, CS = (45, [57, 61, 64, 68]), (42, [57, 61, 64, 66]), (38, [57, 62, 66, 69]), (40, [56, 59, 62, 66]), (47, [59, 62, 66, 69]), (37, [56, 59, 61, 65])
SECTIONS = [(1.98 + a * BAR, 1.98 + b * BAR, l, c, t) for a, b, l, c, t in (
    (0, 4, 'pluck', [AA, FSM, DD_, EE], [81, 0, 76, 0, 73, 76, 81, 0, 78, 0, 73, 0, 69, 73, 78, 0, 74, 0, 78, 81, 0, 78, 74, 0, 76, 74, 71, 0, 68, 0, 71, 0]),
    (4, 8, 'vibes', [AA, DD_, BMI, EE], [73, 0, 0, 76, 81, 0, 76, 0, 74, 0, 0, 78, 81, 0, 78, 0, 71, 0, 74, 0, 78, 0, 74, 0, 80, 0, 76, 0, 71, 0, 74, 0]),
    (8, 10, 'reed', [FSM, CS], [69, 0, 73, 0, 78, 0, 76, 73, 71, 0, 68, 0, 65, 0, 68, 0]),
    (10, 13, 'pluck', [DD_, EE, AA], [78, 0, 81, 0, 86, 0, 81, 78, 80, 0, 83, 0, 88, 0, 83, 80, 85, 0, 81, 0, 76, 0, 81, 0]),
    (13, 16, 'vibes', [FSM, BMI, EE], [78, 0, 0, 73, 0, 0, 69, 0, 74, 0, 0, 71, 0, 0, 66, 0, 68, 0, 71, 0, 74, 0, 76, 0]),
    (16, 19, 'reed', [FSM, DD_, CS], [66, 0, 0, 69, 73, 0, 72, 0, 74, 0, 0, 69, 66, 0, 0, 0, 65, 0, 68, 0, 71, 0, 0, 0]),
    (19, 23, 'reed', [DD_, AA, BMI, EE], [69, 0, 66, 0, 74, 0, 0, 0, 73, 0, 69, 0, 64, 0, 0, 0, 66, 0, 71, 0, 74, 0, 73, 0, 71, 0, 68, 0, 64, 0, 0, 0]),
    (23, 27, 'pluck', [AA, FSM, DD_, EE], [76, 0, 81, 0, 85, 0, 81, 0, 78, 0, 81, 78, 73, 0, 69, 0, 74, 0, 78, 0, 81, 0, 78, 0, 80, 0, 83, 0, 76, 0, 80, 0]),
)]
""" + S[b:]
def rep(a, b):
    global S
    assert a in S, a; S = S.replace(a, b)
rep("(36, 48, 60, 64, 72)): P(pluck", "(45, 57, 64, 69, 73)): P(pluck"); rep("rng(1696)", "rng(1825)"); rep("len(tune) == 4 * len(chords)", "len(tune) == 8 * len(chords)"); rep("T(f0) + i * q / 4", "T(f0) + i * q / 8"); rep("t = at(4 * k)", "t = at(8 * k)")
rep("for o in (0, .1875, .375, .625, .8125): P(wood(1500, r, .04) * .07", "for j, o in enumerate((0, .25, .5, .75)): P(wood((1320, 980)[j % 2], r, .04) * .10"); rep("((.125, .15), (.4375, .13), (.6875, .15))", "((.125, .14), (.375, .12), (.625, .14), (.875, .12))")
rep("# ------------------------------------------------------------------ assembly", """# ---- bell sounds
def tink(r): return soft(modal(.42, [(2217, 1, .085), (2217 * 2.41, .28, .035), (2217 * 1.004, .5, .08)], r), .0015)
def wah(r): return add(*[(o, g, clarinet(n, d, .8, r) * (1 if d < .2 else swell(d + .05, .3))) for o, n, d, g in ((0, 57, .13, .8), (.17, 56, .13, .8), (.34, 54, .34, 1))])
def hello(r): return add((0, 1, throat(.10, lambda u: 390 + 40 * u, 900, r)), (.13, .9, throat(.20, lambda u: 440 - 120 * u, 760, r)))
def putter(r): return add(*[(.045 * i, .75 + .2 * (i % 2), add((0, 1, body(.05, 150, 95, .014, r, .8)), (0, .3, snap(500, 1800, .006, r)))) for i in range(8)])
def popw3(r): return add((0, 1, bub(320, .09, 1.8)), (.05, .8, bub(380, .09, 1.8)), (.10, .8, bub(290, .09, 1.8)), (0, .5, snap(600, 2600, .010, r)))
def saw_(r): return add((0, .8, bp(sweep(.20, 700, 1500, r, 1.6, .6), 450, 3000)), (.24, .7, bp(sweep(.20, 1400, 650, r, 1.6, .4), 450, 3000)))
def yawn_(r): return throat(.50, lambda u: 230 + 90 * np.sin(np.pi * u ** .6), 620, r)
def sigh_(r): return add((0, .8, throat(.36, lambda u: 215 - 75 * u, 520, r)), (0, .5, bp(sweep(.42, 1100, 420, r, .9, .25), 250, 2200)))
# ------------------------------------------------------------------ assembly""")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../oldbell/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = float(os.environ.get('VG', 7.5))")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
