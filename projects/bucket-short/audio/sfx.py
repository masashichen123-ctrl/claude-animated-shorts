# Every sound effect + ambience bed of "The Great Moon Hoax" as a cue list locked to the picture (timeline.py), rendered into one
# stereo SFX stem. Level convention (same as the earlier shorts): each EVENT has a "naive" level (LU relative to the voice
# stem's integrated loudness, measured as the event's max momentary loudness) and is placed SFX_DB = -8 dB under it, plus
# per-cue offsets; ambience BEDS are integrated loudness and not reduced.
# WORD MASKING (the 'car' -> 'cause' lesson): every effect that falls on a spoken word is built dark (low-passed) and low,
# the bright / tonal details (squeaks, bells, clinks, question pop, laughter peals) are moved into the measured narration
# gaps; cues.md lists each event that was moved off its frame.
import numpy as np
from dsp import (SR, ns, tt, rng, dbg, lp, hp, bp, pan, st, place, fades, widen, make_ir, convolve_st,
                 momentary_max, integrated)
import sfx_gen as G
import sfx_emu as E
import sfx_bat as B
import sfx_whale as W
import sfx_pig as P
import sfx_moon as M
import timeline as T

N = ns(T.DUR)
SFX_DB = -8.0                      # chill style: SFX tamed; key hits get their level back via `naive`
fr = T.fr


class Cue:
    def __init__(self, t, name, desc, gen, naive, kind="event", p=0.0, extra=0.0, lpf=None, send=0.1, frame=None):
        self.t, self.name, self.desc, self.gen, self.naive = t, name, desc, gen, naive
        self.kind, self.p, self.extra, self.lpf, self.send = kind, p, extra, lpf, send
        self.applied = naive + (SFX_DB if kind == "event" else 0.0) + extra
        self.measured = None
        self.frame = frame


def ssum(*xs):
    """sum stereo/mono clips of different lengths (zero-padded to the longest)"""
    xs = [st(x) for x in xs]
    n = max(x.shape[1] for x in xs)
    return sum(np.pad(x, ((0, 0), (0, n - x.shape[1]))) for x in xs)


def _bed(dur, fin, fout, parts):
    """parts = list of callables(dur, r) -> stereo or mono; summed, faded"""
    def g(seed):
        r = rng(seed)
        out = np.zeros((2, ns(dur)))
        for fn in parts:
            x = fn(dur, r)
            out += st(x)[:, : out.shape[1]]
        return fades(out, fin, fout), 0.0
    return g


def surf(close=1.0, level=1.0):
    return lambda d, r: W.surf(d, r, close) * level


def wind(level=1.0, bright=700):
    return lambda d, r: W.beach_wind(d, r, level, bright)


def grass(level=1.0):
    return lambda d, r: W.grass_rustle(d, r, level)


def crick(level=1.0, voices=3):
    return lambda d, r: widen(G.crickets(d, r, voices), r, 9, 1.0) * level


def birds(level=1.0, density=0.5, kind="sparrow"):
    return lambda d, r: widen(G.bird_chirps(d, r, density, kind), r, 9, 1.0) * level


def chatter(people=8, level=1.0):
    return lambda d, r: W.crowd(d, r, people, level)


def room(warm=500, level=1.0):
    return lambda d, r: B.room(d, r, warm, level)


def clock(rate=1.0, level=0.15):
    return lambda d, r: B.wall_clock(d, r, rate, level, 0.4)


def park():
    return lambda d, r: W.park_bed(d, r)




