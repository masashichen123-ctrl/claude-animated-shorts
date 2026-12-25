# sound of the full Short (1038 frames): reuses the mixer of the elevator Short (voice, lobby bossa, effects) with cues for the Blender scenes.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../elevator/audio/mix.py")).read()
def sub(a, b):
    global S
    assert S.count(a) == 1, (S.count(a), a); S = S.replace(a, b)
i = S.index("CUES = ["); j = S.index("\n]\n", i) + 3
S = S[:i] + """CUES = [
    (19, 'sparkle', -15., -.2), (44, 'vanish', -17., .2), (58, 'swish', -15., -.1), (69, 'flump', -9., -.1), (76, 'giggle', -16., .3),
    (87, 'page', -14., .1), (96, 'flaps', -13., 0.), (104, 'page', -16., -.1), (109, 'thump', -14., -.1), (116, 'whoosh_in', -16., 0.), (117, 'low_pop', -11., 0.), (129, 'pop3', -13., -.2), (133, 'pop1', -14., .2), (138, 'pop3', -15., .1), (146, 'sparkle', -13., 0.),
    (158, 'creak', -14., 0.), (174, 'squeak', -14., -.1), (190, 'creak', -14., 0.),
    (206, 'steps', -15., -.2), (211, 'hmph', -14., .2), (216, 'hey2', -13., -.2), (221, 'steam', -14., 0.), (224, 'hey', -14., .2), (236, 'hey2', -15., .1),
    (247, 'crank', -14., .2), (256, 'heave', -14., 0.), (267, 'heave2', -14., 0.), (276, 'heave', -13., 0.), (280, 'cork', -8., .1), (288, 'flump', -11., 0.), (294, 'bonk', -7., -.2), (301, 'tiny_ting', -15., -.2),
    (318, 'whoosh_in', -17., 0.), (326, 'swish', -17., .1), (335, 'bread_pat', -6., .1), (335, 'knob', -8., .1), (343, 'tok', -6., .1), (354, 'sparkle', -11., .1), (372, 'steps', -17., .3), (388, 'whoosh_in', -17., 0.),
    (403, 'tick_', -14., 0.), (411, 'tick_', -14., 0.), (419, 'nope', -12., 0.), (424, 'steps', -17., -.2), (440, 'hops', -17., -.3), (463, 'sparkle', -17., -.1), (471, 'hops', -18., -.3), (498, 'whoosh_in', -17., 0.), (519, 'ding2', -12., 0.), (521, 'glide', -14., 0.), (540, 'glide', -14., 0.),
    (555, 'claps', -14., .3), (567, 'claps', -16., .3), (581, 'boop', -13., 0.), (594, 'shrink', -13., 0.), (601, 'flaps', -14., 0.), (609, 'board_slam', -6., 0.), (613, 'softbump', -12., .1),
    (627, 'relay', -17., .2), (640, 'swish', -17., -.1), (654, 'glide', -14., 0.), (694, 'rub', -16., 0.), (716, 'bumped', -7., -.2), (731, 'bumped', -8., .2), (746, 'softbump', -14., 0.),
    (759, 'whoosh_in', -17., 0.), (778, 'roll', -17., 0.), (806, 'roll', -16., 0.), (828, 'whoosh_in', -17., 0.), (844, 'flump', -14., -.2), (866, 'meow', -14., .2), (886, 'swish', -17., 0.),
    (908, 'whoosh_in', -17., 0.), (913, 'pop_in', -10., 0.), (932, 'tiny_ting', -11., .2),
    (952, 'swish', -17., -.1), (978, 'swish', -17., -.1), (1007, 'pat_soft', -10., 0.), (1011, 'hey2', -17., -.2), (1021, 'pop_in', -12., .2), (1031, 'swish', -17., -.1),
]
""" + S[j:]
i = S.index("MUSIC_DIPS = ["); j = S.index("\n", i)
S = S[:i] + "MUSIC_DIPS = [(66, 78, -6.0), (118, 124, -3.0), (280, 298, -4.0), (334, 350, -4.0), (516, 526, -5.0), (606, 618, -8.0), (715, 720, -4.0), (730, 736, -4.0), (1006, 1014, -4.0)]" + S[j:]
for a, b in (("(86,   243,", "(86,   247,"), ("(243,  314,", "(247,  318,"), ("(314,  549,", "(318,  553,"), ("(549,  622,", "(553,  625,"), ("(622,  757,", "(625,  759,"), ("(757,  899,", "(759,  911,"), ("(899,  END,", "(911,  END,"), ("END = 1010 ", "END = 1021 ")): sub(a, b)
i = S.index("VOICE_GAIN_DB ="); j = S.index("\n", i); S = S[:i] + "VOICE_GAIN_DB = 0.8    # one constant gain for the whole voice; the mix lands near -14 LUFS" + S[j:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../elevator/audio"))
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
