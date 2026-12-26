# sound of the full Short (1091 frames): reuses the coin mixer (instruments, effects, assembly) with this Short's voice, its own tune and cues for the Blender scenes.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1091
CUES = [
    (3, 'slurp', -17., -.2), (11, 'sparkle', -18., .1), (22, 'icetap', -11., 0.), (32, 'tiptoe', -15., -.2), (47, 'whoosh_in', -17., 0.), (51, 'pop_in', -9., 0.), (66, 'giggle', -18., -.1), (80, 'squeak', -13., -.2), (85, 'fallw', -17., -.2), (92, 'thump', -6., -.2), (94, 'slide', -14., 0.), (108, 'giggle', -15., .1), (117, 'whoosh_in', -15., .2),
    (126, 'steps', -17., -.3), (142, 'steps', -18., -.1), (156, 'glasst', -13., 0.), (165, 'boop', -17., -.1), (201, 'tin_', -17., -.1), (237, 'sift', -12., 0.), (244, 'sift', -14., 0.), (249, 'tin_', -17., -.1),
    (253, 'pump', -11., .1), (257, 'flowy', -12., 0.), (263, 'pump', -11., .1), (267, 'flowy', -12., 0.), (274, 'pop_in', -15., 0.), (280, 'glasst', -14., 0.), (283, 'clinks', -15., 0.), (288, 'clinks', -18., 0.),
    (307, 'flutter', -15., .2), (312, 'boop', -17., 0.), (320, 'flutter', -16., -.1), (325, 'steps', -15., -.4), (336, 'steps', -17., -.6), (344, 'lamp_click', -19., -.2), (380, 'frost', -14., .1), (398, 'freeze', -6., 0.), (415, 'icicles', -13., 0.), (426, 'frost', -18., -.2),
    (441, 'whoosh_in', -19., 0.), (447, 'steps', -14., -.4), (458, 'boop', -17., -.1), (475, 'icetap', -7., 0.), (478, 'twang', -13., 0.), (494, 'swish', -17., 0.), (501, 'swish', -15., 0.), (509, 'icetap', -15., 0.), (514, 'icetap', -16., 0.), (529, 'glasst', -13., 0.),
    (543, 'heave', -14., -.1), (550, 'heave2', -13., -.1), (556, 'popout', -3., 0.), (560, 'sparkle', -14., .1), (580, 'tick_', -16., -.2), (589, 'tick_', -16., .2), (614, 'slurp', -10., 0.), (623, 'stretch', -13., 0.), (633, 'snapback', -7., 0.), (637, 'whoosh_in', -16., 0.),
    (643, 'slurp', -16., 0.), (651, 'tada', -16., 0.), (667, 'pats', -18., .2), (678, 'coin_in', -13., .2), (685, 'pats', -18., .2), (695, 'coin_in', -13., .2), (697, 'swish', -16., -.1), (709, 'pop_in', -15., -.2), (729, 'icicles', -13., .2), (739, 'whoosh_in', -16., 0.), (745, 'mash', -5., 0.), (752, 'rub', -16., 0.), (758, 'rub2', -16., 0.), (764, 'rub', -16., 0.), (771, 'popout', -10., .1), (774, 'tada', -10., 0.), (783, 'claps', -19., .2),
    (799, 'boop', -17., 0.), (826, 'nope', -8., -.1), (849, 'swish', -15., 0.), (856, 'pop_in', -13., .1), (865, 'steps', -15., 0.), (872, 'rise', -16., .1), (875, 'gotcha', -13., .1), (893, 'rise', -18., 0.), (897, 'flump', -8., 0.), (900, 'sparkle', -14., 0.), (909, 'giggle', -13., .1),
    (921, 'pop_in', -17., -.3), (930, 'pop_in', -14., -.1), (933, 'pop_in', -13., .3), (937, 'uh_oh', -11., .1), (957, 'swish', -17., .1), (963, 'pats', -16., 0.), (966, 'tada', -13., 0.),
    (977, 'whoosh_in', -17., 0.), (984, 'glasst', -10., -.1), (987, 'splat', -13., -.1), (1003, 'drip', -15., -.1), (1012, 'drip', -16., -.1), (1014, 'gotcha', -10., -.2), (1036, 'snapback', -11., 0.), (1044, 'cork', -9., 0.), (1046, 'tada', -13., 0.), (1057, 'clunk', -10., .2), (1061, 'steam', -16., .2), (1067, 'frost', -14., .1), (1080, 'sparkle', -14., 0.)]
