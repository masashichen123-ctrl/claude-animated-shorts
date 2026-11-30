# Every sound effect + ambience bed of "The Dancing Plague" (Strasbourg 1518) as a cue list locked to the picture (timeline.py),
# rendered into one stereo SFX stem. Level convention: each EVENT has a "naive" level (LU relative to the voice stem's integrated
# loudness, measured as the event's max momentary loudness) and is placed SFX_DB under it, plus per-cue offsets; ambience BEDS
# are integrated loudness and not reduced.
# Rule: an SFX under a spoken word stays >= 12 dB under the voice in the speech band (300-5000 Hz), is dark (low-passed),
# or moves into a narration gap. The narration is dense (few gaps), so almost everything here sits low and round on its frame
# (thumps, flops, creaks, steps, murmurs) and the few bright details (the flash, the slap, the gulp, the door creak, the tuning-up
# fiddles, the wink 'ting') sit inside measured gaps (timeline.py lists them).
import numpy as np
from dsp import (SR, ns, tt, rng, dbg, lp, hp, bp, pan, st, place, fades, widen, make_ir, convolve_st,
                 momentary_max, integrated)
import sfx_gen as G
import sfx_emu as E
import sfx_bat as B
import sfx_marathon as M
import sfx_chicago as C
import sfx_whale as W
import sfx_stink as S
import sfx_vault as V
import sfx_pigeon as P
import sfx_dance as D
import timeline as T

N = ns(T.DUR)
SFX_DB = 0.0                       # SFX are supportive; key hits get their level through `naive`
fr = T.fr
BD = 60.0 / 138.0                  # one beat of the 138 bpm dance feel
BED_UP = 4.0                       # beds sit 4 dB above the first pass (the SFX stem was at -39 LUFS, 25 LU under the voice)
G0 = 11.2                          # Frau Troffea's first heel click (frame 336): the dance grid is anchored here


class Cue:
    def __init__(self, t, name, desc, gen, naive, kind="event", p=0.0, extra=0.0, lpf=None, send=0.1, frame=None):
        self.t, self.name, self.desc, self.gen, self.naive = t, name, desc, gen, naive
        self.kind, self.p, self.extra, self.lpf, self.send = kind, p, extra, lpf, send
        self.applied = naive + (SFX_DB if kind == "event" else 0.0) + extra
        self.measured = None
        self.frame = frame


def ssum(*xs):
    xs = [st(x) for x in xs]
    n = max(x.shape[1] for x in xs)
    return sum(np.pad(x, ((0, 0), (0, n - x.shape[1]))) for x in xs)


def _bed(dur, fin, fout, parts, env_pts=None):
    """parts = list of callables(dur, r) -> stereo or mono; summed, faded; env_pts = [(t, gain)] automation"""
    def g(seed):
        r = rng(seed)
        out = np.zeros((2, ns(dur)))
        for fn in parts:
            x = fn(dur, r)
            out += st(x)[:, : out.shape[1]]
        if env_pts:
            out *= np.interp(np.arange(out.shape[1]) / SR, [a for a, _ in env_pts], [v for _, v in env_pts])[None, :]
        return fades(out, fin, fout), 0.0
    return g



def echoed(x, wet=0.55, rt=2.4, seed=51):
    """send an event through a big stone space: dry + a long, dark tail"""
    x = st(x)
    ir = make_ir(rt, seed, pre=0.025, hf=1.7)
    tail = convolve_st(x.mean(0), ir)
    n = max(x.shape[1], tail.shape[1])
    out = np.zeros((2, n))
    out[:, : x.shape[1]] += x * (1 - 0.3 * wet)
    out += wet * tail[:, :n] * 0.9
    return out


