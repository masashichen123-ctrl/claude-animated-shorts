# sound of the full Short: reuses the old keyboard mixer (voice, tune, effects) with cues for the Blender scenes; key hits come from beats.py.   python3 mix_full.py -> full_mix.wav
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from beats import *
S = open(os.path.join(H, "../keyboard/audio/mix.py")).read(); CR = CRASH
i = S.index("CUES = ["); j = S.index("MUSIC_BELOW_VOICE"); K3 = ("key1", "key2", "key3")
cues = [
    (32, 'soft3', -11., -.2), (41, 'soft3', -11., .1), (50, 'soft3', -11., -.1), (21, 'swish', -19., 0.), (56, 'rattle', -17., 0.), (ORDER, 'cork', -9., 0.), (ORDER + 2, 'fallw', -17., 0.), (76, 'shuffle', -16., 0.), (85, 'softbump', -12., 0.),
    (91, 'whoosh_in', -21., 0.), (136, 'rattle', -17., .1), (145, 'boop', -15., 0.), (165, 'whoosh_in', -17., 0.), (190, 'ridges', -13., 0.), (223, 'creak', -17., -.1), (235, 'tiny_ting', -12., -.1), (247, 'whoosh_in', -19., 0.),
    (CR, 'crash', -5., .1), (CR + 6, 'rattle', -13., .1), (313, 'heave', -16., -.2), (319, 'rattle', -13., 0.), (329, 'rattle', -14., 0.), (341, 'nope', -11., 0.), (352, 'page', -11., 0.), (IDEA_ := 373, 'idea_ding', -12., -.1),
    (SHUF, 'cork', -12., 0.), (SHUF + 3, 'shuffle', -11., 0.), (SHUF + 17, 'shuffle', -12., 0.), (415, 'sparkle', -16., .1), (446, 'page', -11., 0.),
    (478, 'slurp', -18., -.2), (508, 'pop_in', -14., 0.), (551, 'softbump', -17., -.2), (640, 'uh_oh', -13., 0.), (657, 'softbump', -15., -.2), (669, 'softbump', -15., .2), (683, 'groan', -16., -.1),
    *[(t, 'shuffle', -12. + (i == 2), .1) for i, t in enumerate(O_SH)], (749, 'idea_ding', -12., 0.), (752, 'sparkle', -14., 0.), (757, 'flowy', -19., 0.),
    (777, 'whoosh_in', -18., 0.), (783, 'coin_in', -12., -.2), (792, 'coin_in', -13., -.2), (801, 'coin_in', -14., -.2), (806, 'steps', -17., -.1), (815, 'whoosh_in', -20., .1),
    (860, 'whoosh_in', -20., .1), (885, 'shuffle', -12., .1), (906, 'shuffle', -11., .1), (916, 'sparkle', -12., .1), (929, 'nope', -9., -.1), *[(935 + round(3.2 * i) + 13, 'tick_', -15., .1) for i in range(1, 2)], (936, 'patter', -14., .1), (943, 'aah', -17., .2),
    (948, 'whoosh_in', -18., 0.), (966, 'heave', -17., 0.), (972, 'cork', -12., 0.), (984, 'boop', -15., 0.), (997, 'soft2', -9., 0.), (1001, 'swish', -14., 0.), (1012, 'flump', -7., 0.), (1014, 'rattle', -13., 0.), (1018, 'giggle', -15., 0.), (1032, 'hops', -13., .2), (1038, 'screen_pop', -12., .2),
    *[(round(1043 + 2.6 * i), 'soft1' if i % 2 else 'soft2', -18., .2) for i in range(0, 11, 2)], (1069, 'swish', -16., .2), (1077, 'ridges', -13., 0.), (1034, 'soft2', -14., -.2),
    *[(t, 'soft3', -10., (QWERTY[0].index(c) - 4.5) * .06) for t, c in TYPE], (TYPE[-1][0] + 2, 'tada', -8., 0.), (1168, 'swish', -15., 0.), (1174, 'pop1', -17., 0.), (1179, 'pop2', -17., 0.), (1182, 'soft2', -13., 0.)]
cues += [(t, K3[(i * 5) % 3], -14., 0.) for i, (t, c) in enumerate(W_SLOW + W_NEW)] + [(t, K3[(i * 5) % 3], -14.5, 0.) for i, (t, c) in enumerate(W_FAST)]
cues += [(t, K3[(i * 5) % 3], -16., -.1 + .2 * (i % 2)) for i, (t, c) in enumerate(O_T1 + O_SLOW + O_T2)] + [(t, 'sounder1' if d else 'sounder0', -18., 0.) for t, d in BEEP]
cues += [(827 + 5 * i, K3[(i * 2) % 3], -20., -.1 + .1 * (i % 3)) for i in range(9)]
cues = sorted((max(0, a - 1) if a > 0 else a, b, c, d) for a, b, c, d in cues)
dips = [(CR - 2, 351, -6.), (NO_ := 928, 945, -5.)]
S = S[:i] + "CUES = %r\nMUSIC_DIPS = %r\nFRAMES = %d\n" % (cues, dips, N) + S[j:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../keyboard/audio")).replace("VOICE_GAIN_DB = 0.6 ", "VOICE_GAIN_DB = 0.1 ")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
