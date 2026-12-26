# sound of the full Short (1069 frames): reuses the piggybank mixer (voice, tune, effects) with cues for the Blender scenes.   python3 mix_full.py -> full_mix.wav
import os
# ---------------------------------------------------------------- PICTURE TIMES in frames: the same numbers as the constants in scene_*.py. Retime here, nothing else needs touching.
PICTURE = dict(
    ROOM_IN=37, ROOM_WALK=46, ROOM_BOOK=62, ROOM_POP=79, ROOM_CLAY=87,                                                                        # scene_room: coin in, girl walks, book opens, clay card pops up, glare
    COIN1=141, COIN2=158, COIN3=171, SIGN=188, SIGN_I=198, SIGN_Y=209, SIGN_G=215, PUZZLED=248, KNEAD=266, PIG=295, FLATTERED=301, CHEER=316,    # scene_village
    SLAM=354, PIG_LANDS=364, PUSH=380, BOOK1=391, BOOK2=404, BOOK3=416, PULL=437, EMPTY=445, LOOK=474,                                         # scene_hall
    FLY=492, LAMPS=526, TURN=574, JCOIN=599, SNEEZE=651, ENTER=666, THINK=690, RAISE=698, SMASH=713, OTHERS=719, GASP=731,                       # scene_java
    GALLERY=747, WHOLE=784, CLOUD=814, MALLET=828, WHEEL=834, BEARD=859, SELF=884, EXPERTS=878, POPUP=893, COVER=897, TOOLS=916, INSIDE=936, EYE2=951, OUT=962, UNROLL=970, WORD=982,   # scene_museum
    SHRUG=1021, COIN_UP=1034, LAMP=1052)                                                                                                         # scene_room, night
P = type("P", (), PICTURE)
# (frame, effect, dB against the voice, pan); swelling sounds start a few frames before the picture hits
CUES = [
    (P.ROOM_IN, 'coin_in', -7., -.2), (P.ROOM_WALK, 'steps', -18., .1), (P.ROOM_BOOK, 'page', -11., .1), (P.ROOM_POP - 1, 'pop_in', -11., .1), (P.ROOM_CLAY, 'hmph', -16., .1), (P.ROOM_CLAY + 7, 'whoosh_in', -16., 0.),
    (P.COIN1, 'coin_in', -9., -.2), (P.COIN2, 'coin_in', -9., 0.), (P.COIN3, 'coin_in', -10., .2), (P.SIGN, 'clack', -15., 0.), (P.SIGN_I, 'vanish', -13., 0.), (P.SIGN_Y, 'pop1', -9., 0.), (P.SIGN_G, 'pop3', -11., .2),
    (P.SIGN_G + 7, 'whoosh_in', -18., .1), (P.PUZZLED, 'boop', -14., 0.), (P.KNEAD, 'rub', -14., 0.), (P.KNEAD + 10, 'rub2', -14., 0.), (P.PIG, 'splat', -4., 0.), (P.FLATTERED + 2, 'oink', -12., .3), (P.CHEER - 1, 'tada', -13., 0.), (P.CHEER + 6, 'claps', -15., -.2),
    (P.SLAM - 10, 'page', -15., .1), (P.SLAM, 'slam', -4., 0.), (P.PIG_LANDS, 'oink', -12., -.1), (P.PUSH, 'roll', -16., 0.),
    (P.BOOK1, 'thump', -11., .1), (P.BOOK2, 'thump', -11., .1), (P.BOOK3, 'thump', -10., .1), (P.PULL, 'slide', -12., 0.), (P.EMPTY + 2, 'flutter', -13., .1), (P.LOOK, 'nope', -14., 0.),
    (P.FLY - 3, 'whoosh_in', -16., 0.), (P.LAMPS - 1, 'lamp_on', -14., -.3), (P.LAMPS + 9, 'lamp_on', -14., .2), (P.TURN, 'pots', -11., 0.), (P.JCOIN, 'coin_in', -6., 0.), (P.JCOIN + 14, 'oink', -15., 0.),
    (P.SNEEZE - 1, 'pop1', -14., 0.), (P.SNEEZE + 14, 'coin_in', -13., 0.), (P.ENTER, 'steps', -15., -.3), (P.THINK, 'gulp', -13., 0.), (P.RAISE, 'swish', -14., -.1), (P.SMASH - 4, 'swish', -10., -.1), (P.SMASH, 'smash', -1., 0.), (P.OTHERS, 'hops', -15., .2), (P.SMASH + 13, 'coins', -8., .1),
    (P.GALLERY - 3, 'whoosh_in', -15., 0.), (P.WHOLE, 'lamp_click', -7., 0.), (P.WHOLE + 4, 'sparkle', -13., 0.), (P.CLOUD, 'pop_in', -13., 0.), (P.MALLET, 'swish', -15., -.1), (P.BEARD - 11, 'unroll', -15., -.1), (P.BEARD, 'softbump', -12., -.1),
    (P.EXPERTS, 'steps', -15., -.2), (P.SELF, 'oink', -15., 0.), (P.POPUP, 'pop_in', -13., 0.), (P.COVER, 'slide', -14., 0.), (P.TOOLS, 'swish', -15., 0.), (P.INSIDE - 5, 'whoosh_in', -15., 0.), (P.INSIDE + 2, 'boop', -14., .1), (P.EYE2, 'squeak', -16., -.1), (P.OUT - 3, 'whoosh_in', -17., 0.),
    (P.UNROLL, 'unroll', -8., 0.), (P.WORD, 'thud', -7., 0.), (P.SHRUG, 'boop', -14., 0.), (P.COIN_UP, 'tiny_ting', -14., -.1), (P.LAMP, 'lamp_click', -8., .2)]
