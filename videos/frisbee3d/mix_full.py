# sound of the full Short (1245 frames): the coin mixer (voice always on top, ducking, limiter, effects) with this Short's voice, its own tune in B flat and its own cues.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1245
CUES = [
    (2, 'whirr', -17., 0.), (18, 'whirr', -19., 0.), (45, 'flip', -14., 0.), (49, 'sparkle', -15., 0.), (57, 'whoosh_in', -16., 0.), (64, 'splat', -8., 0.), (74, 'tin_catch', -13., 0.), (78, 'slurp', -14., -.2), (82, 'whoosh_in', -16., 0.),
    (100, 'softbump', -16., -.1), (113, 'steps', -17., -.2), (128, 'steps', -17., -.1), (142, 'steps', -17., 0.), (169, 'softbump', -13., 0.), (180, 'munch', -13., 0.), (190, 'munch', -13., 0.), (200, 'munch', -13., 0.), (219, 'hmph', -17., 0.), (228, 'tin_catch', -16., 0.), (250, 'tiny_ting', -13., .1),
    (264, 'tin_catch', -16., .2), (277, 'tiptoe', -19., .2), (287, 'whirr', -12., .3), (302, 'whoosh_in', -17., 0.), (325, 'whirr', -12., 0.), (338, 'flaps', -19., -.3), (350, 'whirr', -16., 0.), (377, 'tin_catch', -11., .2),
    (384, 'whirr', -17., -.1), (396, 'tin_catch', -15., .1), (402, 'tin_catch', -14., -.2), (412, 'whirr', -17., -.1), (425, 'tin_catch', -13., 0.), (438, 'whirr', -17., .1), (443, 'tin_catch', -15., .1), (456, 'whirr', -18., .2), (466, 'tin_catch', -16., -.1), (476, 'heave', -18., -.1),
    (480, 'whirr', -15., .1), (487, 'clonk', -8., .3), (500, 'whirr', -13., .1), (506, 'whoosh_in', -13., 0.),
    (512, 'whirr', -15., 0.), (532, 'wave', -22., -.3), (554, 'whirr', -17., 0.), (571, 'catch', -9., .2), (589, 'curlt', -15., 0.), (599, 'softbump', -15., 0.), (614, 'whirr', -14., .1), (632, 'catch', -14., .3), (651, 'whirr', -13., .2), (667, 'catch', -15., 0.),
    (672, 'saucer', -17., .1), (692, 'saucer', -18., .1), (709, 'aah', -19., -.2), (729, 'whoosh_in', -17., .2), (738, 'catch', -13., .2), (757, 'pop_in', -10., .1), (764, 'pop_in', -14., 0.), (770, 'tada', -14., .1),
    (791, 'slide', -15., -.2), (806, 'hmph', -19., 0.), (814, 'coins', -12., -.1), (822, 'coins', -14., -.1), (831, 'dash', -15., -.4), (840, 'steps', -17., .2), (853, 'whirr', -17., .3), (868, 'whirr', -17., .1), (874, 'steps', -17., .3), (886, 'blocks', -13., .4), (894, 'blocks', -13., .2),
    (902, 'knob', -12., .1), (913, 'high5', -7., .1), (947, 'knob', -13., .1), (957, 'whoosh_in', -19., .1), (966, 'clonkw', -9., .1), (980, 'tiny_ting', -13., .1), (979, 'tok', -13., .1),
    (996, 'steps', -18., 0.), (1016, 'softbump', -13., .1), (1037, 'lamp_click', -10., .1), (1046, 'steps', -18., 0.), (1059, 'steps', -20., -.4), (1066, 'nibble', -19., 0.), (1079, 'squeak', -20., 0.), (1092, 'whoosh_in', -17., .2), (1095, 'rattle', -16., .1), (1103, 'whirr', -13., .1), (1112, 'whoosh_in', -15., 0.),
    (1122, 'flip', -15., .1), (1132, 'whirr', -15., .1), (1150, 'whirr', -16., -.1), (1173, 'whoosh_in', -16., 0.), (1187, 'bonk', -5., 0.), (1202, 'sparkle', -14., 0.), (1214, 'claps', -20., -.1), (1230, 'whirr', -16., 0.)]
