# sound of the full Short (1248 frames): reuses the popcorn mixer (voice, tune, effects) with cues for the Blender scenes.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../popcorn/audio/mix.py")).read()
i = S.index("CUES = ["); j = S.index("\n]\n", i) + 3
S = S[:i] + """CUES = [
    (0, 'popcorn', -9., 0.), (21, 'chomp', -12., 0.), (36, 'popcorn', -12., 0.), (53, 'chomp', -12., 0.), (59, 'whoosh_in', -19., 0.), (81, 'softbump', -9., -.1), (83, 'boop', -13., 0.), (104, 'whoosh_in', -17., 0.), (109, 'bigpop', -5., 0.), (111, 'popcorn', -9., .1), (121, 'thud', -8., -.1), (131, 'popcorn', -14., .1), (133, 'sparkle', -15., -.1),
    (141, 'whoosh_in', -19., 0.), (172, 'sparkle', -12., 0.), (189, 'hops', -18., 0.), (200, 'flump', -10., 0.), (201, 'pop_in', -16., 0.), (221, 'whoosh_in', -21., 0.), (230, 'crank', -17., 0.), (242, 'whoosh_in', -17., -.2), (247, 'nope', -9., -.1), (254, 'swish', -14., .1),
    (284, 'boop', -14., .1), (296, 'steps', -18., -.1), (311, 'thunk', -14., 0.), (337, 'tiny_ting', -10., 0.), (339, 'coins', -20., 0.), (345, 'hmph', -16., -.2),
    (360, 'swish', -18., -.2), (371, 'pop1', -10., 0.), (379, 'boop', -15., 0.), (388, 'popcorn', -12., .1), (411, 'popcorn', -11., .1), (427, 'squeak', -16., 0.), (436, 'rollc', -15., .1), (451, 'steps', -17., .2), (462, 'rollc', -16., -.1), (484, 'rollc', -16., 0.), (470, 'popcorn', -14., 0.), (503, 'rollc', -15., -.1), (513, 'gear_clonk', -7., -.1), (515, 'popcorn', -11., 0.), (519, 'uh_oh', -11., .2), (536, 'popcorn', -13., -.1),
    (571, 'tada', -11., 0.), (577, 'aah', -16., -.1), (592, 'whoosh_in', -21., 0.), (602, 'chomp', -13., -.2), (615, 'chomp', -12., .2), (628, 'chomp', -12., -.2),
    (648, 'relay', -14., 0.), (656, 'vanish', -13., 0.), (661, 'relay', -16., .1), (670, 'pop_in', -15., 0.), (684, 'uh_oh', -11., 0.), (690, 'flutter', -15., .1), (712, 'whoosh_in', -21., -.1), (737, 'swish', -15., -.1), (760, 'coin_in', -10., -.1), (772, 'chomp', -14., .1),
    (781, 'shrink', -13., 0.), (799, 'drip', -14., .1), (810, 'hmph', -15., 0.), (823, 'coins', -13., -.1), (846, 'coins', -15., -.1), (868, 'coins', -14., -.1), (875, 'tada', -12., -.1), (897, 'swish', -14., .2), (908, 'flaps', -12., .2), (914, 'popcorn', -11., -.1), (923, 'giggle', -13., -.2),
    (941, 'rollc', -15., -.2), (955, 'rollc', -16., 0.), (970, 'thunk', -13., .1), (972, 'popcorn', -13., .1), (986, 'coin_in', -10., -.2), (997, 'idea_ding', -13., -.2), (1027, 'fallw', -16., .1), (1040, 'slam', -5., .1), (1042, 'popcorn', -9., .1), (1052, 'patter', -14., .1), (1060, 'giggle', -15., -.2),
    (1070, 'chomp', -14., .2), (1078, 'relay', -13., 0.), (1089, 'coin_in', -14., 0.), (1107, 'lamp_on', -9., 0.), (1110, 'sparkle', -11., .1), (1113, 'popcorn', -13., .1),
    (1151, 'softbump', -11., 0.), (1157, 'boop', -15., 0.), (1175, 'whoosh_in', -17., 0.), (1181, 'bigpop', -6., 0.), (1184, 'popcorn', -9., -.1), (1190, 'claps', -15., 0.), (1206, 'whoosh_in', -20., 0.), (1221, 'swish', -15., -.2), (1229, 'swish', -15., .2), (1241, 'popcorn', -13., 0.)]
""" + S[j:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../popcorn/audio"))
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