# music steps back further here: (from, to, dB)
MUSIC_DIPS = [(P.ROOM_IN - 1, P.ROOM_IN + 7, -4.), (P.PIG - 3, P.PIG + 7, -5.), (P.SLAM - 2, P.SLAM + 7, -5.), (P.SMASH - 9, P.SMASH + 20, -9.), (P.WHOLE - 2, P.WHOLE + 6, -4.), (P.WORD - 4, P.WORD + 14, -8.)]
VOICE_GAIN_DB = float(os.environ.get("VG", -.10))    # one constant gain for the whole voice, brings the mix to -14 LUFS
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../piggybank/audio/mix.py")).read().split("if __name__")[0]
def cut(a, b, new):
    """replace everything from a up to and including b"""
    global S
    i = S.index(a); j = S.index(b, i) + len(b); S = S[:i] + new + S[j:]
cut("CUES = [", "\n]\n", f"CUES = {CUES!r}\n"); cut("MUSIC_DIPS = [", "]\n", f"MUSIC_DIPS = {MUSIC_DIPS!r}\n"); cut("VOICE_GAIN_DB = ", "\n", f"VOICE_GAIN_DB = {VOICE_GAIN_DB}\n")
cut("END = 1036", "\n", f"END = {P.LAMP}\n")          # the last chord comes with the light, then frame 0 starts the tune again
cut("SECTIONS = [", "\n]\n", f"""SECTIONS = [
    (0, 101, 'vibes', [G, EM, D], [79, 78, 74, 0, 76, 0, 79, 71, 74, 0, 78, 81]),
    (101, 341, 'reed', [G, C, G, D, EM, C, D], [74, 0, 71, 74, 76, 0, 79, 76, 74, 71, 0, 67, 69, 0, 74, 0, 71, 0, 76, 79, 76, 0, 72, 67, 69, 71, 74, 0]),
    (341, {P.FLY}, 'pluck', [EM, AM, B7, EM], [71, 0, 76, 0, 72, 0, 69, 0, 71, 0, 75, 78, 76, 0, 71, 0]),
    ({P.FLY}, {P.SMASH}, 'vibes', [G, D, G, C, G, D], [74, 76, 79, 0, 81, 0, 79, 76, 74, 0, 79, 81, 83, 0, 81, 79, 76, 74, 0, 71, 74, 0, 69, 0]),
    ({P.SMASH}, {P.GALLERY}, 'pluck', [D], [0, 74, 78, 81]),
    ({P.GALLERY}, 870, 'reed', [EM, C, AM, D], [71, 0, 67, 0, 72, 0, 76, 0, 72, 0, 69, 0, 66, 0, 69, 74]),
    (870, END, 'pluck', [EM, B7, EM, AM, D], [76, 0, 79, 78, 75, 0, 71, 0, 76, 79, 76, 0, 72, 0, 0, 69, 74, 0, 78, 81]),
]
""")
S = S.replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../piggybank/audio"))
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