MUSIC_DIPS = [(44, 50, -4.), (62, 72, -6.), (216, 228, -5.), (485, 498, -5.), (756, 768, -4.), (862, 876, -5.), (911, 918, -4.), (974, 984, -7.), (1036, 1060, -5.), (1184, 1196, -7.)]""" + S[k2:]
# a different tune: a skipping afternoon in B flat, one chord every 1.0 to 1.4 s
a = S.index("SECTIONS = ["); b = S.index("\n]\n", a) + 3
S = S[:a] + """BB, EB, F7, GMi, CMi, DMi, BO = (46, [58, 62, 65, 69]), (39, [58, 63, 67, 70]), (41, [57, 60, 63, 65]), (43, [58, 62, 65, 67]), (48, [58, 60, 63, 67]), (38, [57, 62, 65, 69]), (45, [57, 60, 63, 66])
SECTIONS = [
    (0, 87, 'vibes', [BB, F7], [77, 0, 74, 77, 81, 79, 0, 75]),
    (87, 270, 'pluck', [BB, GMi, EB, F7, BB], [74, 77, 0, 82, 0, 79, 77, 0, 75, 0, 79, 0, 77, 74, 72, 0, 70, 0, 74, 0]),
    (270, 319, 'reed', [CMi, F7], [75, 0, 72, 0, 74, 75, 77, 81]),
    (319, 509, 'vibes', [EB, BB, F7, GMi, EB, F7], [82, 0, 79, 75, 77, 0, 82, 0, 81, 79, 0, 77, 74, 0, 79, 0, 75, 79, 82, 0, 81, 0, 84, 0]),
    (509, 650, 'pluck', [BB, EB, BB, F7], [82, 0, 82, 81, 79, 0, 75, 0, 77, 0, 74, 77, 75, 72, 0, 69]),
    (650, 790, 'vibes', [GMi, BO, EB, F7], [70, 0, 74, 0, 72, 0, 75, 0, 79, 0, 82, 0, 81, 0, 77, 0]),
    (790, 993, 'pluck', [EB, F7, BB, GMi, CMi, F7], [79, 0, 79, 82, 81, 0, 77, 0, 74, 77, 82, 0, 79, 0, 74, 0, 75, 0, 79, 84, 81, 0, 77, 0]),
    (993, 1096, 'reed', [GMi, DMi], [70, 0, 0, 69, 65, 0, 62, 0]),
    (1096, 1215, 'vibes', [EB, F7, BB], [75, 79, 82, 0, 81, 84, 0, 81, 82, 0, 86, 0]),
]
""" + S[b:]
S = S.replace("(36, 48, 60, 64, 72)): P(pluck", "(46, 53, 62, 65, 70)): P(pluck").replace("# (from, to, lead", "# from, to, lead")
S = S.replace("# ------------------------------------------------------------------ assembly", """# ---- flying things: air that beats while the disc turns; hands on tin; wooden blocks
def whirr(r): n = ns(.42); t = np.arange(n) / SR; return bp(sweep(.42, 600, 1500, r, 1., .45), 350, 2700) * (1 + .75 * np.sin(phase(15 + 5 * np.linspace(0, 1, n))))
def tin_catch(r): return add((0, .8, body(.09, 230, 150, .016, r, .8)), (0, .5, tin(760, r, .032, .2)), (.012, .25, tin(1240, r, .022, .16)))
def clonk(r): return add((0, 1, body(.14, 320, 170, .025, r, .4)), (0, .8, tin(690, r, .05, .3)), (.10, .3, tin(940, r, .03, .2)), (.02, .4, coil(420, .22, .05, 22)))
def munch(r): return add(*[(.085 * i, 1 - .06 * (i % 2), add((0, 1, snap(600, 2300, .010, r)), (0, .6, body(.07, 230, 140, .015, r, .8)))) for i in range(4)])
def nibble(r): return add(*[(.055 * i, .9, snap(1300, 3600, .004, r)) for i in range(6)])
def saucer(r): n = ns(.55); t = np.arange(n) / SR; return lp(np.sin(phase(560 + 90 * np.sin(TAU * 6.5 * t))) * swell(.55, .4), 1900)      # a small wobbling space whistle
def wave(r): return bp(r.standard_normal(ns(.9)), 300, 1500) * swell(.9, .4)
def blocks(r): return add(*[(.045 * i, .7 + .3 * r.random(), wood(620 + 90 * ((i * 3) % 5), r, .06)) for i in range(6)])
def clonkw(r): return add((0, 1, wood(560, r, .1)), (0, .7, body(.12, 210, 130, .022, r, .6)), (.07, .3, wood(700, r, .05)))
def high5(r): return add((0, 1, snap(700, 3400, .010, r)), (0, .6, body(.08, 330, 200, .014, r, .6)))
# ------------------------------------------------------------------ assembly""")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../frisbee/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % float(os.environ.get("VG", 6.85)))
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
