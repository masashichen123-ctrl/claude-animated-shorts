# Every sound effect + ambience bed of "Project Pigeon" as a cue list locked to the picture (timeline.py), rendered into
# one stereo SFX stem. Level convention (same as the whale / emu / bat shorts): each EVENT has a "naive" level (LU
# relative to the voice stem's integrated loudness, measured as the event's max momentary loudness) and is placed
# SFX_DB = -8 dB under it, plus per-cue offsets; ambience BEDS are integrated loudness and not reduced.
# WORD MASKING RULE ('car' once became 'cause'): an SFX on a spoken word stays >= 12 dB under the voice in 300-5000 Hz,
# is dark (low-passed), or moves into the gap. Pigeon coos, flaps, feathers, pecks and taps are built soft + dark and
# sit very low under the words; the bright details (pings, the cha-ching, clinks, the wink) are placed in gaps or
# above the speech band. Events that had to move off their SHOTS.md frame are listed in cues.md.
import numpy as np
from dsp import (SR, ns, tt, rng, dbg, lp, hp, bp, pan, st, place, fades, widen, make_ir, convolve_st,
                 momentary_max, integrated)
import sfx_gen as G
import sfx_emu as E
import sfx_bat as B
import sfx_whale as W
import sfx_pigeon as P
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


lab = lambda lv=1.0: (lambda d, r: P.lab_room(d, r, lv))
loft = lambda: (lambda d, r: P.loft_air(d, r))
crt = lambda lv=1.0: (lambda d, r: P.crt_hum(d, r, lv))
sky = lambda: (lambda d, r: lp(G.breeze(d, r, 0.9, 0.2, 800), 1600, 1))
radar = lambda: (lambda d, r: P.radar_sweep(d, r))
office_hum = lambda lv=1.0: (lambda d, r: P.modern_hum(d, r, lv))
keys = lambda: (lambda d, r: P.keyboard(d, r, 2.5, 1.0))
tubes = lambda: (lambda d, r: P.tubes_warm(d, r))
window = lambda: (lambda d, r: P.window_air(d, r))
clock = lambda: (lambda d, r: B.wall_clock(d, r, 1.0, 0.05, -0.5))


