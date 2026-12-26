# sound of the full Short (1026 frames): reuses the pen cap mixer (voice, tune, effects) with cues for the Blender scenes.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../pencap/audio/mix.py")).read()
i = S.index("CUES = ["); j = S.index("\n]\n", i) + 3; S = S[:i] + """CUES = [
    (9, 'steam', -17., .1), (27, 'vanish', -18., .1), (36, 'boop', -13., .1), (53, 'vanish', -15., .1), (76, 'cork', -8., .1), (83, 'drip', -14., .1), (113, 'steam', -14., .1), (138, 'steam', -17., .1), (155, 'nope', -8., .1), (171, 'vanish', -13., .1), (177, 'swish', -16., 0.), (196, 'pop_in', -12., -.1), (213, 'crunch', -13., 0.), (222, 'whoosh_in', -17., .1), (243, 'crunch', -13., -.2), (256, 'crunch', -13., .1),
    (280, 'whoosh_in', -17., 0.), (285, 'crunch', -15., .2), (293, 'clocky', -13., 0.), (300, 'swish', -17., .3), (308, 'pop_in', -17., -.2), (317, 'pop_in', -17., .2), (333, 'whoosh_in', -18., 0.), (345, 'swish', -16., .3), (367, 'aah', -12., 0.), (390, 'cork', -10., 0.), (399, 'gulp', -7., 0.), (404, 'whoosh_in', -13., 0.),
    (416, 'shrink', -15., 0.), (430, 'boop', -11., -.1), (439, 'boop', -11., 0.), (PLUG, 'plug', -2., .2), (PLUG + 9, 'uh_oh', -14., .1), (478, 'swish', -16., 0.), (500, 'whoosh_in', -16., 0.), (515, 'thunk', -5., 0.), (518, 'lamp_on', -13., 0.), (517, 'sparkle', -14., .1), (529, 'whoosh_in', -17., 0.),
    (549, 'swish', -16., 0.), (558, 'boop', -14., -.1), (565, 'boop', -12., .1), (578, 'boop', -16., -.1), (609, 'squeezy', -10., 0.), (625, 'cork', -11., 0.), (628, 'sparkle', -15., 0.), (632, 'cork', -13., .1), (638, 'whoosh_in', -14., 0.),
    (653, 'slide', -15., -.2), (662, 'pop_in', -14., -.2), (690, 'knob', -13., .1), *[(f, 'fill%d' % i, -13., 0.) for i, f in enumerate(FILL)], (715, 'tiny_ting', -12., .1), (719, 'sparkle', -16., 0.), (751, 'whoosh_in', -15., .2), (772, 'pop_in', -15., -.2), (800, 'tada', -12., 0.), (807, 'whoosh_in', -14., 0.),
    (819, 'drip', -13., 0.), (838, 'swish', -16., 0.), (857, 'pop_in', -18., .1), (871, 'tiny_ting', -13., .1), (905, 'cork', -11., .2), (926, 'steam', -15., .2), (958, 'swish', -16., .1), (968, 'drip', -12., .2), (976, 'whoosh_in', -17., 0.), (992, 'idea_ding', -12., .1), (1012, 'pop_in', -16., -.1), (1020, 'boop', -18., .1)]
""" + S[j:]
def R(a, b):
    global S
    assert S.count(a) == 1, a; S = S.replace(a, b)
R("FRAMES = int(re.search(r'TOTAL = (\\d+)', _c).group(1))", "FRAMES = 1026"); R("PLUG = C['pipe'] + 2;", "PLUG = 457;")
R("FILL = [C['much'] - 4 + int(i * (C['minute'] + 6 - C['much']) / 7.5 + .5) for i in range(8)]", "FILL = [697, 700, 702, 704, 707, 709, 711, 713]")      # the ball climbs to 8
R("A2, A3, A4, A5 = C['meet'] - 8, C['goes'] + 14, C['standard'] - 10, C['ink2'] - 8", "A2, A3, A4, A5 = 266, 474, 643, 817")                          # the tune changes with the place
R("MUSIC_DIPS = [(C['wrong'] - 2, C['wrong'] + 8, -4.0), (C['moment'] - 4, C['moment'] + 8, -5.0), (PLUG - 4, PLUG + 14, -8.0)]", "MUSIC_DIPS = [(154, 166, -4.0), (394, 406, -5.0), (453, 471, -8.0), (513, 520, -3.0)]")
R("VOICE_GAIN_DB = -0.7", "VOICE_GAIN_DB = 0.62"); R("CEILING_DB = -1.1          #", "CEILING_DB = -1.25          #"); R("VOICE_CEILING_DB = -1.1 ", "VOICE_CEILING_DB = -1.3 ")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../pencap/audio"))
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