# events moved off their SHOTS.md frame (picture frame -> placed time / frame) to keep them out of spoken words
MOVED = [
    ("newsboy shout (clear)", "87-100", "2.05 s (f62), the gap after '1835,'", -30, "voiced kid shout on 'newspaper announced'; a dark far shout stays on 87"),
    ("man-bat pop + squeaks", "177-194", "5.58 s (f167), the gap after 'moon,'", -10, "tonal squeaks on 'including bat'; dark wing flaps stay on the frame"),
    ("bell ding", "326-331", "10.87 s (f326) on the frame, very dark and soft (no gap exists: 'August twenty-fifth' runs 10.86-12.12)", 0, "kept on the frame, 700 Hz-ish, low-passed"),
    ("telescope hoist ratchet (clear)", "451-473", "14.56 s (f437), the gap after 'South Africa'... before 'had built'", -14, "wooden ratchet clicks on 'built a giant'; the dark creak stays on 451"),
    ("eye-wide pop", "534", "17.36 s (f521), the gap before 'And through it'", -13, "tonal bubble on 'through it'"),
    ("man-bat loop-de-loop 'wheee'", "610-622", "21.46 s (f644), the gap after 'man-bats.'", 34, "slide-whistle tone on 'winged humans called man-bats'; a dark whoosh stays on the frame"),
    ("page-pile flick", "755", "25.60 s (f768), the gap before 'But'", 13, "bright paper flick on 'Locke' -> after it"),
    ("coin-bag clink", "896-902", "30.60 s (f918), the gap after 'climbed.'", 22, "metal clinks on 'sales climbed'; the dark bag thump stays on 896"),
    ("teacup clink", "929-949", "32.06 s (f962), the gap after 'Herschel,'", 17, "china ring on 'Unluckily for Herschel'"),
    ("big laugh", "1048-1059", "35.72 s (f1072), the gap after 'funny.'", 20, "voiced laughter on 'whole thing funny'; a dark chuckle bed stays on the frames"),
    ("question-mark 'huh?' pop", "1280", "43.06 s (f1292), the gap after 'true,'", 12, "tonal pop on 'to be true'"),
    ("wink ting after-sparkle", "1500", "50.10 s (f1503), after 'so.'", 3, "extra, in the end gap"),
]