def cues():
    Cs = []
    R = rng(1518)
    rr = lambda: rng(int(R.integers(1 << 30)))
    add = Cs.append
    Dn = T.DUR
    f30 = lambda t: int(round(t * 30))

    def ev(t, name, desc, fn, naive, p=0.0, lpf=None, send=0.1, frame=None, extra=0.0):
        add(Cue(t, name, desc, (lambda fn=fn, r=rr(): (fn(r), 0.0)), naive, p=p, lpf=lpf, send=send, frame=frame if frame is not None else f30(t), extra=extra))

    # ------------------------------------------------ ambience beds (integrated loudness vs the voice stem)
    sq = lambda d, r: C.murmur(d, r, 16, 1.0, 1500)
    beds = [
        (0.0, 5.65, "amb_market", "the Strasbourg market square, bright summer day: a big crowd murmur (shot 1)", [sq], -36, [(0, 0.8), (4.9, 0.8), (5.0, 1.0), (5.5, 1.0)]),
        (0.0, 5.65, "dancing_feet", "@0-165 hundreds of frantic dancing feet on the cobbles (dark), DOUBLING in speed and level @149 when the band strikes up",
         [lambda d, r: st(M.frantic_feet(d, r, 5.0, 1400)) * 0.9], -31, [(0, 0.5), (1.2, 0.7), (2.4, 0.85), (4.9, 0.85), (5.0, 1.0), (5.5, 1.0)]),
        (5.5, 12.45, "amb_morning", "a quiet July morning in a narrow street: a soft breeze, a far dog, a faint stir (shot 2)", [lambda d, r: G.breeze(d, r, 0.5, 0.2, 700)], -40, None),
        (6.85, 12.4, "dawn_birds", "@217 dawn birds over the rooftops, fading as she dances (shot 2)", [lambda d, r: S.birds(d, r, "sparrow", 0.7)], -42, [(0, 0.0), (0.4, 1.0), (4.0, 1.0), (5.5, 0.4)]),
        (12.3, 17.35, "amb_square", "the square at morning, filling with people: a growing murmur (shot 3)", [lambda d, r: C.murmur(d, r, 12, 1.0, 1400)], -39, [(0, 0.5), (2.8, 0.5), (3.9, 1.0), (4.5, 1.0), (4.65, 0.0)]),
        (14.2, 17.35, "crowd_swell", "@472-494 the square fills with hundreds: a swelling tide of dancing feet and voices (dark)",
         [lambda d, r: D.crowd_feet(d, r, 5.2, 22, 1500, 0.7)], -31, [(0, 0.0), (0.9, 0.3), (1.6, 0.7), (2.3, 1.0), (2.55, 0.8), (2.7, 0.0)]),
        (17.2, 22.3, "amb_chamber", "the council chamber, warm: room tone, a quiet murmur, a creaking bench (shot 4)", [lambda d, r: C.council_hall(d, r, 0.9)], -38, None),
        (22.0, 27.0, "amb_chamber2", "the council chamber, bright: room tone and a restless shuffle (shot 5)", [lambda d, r: C.council_hall(d, r, 1.0)], -38, None),
        (26.9, 31.4, "amb_guild", "the golden guildhall square: a light murmur, a breeze (shot 6)", [lambda d, r: C.murmur(d, r, 10, 0.8, 1300), lambda d, r: G.breeze(d, r, 0.35, 0.2, 700)], -39, None),
        (31.25, 36.8, "chaos_feet", "@958-1075 the whole crowd spinning into chaos (frantic feet + voices, dark), thinning as the dancers wobble and flop",
         [lambda d, r: D.crowd_feet(d, r, 7.5, 24, 1500, 0.7)], -31, [(0, 0.0), (0.2, 0.6), (0.7, 1.0), (1.95, 1.0), (2.1, 0.25), (3.6, 0.2), (5.4, 0.0)]),
        (36.6, 43.2, "amb_dusk", "the council steps at dusk: a hushed, tired murmur and a breeze (shot 8)", [lambda d, r: C.murmur(d, r, 8, 0.7, 1000), lambda d, r: G.breeze(d, r, 0.4, 0.2, 650)], -40, None),
        (42.95, 46.3, "amb_country", "a country road at golden hour: a light breeze, rustling leaves, far birdsong (shot 9)", [lambda d, r: S.countryside(d, r)], -37, [(0, 0.0), (0.3, 1.0), (1.9, 1.0), (2.1, 0.6), (3.35, 0.4)]),
        (43.15, 45.1, "wagon", "@1310-1336 a creaking wagon rolling over a country road (clip-clop, wheels, wood creak; dark)",
         [lambda d, r: C.hooves(d, r, 1.6, 0.8), lambda d, r: M.wagon_creak(d, r) * 3.0], -34, [(0, 0.0), (0.2, 1.0), (1.3, 1.0), (1.9, 0.0)]),
        (44.98, 46.3, "prayer", "@1349-1363 a hushed murmur of prayer at the chapel (dark)", [lambda d, r: D.prayer(d, r, 1.0)], -39, [(0, 0.0), (0.3, 1.0), (1.0, 1.0), (1.3, 0.3)]),
        (46.1, 51.45, "amb_library", "the university library, warm: a quiet room tone, a far clock, a page turn (shot 10)", [lambda d, r: C.office(d, r, 0.9), lambda d, r: B.wall_clock(d, r, 1.0, 0.12)], -39, None),
        (51.25, Dn, "amb_dusk_square", "the quiet dusk square: a far murmur, a breeze, a few crickets (shot 11)", [lambda d, r: lp(V.night_town(d, r, 0.8), 1500, 2), lambda d, r: G.breeze(d, r, 0.3, 0.2, 600)], -40, [(0, 0.0), (0.4, 1.0), (5.2, 1.0), (6.7, 0.5)]),
        (52.95, 55.2, "sway_murmur", "@1590-1606 a small crowd starts to sway: a soft murmur and slow shuffle (dark)", [lambda d, r: D.sway_murmur(d, r)], -37, [(0, 0.0), (0.5, 1.0), (1.2, 1.0), (1.55, 0.0)]),
    ]
    for i, (a, b, name, desc, parts, lvl, env) in enumerate(beds):
        fo = 0.12 if b < Dn - 0.01 else 0.8
        fi = 0.4 if a == 0 else 0.1
        g = _bed(b - a, fi, fo, parts, env)
        add(Cue(a, name, desc, (lambda g=g, sd=500 + i: g(sd)), lvl + BED_UP, "bed", send=0.0))

    # ------------------------------------------------ XF air swells (dissolves at 1385 and 1540)
    for f in T.XF:
        add(Cue(fr(f), "xf_air", f"soft warm-air swell through the dissolve @{f}",
                (lambda r=rr(): (G.whoosh(0.6, r, 0.3, 300, 1500, 0.9, 0.2, 0.06), 0.3)), -27, lpf=1800, send=0.15, frame=f))

    # ------------------------------------------------ shot 1: the hook
    ev(fr(T.PURSE) - 0.02, "purse_chink", "@134 the council chief hands the heavy purse to the fiddler: a dull coin-bag thump + coin chinks (dark; lands just before 'hiring')",
       D.purse_chink, -17, p=-0.15, lpf=2600, send=0.12, frame=T.PURSE)
    ev(T.FLASH_T, "flash_pff", "@165 the white FLASH: a soft muffled 'pfoomf' (sub + dark air), not a bang (in the gap 5.28-5.94)",
       M.flash_pff, -8, send=0.1, frame=T.FLASH)

    # ------------------------------------------------ shot 2: Frau Troffea's morning
    ev(fr(T.CAL) - 0.07, "calendar_flip", "@198 a calendar page flips over to the sun (a soft dark 'fwip-fwip', under 'in' / 'July')",
       lambda r: S.calendar_flips(r, 2, 0.12, 1500), -26, p=-0.3, lpf=1700, send=0.1, frame=T.CAL)
    ev(fr(T.SPIRE), "cathedral_bell", "@217 a distant cathedral bell over the rooftops (far, dark, long tail; first stroke under 'Strasbourg')",
       lambda r: V.far_bell(r, 2.0, 262.0, 1.0), -24, p=-0.35, lpf=1500, send=0.5, frame=T.SPIRE)
    ev(7.93, "cathedral_bell2", "the bell's second stroke in the gap before 'when' (7.87-8.24)",
       lambda r: V.far_bell(r, 2.0, 262.0, 1.0), -22, p=-0.35, lpf=1500, send=0.5, frame=f30(7.93))
    ev(T.DOOR_T - 0.06, "door_creak", "@247 a door creaks open: a short wooden creak and a latch 'tok', inside the gap 7.87-8.24 (frame 247 = 8.23)",
       lambda r: np.concatenate([G.creak(0.2, r, 90, 140), np.zeros(ns(0.01)), V.lock_clack(r, 0.8) * 0.6]), -14, p=0.3, lpf=2400, send=0.2, frame=T.DOOR)
    add(Cue(fr(336) - 0.02, "troffea_heels", "@336-350 Frau Troffea kicks up her heels and begins to dance: a step on every beat of the 138 bpm dance grid (dark), her footsteps ARE the beat until the baker joins @416",
            (lambda r=rr(): (D.dance_steps(r, 0, 14.75 - G0, 138.0, 1500, 0.55), 0.0)), -23, lpf=1800, send=0.1, frame=336, p=-0.1))

    # ------------------------------------------------ shot 3: the dancers join
    ev(fr(T.LOAF) - 0.04, "loaf_thud", "@416 the baker drops his loaf: a soft dark floury 'phlump' (under 'soon')",
       lambda r: M.flop_thud(r, 0.7, 600), -19, p=0.25, lpf=700, send=0.1, frame=T.LOAF)
    for k, (f_, nm, pp) in enumerate(zip(T.JOLTS, ("cobbler", "child", "merchants"), (-0.35, 0.3, -0.1))):
        ev(fr(f_) - 0.02, f"join_boing{k + 1}", f"@{f_} the {nm} join with a jolt: a small dark 'boing' + a step flurry (under 'other people joined')",
           lambda r, k=k: (lambda x: x)(np.concatenate([M.swirl_boing(r, 0.3) * 0.9, np.zeros(ns(0.02))])), -27, p=pp, lpf=900, send=0.1, frame=f_)
    ev(fr(T.SWELL[0]), "crowd_cheer", "@472 the crowd swells: a soft murmur of voices rising (dark, under 'By some accounts')",
       lambda r: st(C.murmur(1.2, r, 18, 1.0, 1100)), -24, send=0.2, lpf=1200, frame=T.SWELL[0])

    # ------------------------------------------------ shot 4: the council chamber
    ev(fr(T.PLEAD) - 0.05, "plead", "@538 the council chief leans forward, pleading: a tiny worried 'ooh' (dark, quiet; under 'asked')",
       lambda r: st(G.oof(r)), -25, p=-0.2, lpf=800, send=0.2, frame=T.PLEAD)
    ev(fr(T.BEARDS) - 0.05, "beard_murmur", "@557 the doctors confer, stroking their beards: low 'hm-hm' murmurs (dark; under 'doctors')",
       lambda r: st(C.murmur(1.1, r, 4, 1.0, 650)), -24, p=0.2, lpf=800, send=0.2, frame=T.BEARDS)
    ev(19.60, "chart_rustle", "@596-619 the chart is held up: paper rustle (starts in the gap 19.56-19.86, then dark and quiet under 'doctors had a theory')",
       lambda r: np.concatenate([D.paper_rustle(0.7, r), D.paper_rustle(0.5, r) * 0.4]), -22, p=0.2, lpf=2600, send=0.1, frame=T.CHART[0])
    ev(fr(T.JIG[0]), "jig_shoes", "@648-661 the doctors' tiny jig: six little shoe taps (dark; under 'dance it out')",
       lambda r: D.steps(r, [i * 60.0 / 160 / 2 for i in range(6)], 1800, 1.0, "heel"), -24, p=0.1, lpf=1900, send=0.1, frame=T.JIG[0])

    # ------------------------------------------------ shot 5: the plan
    ev(fr(T.SCROLL[0]), "scroll_unroll", "@703-718 the chief unrolls a big scroll: a papery unroll (dark, under 'the city had a plan')",
       lambda r: C.paper_unroll(r, 0.5), -22, p=0.1, lpf=2200, send=0.1, frame=T.SCROLL[0])
    ev(fr(T.SCROLL[1]) + 0.06, "applause", "@718 the councillors applaud: a small round of clapping, swelling into the gap after 'plan.' (24.26-24.56) and gone before 'Unluckily'",
       lambda r: D.applause_swell(r, 1.0), -21, p=0.0, lpf=3200, send=0.2, frame=T.SCROLL[1])
    ev(fr(T.GULP[0]) + 0.1, "scroll_tap", "@755 the chief proudly taps the scroll (a dull paper-and-wood tap, under 'plan')",
       lambda r: V.knee_knock(r), -27, p=0.15, lpf=1400, send=0.1, frame=T.GULP[0])
    ev(T.GULP_T, "freeze_gulp", "@775 the councillors' smiles freeze, one gulps: a small gulp in the gap after 'dancing.' (frame 775 = 25.83; a 'held breath' sits on the frame)",
       lambda r: M.gulp(r), -16, p=-0.1, send=0.15, frame=f30(T.GULP_T))
    ev(fr(T.GULP[1]), "held_breath", "@775 a dark held-breath hush as the smiles freeze (under 'dancing')",
       lambda r: M.held_breath(r, 0.5), -27, p=0.1, lpf=900, send=0.1, frame=T.GULP[1])

    # ------------------------------------------------ shot 6: the guildhall
    ev(fr(T.DOORS[0]), "doors_boom", "@809-826 the huge guildhall doors swing open with a boom (a long low creak, then a deep boom @826, dark; under 'Officials opened the guildhalls')",
       D.door_boom, -15, p=0.0, lpf=900, send=0.35, frame=T.DOORS[0])
    ev(28.02, "saw", "@848 carpenters saw planks: saw strokes begin in the gap 28.05-28.26 and run dark under 'built a stage'",
       lambda r: D.saw(1.3, r), -26, p=-0.4, lpf=2600, send=0.1, frame=f30(28.02))
    ev(fr(T.HAMMER[0]), "hammering", "@848-857 carpenters hammer the stage together: six dark hammer blows on the beat (under 'built a stage')",
       lambda r: D.hammer_train(r, [i * BD for i in range(4)], 0.8, 1400), -19, p=0.35, lpf=1500, send=0.15, frame=T.HAMMER[0])
    ev(29.02, "tuning_up", "@883-893 the musicians arrive tuning up: fiddles and pipes tuning from the gap 29.01-29.24, quiet and round under 'hired musicians'",
       lambda r: D.band_tuning(r, 1.0), -22, p=0.0, lpf=3000, send=0.2, frame=T.TUNING[0])
    ev(fr(T.FLOURISH[0]), "dancers_swish", "@914-928 the professional dancers leap on and pirouette: three ribbon swishes (dark air; under 'professional dancers')",
       lambda r: D.swishes(r, [0.0, 0.2, 0.42], 1300), -31, p=0.0, lpf=1300, send=0.15, frame=T.FLOURISH[0])
    ev(fr(T.FLOURISH[1]) - 0.05, "dancer_landing", "@928 the dancer lands the pirouette on the stage (a soft dark plank 'tap')",
       lambda r: np.asarray(V.cobble_step(r, 1.0), float), -26, p=0.0, lpf=1100, send=0.1, frame=T.FLOURISH[1])

    # ------------------------------------------------ shot 7: chaos and collapse
    ev(fr(T.FRANTIC[0]) - 0.1, "spin_whirl", "@958-976 the crowd spins into chaos: whirling swishes of bonnets and skirts (dark; under 'It made things worse')",
       lambda r: D.swishes(r, [0.0, 0.18, 0.4, 0.6, 0.85], 1700), -23, p=0.0, lpf=1700, send=0.15, frame=T.FRANTIC[0])
    ev(fr(999) - 0.02, "wobble", "@999 individual dancers wobble, eyes swirling: a dizzy low 'woo-ooo' (dark; under 'Some dancers')",
       lambda r: D.wobble(r, 0.8), -21, p=-0.3, lpf=900, send=0.15, frame=999)
    ev(33.0, "star_chimes0", "@999 little star chimes start in the gap 32.97-33.28 (comic)", lambda r: D.star_chimes(r, 3, 0.07), -19, p=0.3, send=0.3, frame=f30(33.0))
    ev(fr(1015), "flop1", "@1015 a dancer flops onto a bench ('collapsed'): a soft dark thud",
       lambda r: D.flops(r, [0.0], 1.0), -21, p=-0.4, lpf=700, send=0.1, frame=1015)
    ev(fr(1034), "flop2", "@1034-1062 two more dancers flop onto the ground (soft, dark; under 'heart attacks, strokes')",
       lambda r: D.flops(r, [0.0, 0.42], 0.9), -22, p=0.4, lpf=700, send=0.1, frame=1034)
    ev(34.56, "star_chimes1", "@1039 tiny star chimes circling a fallen dancer (quiet)", lambda r: D.star_chimes(r, 3, 0.08), -26, p=-0.3, send=0.3, lpf=6500, frame=f30(34.56))
    ev(fr(1062), "flop3", "@1062 a baker spread-eagles on the ground, loaf on his chest (a soft dark thud + a loaf 'bop')",
       lambda r: D.flops(r, [0.0, 0.2], 1.1), -21, p=0.0, lpf=700, send=0.1, frame=1062)
    ev(fr(1075), "drum_sleep", "@1075 a child falls asleep on a drum: one soft low drum thud (dark; under 'exhaustion')",
       lambda r: np.asarray(I_bass(r), float), -22, p=0.3, lpf=500, send=0.15, frame=1075)
    ev(36.40, "star_chimes2", "@1075 the last star chimes, in the gap after 'exhaustion.' (36.34-36.78)", lambda r: D.star_chimes(r, 4, 0.1), -17, p=0.25, send=0.35, frame=f30(36.4))

    # ------------------------------------------------ shot 8: the ban
    ev(fr(T.SIGH[0]) + 0.05, "head_shake", "@1138-1159 the exhausted chief slowly shakes his head: a soft cloth swish (dark; under 'changed their minds')",
       lambda r: B.head_shake(r), -26, p=-0.2, lpf=1500, send=0.1, frame=T.SIGH[0])
    ev(fr(T.SIGH[1]) - 0.05, "sigh", "@1159 a long tired sigh (dark, quiet; under 'minds')",
       lambda r: st(M.sigh(r, 0.6)), -25, p=0.1, lpf=800, send=0.2, frame=T.SIGH[1])
    ev(T.SLAP_T, "x_slap", "@1182 a hand slaps the big red X onto the drum: a crisp 'smack' in the gap 39.12-39.40 (frame 1182 = 39.4), just before 'banned'",
       lambda r: V.palm_slap(r, 1.0), -13, p=0.1, send=0.2, frame=f30(T.SLAP_T))
    ev(fr(T.XSTAMP), "x_thud", "@1197 the red X thud on the drum: a dark hollow drum boom (under 'music')",
       lambda r: D.drum_thud(r), -17, p=0.1, lpf=900, send=0.2, frame=T.XSTAMP)
    ev(fr(T.PLANKS[0]), "planks_crash", "@1216-1235 carpenters tear the stage down: timber tearing and planks crashing to the ground (dark; under 'tore down the stage')",
       lambda r: D.plank_crash(r, 1300), -15, p=0.0, lpf=1500, send=0.3, frame=T.PLANKS[0])
    ev(fr(T.NAILS[0]), "nail_hammer", "@1249-1278 a crier nails up the sign: four hammer blows (dark; under 'restricted public dancing')",
       lambda r: D.hammer_train(r, [0.0, 0.3, 0.63, 0.97], 0.6, 1300), -23, p=0.3, lpf=1400, send=0.15, frame=T.NAILS[0])

    # ------------------------------------------------ shot 9: the shrine
    ev(fr(T.WAGON[1]), "wagon_wheel", "@1336 the wagon's wheels lurch over a rut (a dark knock)", lambda r: M.flop_thud(r, 0.5, 500), -26, p=0.4, lpf=500, send=0.1, frame=T.WAGON[1])
    ev(fr(T.CHAPEL[0]), "chapel_bell", "@1349 the hilltop chapel bell: a far, dark bell stroke (under 'shrine')",
       lambda r: V.far_bell(r, 2.2, 330.0, 1.0), -23, p=0.3, lpf=1500, send=0.5, frame=T.CHAPEL[0])
    ev(45.78, "foot_tap1", "@1363 one foot keeps tapping: a lone soft tap in the gap 45.67-46.27", lambda r: E.heel_click(r), -20, p=0.0, lpf=1800, send=0.3, frame=f30(45.78))
    ev(46.02, "foot_tap2", "...and again", lambda r: E.heel_click(r), -22, p=0.0, lpf=1800, send=0.3, frame=f30(46.02))

    # ------------------------------------------------ shot 10: the library
    ev(fr(T.POINTER) - 0.03, "pointer_tap", "@1415 the historian taps the chart with her pointer: a dark wooden tap (before 'mass')",
       lambda r: S.pick_tap(r), -24, p=-0.1, lpf=1700, send=0.1, frame=T.POINTER)
    ev(fr(T.BOWL), "bowl_clink", "@1484 an empty bowl clinks (a small ceramic 'tink', dark; under 'famine')",
       lambda r: S.teacup(r), -26, p=0.2, lpf=2400, send=0.2, frame=T.BOWL)
    ev(fr(T.COUGH), "cough", "@1504 a green-faced figure coughs: a small far cough (dark; under 'disease')",
       lambda r: st(M.cough(r, 1)), -26, p=0.4, lpf=1000, send=0.25, frame=T.COUGH)
    ev(fr(T.STEAM[0]), "steam_hiss", "@1520-1533 steam hisses from the stressed figure's ears (dark; under 'enormous stress')",
       lambda r: C.steam_hiss(0.6, r, 1.0, 1200), -29, p=-0.2, lpf=1300, send=0.1, frame=T.STEAM[0])
    ev(fr(T.STEAM[0]) + 0.05, "clock_tick", "@1520-1540 a clock ticks beside the steaming face (dark ticks, quicker and quicker)",
       lambda r: B.ticking(0.7, r, 8.0, 1, 0.0), -27, p=0.3, lpf=2200, send=0.1, frame=T.STEAM[0])

    # ------------------------------------------------ shot 11: the end
    ev(fr(T.FOOT), "foot_tap", "@1574 a lone figure taps a foot (one soft, dark tap; just after 'a')",
       lambda r: E.heel_click(r), -26, p=0.0, lpf=1300, send=0.3, frame=T.FOOT)
    ev(T.PALM[0] - 0.01, "face_palm", "@1651 the chief puts his face in his hand: a dull dark 'pap' (low-passed; on 'Strasbourg' it is deliberately soft)",
       lambda r: W.face_palm(r), -22, p=-0.1, lpf=800, send=0.2, frame=T.PALM[0])
    ev(fr(T.SHRUG), "shrug", "@1676 he peeks at the camera and shrugs: a soft cloth rustle (dark; under 'first')",
       lambda r: M.cloth_lift(r, 0.4), -29, p=0.15, lpf=1200, send=0.1, frame=T.SHRUG)
    add(Cue(T.WINK_T, "wink_ting", "@1700 the drummer winks: a bright 'ting' (the voice has ended at 56.2)",
            lambda r=rr(): (M.wink_ting(r), 0.0), -9, p=0.2, send=0.3, frame=T.WINK))
    ev(57.0, "gull_end", "a last far swallow-like chirp over the dusk square as the picture ends (quiet)", lambda r: W.gull(r, far=0.5), -26, p=-0.4, send=0.4, frame=f30(57.0), lpf=5000)
    return Cs


def I_bass(r):
    import instruments as I
    return I.bass_drum(0.6, r, 0.6, 80.0)



# ================================================================ render
def render(v_ref, on_event=None):
    """v_ref = integrated loudness of the voice stem (stereo). Returns (stereo stem, cue list with measured levels)."""
    Cs = cues()
    out = np.zeros((2, N))
    send = np.zeros(N)
    for c in Cs:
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
    return out, Cs
