# sound of the full Short (1086 frames): reuses the coin mixer (voice, tune, effects) with cues for the Blender scenes.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1086; C = {'shave2': 292}; A2, A3, A4, A5 = 130, 460, 648, 781
CUES = [
    (3, 'sparkle', -17., 0.), (22, 'ridges', -13., -.2), (34, 'boop', -15., 0.), (56, 'creak', -17., -.1), (77, 'nope', -9., 0.), (79, 'swish', -14., -.1), (87, 'thump', -9., -.2), (89, 'slide', -17., .3), (100, 'tiptoe', -16., .3), (109, 'gotcha', -8., .2), (119, 'whoosh_in', -14., .3),
    (131, 'whoosh_in', -17., 0.), (146, 'pop_in', -16., -.1), (157, 'sparkle', -13., .1), (190, 'filing2', -11., .1), (199, 'filing2', -12., .1), (208, 'filing2', -13., .1), (217, 'filing2', -12., .1), (226, 'filing2', -12., .1), (236, 'giggle', -14., -.1),
    (250, 'coin_in', -10., .1), (260, 'softbump', -13., 0.), (269, 'coins', -13., -.2), (276, 'sparkle', -17., -.2),
    (284, 'filing2', -12., .1), (299, 'rollc', -15., .1), (303, 'filing2', -12., .1), (311, 'rollc', -15., .1), (316, 'filing2', -13., .1), (324, 'rollc', -15., .1), (329, 'filing2', -13., .1), (333, 'swish', -16., .1), (343, 'softbump', -15., .2), (344, 'pats', -14., 0.), (347, 'pop_in', -11., 0.), (366, 'thud', -7., 0.), (369, 'giggle', -16., -.1),
    (375, 'whoosh_in', -19., 0.), (396, 'pop_in', -14., .1), (412, 'boop', -17., .1), (440, 'uh_oh', -12., 0.),
    (461, 'whoosh_in', -18., 0.), (477, 'idea_ding', -11., -.2), (487, 'swish', -17., -.2), (498, 'clunk', -8., .1), (501, 'ratchet', -13., -.1), (509, 'ratchet', -13., -.1), (517, 'ratchet', -13., -.1), (525, 'ratchet', -13., -.1), (533, 'ratchet', -13., -.1), (543, 'tada', -10., 0.),
    (562, 'filing2', -11., 0.), (571, 'filing2', -12., 0.), (580, 'filing2', -12., 0.), (593, 'swish', -16., 0.), (607, 'uh_oh', -12., 0.), (616, 'steps', -14., .3), (631, 'gotcha', -6., .1),
    (649, 'steps', -13., -.2), (662, 'steps', -14., -.1), (675, 'steps', -14., 0.), (688, 'steps', -15., 0.), (700, 'steps', -16., .4), (708, 'knees', -14., 0.), (717, 'tada', -11., 0.),
    (743, 'fallw', -18., 0.), (754, 'bonk', -4., 0.), (768, 'catch', -10., .2), (770, 'sparkle', -14., .2),
    (782, 'filing2', -14., -.1), (796, 'swish', -12., -.1), (805, 'thump', -9., -.2), (808, 'curlt', -17., -.4), (835, 'hmph', -14., -.1), (841, 'steps', -17., -.3), (853, 'clunk', -8., .1), (856, 'coins', -20., .1),
    (859, 'whoosh_in', -19., 0.), (880, 'pop_in', -13., 0.), (885, 'tiny_ting', -13., 0.), (897, 'tiptoe', -18., .4), (916, 'pock', -9., 0.), (922, 'nope', -12., .2), (935, 'shrink', -14., .3), (945, 'whoosh_in', -18., 0.),
    (957, 'sparkle', -13., .1), (971, 'pats', -16., -.2), (988, 'tada', -13., 0.), (1004, 'ridges', -15., .2), (1024, 'ridges', -15., .2), (1047, 'tick_', -13., -.1), (1055, 'tick_', -13., -.1), (1053, 'whoosh_in', -18., .4), (1063, 'tick_', -14., -.1), (1080, 'boop', -14., 0.)]
MUSIC_DIPS = [(76, 88, -4.), (107, 118, -4.), (345, 354, -4.), (364, 370, -5.), (607, 643, -7.), (742, 764, -7.), (795, 806, -4.), (852, 857, -5.)]""" + S[k2:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = 2.15")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