def cues():
    C = []
    R = rng(1835)
    rr = lambda: rng(int(R.integers(1 << 30)))
    add = C.append
    F = lambda t: int(round(t * T.FPS))

    # ------------------------------------------------ ambience beds (integrated loudness vs the voice stem)
    beds = [
        (0.0, 4.25, "amb_street_dawn", "a New York street at dawn: sparrows, a soft breeze, far chatter (shot 1)", [wind(0.4, 600), birds(0.9, 0.55), chatter(7, 0.5)], -38),
        (4.10, 7.65, "amb_moon_rise", "the Moon rises over the rooftops: a hushed breeze, a few far crickets (shot 1)", [wind(0.35, 450), crick(0.25, 2)], -44),
        (7.45, 12.30, "amb_press_room", "the printing-press room: warm room tone (shot 2)", [room(550, 1.0)], -42),
        (12.05, 17.80, "amb_cape_dusk", "the Cape observatory at dusk: breeze, palms, savanna crickets (shot 3)", [wind(0.55, 600), crick(0.5, 2), grass(0.3)], -41),
        (17.55, 22.10, "amb_eyepiece", "the eyepiece view and the lunar landscape: a hushed airy hum (shot 4)", [wind(0.3, 400)], -47),
        (21.90, 25.95, "amb_desk", "the editor's desk: room tone, a slow clock (shot 5)", [room(450, 1.0), clock(0.8, 0.5)], -42),
        (25.75, 29.25, "amb_street_stand", "the newspaper stand: a bright crowd murmur, sparrows (shot 6)", [chatter(10, 0.9), birds(0.6, 0.4), wind(0.4, 700)], -38),
        (29.05, 31.05, "amb_press_room2", "the press room again (shot 7)", [room(550, 1.0)], -43),
        (30.90, 32.60, "amb_herschel_tea", "Herschel at his desk with his tea: room tone, a clock (shot 7)", [room(450, 1.0), clock(1.0, 0.5)], -43),
        (32.45, 34.05, "amb_obs_night", "the mountain observatory at night: a still breeze (shot 7)", [wind(0.5, 500), grass(0.3)], -43),
        (33.85, 36.30, "amb_study", "Herschel's study: room tone, a clock (shot 8)", [room(550, 1.0), clock(1.0, 0.6)], -42),
        (36.05, 40.05, "amb_office", "the newspaper office: room tone, a clock (shot 9)", [room(500, 1.0), clock(0.9, 0.5)], -42),
        (39.90, 43.40, "amb_phone", "the modern phone: a hushed room (shot 10)", [room(380, 0.6)], -46),
        (43.20, 47.05, "amb_street_1835", "the 1835 street: a nodding crowd murmur, a breeze, sparrows (shot 10)", [chatter(9, 0.7), wind(0.4, 600), birds(0.5, 0.3)], -39),
        (46.90, T.DUR, "amb_moon_sky", "the big Moon in a starry sky: a soft breeze, far crickets (shot 10)", [wind(0.4, 500), crick(0.3, 2)], -42),
    ]
    for i, (a, b, name, desc, parts, lvl) in enumerate(beds):
        g = _bed(b - a, 0.35 if a > 0 else 0.4, 0.35 if b < T.DUR - 0.01 else 0.8, parts)
        add(Cue(a, name, desc, (lambda g=g, sd=100 + i: g(sd)), lvl, "bed", send=0.0))

    # ------------------------------------------------ XF air swells
    for f in T.XF:
        add(Cue(fr(f), "xf_air", f"soft air swell through the dissolve @{f}",
                (lambda r=rr(): (G.whoosh(0.7, r, 0.3, 300, 1500, 0.9, 0.2, 0.08), 0.3)), -18, send=0.15, frame=f))

    # ------------------------------------------------ shot 1: the hook (0-227)
    add(Cue(0.05, "newsboy_run", "@0 the newsboy sprints down the cobbles (dark, soft, under '1835,')",
            lambda: (lp(B.running(2.2, rng(1), 1, 3.8, 0.3), 1000, 2), 0.0), -22, lpf=900, frame=0))
    add(Cue(2.0, "newsboy_shout", "@~62 the newsboy's 'Extra!' shout (moved into the gap after '1835,'; picture shouting @87-100)",
            lambda: (M.newsboy(rng(62), 255.0), 0.0), -9, p=-0.3, send=0.08, frame=F(2.0)))
    add(Cue(fr(87), "newsboy_shout_far", "@87 a second, far and dark shout under 'newspaper announced'",
            lambda: (lp(M.newsboy(rng(87), 240.0), 1500, 2), 0.0), -27, lpf=1400, p=0.3, send=0.2, frame=87))
    add(Cue(fr(100), "crowd_spill", "@~100 townsfolk spill out of the doors: a far murmur of voices (dark, under 'announced that life')",
            lambda: (W.crowd(1.6, rng(100), 6, 1.0), 0.0), -30, kind="event", lpf=1200, send=0.15, frame=100))
    add(Cue(fr(122), "moon_rise_swell", "@122 the huge Moon rises over the roofs: a soft airy swell (dark, under 'life had been')",
            lambda: (M.magic_swell(1.4, rng(122), 3), 0.0), -22, lpf=1500, send=0.2, frame=122))
    add(Cue(5.58, "man_bat_pop", "the little man-bat pops over the Moon's rim and waves (moved 10 f early into the gap after 'moon,'; picture @177)",
            lambda: (M.man_bat_wave(rng(167)), 0.0), -7, p=0.2, send=0.2, frame=F(5.58)))
    add(Cue(fr(180), "man_bat_flaps", "@180 a couple of dark wing flaps as it waves (under 'bat')",
            lambda: (B.flaps(0.5, rng(180), 11.0, 1.2), 0.0), -26, lpf=900, p=0.2, frame=180))
    add(Cue(fr(T.FLASH), "flash_swell", "reverse air swell into the white FLASH @224 (peaks on the frame, in the gap)",
            lambda: (G.whoosh(0.5, rng(224), 0.42, 500, 3500, 0.9, 0.04, 0.3), 0.42), -9, frame=T.FLASH))
    add(Cue(fr(T.FLASH) + 0.02, "flash_pff", "on the flash: a soft muffled 'pfoomf' (sub + dark air), not a bang",
            lambda: (np.pad(B.kick_thump(rng(225), 1.0), (0, ns(0.2))) + lp(B.poof(rng(226)), 900, 2) * 0.5, 0.0), -7, frame=T.FLASH))

    # ------------------------------------------------ shot 2: the press room (227-365)
    add(Cue(fr(230), "press_roll", "@230-286 the press rolls: heavy chug + dark clack, speeding up, a rolling whirr (low-passed, under 'The paper was The Sun. It ran six')",
            lambda: (M.press_roll(1.95, rng(230)), 0.0), -15, lpf=650, send=0.08, frame=230))
    add(Cue(fr(245), "sun_stamp", "@245-251 the sun-face masthead is stamped on: a dark round thud (nothing above ~420 Hz, under 'The Sun')",
            lambda: (P.stamp_thud(rng(245)), 0.0), -9, lpf=420, send=0.08, frame=245))
    for k in range(6):
        tm = fr(271) + k * 0.1
        add(Cue(tm, "paper_flap", f"@{271 + 3 * k} sheet {k + 1} of 6 flaps off the press (dark and low, under 'ran six articles')",
                (lambda r=rr(): (M.paper_flap(r, 1.0), 0.0)), -26, lpf=1100, p=[-0.4, 0.3, -0.2, 0.4, -0.1, 0.2][k], frame=F(tm)))
    add(Cue(9.62, "paper_stack", "@286 the stack settles (dark flump)",
            lambda: (M.paper_pile(rng(286), 1.0), 0.0), -21, lpf=450, frame=F(9.62)))
    add(Cue(fr(301), "calendar_leaf", "@301 a calendar leaf flips (dark and low, under 'starting')",
            lambda: (P.leaf_flip(rng(301), 1.0), 0.0), -26, lpf=1300, p=0.2, frame=301))
    add(Cue(fr(326), "bell_ding", "@326-331 the bell dings (very dark and soft, on the frame, over 'August'; no gap exists around it)",
            lambda: (lp(M.bell(rng(326), 620.0, 1.6), 1400, 2), 0.0), -22, lpf=1400, p=0.1, send=0.2, frame=326))

    # ------------------------------------------------ shot 3: the Cape observatory (365-530)
    add(Cue(fr(412), "coat_swish", "@412-423 Herschel strides out proudly: a coat swish and a cane tap (dark, under 'Sir John')",
            lambda: (P.flap_cloth(rng(412), 0.5, 2), 0.0), -27, lpf=900, p=-0.2, frame=412))
    add(Cue(14.56, "hoist_ratchet", "@437-451 the winch ratchets as the hoist begins (moved 14 f early into the gap before 'had built')",
            lambda: (M.ratchet(0.32, rng(437), 16, 9), 0.0), -10, p=-0.3, send=0.1, frame=F(14.56)))
    add(Cue(fr(451), "telescope_hoist", "@451-473 workers hoist the giant telescope: rope + pulley creaks and timber thumps (dark, under 'built a giant')",
            lambda: (M.hoist(1.4, rng(451)), 0.0), -17, lpf=650, p=0.0, send=0.1, frame=451))
    add(Cue(fr(496), "scope_pan", "@496-503 the camera pans along the telescope to the Moon: a long soft whoosh (dark, under 'South Africa')",
            lambda: (G.whoosh(1.0, rng(496), 0.5, 250, 1500, 0.9, 0.35, 0.1), 0.5), -23, lpf=600, send=0.1, frame=496))

    # ------------------------------------------------ shot 4: the eyepiece view (530-660)
    add(Cue(17.36, "eye_pop", "@534 Herschel's eye goes wide: a tiny round pop (moved 13 f early into the gap before 'And through it')",
            lambda: (W.bloop(rng(521)), 0.0), -11, p=0.0, send=0.15, frame=F(17.36)))
    add(Cue(fr(547), "eyepiece_swell", "@547 CUT to the round eyepiece view: a hushed airy swell with soft glass glints (dark, under 'it he had seen')",
            lambda: (M.magic_swell(1.5, rng(547), 5), 0.0), -24, lpf=1700, send=0.25, frame=547))
    add(Cue(fr(562), "unicorn_munch", "@562-585 the unicorn grazes on the crater: soft crunchy chews (dark, under 'unicorns')",
            lambda: (M.munch(rng(562), 0.9), 0.0), -23, lpf=700, p=0.2, frame=562))
    add(Cue(fr(594), "man_bat_flock", "@594-622 a flock of man-bats flaps across the sky (dark leathery flaps, under 'winged humans called man')",
            lambda: (B.flutter(1.0, rng(594), 5, 0.9, 11.0, 0.0), 0.0), -21, lpf=900, send=0.12, frame=594))
    add(Cue(fr(612), "loop_whoosh", "@612 one man-bat does a loop-de-loop: a dark soft whoosh (the 'wheee' itself is moved)",
            lambda: (G.whoosh(0.6, rng(612), 0.5, 250, 1400, 0.9, 0.3, 0.1), 0.5), -25, lpf=600, p=0.3, frame=612))
    add(Cue(21.46, "loop_whee", "the man-bat's 'wheee' loop-de-loop (moved +34 f into the gap after 'man-bats.')",
            lambda: (M.loop_whee(rng(644)), 0.0), -10, p=0.35, send=0.08, frame=F(21.46)))

    # ------------------------------------------------ shot 5: the editor's desk (660-776)
    add(Cue(fr(666), "quill_scribble", "@666-683 Locke scribbles furiously: a steel-nib scratch in strokes (dark, under 'word was made up')",
            lambda: (E.pen_scratch(0.62, rng(666), 7.0), 0.0), -22, lpf=2600, p=-0.2, frame=666))
    add(Cue(fr(683), "thought_bubble", "@683 the wild thought bubble of unicorns and man-bats pops up: a round 'bloop' (dark, under 'up by a')",
            lambda: (W.bloop(rng(683)), 0.0), -22, lpf=1100, p=0.25, send=0.12, frame=683))
    add(Cue(fr(700), "quill_flourish", "@700-704 the quill dips with a flourish (dark, under 'Sun writer')",
            lambda: (E.pen_flourish(rng(700), 0.4), 0.0), -22, lpf=2800, p=0.0, frame=700))
    add(Cue(fr(730), "ink_splat", "@730 ink splatters across the page: a dark wet 'splut' (under 'Richard')",
            lambda: (W.splat(rng(730), 0.8, 800), 0.0), -17, lpf=800, p=-0.1, frame=730))
    add(Cue(24.90, "ink_splat2", "@747 a second ink splash (dark, under 'Adams')",
            lambda: (W.splat(rng(747), 0.5, 700), 0.0), -21, lpf=700, p=0.3, frame=F(24.9)))
    add(Cue(24.60, "page_pile", "@740 pages pile up around him: a dark paper flump (under 'Richard Adams')",
            lambda: (M.paper_pile(rng(740), 1.0), 0.0), -22, lpf=500, p=-0.3, frame=F(24.6)))
    add(Cue(25.60, "page_flick", "@765 the last pages flutter down (moved 13 f late into the gap before 'But')",
            lambda: (P.leaf_flurry(0.24, rng(765), 4), 0.0), -10, p=0.0, send=0.1, frame=F(25.6)))

    # ------------------------------------------------ shot 6: the newspaper stand (776-874)
    add(Cue(fr(785), "crowd_gasp", "@785-793 the crowd gasps (a wide breathy intake, dark, under 'readers')",
            lambda: (M.crowd_gasp(rng(785), 6), 0.0), -20, lpf=1500, send=0.15, frame=785))
    for k, tm in enumerate([fr(793), fr(793) + 0.13, fr(793) + 0.27]):
        add(Cue(tm, "heart_pip", f"@793 floating heart {k + 1}/3 pops up (dark round pip, under 'loved')",
                (lambda r=rr(): (M.pip(r), 0.0)), -27, lpf=900, p=[-0.5, 0.0, 0.5][k], frame=F(tm)))
    add(Cue(fr(821), "fan_flutter", "@821-837 a woman fans herself (dark paper-fan flutters, under 'many of them')",
            lambda: (M.fan_flutter(rng(821), 0.7), 0.0), -26, lpf=1300, p=-0.4, frame=821))
    add(Cue(fr(837), "hat_tip", "@837 a man tips his top hat to the Moon (a dark felt brush, under 'believed')",
            lambda: (M.hat_doff(rng(837)), 0.0), -27, lpf=800, p=0.4, frame=837))

    # ------------------------------------------------ shot 7: sales, Herschel's tea, the empty Moon (874-1017)
    for k, tm in enumerate([29.18, 29.36, 29.54, 29.72]):
        add(Cue(tm, "stack_grow", f"@{F(tm)} the stack of papers grows ({k + 1}/4; dark rising flumps, under 'Luckily, the newspaper's')",
                (lambda r=rr(), k=k: (M.paper_pile(r, 0.8 + 0.1 * k), 0.0)), -25 + k, lpf=450, p=[-0.2, 0.2, -0.1, 0.1][k], frame=F(tm)))
    add(Cue(fr(874), "stack_rise", "@874-896 the stack climbs past the ceiling: a soft rising whoosh (dark, under 'Luckily, the newspaper's sails')",
            lambda: (G.whoosh(0.9, rng(874), 0.7, 200, 1200, 0.9, 0.2, 0.1), 0.7), -24, lpf=550, frame=874))
    add(Cue(fr(896), "coin_bag_thud", "@896-902 the coin-bag crown lands on top: a dark soft thud (under 'sails')",
            lambda: (W.sand_thud(rng(896), 0.7), 0.0), -19, lpf=450, p=0.0, frame=896))
    add(Cue(30.60, "coin_clink", "@896-902 the coin bag's clinks and ring (moved 22 f into the gap after 'climbed.')",
            lambda: (M.coin_clink(rng(918)), 0.0), -9, p=0.15, send=0.2, frame=F(30.60)))
    add(Cue(32.06, "teacup_clink", "@~940 Herschel sets down his teacup (moved into the gap after 'Herschel,')",
            lambda: (M.cup_clink(rng(962)), 0.0), -13, p=-0.3, send=0.15, frame=F(32.06)))
    add(Cue(fr(949), "paper_rustle_h", "@949 Herschel's paper rustles as his eyebrows shoot up (dark, under 'Herschel')",
            lambda: (P.leaf_flurry(0.25, rng(949), 3), 0.0), -26, lpf=1100, p=-0.2, frame=949))
    add(Cue(32.55, "cricket", "@975-990 a lone cricket chirps at the empty Moon (soft, high; under 'never seen')",
            lambda: (widen(G.crickets(0.9, rng(975), 1), rng(976), 8, 1.0), 0.0), -22, kind="event", frame=F(32.55), send=0.0))
    add(Cue(fr(990), "shrug_cloth", "@990 Herschel shrugs: a soft coat swish (dark, under 'any of it')",
            lambda: (P.flap_cloth(rng(990), 0.4, 2), 0.0), -27, lpf=900, frame=990))

    # ------------------------------------------------ shot 8: the study (1017-1085)
    add(Cue(fr(1031), "chuckle", "@1031 Herschel starts to chuckle: soft 'heh heh' (dark, low, under 'found the')",
            lambda: (M.laugh(0.7, rng(1031), 120.0, 4.5, 0.6), 0.0), -22, lpf=1500, p=-0.1, send=0.15, frame=1031))
    add(Cue(fr(1048), "belly_laugh", "@1048-1059 he laughs out loud, holding his belly (dark, low, under 'whole thing funny')",
            lambda: (M.belly_laugh(0.95, rng(1048), 118.0), 0.0), -24, lpf=1400, p=0.0, send=0.15, frame=1048))
    add(Cue(35.72, "big_laugh", "@1048-1059 the big laugh's last peals (moved 20 f into the gap after 'funny.')",
            lambda: (M.laugh(0.38, rng(1072), 125.0, 6.0, 1.0), 0.0), -12, p=0.0, send=0.2, frame=F(35.72)))

    # ------------------------------------------------ shot 9: the confession (1085-1198)
    add(Cue(fr(1085), "calendar_leaf2", "@1085 a calendar leaf flips (dark and low, under 'Years')",
            lambda: (P.leaf_flip(rng(1085), 1.0), 0.0), -26, lpf=1200, p=0.1, frame=1085))
    add(Cue(fr(1144), "invent_stamp", "@1144 the big rubber stamp of the invention pictogram: a dark round THUD (nothing above ~420 Hz, under 'invented')",
            lambda: (fades(P.stamp_thud(rng(1144))[: ns(0.4)], 0.0, 0.18), 0.0), -6, lpf=300, send=0.1, frame=1144))
    add(Cue(fr(1163), "bubble_pop2", "@1163 the thought bubble of unicorns and man-bats pops (dark, under 'entire')",
            lambda: (W.bloop(rng(1163)), 0.0), -26, lpf=900, p=0.2, send=0.12, frame=1163))
    add(Cue(39.55, "bridge_pip", "@1186 a tiny 'bwip' in the gap before 'So the next time' (transition to the phone)",
            lambda: (W.bloop(rng(1186)), 0.0), -12, p=0.0, send=0.2, frame=F(39.55)))

    # ------------------------------------------------ shot 10: the phone, the 1835 street, the Moon (1198-1530)
    add(Cue(fr(1213), "phone_scroll", "@1213-1261 a thumb scrolls a feed of pictograms: soft blips and swipes (dark, low, under 'something online sounds too wild')",
            lambda: (M.phone_scroll(1.6, rng(1213)), 0.0), -26, lpf=1800, p=0.0, frame=1213))
    add(Cue(43.06, "question_pop", "@1280 the giant question mark: a rising 'huh?' + bubble (moved 12 f into the gap after 'true,')",
            lambda: (fades(P.question_pop(rng(1292))[: ns(0.25)], 0.0, 0.05), 0.0), -6, p=0.0, send=0.08, frame=F(43.06)))
    for k, tm in enumerate([fr(1324), fr(1349), fr(1374)]):
        add(Cue(tm, "hat_raise", f"@{F(tm)} hats are raised to the Moon ({k + 1}/3; dark felt brush, under '1835, people believed')",
                (lambda r=rr(): (M.hat_doff(r), 0.0)), -27, lpf=800, p=[-0.4, 0.3, 0.0][k], frame=F(tm)))
    add(Cue(fr(1413) - 0.1, "moon_fills_swell", "@1413-1440 the big Moon fills the sky: a soft airy swell with glints (dark, under 'bat people on the moon')",
            lambda: (M.magic_swell(1.6, rng(1413), 4), 0.0), -24, lpf=1600, send=0.25, frame=1413))
    add(Cue(fr(1437), "man_bat_rim", "@1437 a lone man-bat pops over the rim waving (dark, soft, under 'moon')",
            lambda: (lp(M.man_bat_wave(rng(1437)), 1400, 2), 0.0), -25, lpf=1400, p=0.2, frame=1437))
    add(Cue(fr(1468), "paper_float", "@1468-1488 the newspaper floats up toward the Moon (dark soft flutters, under 'newspaper said so')",
            lambda: (M.paper_float(rng(1468), 1.1), 0.0), -26, lpf=1000, p=0.1, frame=1468))
    add(Cue(fr(1490), "catch_flip", "@1490 the man-bat catches the paper and flips it open (a dark leaf flip)",
            lambda: (P.leaf_flip(rng(1490), 1.0), 0.0), -26, lpf=1000, p=0.2, frame=1490))
    add(Cue(fr(1500), "wink_ting", "@1500 the man-bat gives a thumbs-up and winks at the camera: a small, very high 'ting' (E8 over a soft E7)",
            lambda: (W.wink_ting(rng(1500)), 0.0), -3, p=0.3, send=0.25, frame=1500))
    add(Cue(50.10, "wink_sparkle", "a tiny trail of moon-bells after the wink (gap after 'so.')",
            lambda: (M.rainbow_sparkle(rng(1503), 4), 0.0), -14, p=-0.2, send=0.3, frame=F(50.10)))
    return C