def cues():
    C = []
    R = rng(1943)
    rr = lambda: rng(int(R.integers(1 << 30)))
    add = C.append

    # ------------------------------------------------ ambience beds (integrated loudness vs the voice stem)
    beds = [
        (0.0, 5.62, "amb_lab_hook", "1940s lab, warm room tone + mains hum + a faint wall clock (shot 1)", [lab(1.0)], -41),
        (5.52, 9.62, "amb_lab_board", "the lab at the chalkboard (shot 2)", [lab(1.0)], -41),
        (9.52, 12.12, "amb_lab_box", "the lab bench, the training box (shot 3)", [lab(1.0)], -41),
        (12.02, 16.82, "amb_nose", "inside the nose cone: close room tone (shot 4)", [lab(0.9)], -41),
        (13.4, 20.1, "amb_crt_hum", "three CRT screens glowing: a soft mains hum that swells in from @406 (shots 4-5)", [crt(1.0)], -43),
        (16.72, 20.1, "amb_screen_pov", "close on a screen: a quiet room, the scrolling landscape (shot 5)", [lab(0.6)], -45),
        (19.95, 21.9, "amb_sky", "a bright sky: a gentle high-altitude breeze (shot 5 sky, @600)", [sky()], -40),
        (21.72, 26.82, "amb_lab_rule", "the lab: mistakes and the rule (shot 6)", [lab(1.0)], -41),
        (26.72, 28.6, "amb_lab_vote", "the lab bench, the ballot box (shot 7)", [lab(1.0)], -41),
        (28.5, 31.5, "amb_office", "a funding office: still room tone, a desk clock (shot 8)", [lab(0.8), clock()], -41),
        (31.4, 33.2, "amb_loft", "a cosy pigeon loft at golden hour: warm tone, a breeze, far soft coos (shot 9)", [loft()], -39),
        (33.12, 35.6, "amb_blueprint", "the lab after the stamp: a hush (shot 9b)", [lab(0.8)], -43),
        (35.5, 39.6, "amb_radar_room", "a dim army radar room: a low motor hum + the slow rotating sweep (shot 10)", [radar(), lab(0.5)], -39),
        (39.45, 45.9, "amb_navy", "1948 Navy office: quiet room tone, a wall clock (shot 11)", [lab(0.9), clock()], -41),
        (45.8, 49.2, "amb_orcon", "the project drawer and the calendar (shot 12a)", [lab(0.8)], -43),
        (49.0, 52.45, "amb_tubes", "1950s electronics lab: transformer hum, tubes warming up (shot 12b)", [tubes()], -37),
        (52.3, 55.0, "amb_modern_office", "a modern office: air handling + a faint fluorescent hum + far keyboards (shot 13a)", [office_hum(1.0), keys()], -39),
        (54.9, T.DUR, "amb_ledge", "the window ledge, high above the street: a breeze, far traffic, a tiny bird (shot 13b)", [window()], -39),
    ]
    for i, (a, b, name, desc, parts, lvl) in enumerate(beds):
        fo = 0.12 if b < T.DUR - 0.01 else 0.8
        g = _bed(b - a, 0.08 if a > 0 else 0.4, fo, parts)
        add(Cue(a, name, desc, (lambda g=g, sd=200 + i: g(sd)), lvl, "bed", send=0.0))

    # ------------------------------------------------ XF air swells
    for f in T.XF:
        add(Cue(fr(f) - 0.2, "xf_air", f"soft air swell through the dissolve @{f}",
                (lambda r=rr(): (G.whoosh(0.7, r, 0.3, 300, 1500, 0.9, 0.2, 0.08), 0.3)), -19, send=0.15, frame=f))

    # ------------------------------------------------ shot 1: the hook
    add(Cue(fr(T.HATCH), "hatch_creak", "@121 the nose-cone hatch swings open: a metallic hinge creak + latch (dark, quiet under 'put pigeons')",
            lambda: (P.hatch_creak(rng(121), 0.75), 0.0), -15, p=-0.1, lpf=1200, send=0.1, frame=T.HATCH))
    for k, f in enumerate(T.PEEKS):
        add(Cue(fr(f), "pigeon_coo", f"@{f} pigeon {k + 1} peeks out of the hatch: a soft coo (quiet, dark)",
                (lambda r=rr(), k=k: (P.coo(r, [420, 470, 395][k], 0.5), 0.0)), [-17, -17, -21][k], p=[-0.35, 0.0, 0.35][k], lpf=1000, send=0.2, frame=f))
        add(Cue(fr(f) - 0.04, "pigeon_flap", f"@{f} ...and a tiny wing flap",
                (lambda r=rr(): (P.flap(0.22, r, 12.0, 1.0), 0.0)), -20, p=[-0.35, 0.0, 0.35][k], lpf=1100, send=0.1, frame=f))
    add(Cue(fr(T.FLASH), "flash_swell", "reverse air swell into the white FLASH @166 (peaks on the frame, in the gap)",
            lambda: (G.whoosh(0.27, rng(166), 0.2, 500, 3500, 0.9, 0.03, 0.3), 0.2), -10, frame=T.FLASH))
    add(Cue(fr(T.FLASH), "flash_plink", "@166 on the flash: a glassy 'plink' of the idea light + a soft poof",
            lambda: (ssum(B.bulb_plink(rng(167)), lp(B.poof(rng(168), 0.6), 800, 2) * 0.4), 0.0), -9, p=0.1, send=0.25, frame=T.FLASH))

    # ------------------------------------------------ shot 2: chalkboard
    add(Cue(fr(184), "chalk_scribble", "@184 Skinner chalks the plan on the board: soft gritty strokes (dark, under 'psychologist was B')",
            lambda: (P.chalk_scribble(0.75, rng(184), 5), 0.0), -21, p=-0.2, lpf=2500, frame=184))
    for k, (f, nv) in enumerate([(208, -23), (236, -12)]):
        add(Cue(fr(f), "chalk_tap", f"@{f} chalk taps the board ({k + 1}/3)", (lambda r=rr(): (P.chalk_tap(r), 0.0)), nv, p=-0.1, lpf=2800, frame=f))
    add(Cue(fr(250), "chalk_pictogram", "@250-265 the pictogram plan (pigeon, arrow, missile, bullseye): strokes",
            lambda: (P.chalk_scribble(0.55, rng(250), 4), 0.0), -22, p=-0.15, lpf=2500, frame=250))
    for k, (f, nv) in enumerate([(265, -22), (276, -11)]):
        add(Cue(fr(f), "chalk_tap", f"@{f} the last chalk taps (bullseye / the beam, the 2nd in the gap after 'simple.')", (lambda r=rr(): (P.chalk_tap(r, 1.1), 0.0)), nv, p=-0.1, lpf=2800, frame=f))

    # ------------------------------------------------ shot 3: the training box
    for k, f in enumerate(T.PECKS):
        add(Cue(fr(f), "peck_tap", f"@{f} the pigeon pecks the lit screen: a tiny glassy 'tk'", (lambda r=rr(): (P.peck_tap(r), 0.0)), -22, p=-0.3, lpf=2500, frame=f))
        fp = f + 3 if k == 0 else f
        add(Cue(fr(fp) + 0.02, "pellet_ping", f"@{fp} a food pellet drops into the steel tray: 'ping'", (lambda r=rr(): (P.pellet_ping(r), 0.0)), -20, p=0.25, lpf=3000, send=0.2, frame=fp))
        if k < 2:
            add(Cue(fr(f) + 0.22, "gobble", f"the pigeon gobbles pellet {k + 1}", (lambda r=rr(): (P.gobble(r, 3), 0.0)), -26, p=-0.2, lpf=2500, frame=f + 7))
    add(Cue(fr(351), "gobble", "the last pellet gobbled (gap after 'target.')", (lambda r=rr(): (P.gobble(r, 4), 0.0)), -15, p=-0.2, lpf=3000, frame=351))

    # ------------------------------------------------ shot 4: screens glow, pigeons hop in
    for k, f in enumerate([406, 416, 426]):
        add(Cue(fr(f), "crt_on", f"@{f} CRT screen {k + 1} glows on: a soft low thunk + a rising hum", (lambda r=rr(): (P.crt_on(r), 0.0)),
                -13, p=[-0.4, 0.0, 0.4][k], lpf=700, send=0.1, frame=f))
    for k, f in enumerate(T.HOPS):
        add(Cue(fr(f), "hop_in", f"@{f} pigeon {k + 1} hops into its seat: feathery flutter + little harness clicks (dark)",
                (lambda r=rr(): (P.hop_in(r), 0.0)), -17, p=[-0.45, 0.0, 0.45][k], lpf=2000, send=0.12, frame=f))

    # ------------------------------------------------ shot 5: the ding, the sky, the servo
    add(Cue(fr(T.DING), "peck_ding", "@571 a pigeon pecks the target: a small 'ding' (G6)", lambda: (P.ding(rng(571)), 0.0), -19, p=0.1, lpf=2600, send=0.25, frame=T.DING))
    add(Cue(fr(600) - 0.1, "sky_whoosh", "@600 the cut to the bright sky: a gentle whoosh of air", lambda: (P.sky_whoosh(1.6, rng(600)), 0.1), -16, p=0.1, lpf=1500, send=0.2, frame=600))
    add(Cue(fr(T.STEER[0]), "servo_steer", "@607-632 a soft servo whirr as the missile banks toward the target (pitch rises, then eases)",
            lambda: (P.servo(0.95, rng(607), [(0, 170), (0.12, 250), (0.45, 340), (0.7, 300), (0.95, 200)]), 0.0), -22, p=0.15, lpf=1300, send=0.1, frame=T.STEER[0]))

    # ------------------------------------------------ shot 6: mistakes, the rule, 'aye'
    add(Cue(fr(T.WRONG), "cloud_peck", "@676 a pigeon pecks a cloud: a silly little 'pff-tk'", lambda: (P.cloud_peck(rng(676)), 0.0), -18, p=-0.3, lpf=1500, frame=T.WRONG))
    add(Cue(fr(684), "worm_peck", "@684 another pecks a worm: 'tk-tk' + a squeaky slurp", lambda: (P.worm_peck(rng(684)), 0.0), -18, p=0.3, lpf=2000, frame=684))
    add(Cue(fr(T.SLAP), "face_palm", "@690 Skinner face-palms: a soft dark slap (gap after 'mistakes,')", lambda: (W.face_palm(rng(690)), 0.0), -9, p=0.0, send=0.1, frame=T.SLAP))
    add(Cue(fr(735), "chalk_scribble", "@735 (moved from @728, which is under 'rule.') Skinner writes the rule on the board (2 of 3 checkmarks): chalk strokes in the gap after 'rule.'",
            lambda: (P.chalk_scribble(0.4, rng(728), 3), 0.0), -17, p=-0.2, lpf=2500, frame=735))
    add(Cue(fr(745), "chalk_tap", "the chalk taps the last checkmark (gap after 'rule.')", lambda: (P.chalk_tap(rng(737)), 0.0), -12, p=-0.1, lpf=2800, frame=745))
    for k, f in enumerate([748, 756]):
        add(Cue(fr(f), "wing_aye", f"@{f} pigeon {k + 1} raises a wing 'aye': a quick flap (dark)", (lambda r=rr(): (P.wing_aye(r), 0.0)), -17, p=[-0.45, 0.0][k], lpf=1300, frame=f))
    add(Cue(fr(770), "head_tilt", "@770 the third pigeon tilts its head: a tiny feather rustle", lambda: (P.feather_rustle(rng(770), 0.3), 0.0), -20, p=0.45, lpf=1500, frame=770))
    add(Cue(fr(782), "wing_aye", "@782 the third shrugs and joins: a wing flap 'aye'", lambda: (P.wing_aye(rng(782)), 0.0), -20, p=0.45, lpf=1000, frame=782))

    # ------------------------------------------------ shot 7: the vote
    for k, f in enumerate([818, 826, 836]):
        add(Cue(fr(f), "ballot_slip", f"@{f} a pigeon drops a ballot slip into the box: paper flutter + a wooden 'tk' ({k + 1}/3)",
                (lambda r=rr(), k=k: (P.ballot_drop(r, [0.2, 0.2, 0.1][k]), 0.0)), -21, p=[-0.4, 0.0, 0.4][k], lpf=2200, frame=f))
    add(Cue(fr(T.BALLOT[0]) + 0.05, "servo_swerve", "@818-850 the toy missile swerves left and right in time with the votes: servo whirr",
            lambda: (P.servo(1.05, rng(819), [(0, 220), (0.15, 340), (0.3, 230), (0.5, 340), (0.65, 230), (0.85, 330), (1.05, 200)]), 0.0), -21, p=0.2, lpf=1200, frame=T.BALLOT[0]))
    add(Cue(fr(844), "green_blip", "@844 the green light blips (gap after 'vote.')", lambda: (P.blip(rng(844)), 0.0), -14, p=0.3, send=0.15, frame=844))

    # ------------------------------------------------ shot 8: the money
    add(Cue(fr(T.CASH[0]), "cash_slide", "@866 a thick wad of cash and a cheque slid across the desk (soft, dark)", lambda: (P.cash_slide(rng(866), 0.6), 0.0), -17, p=-0.2, lpf=1600, frame=T.CASH[0]))
    add(Cue(fr(T.CASH[1]), "coin_sparkle", "@890 gold coin sparkle (very high, above the speech band)", lambda: (P.coin_sparkle(rng(890), 0.8), 0.0), -20, p=0.3, send=0.3, frame=T.CASH[1]))
    add(Cue(fr(T.CHING), "cha_ching", "@934 the cash-register 'cha-ching' (moved from @890, under 'twenty-five thousand', into the gap after 'start.', 31.13 s)", lambda: (P.cha_ching(rng(931)), 0.0), -11, p=0.1, send=0.2, frame=T.CHING))

    # ------------------------------------------------ shot 9: loft, cancel stamp, calendar
    add(Cue(fr(T.LOFT[0]), "loft_flutter", "@959-984 the three pigeons flutter in happy circles: soft wingbeats panning + a coo (dark)",
            lambda: (P.loft_flutter(rng(959), 1.1), 0.0), -17, lpf=1300, send=0.2, frame=T.LOFT[0]))
    add(Cue(fr(T.STAMP), "cancel_stamp", "@1002 the red CANCEL stamp slams down on the blueprint: a dark low thud", lambda: (P.cancel_stamp(rng(1002)), 0.0), -8, p=0.0, lpf=600, send=0.08, frame=T.STAMP))
    add(Cue(fr(T.PAGE), "page_flip", "@1021 a calendar page flips (dark, under '1944')", lambda: (P.page_flip(rng(1021), 1), 0.0), -17, p=0.2, lpf=1800, frame=T.PAGE))
    add(Cue(fr(1048), "page_flip2", "@1048 the page settles: a second flip (gap after '1944.')", lambda: (P.page_flip(rng(1048), 2), 0.0), -14, p=0.2, lpf=3000, frame=1048))

    # ------------------------------------------------ shot 10: the radar room
    for k, f in enumerate([1111, 1123, 1135]):
        add(Cue(fr(f), "radar_ping", f"@{f} the radar sweep pings ({k + 1}/3, soft, under 'military trusted radar')", (lambda r=rr(), f=[1040, 1040, 1040][k]: (P.radar_ping(r, f), 0.0)), -20, p=0.1, lpf=1800, send=0.3, frame=f))
    add(Cue(fr(T.SALUTE), "salute", "@1172 the officer salutes the radar like a hero: heel clicks + a hand swish (gap after 'birds.')", lambda: (E.salute(rng(1172)), 0.0), -17, p=-0.2, frame=T.SALUTE))

    # ------------------------------------------------ shot 11: the Navy office
    add(Cue(fr(T.FOLDER), "folder_open", "@1237 the Navy officer opens a thick folder with an eagle crest (dark)", lambda: (P.folder_open(rng(1237)), 0.0), -15, p=0.0, lpf=1000, frame=T.FOLDER))
    add(Cue(fr(1286), "ink_pad", "@1286 the stamp meets the ink pad: a soft squish", lambda: (lp(B.poof(rng(1286), 0.4), 700, 2) * 0.6, 0.0), -22, p=0.1, lpf=900, frame=1286))
    add(Cue(fr(T.EMBLEM[1]), "emblem_stamp", "@1337 the solemn eagle emblem stamped: a firm, low thud (with the low horn in the score)", lambda: (P.ink_stamp(rng(1337)), 0.1), -9, p=0.0, lpf=700, send=0.1, frame=T.EMBLEM[1]))

    # ------------------------------------------------ shot 12: Orcon, the drawer, the calendar, electronics
    add(Cue(fr(T.DRAWER), "drawer_close", "@1375 the project folder goes in the drawer and it is pushed shut (the thump lands on the frame, the roll leads in)",
            lambda: (P.drawer_close(rng(1375)), 0.4), -12, p=0.0, lpf=800, send=0.1, frame=T.DRAWER))
    add(Cue(fr(T.YEARS[0]), "year_ticks", "@1408-1429 the calendar flips through the years: a run of clacks (dark)", lambda: (P.year_ticks(rng(1408)), 0.0), -20, p=0.15, lpf=2200, frame=T.YEARS[0]))
    add(Cue(fr(T.ELEC[0]), "beep", "@1495 the little box beeps", lambda: (P.beep(rng(1495), 880, 2), 0.0), -20, p=0.3, lpf=1500, send=0.15, frame=1495))
    add(Cue(fr(1497), "servo_toy", "@1495-1539 the toy missile steers perfectly by itself: a smooth servo whirr", lambda: (P.servo(1.3, rng(1497), [(0, 150), (0.2, 260), (0.5, 330), (0.9, 290), (1.3, 190)]), 0.0), -22, p=0.0, lpf=1100, frame=1497))
    add(Cue(fr(1519), "pigeon_sigh", "@1519 the pigeon sighs (soft, dark)", lambda: (P.sigh(rng(1519), 0.8), 0.0), -19, p=-0.3, lpf=900, frame=1519))
    add(Cue(fr(T.HOOK), "hook_clink", "@1525 the tiny harness goes onto its hook: a soft 'tink' + a little swing", lambda: (P.hook_clink(rng(1525)), 0.0), -20, p=-0.3, lpf=3500, frame=T.HOOK))
    add(Cue(fr(1557), "pigeon_wave", "@1557 the pigeon waves goodbye: a small flap and a coo (gap after 'reliable.')", lambda: (ssum(P.flap(0.3, rng(1557), 10.0, 1.0) * 0.6, np.pad(P.coo(rng(1558), 440, 0.4) * 0.5, (ns(0.05), 0))), 0.0), -14, p=-0.3, lpf=1400, send=0.2, frame=1557))

    # ------------------------------------------------ shot 13: the modern office, the ledge, the wink
    add(Cue(fr(T.OOH[0]), "ooh_faint", "@1604 the smug coworker teases: a faint far 'ooh' (very quiet under 'calls you a bird')", lambda: (P.ooh(rng(1604), 175, 0.8), 0.0), -28, p=0.3, send=0.2, frame=T.OOH[0]))
    add(Cue(fr(1639), "ooh_main", "@1639 ...and the full teasing 'ooooh' in the gap after 'bird-brain,'", lambda: (P.ooh(rng(1639), 190, 0.8), 0.0), -15, p=0.3, send=0.2, frame=1639))
    add(Cue(fr(T.PUFF[0]), "chest_puff", "@1688-1730 the proud pigeon puffs out its chest: air + feathers (dark, quiet)", lambda: (P.chest_puff(rng(1688), 0.9), 0.0), -23, p=0.2, lpf=1000, send=0.15, frame=T.PUFF[0]))
    add(Cue(fr(T.WINK), "wink_ting", "@1750 the pigeon WINKS: a small, very high 'ting' (E8 over a soft E7: above the speech band; the 7th of the final Fmaj9)", lambda: (W.wink_ting(rng(1750)), 0.0), -6, p=0.3, send=0.25, frame=T.WINK))
    add(Cue(58.46, "pigeon_happy", "a happy little coo after the wink", lambda: (P.coo(rng(1760), 480, 0.4) * 0.8, 0.0), -17, p=0.3, lpf=1500, send=0.25, frame=1754))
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