MUSIC_DIPS = [(90, 98, -5.), (304, 322, -5.), (379, 397, -3.), (398, 408, -6.), (555, 566, -6.), (622, 634, -5.), (744, 750, -5.), (936, 958, -6.), (1013, 1024, -5.)]""" + S[k2:]
# a tune of its own: skipping, in G, quicker than the coin tune; vibes and a minor turn for the night
a = S.index("SECTIONS = ["); b = S.index("\n]\n", a) + 3
S = S[:a] + """SECTIONS = [
    (0,    121,  'pluck', [G, EM, D], [74, 79, 0, 83, 81, 0, 79, 76, 74, 0, 78, 81]),
    (121,  291,  'reed',  [G, CM, A, D], [71, 0, 74, 79, 76, 0, 72, 0, 73, 76, 0, 79, 78, 0, 74, 0]),
    (291,  440,  'vibes', [EM, B7, EM], [76, 0, 0, 79, 75, 0, 0, 78, 83, 0, 79, 0]),
    (440,  640,  'pluck', [G, D, EM, CM, D], [83, 0, 79, 0, 81, 78, 0, 74, 76, 0, 79, 0, 84, 83, 0, 79, 81, 0, 78, 0]),
    (640,  799,  'reed',  [CM, G, A, D], [79, 84, 0, 83, 79, 0, 74, 0, 76, 81, 0, 79, 78, 0, 81, 0]),
    (799,  977,  'vibes', [EM, CM, G, D], [79, 0, 76, 0, 84, 0, 79, 76, 83, 0, 79, 74, 78, 0, 81, 0]),
    (977,  END,  'pluck', [EM, D], [88, 0, 83, 0, 86, 0, 81, 0]),
]
""" + S[b:]
S = S.replace("for j, nn in enumerate((36, 48, 60, 64, 72))", "for j, nn in enumerate((43, 55, 59, 62, 67))").replace("rng(1696)", "rng(1905)")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../icepop/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = float(os.environ.get('VG', 6.75))")
S += """
# ---- ice and drink sounds
def glasst(r): return add((0, 1, glass(1650, r, .045, .22)), (0, .4, wood(620, r, .06)))
def clinks(r): return add(*[(.095 * i, .8 - .1 * (i % 2), glass(1900 + 160 * (i % 3), r, .022, .12)) for i in range(3)])
def icetap(r): return add((0, 1, wood(1350, r, .05)), (0, .8, glass(2450, r, .018, .12)), (0, .5, body(.08, 330, 220, .014, r, .3)))
def icicles(r): return add(*[(.05 * i, .75 - .07 * i, glass(1800 + 260 * i, r, .03, .16)) for i in range(5)])
def frost(r): return add(*[(.075 * i, .7, marimba(n, 1, r)) for i, n in enumerate((91, 95, 98, 95, 103))], *[(.05 * i + .02, .16, snap(2600, 5200, .004, r)) for i in range(8)])
def freeze(r): return add((0, 1, body(.16, 260, 120, .03, r, .5)), *[(.022 * i + r.uniform(0, .01), .9 * .86 ** i, add((0, 1, snap(1200, 4600, .005, r)), (0, .6, glass(1500 + 330 * ((i * 3) % 7), r, .02, .1)))) for i in range(13)])
def pump(r): return add((0, .7, creak(r)), (.10, .8, body(.12, 210, 130, .025, r, .6)), (.10, .4, tin(700, r, .025, .15)))
def sift(r): return bp(r.standard_normal(ns(.2)), 2200, 5200) * swell(.2, .35) * .6
def tin_(r): return add((0, 1, tin(900, r, .025, .16)), (0, .5, wood(520, r)))
def twang(r): return add((0, .8, coil(210, .42, .13, 13)), (0, .4, wood(700, r)))
def popout(r): return add((0, 1, bub(260, .12, 2.1)), (0, .7, snap(500, 2600, .010, r)), (.01, .7, body(.16, 240, 110, .035, r, .7)), (.09, .4, glass(2300, r, .03, .15)))
def stretch(r): return lp(rubber(.36, 240, 760), 2600)
def snapback(r): return add((0, 1, snap(700, 3400, .006, r)), (.0, .8, bub(520, .09, -.5)), (.05, .6, coil(330, .24, .06, 20)))
def mash(r): return add((0, 1, body(.22, 210, 85, .045, r, .9)), (0, .6, snap(500, 2600, .012, r)), *[(.02 + .03 * i, .4 * .85 ** i, glass(1700 + 280 * (i % 4), r, .02, .1)) for i in range(6)])
"""
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
