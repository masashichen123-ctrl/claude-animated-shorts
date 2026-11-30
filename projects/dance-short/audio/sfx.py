# Every sound effect + ambience bed of "The Great Stink" (London 1858) as a cue list locked to the picture (timeline.py),
# rendered into one stereo SFX stem. Level convention (same as the earlier shorts): each EVENT has a "naive" level (LU relative to
# the voice stem's integrated loudness, measured as the event's max momentary loudness) and is placed SFX_DB under it, plus
# per-cue offsets; ambience BEDS are integrated loudness and not reduced.
# Rule: an SFX under a spoken word stays >= 12 dB under the voice in the speech band (300-5000 Hz), is dark (low-passed),
# or moves into a narration gap. So everything that lands on a word here is built low and round (the stink drone, squelches,
# pegs, thumps, flushes, dunks, steps, chuffs) and the bright or sustained details (the gavel 'tok', the thermometer 'ting', the
# ladle blorp, the sniff, the lantern clink, the gasp, the tut, the till 'ching', the coin shower, the gulp, the tea cup, the wink
# 'ting') sit inside measured gaps (timeline.py lists them).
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
import timeline as T

N = ns(T.DUR)
SFX_DB = -4.0                      # SFX are supportive; key hits get their level through `naive`
fr = T.fr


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
    """send an event through the big sewer: dry + a long, dark cathedral tail"""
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
    R = rng(1858)
    rr = lambda: rng(int(R.integers(1 << 30)))
    add = Cs.append
    D = T.DUR
    f30 = lambda t: int(round(t * 30))

    def ev(t, name, desc, fn, naive, p=0.0, lpf=None, send=0.1, frame=None, extra=0.0):
        add(Cue(t, name, desc, (lambda fn=fn, r=rr(): (fn(r), 0.0)), naive, p=p, lpf=lpf, send=send, frame=frame if frame is not None else f30(t), extra=extra))

    # ------------------------------------------------ ambience beds (integrated loudness vs the voice stem)
    beds = [
        (0.0, 4.5, "amb_hook_river", "hot hazy day on the Thames at Westminster: lapping, a breeze, bluebottles (shot 1)", [lambda d, r: S.river_bed(d, r, 1.0, 1.0, 0.0)], -37, None),
        (0.0, 4.4, "stink_drone", "@0-131 the growing low 'stink' drone (52 / 55 / 78 Hz cluster, queasy 0.6 Hz sway, dark below ~420 Hz) swelling to the flash and cut off with it",
         [lambda d, r: S.stink_drone(d, r)], -29, [(0, 0.0), (0.8, 0.22), (2.2, 0.5), (3.3, 0.85), (4.2, 1.0), (4.38, 0.0)]),
        (4.35, 9.45, "amb_river_street", "the riverside street, hot: sticky lapping Thames, bubbles, flies, far gulls (shot 2)", [lambda d, r: S.river_bed(d, r, 1.0, 1.0, 0.5)], -36, None),
        (9.25, 12.35, "amb_heat", "the heat wave: a dry buzzing heat haze over the river, flies (shot 3)", [lambda d, r: M.heat_road(d, r, 1.0, 0.6), lambda d, r: S.river_bed(d, r, 0.6, 1.0, 0.0)], -37, None),
        (10.55, 12.3, "cauldron", "@316-348 the river bubbling like a cauldron (big slow green bubbles + simmer + steam; dark)", [lambda d, r: S.cauldron(d, r)], -31, [(0, 0.0), (0.25, 0.7), (0.8, 1.0), (1.55, 1.0), (1.75, 0.0)]),
        (12.2, 16.8, "amb_bank", "Parliament's riverbank, hot: lapping Thames, a barge far off, flies (shot 4)", [lambda d, r: S.river_bed(d, r, 0.9, 1.0, 0.3)], -37, None),
        (14.1, 16.75, "stink_drone2", "@426-473 the stink drifting in: the low stink drone fades up under 'so the smell moved in'", [lambda d, r: S.stink_drone(d, r, 0.9)], -32, [(0, 0.0), (0.8, 0.5), (1.6, 1.0), (2.3, 0.8), (2.6, 0.0)]),
        (16.6, 21.7, "amb_chamber", "the House, hot and stuffy: room tone, a restless murmuring, a creaking bench, flies (shots 5-6)", [lambda d, r: C.council_hall(d, r, 0.9), lambda d, r: E.flies(d, r, 2, 0.1)], -38, None),
        (21.4, 25.95, "amb_chamber2", "the debating chamber: a hush and a restless murmur (shot 6)", [lambda d, r: C.council_hall(d, r, 1.0)], -38, None),
        (25.7, 30.6, "amb_ward", "a dull day, a long hospital ward: weak murmurs, a sheet rustle, a slow far clock (shot 7)", [lambda d, r: S.ward_murmur(d, r)], -36, [(0, 0.0), (0.4, 0.5), (1.2, 0.5), (2.1, 1.0), (4.0, 1.0), (4.9, 0.0)]),
        (30.4, 37.1, "amb_commons", "Parliament again, bright: a lazy room tone, a clock, a far murmur (shot 8)", [lambda d, r: C.council_hall(d, r, 0.7), lambda d, r: C.office(d, r, 0.8)], -39, None),
        (36.95, 42.75, "amb_treasury", "the treasury, bright: a quiet room tone, a wall clock, a far street (shot 9)", [lambda d, r: C.office(d, r, 1.0)], -39, None),
        (42.55, 45.95, "amb_study", "Bazalgette's study, warm: a quiet room tone and a clock (shot 10a)", [lambda d, r: C.office(d, r, 0.9)], -39, None),
        (45.75, 49.05, "tunnel_room", "@1375-1449 the vast brick tunnel like a cathedral: a deep room tone and far drips with a long echo",
         [lambda d, r: S.tunnel_room(d, r)], -33, [(0, 0.0), (0.25, 1.0), (3.0, 1.0), (3.3, 0.0)]),
        (45.78, 49.1, "tunnel_stream", "@1390-1449 a neat channel carrying the brown stream past the camera (smooth flow, dark)", [lambda d, r: S.stream(d, r)], -34, [(0, 0.0), (0.5, 0.8), (1.5, 1.0), (2.9, 1.0), (3.3, 0.0)]),
        (48.8, 49.8, "beam_engine", "@1466 the pumping station: the great beam engine's heavy dark 'chuff-thump' stroke and rocking creak", [lambda d, r: S.beam_engine(d, r, 2.3)], -29, [(0, 0.0), (0.12, 1.0), (0.8, 1.0), (1.0, 0.0)]),
        (49.5, 51.1, "countryside", "@1487-1499 the green edge of London: a light breeze, rustling leaves, far birdsong", [lambda d, r: S.countryside(d, r)], -36, [(0, 0.0), (0.25, 1.0), (1.3, 1.0), (1.6, 0.0)]),
        (50.9, D, "amb_clean_river", "the clean sparkling Thames in sunshine: gentle lapping, a fresh breeze, a few gulls (shot 11)", [lambda d, r: S.clean_river(d, r)], -36, [(0, 0.0), (0.5, 1.0), (3.6, 1.0), (4.1, 0.7)]),
    ]
    for i, (a, b, name, desc, parts, lvl, env) in enumerate(beds):
        fo = 0.12 if b < D - 0.01 else 0.8
        fi = 0.4 if a == 0 else 0.1
        g = _bed(b - a, fi, fo, parts, env)
        add(Cue(a, name, desc, (lambda g=g, sd=300 + i: g(sd)), lvl, "bed", send=0.0))

    # ------------------------------------------------ XF air swells
    for f in T.XF:
        add(Cue(fr(f), "xf_air", f"soft warm-air swell through the dissolve @{f}",
                (lambda r=rr(): (G.whoosh(0.6, r, 0.3, 300, 1500, 0.9, 0.2, 0.06), 0.3)), -26, lpf=1800, send=0.15, frame=f))

    # ------------------------------------------------ shot 1: the hook
    ev(2.27, "squelch_swell", "@68-99 the green stink cloud rolls in off the Thames: a slow squelchy swell of dark gurgles (below ~700 Hz, under 'smell forced the British')",
       lambda r: S.squelch_swell(1.15, r), -20, p=-0.2, send=0.1, frame=68)
    ev(T.fr(T.PEGS), "peg_snaps", "@99 the MPs pinch their noses: three wooden clothes-peg 'tak's, tiny and dark (on 'Parliament')",
       lambda r: S.pegs(r, 3, 0.07, 900), -25, p=0.25, lpf=1200, send=0.08, frame=T.PEGS)
    ev(T.fr(T.GAVEL), "despatch_thump", "@118 the MP bangs the despatch box: a deep oak 'dunk' (sub + box resonance, dark; on 'act.')",
       S.despatch_thump, -13, p=0.0, lpf=800, send=0.12, frame=T.GAVEL)
    ev(T.fr(T.GAVEL) + 0.04, "green_puff", "@118 ...and the green stink puff bursting from the box: a round dark 'ffwoomp'", S.green_puff, -21, p=-0.2, send=0.1, frame=T.GAVEL)
    ev(T.GAVEL_CRACK, "gavel_crack", "...the gavel's crisp 'tok' lands in the gap after 'act.' (4.29-4.93; the frame is 3.93)", C.gavel, -10, p=0.1, send=0.15, frame=f30(T.GAVEL_CRACK))
    add(Cue(T.FLASH_T, "flash_pff", "@131 the white FLASH: a soft muffled 'pfoomf' (sub + dark air), not a bang (in the gap 4.29-4.93)",
            lambda: (M.flash_pff(rng(131)), 0.0), -8, send=0.1, frame=T.FLASH))

    # ------------------------------------------------ shot 2: the river and the toilets
    ev(5.0, "stink_wobble", "@150-181 stink lines rise off the Thames: a queasy low 'wah-wah-wah' (dark, under 'The smell came from')", lambda r: W.stink_wobble(r, 1.1), -22, lpf=900, p=-0.25, frame=150)
    ev(4.75, "barge_creak", "a barge's timbers and mooring rope creaking on the swell (dark)", lambda r: S.barge_creak(2.0, r), -24, p=-0.5, send=0.1, frame=f30(4.75))
    ev(T.fr(203) - 0.22, "toilet_flush", "@203 a toilet flushes in the terrace cutaway: the chain 'clunk' lands in the gap before 'Every' (6.47-6.78), the swirl runs dark under 'toilet in London'",
       lambda r: S.toilet_flush(r, 2.4), -17, lpf=1500, p=0.0, send=0.15, frame=T.FLUSH)
    ev(7.0, "pipe_run", "@203-233 water runs down the wall pipe (a hollow gurgle, dark)", lambda r: S.pipe_run(1.6, r), -23, p=0.4, send=0.1, frame=f30(7.0))
    ev(T.fr(233), "pipe_bloop1", "@233 the first pipe empties into the river: a round 'bloop' (dark; under 'drained')", lambda r: S.pipe_bloop(r, 1.0), -19, lpf=800, p=-0.35, send=0.1, frame=233)
    ev(7.98, "flush2", "another house, another flush (small, dark)", lambda r: S.toilet_flush(r, 1.8), -25, lpf=900, p=0.5, send=0.1, frame=f30(7.98))
    ev(T.fr(257), "pipe_bloop2", "@257 the last pipe 'bloop's into the river (dark, under 'into')", lambda r: S.pipe_bloop(r, 0.85), -22, lpf=700, p=0.3, send=0.1, frame=257)
    ev(9.23, "drips", "...and the drips after the last bloop, in the gap after 'it.' (8.92-9.36)", lambda r: S.drips(r, 2, 1100, 0.10), -24, p=-0.3, send=0.25, frame=f30(8.93))
    ev(T.PEG_FISH, "fish_peg_snap", "the fish in the tiny top hat clips a peg on its fin: a tiny bright 'tik' (gap after 'it.')", lambda r: S.peg_snap(r, 4200), -21, p=0.25, send=0.1, frame=f30(T.PEG_FISH))

    # ------------------------------------------------ shot 3: the heat wave
    ev(fr(280), "sun_rise", "@280-299 the sun beats down: a rising shimmering whistle (dark, quiet; under 'Then came a heat wave')", lambda r: S.sun_rise(r, 0.66), -28, lpf=1100, p=0.0, send=0.1, frame=280)
    ev(fr(T.THERMO), "thermo_pop", "@299 the thermometer's bulb pops: a dark 'bwip-pop' + a wobbling 'bwoing' (on 'wave')", S.thermo_pop, -21, lpf=900, p=0.1, send=0.1, frame=T.THERMO)
    ev(T.THERMO_TING, "thermo_ting", "...and the glass 'ting' of the bulb in the gap after 'wave,' (10.41-10.66; the frame is 9.97)", lambda r: M.glass_tink(r, 4300.0), -15, p=0.2, send=0.25, frame=f30(T.THERMO_TING))
    ev(fr(326) + 0.02, "ladle_stir", "@326-348 a giant ladle stirs the cauldron river: a thick swirling slosh + a wooden knock (dark; under 'river started to')", lambda r: S.ladle_stir(r, 0.95), -19, lpf=900, p=-0.1, send=0.1, frame=326)
    ev(T.CAULDRON_BLORP, "big_blorp", "@348 a huge green bubble belches up: a low 'blorp' in the gap after 'cook.' (11.87-12.28)", S.big_blorp, -12, p=0.2, send=0.12, frame=T.LADLE[1])

    # ------------------------------------------------ shot 4: the smell moves in
    ev(fr(T.SWELL[0]), "stink_swell", "@426-473 the stink swell drifts in from the river across the terrace (a slow dark squelchy swell; under 'riverbank, so the smell')", lambda r: S.squelch_swell(1.55, r), -19, p=-0.3, send=0.1, frame=T.SWELL[0])
    ev(fr(T.SNIFF), "sniff_dark", "@473 the top-hatted MP sniffs and goes green: a tiny dark inhale (on 'in.')", lambda r: B.sniff(r, 1), -23, lpf=900, p=0.2, send=0.08, frame=T.SNIFF)
    ev(T.SNIFF_T, "sniff_run", "...his sniff-sniff in the gap after 'in.' (16.12-16.72)", lambda r: S.sniff_run(r, 2), -13, p=0.2, send=0.1, frame=f30(T.SNIFF_T))
    ev(16.22, "runoff", "...and he runs off: quick dark scuffing steps fading before 'The politicians'", lambda r: fades(M.frantic_feet(0.5, r, 6.5, 1000), 0.01, 0.2), -17, lpf=1100, p=-0.45, send=0.05, frame=f30(16.22))

    # ------------------------------------------------ shot 5: curtains, chemicals, the green tickle
    ev(fr(T.DUNK[0]) + 0.02, "curtain_dunk1", "@515 an MP dunks a huge velvet curtain into a bucket of glowing green chemical: a cloth 'whumph' + a thick slosh (dark; on 'soaked')", lambda r: S.curtain_dunk(r, 1.0), -16, lpf=1000, p=-0.4, send=0.1, frame=T.DUNK[0])
    ev(17.95, "curtain_dunk2", "@538 the second MP dunks his curtain: a heavier splash (dark; under 'the curtains')", lambda r: S.curtain_dunk(r, 0.9), -17, lpf=1000, p=0.4, send=0.1, frame=538)
    ev(T.fr(T.DUNK[1]) + 0.02, "chem_fizz", "@552 the chemical fizzes in the bucket (tiny bubbles, quiet; under 'chemicals')", lambda r: S.chem_fizz(0.9, r), -27, lpf=2000, p=0.0, send=0.05, frame=T.DUNK[1])
    ev(fr(T.HANG[0]) + 0.01, "curtain_flap", "@563-577 the soaked curtains are flung up and hung: a heavy 'whomp-whomp' flap + rings on the rail (dark; under 'block')", lambda r: S.curtain_flap(r), -17, lpf=1000, p=-0.2, send=0.1, frame=T.HANG[0])
    ev(fr(T.TICKLE) + 0.02, "green_tickle", "@600 a green stink finger pokes through the curtain and tickles an MP's nose: a wiggly 'wheeoo' (dark, quiet; under 'did not')", S.tickle, -24, lpf=1800, p=0.3, send=0.1, frame=T.TICKLE)
    ev(fr(T.HATPOP) - 0.02, "hat_pop", "@612 his hat pops up off his head: a dull 'fwup' (dark; under 'help')", S.hat_pop, -17, lpf=1100, p=0.3, send=0.1, frame=T.HATPOP)
    ev(T.HAT_LAND, "hat_land", "...and the top hat lands and rolls: a hollow 'bonk' + wobble in the gap after 'much.' (21.04-21.45)", S.hat_land, -13, p=0.35, send=0.12, frame=f30(T.HAT_LAND))

    # ------------------------------------------------ shot 6: Disraeli
    ev(fr(T.STYGIAN[0]), "ferry_creak", "@694-706 the ferryman's boat on the black Styx: slow oar-lock creaks + dark water (very dark; under 'Stygian')", lambda r: S.ferry_creak(0.85, r), -22, lpf=700, p=-0.4, send=0.15, frame=T.STYGIAN[0])
    ev(T.CLINK_T, "lantern_clink", "@706 the ferryman's lantern clinks on its hook, in the gap after 'pool,' (23.92-24.29; the frame is 23.53)", S.lantern_clink, -14, p=0.45, send=0.3, frame=T.STYGIAN[1])
    ev(fr(T.MONSTERS[0]), "monster_squeaks", "@743-761 tiny green stink monsters pop out of the river with tiny 'eep' squeaks (thin, mostly above 3.5 kHz, very quiet; under 'intolerable')", lambda r: S.monster_squeaks(r, 5, 0.55), -23, p=0.1, send=0.15, frame=T.MONSTERS[0])
    ev(25.42, "gasp_dark", "@761 the MPs begin to gasp (a dark, quiet 'ooh'; under 'horrors')", lambda r: C.gasp(r, 3), -22, lpf=700, p=-0.3, send=0.1, frame=f30(25.42))
    ev(T.GASP_T, "mp_gasp", "...the MPs' gasp 'ooooh' as they hold their pegs tighter, in the gap after 'horrors.' (26.07-26.48)", lambda r: C.gasp(r, 5), -13, p=0.0, send=0.15, frame=f30(T.GASP_T))

    # ------------------------------------------------ shot 7: cholera
    ev(T.FLIP_T, "calendar_flip", "@798 the calendar page flips back: soft page 'fwip's, the first in the gap before 'five' (26.07-26.48)", lambda r: S.calendar_flips(r, 2, 0.12, 3200), -15, p=0.3, send=0.1, frame=f30(T.FLIP_T))
    ev(26.66, "calendar_flip2", "@808-815 two more pages (dark, quiet; under 'five years')", lambda r: S.calendar_flips(r, 2, 0.13, 1500), -23, lpf=1500, p=0.35, send=0.08, frame=f30(26.66))
    ev(28.55, "ward_cough", "@840 a sick Londoner coughs in the ward (dark, soft; under 'cholera had killed')", lambda r: M.cough(r, 2, 120), -21, lpf=700, p=-0.5, send=0.1, frame=f30(28.55))
    ev(T.fr(T.TUT1), "tut_dark", "@853 the doctor shakes his head 'tsk' (dark and quiet; under 'killed')", C.tut, -23, lpf=900, p=0.2, send=0.08, frame=T.TUT1)
    ev(28.9, "funeral_cart", "@~870 a tiny funeral cart passes the window: a slow wheel creak and far hoof clops (very quiet, gentle)", lambda r: S.cart_creak(1.9, r), -31, lpf=500, p=0.55, send=0.1, frame=f30(28.9))
    ev(27.58, "ward_cough2", "@810 another weak cough in the gap after 'earlier,' (27.55-27.86)", lambda r: M.cough(r, 1, 135), -19, lpf=900, p=0.5, send=0.1, frame=f30(27.58))
    ev(T.TUT_T, "doctor_tut", "...the doctor's tut 'tsk, tsk' in the gap after 'Londoners.' (30.14-30.44)", C.tut, -11, p=-0.15, send=0.08, frame=f30(T.TUT_T))

    # ------------------------------------------------ shot 8: the rush
    ev(30.5, "yawn", "@915 an MP yawns, lounging in slow motion (a low breathy 'aaah-hum', dark; under 'Nobody')", S.yawn, -22, lpf=700, p=-0.3, send=0.1, frame=915)
    ev(30.92, "paper_rustle", "@927 an MP shakes out his newspaper, feet up (a soft crackle, dark; under 'rushed')", lambda r: S.newspaper(r, 0.5), -22, lpf=1500, p=0.4, send=0.08, frame=f30(30.92))
    ev(T.FLAP_T, "paper_flap", "@940 the newspaper flaps shut: a dry flap in the gap after 'rushed,' (31.24-31.65)", lambda r: S.newspaper(r, 0.3), -14, p=0.4, send=0.08, frame=T.PAPER)
    ev(31.5, "whiff", "@945 a green whiff wafts in: a thin queasy wobble (dark; under 'but a smell')", lambda r: W.stink_wobble(r, 0.8), -25, lpf=700, p=0.0, send=0.1, frame=945)
    ev(fr(T.STAMPEDE[0]), "stampede", "@954-967 they all leap up and sprint, pegs on, hats flying: a stampede of boots (dark, no brightness; under 'smell in Parliament')", lambda r: S.stampede(1.0, r, 5, 1100), -19, lpf=1100, p=0.0, send=0.08, frame=T.STAMPEDE[0])
    ev(31.95, "hats_flap", "@967 hats flapping on the sprint (a leathery 'fwap-fwap', dark)", lambda r: S.hats_flap(0.8, r), -24, lpf=1200, p=-0.3, send=0.08, frame=f30(31.95))
    ev(T.STAMPEDE_TAIL, "stampede_tail", "...the stampede's last boots and flapping hats spilling into the gap after 'Parliament.' (32.67-33.13)", lambda r: S.hats_flap(0.4, r), -16, p=0.3, send=0.1, frame=f30(T.STAMPEDE_TAIL))
    ev(T.RIFFLE_T, "riffle", "@994 the calendar riffles fast: a speeding page flutter, mostly in the gap before 'Within weeks' (32.67-33.13; the frame is 33.13)", lambda r: S.riffle(r, 0.55, 2600), -14, p=0.0, send=0.1, frame=T.RIFFLE)
    ev(fr(T.STAMP), "stamp", "@1023 a big stamp slams on the bill: a heavy desk 'thud' + a papery slap (dark; on 'passed')", lambda r: S.stamp_thud(r, 800), -13, lpf=900, p=0.0, send=0.1, frame=T.STAMP)
    ev(fr(T.COINS[0]), "coin_crash", "@1043-1060 a mountain of coin bags crashes down: bag thumps + a rumble of rolling coins (dark; under 'three million')", lambda r: S.coin_crash(r, 1.4), -18, lpf=1000, p=0.0, send=0.12, frame=T.COINS[0])
    ev(T.CHINKS_T, "coin_chinks", "...and the coins settle with bright little chinks in the gap after 'river.' (36.58-37.01)", lambda r: S.coin_shower(r, 0.9), -15, p=0.2, send=0.25, frame=T.COINS[1])

    # ------------------------------------------------ shot 9: the treasury and the map
    ev(37.06, "cheque_flutter", "@1111 the treasurer waves his cheque: a quick papery flutter (dark, quiet; under 'Luckily')", lambda r: S.cheque_flutter(r, 0.8), -26, lpf=2200, p=0.35, send=0.05, frame=1111)
    ev(fr(T.KACHING[0]), "till_thunk", "@1127 the cheerful 'ka-' of the till drawer (dark; under 'government finally')", S.till_thunk, -17, lpf=900, p=-0.1, send=0.1, frame=T.KACHING[0])
    ev(38.15, "cheque_flutter2", "@1145 the cheque flutters again (dark, quiet)", lambda r: S.cheque_flutter(r, 0.6), -27, lpf=2200, p=0.3, send=0.05, frame=f30(38.15))
    ev(T.KACHING_T, "till_ching", "...and the bright 'CHING' of the till bell in the gap after 'money.' (38.95-39.29; the frame is 37.57)", S.till_ching, -10, p=0.05, send=0.3, frame=T.KACHING[1])
    ev(T.MAP_T, "map_unroll", "@1195 a big map of London unrolls over the treasurer's face: a crackly paper curl (starts in the gap after 'Unluckily,' 39.75-39.96, then low under 'someone had to')", lambda r: C.paper_unroll(r, 0.8), -20, lpf=2400, p=-0.2, send=0.1, frame=T.MAPUN)
    for k, tm_ in enumerate((40.84, 41.26, 41.62)):
        add(Cue(tm_, "pick_tap", f"@{T.PICK[0]}-{T.PICK[1]} a worker's pickaxe taps the clay under the city ({k + 1}/3): a dull iron 'tonk' with the tunnel's echo (dark; under 'sewer under an entire')",
                (lambda r=rr(): (echoed(S.pick_tap(r), 0.5), 0.0)), [-19, -20, -19][k], lpf=1400, p=[-0.3, 0.2, -0.1][k], send=0.0, frame=f30(tm_)))
    add(Cue(T.GULP_T, "gulp", "@1253 the tiny worker gulps at the dark: a round 'glunk' in the gap after 'city.' (42.14-42.71; the frame is 41.77)",
            lambda r=rr(): (echoed(M.gulp(r), 0.35), 0.0), -12, p=0.0, send=0.1, frame=T.PICK[1]))

    # ------------------------------------------------ shot 10: Bazalgette and the sewers
    add(Cue(fr(T.STEPS), "bazalgette_steps", "@1284 Bazalgette strides in with rolled drawings: four confident leather heels on the study floor (dark; under 'That someone was')",
            lambda r=rr(): (S.footsteps(r, 4, 0.34, 0.9), 0.0), -19, lpf=1000, send=0.1, frame=T.STEPS))
    ev(43.7, "drawing_unroll", "@1306-1348 he unrolls the drawing on his desk: a paper curl (dark; under 'engineer named Joseph'), its end flopping flat in the gap before 'Bazalgette' (44.14-44.35)", lambda r: C.paper_unroll(r, 0.62), -21, lpf=1500, p=0.25, send=0.1, frame=T.UNROLL[0] + 8)
    add(Cue(T.DRIP_T, "tunnel_drip", "@1375 the cut to the vast tunnel: a drip with a long echo in the gap before the cut (45.53-45.86)",
            lambda r=rr(): (echoed(M.drip(r, 1000.0), 0.7, 2.8), 0.0), -15, p=-0.2, send=0.0, frame=T.TUNNEL))
    for k, (tm_, pp, nv) in enumerate(((46.3, -0.4, -23), (47.0, 0.35, -23), (47.56, -0.1, -17))):
        add(Cue(tm_, "navvy_shovel", f"@1390 navvies shovel the sewer floor ({k + 1}/3, dark; echoing)",
                (lambda r=rr(): (echoed(C.shovel(r), 0.45), 0.0)), nv, lpf=1100, p=pp, send=0.0, frame=f30(tm_)))
    ev(fr(T.CHUFF) - 0.05, "steam_hiss", "@1466 the beam engine lets off steam (a soft dark 'pssh'; under 'river')", lambda r: C.steam_hiss(1.0, r, 1.0, 1000), -22, lpf=1000, p=0.3, send=0.1, frame=T.CHUFF)
    ev(T.BIRD_T, "birds", "@1487-1499 birdsong at the green edge of London (sparrows + blackbird) in the gap after 'London.' (50.25-50.87)", lambda r: S.birds(1.0, r, "sparrow", 1.5), -16, p=0.0, send=0.3, frame=f30(T.BIRD_T))
    ev(50.3, "blackbird", "...and a blackbird's fluting phrase (same gap)", lambda r: S.birds(0.9, r, "blackbird", 3.0), -18, p=-0.3, send=0.3, frame=f30(50.3))

    # ------------------------------------------------ shot 11: the clean river
    ev(fr(T.INHALE) + 0.03, "inhale1", "@1554 the MPs take deep, happy breaths on the terrace (a soft airy inhale, dark; under 'politicians')", lambda r: S.inhale(r, 0.8, 800), -26, lpf=800, p=-0.3, send=0.1, frame=T.INHALE)
    ev(52.2, "inhale2", "@1566 a second deep contented breath (dark; under 'act.')", lambda r: S.inhale(r, 0.7, 800, 0.8), -30, lpf=800, p=0.3, send=0.1, frame=f30(52.2))
    ev(fr(T.HATTIP), "hat_tip", "@1568 an MP tips his hat to the camera: a soft felt 'fwip' (dark; on 'act.')", S.hat_tip, -29, lpf=700, p=0.2, send=0.1, frame=T.HATTIP)
    ev(T.TEA_T, "teacup", "...the bright 'clink' of the teacup in the gap after 'act.' (52.80-53.12; the frame is 51.8)", S.teacup, -14, p=-0.35, send=0.25, frame=f30(T.TEA_T))
    ev(52.98, "fish_unpeg", "@1593 the fish unpegs its fin: a tiny 'tik-pop' in the same gap", lambda r: S.peg_snap(r, 3400), -17, p=0.3, send=0.15, frame=f30(52.98))
    ev(fr(T.FISH_SNIFF) + 0.15, "fish_sniff", "@1593-1610 the fish takes a big happy sniff (a dark inhale; under 'bad smell')", lambda r: B.sniff(r, 2), -23, lpf=900, p=0.0, send=0.1, frame=T.FISH_SNIFF)
    add(Cue(T.WINK_T, "wink_ting", "@1610 the fish winks: a small bright 'ting' on A7 (in the gap after 'could.' 54.03; the frame is 53.67)",
            lambda r=rr(): (M.wink_ting(r), 0.0), -9, p=0.2, send=0.3, frame=T.WINK))
    ev(54.45, "gull_end", "a far gull over the clean Thames as the picture ends (quiet)", lambda r: W.gull(r, far=0.5), -22, p=-0.4, send=0.3, frame=f30(54.45))
    return Cs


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
