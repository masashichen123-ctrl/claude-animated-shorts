# sound of the 138-frame demo: reuses the popcorn mixer (voice, tune, effects) with its own cues.   python3 mix_demo.py -> demo_mix.wav
import os, re
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../popcorn/audio/mix.py")).read()
i = S.index("CUES = ["); j = S.index("\n]\n", i) + 3
S = S[:i] + """CUES = [(0, 'popcorn', -9., 0.), (21, 'chomp', -12., 0.), (36, 'popcorn', -12., 0.), (53, 'chomp', -12., 0.), (58, 'whoosh_in', -19., 0.), (81, 'softbump', -9., -.1), (83, 'boop', -13., 0.),
    (104, 'whoosh_in', -17., 0.), (109, 'bigpop', -5., 0.), (111, 'popcorn', -9., .1), (121, 'thud', -8., -.1), (123, 'popcorn', -11., .1), (127, 'sparkle', -14., -.1)]
""" + S[j:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../popcorn/audio"))
g = {"__name__": "mixdemo"}; exec(compile(S, "mix", "exec"), g); v, fx, mus, mix, *_ = g["build"]()
n = 138 * g["SR"] // 30; out = g["fades"](mix[:, :n].copy(), .003, .20); g["write_wav"](os.path.join(H, "demo_mix.wav"), out); print("LUFS", g["integrated"](out), "peak", g["true_peak"](out), n)