# ================================================================ render
def render(v_ref, on_event=None):
    """v_ref = integrated loudness of the voice stem (stereo). Returns (stereo stem, cue list with measured levels)."""
    C = cues()
    out = np.zeros((2, N))
    send = np.zeros(N)
    for c in C:
        x, anchor = c.gen()
        x = np.asarray(x, float)
        x = pan(x, c.p) if x.ndim == 1 else x
        x = fades(x, 0.0005, 0.01)              # never start or stop on a non-zero sample
        if c.lpf:
            x = lp(x, c.lpf, 2)
        tgt = v_ref + c.applied
        cur = momentary_max(x) if c.kind == "event" else integrated(x)
        if np.isfinite(cur):
            x = x * dbg(tgt - cur)
        c.measured = momentary_max(x) - v_ref if c.kind == "event" else integrated(x) - v_ref
        t0 = c.t - anchor
        place(out, x, t0)
        if on_event:
            on_event(c, x, t0)
        if c.send > 0:
            G._place_mono(send, c.send * x.mean(0), t0)
    outback = make_ir(1.2, 77, pre=0.015, hf=1.8, early=[(0.09, 0.3, -0.5), (0.17, 0.2, 0.6)])
    out += 0.45 * convolve_st(send, outback)
    out = hp(out, 28, 2)
    end = ns(T.DUR - 0.15)
    out[:, end:] *= np.linspace(1, 0, N - end)[None, :] ** 2
    return out, C
