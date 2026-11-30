# Every sound effect + ambience bed of "The Pig War" as a cue list locked to the picture (timeline.py), rendered into one
# stereo SFX stem. Level convention (same as the earlier shorts): each EVENT has a "naive" level (LU relative to the voice
# stem's integrated loudness, measured as the event's max momentary loudness) and is placed SFX_DB = -8 dB under it, plus
# per-cue offsets; ambience BEDS are integrated loudness and not reduced.
# WORD MASKING (the 'car' -> 'cause' lesson): every effect that falls on a spoken word is built dark (low-passed) and low,
# the bright / tonal details (gasp, oinks, kettle whistle, musket cock, bugle, ting, bells, plinks, stamp dust, calendar
# leaves) are moved into the measured narration gaps; cues.md lists each event that was moved off its frame.
import numpy as np
from dsp import (SR, ns, tt, rng, dbg, lp, hp, bp, pan, st, place, fades, widen, make_ir, convolve_st,
                 momentary_max, integrated)
import sfx_gen as G
import sfx_emu as E
import sfx_bat as B
import sfx_whale as W
import sfx_pig as P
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
    ("flags snap (hook)", "74-103", "2.28 / 2.37 s (f68 / f71), the gap after '1859,'", -6, "tonal / bright cloth snap on 'the United States'"),
    ("pig oink", "154-164", "5.82 s (f175), the gap after 'pig,'", 11, "voiced sound on 'Over a pig'; the chewing stays on the frame, dark and low"),
    ("flag snaps (hilltop)", "247-269", "7.88 / 8.02 s (f236 / f241), the gap after 'Island,'", -11, "bright cloth snap on 'a small island'"),
    ("hoe scrapes", "320-344", "10.42 / 10.54 s (f313 / f316), the gap after 'claimed.'", -4, "noisy scrape on 'American farmer'; a dark third scrape stays under 'named'"),
    ("musket cock", "~451", "14.80 s (f444), the gap before 'so he shot it'", -7, "metal clicks on 'so'"),
    ("squealing oink", "467", "15.80 s (f474), the gap after 'it.'", 7, "voiced squeal on 'it.'; the tumble thuds stay on 467, dark"),
    ("kettle steam whistle", "515-521", "17.91 s (f537), the gap after 'company,'", 16, "tonal whistle on 'British company'; the steam hiss stays on the frame, dark"),
    ("ship's horn toot", "683", "22.40 s (f672), the gap before 'The British'", -11, "brass-like tone on 'British'; a very dark long horn stays under 'answered with three'"),
    ("big Marines stamp (extra)", "739-757", "25.62 s (f769), the gap after 'Marines.'", 12, "the three unison stamps on 744 / 751 / 758 stay on frame, dark and low"),
    ("fuse sizzle (loud part)", "836-842", "27.23 s (f817), the gap before 'and not a single shot'", -19, "crackle on 'single shot'; a dark soft sizzle continues under the words"),
    ("bugle call", "896-923", "29.00 s (f870), the gap after 'Luckily,' (the muffled drum roll stays on 896-923)", -26, "brass on 'the pig was the only casualty'"),
    ("pencil tap", "973", "32.30 s (f969), the gap before 'nobody'", -4, "woody tap on 'nobody'"),
    ("question-mark 'huh?' pop", "1019", "34.30 s (f1029), the gap after 'island.'", 10, "tonal pop on 'island'"),
    ("calendar leaves", "1042-1065", "34.43 s (f1033) + 35.69 s (f1071) in the gaps; dark leaves under 'So for 12 years'", -9, "paper noise on 'So for 12'"),
    ("monocle plink", "1238-1265", "41.16 s (f1235), the micro-gap before 'they asked'", -3, "glassy ping on 'they asked'"),
    ("dust puff off the map", "1282", "43.20 s (f1296), the gap after 'it.' (the stamp THUD itself stays on 1282, nothing above ~420 Hz)", 14, "noise on 'settle it'"),
    ("calendar leaf flip", "1303", "43.27 s (f1298), the gap before '1872'", -5, "paper noise on 'In 1872'"),
    ("ship's bell", "1365-1396", "45.25 s (f1357) and 46.90 s (f1407), the gaps around 'the British Marines went home.'", -8, "bell partials on the words"),
    ("flag snaps (finale)", "1424", "47.33 / 47.41 s (f1420 / f1422), the gap before 'Two'", -4, "cloth snap on 'Two'"),
    ("brass fanfare", "1560-1588", "53.30 s (f1599), after 'pig.'", 11, "brass on 'casualty was the pig' (the music's muted trumpet plays the theme under it)"),
]


def cues():
    C = []
    R = rng(1859)
    rr = lambda: rng(int(R.integers(1 << 30)))
    add = C.append
    F = lambda t: int(round(t * T.FPS))

    # ------------------------------------------------ ambience beds (integrated loudness vs the voice stem)
    beds = [
        (0.0, 4.95, "amb_bay_hook", "San Juan Island bay on a bright day: gentle surf, a steady wind over the headland (shot 1)", [surf(0.8), wind(1.0)], -38),
        (4.85, 6.50, "amb_pig_cu", "the pig close-up: a hushed breeze, the bay far off (shot 2)", [surf(0.3, 0.6), wind(0.5, 500)], -44),
        (6.40, 8.20, "amb_island_map", "the map zooms into the island: water, a breath of sea wind (shot 2)", [surf(1.1), wind(0.8)], -39),
        (8.05, 10.45, "amb_flagpoles", "the hilltop with two flagpoles: wind, cloth flutter (shot 2)", [wind(1.0, 800), lambda d, r: pan(G.flag_flutter(d, r) * 0.25, 0.0)], -40),
        (10.30, 15.95, "amb_garden", "Cutlar's potato garden at morning: a soft breeze, sparrows, a few crickets (shot 3)", [wind(0.5, 600), birds(0.9, 0.5), crick(0.35, 2)], -40),
        (15.80, 19.95, "amb_post", "the Hudson's Bay trading post: breeze through the logs, far chatter (shot 4)", [wind(0.7, 600), chatter(5, 0.25)], -42),
        (19.85, 22.75, "amb_beach", "the beach: gentle surf, wind, far gulls (shot 5)", [surf(1.0), wind(0.8)], -39),
        (22.60, 24.65, "amb_bay_ships", "the bay: open water slosh, wind over the three warships (shot 5)", [surf(1.1), wind(0.9)], -39),
        (24.45, 26.25, "amb_deck", "the Marines' deck: water lapping, rigging wind (shot 5)", [surf(0.5, 0.7), wind(0.9, 600)], -42),
        (26.05, 28.95, "amb_standoff", "the standoff valley: wind in the grass, very quiet (shot 6)", [wind(0.8, 600), grass(0.5)], -42),
        (28.85, 31.85, "amb_funeral", "the quiet funeral: a still breeze, a bird or two (shot 7)", [wind(0.5, 500), birds(0.5, 0.25)], -42),
        (31.70, 34.45, "amb_surveyor", "the surveyor's table: room tone, one soft far bird (shot 7)", [room(450, 1.0), birds(0.2, 0.2)], -44),
        (34.25, 36.30, "amb_seasons", "seasons turning: spring birdsong into summer breeze (shot 8)", [wind(0.6, 700), birds(1.0, 0.7)], -39),
        (36.00, 38.70, "amb_camps_play", "the two camps: far friendly chatter, a light breeze (shot 8)", [chatter(8, 0.5), wind(0.5, 700)], -42),
        (38.45, 40.50, "amb_pan_crickets", "the slow pan across the island at dusk: crickets, a warm breeze (shot 8)", [crick(1.0, 3), wind(0.4, 600)], -42),
        (40.30, 45.35, "amb_kaiser_study", "the Kaiser's study: room tone and a slow wall clock tick (shot 9)", [room(550, 1.0), clock(1.0, 0.7)], -40),
        (45.20, 47.15, "amb_bay_goodbye", "the bay at morning: surf, wind, a gull or two (shot 9)", [surf(1.0), wind(0.8)], -39),
        (47.00, 51.60, "amb_flags_cloud", "the flags, warships, soldiers and the war cloud: a rising wind (shot 10)", [wind(1.1, 800), surf(0.4, 0.6)], -39),
        (51.45, T.DUR, "amb_monument", "the monument at golden hour: birds, soft breeze, far surf (shot 10)", [park()], -38),
    ]
    for i, (a, b, name, desc, parts, lvl) in enumerate(beds):
        g = _bed(b - a, 0.35 if a > 0 else 0.4, 0.35 if b < T.DUR - 0.01 else 0.8, parts)
        add(Cue(a, name, desc, (lambda g=g, sd=100 + i: g(sd)), lvl, "bed", send=0.0))

    # ------------------------------------------------ XF air swells
    for f in T.XF:
        add(Cue(fr(f), "xf_air", f"soft air swell through the dissolve @{f}",
                (lambda r=rr(): (G.whoosh(0.7, r, 0.3, 300, 1500, 0.9, 0.2, 0.08), 0.3)), -18, send=0.15, frame=f))

    # ------------------------------------------------ shot 1: the hook
    add(Cue(2.28, "flag_snap", "the first flag snaps taut in the gust (gap after '1859,'; picture @74-103)",
            lambda: (P.flag_snap(rng(74), 1.0), 0.0), -6, p=-0.5, frame=F(2.28)))
    add(Cue(2.37, "flag_snap", "the second flag snaps (still in the gap)",
            lambda: (P.flag_snap(rng(75), 0.8), 0.0), -7, p=0.5, frame=F(2.37)))
    add(Cue(fr(98), "flag_snap_soft", "@98 a third soft snap, dark, under 'and'",
            lambda: (P.flag_snap(rng(98), 0.7), 0.0), -21, p=0.0, lpf=800, frame=98))
    add(Cue(fr(110), "cannon_wheels", "@110-122 the two cannon barrels swing round on creaky wooden wheels (dark, under 'nearly went')",
            lambda: (P.cannon_wheels(0.55, rng(110), 1.0), 0.0), -14, lpf=700, send=0.1, frame=110))
    add(Cue(fr(133), "pig_trot", "@133 the pig's little hooves trot into the frame (dark, soft, under 'war')",
            lambda: (P.trot(rng(133), 0.6, 7.5, 0.4), 0.0), -21, lpf=800, frame=133))
    add(Cue(fr(133) + 0.10, "pig_chew_hook", "@133 happy chewing as he trots in (dark, low, under 'war')",
            lambda: (P.chew(rng(134), 0.5, 4.2, 1.0), 0.0), -24, lpf=700, p=0.0, frame=133))
    add(Cue(4.80, "gasp_both", "@137-147 both sides gasp (two breathy intakes, L and R) in the gap after 'war.'",
            lambda: (ssum(pan(P.gasp(rng(141), 0.26, 1.0), -0.5), pan(P.gasp(rng(142), 0.24, 1.15), 0.55) * 0.9), 0.0), -9, lpf=3500, send=0.15, frame=F(4.80)))
    add(Cue(fr(T.FLASH), "flash_swell", "reverse air swell into the white FLASH @147 (peaks on the frame, in the gap)",
            lambda: (G.whoosh(0.5, rng(147), 0.42, 500, 3500, 0.9, 0.04, 0.3), 0.42), -9, frame=T.FLASH))
    add(Cue(fr(T.FLASH) + 0.02, "flash_pff", "on the flash: a soft muffled 'pfoomf' (sub + dark air), not a bang",
            lambda: (np.pad(B.kick_thump(rng(148), 1.0), (0, ns(0.2))) + lp(B.poof(rng(149)), 900, 2) * 0.5, 0.0), -7, frame=T.FLASH))

    # ------------------------------------------------ shot 2: the pig CU, the map, the flags
    add(Cue(fr(154), "pig_chew", "@154-164 the pig chews its potato in close-up (soft wet munches, dark, under 'Over a pig')",
            lambda: (P.chew(rng(154), 0.75, 3.8, 1.0), 0.0), -17, lpf=900, frame=154))
    add(Cue(5.82, "pig_oink", "the pig's deadpan oink (moved off @154-164 into the gap after 'pig,')",
            lambda: (P.oink(rng(175), 1.0), 0.0), -1, p=0.0, send=0.12, frame=F(5.82)))
    add(Cue(6.40, "map_whoosh", "@194 the map zooms into the island: a whoosh rising in the gap, its tail dark under 'it happened on'",
            lambda: (G.whoosh(1.3, rng(194), 0.55, 350, 2200, 0.9, 0.35, 0.1), 0.55), -15, lpf=700, send=0.15, frame=192))
    add(Cue(7.80, "gull_far", "a far gull over the water (gap after 'Island,')",
            lambda: (W.gull(rng(235), k=2, far=0.35), 0.0), -15, p=-0.5, send=0.3, frame=F(7.80)))
    add(Cue(7.88, "flag_snap", "@242-247 the US flag snaps on the hilltop (moved into the gap after 'Island,')",
            lambda: (P.flag_snap(rng(236), 0.9), 0.0), -11, p=-0.35, frame=F(7.88)))
    add(Cue(8.02, "flag_snap", "@247 the Union Jack snaps beside it (gap)",
            lambda: (P.flag_snap(rng(237), 0.9), 0.0), -11, p=0.35, frame=F(8.02)))
    add(Cue(fr(276), "rope_pull", "@276-293 the two officers tug the map: a rope-pull creak (dark, low, under 'both countries claimed')",
            lambda: (G.creak(0.7, rng(276), 45, 80, G.WOOD, None, 0.2, 0.03, 1.0), 0.0), -24, lpf=500, p=0.0, send=0.08, frame=276))

    # ------------------------------------------------ shot 3: the garden
    add(Cue(10.42, "hoe_scrape", "@320 the hoe scrapes the soil (gap after 'claimed.')",
            lambda: (W.shovel_scrape(rng(312), 0.3), 0.0), -13, p=-0.2, lpf=3000, frame=F(10.42)))
    add(Cue(10.54, "hoe_scrape", "...a second scrape in the gap", lambda: (W.shovel_scrape(rng(316), 0.28), 0.0),
            -17, p=0.1, lpf=3000, frame=F(10.54)))
    add(Cue(fr(338), "hoe_scrape", "@338 one more scrape, dark, under 'named'", lambda: (W.shovel_scrape(rng(338), 0.3), 0.0),
            -21, p=0.0, lpf=900, frame=338))
    add(Cue(fr(320), "crickets", "@320-344 a few crickets in the potato rows (very high, very soft)",
            lambda: (widen(G.crickets(1.4, rng(321), 3), rng(322), 8, 1.0), 0.0), -26, kind="event", frame=320, send=0.0))
    add(Cue(12.76, "pig_snuffle", "@382 the pig snuffles in the dirt (starts in the gap after 'found'; dark under the words)",
            lambda: (P.snuffle(rng(383), 1.6, 5.5, 1.0), 0.0), -21, lpf=1000, p=0.2, frame=F(12.76)))
    for k, tm in enumerate([13.36, 13.62, 13.90, 14.07, 14.32, 14.50]):
        add(Cue(tm, "spud_fly", f"@396-428 a potato flies out of the soil ({k + 1}/6; dark 'thup', under 'a pig in his potato garden')",
                (lambda r=rr(): (W.stick_pop(r), 0.0)), -28, p=[-0.5, 0.4, -0.2, 0.5, 0.0, -0.4][k], lpf=500, frame=F(tm)))
    add(Cue(14.72, "spud_land", "a last spud lands in the dirt (gap after 'garden,')",
            lambda: (W.sand_thud(rng(441), 0.5), 0.0), -13, p=0.3, lpf=1500, frame=F(14.72)))
    add(Cue(14.80, "musket_cock", "@451 the musket is cocked: click-click-clack (moved 6 f early into the gap before 'so he shot')",
            lambda: (P.musket_cock(rng(444)), 0.0), -3, p=0.15, send=0.12, frame=F(14.80)))
    add(Cue(fr(460), "musket_pop", "@460 the BANG: a friendly low 'pomp' (everything above ~450 Hz rolled off), short; the crack is left out",
            lambda: (P.musket_pop(rng(460)), 0.0), -2, lpf=350, send=0.08, frame=460))
    add(Cue(fr(460) + 0.03, "smoke_puff", "@460 the big white smoke puff: a soft dark 'fwoomf' bloom",
            lambda: (P.smoke_puff(rng(461), 1.0, 1.0), 0.0), -12, lpf=650, send=0.1, frame=460))
    add(Cue(fr(467), "pig_tumble", "@467 the pig tumbles away over the fence: soft bouncing thuds (dark, under 'it.')",
            lambda: (P.pig_tumble(rng(467)), 0.0), -24, lpf=700, p=0.4, frame=467))
    add(Cue(15.80, "pig_squeal", "@467 the pig's surprised squealing 'oink' (moved +10 f into the gap after 'it.')",
            lambda: (P.squeal(rng(473), 0.34), 0.0), -2, p=0.45, send=0.15, frame=F(15.80)))

    # ------------------------------------------------ shot 4: the trading post
    add(Cue(fr(494), "fence_creak", "@494 the pig-sized hole in the fence: a woody creak (dark, low, under 'belonged')",
            lambda: (P.fence_creak(rng(494), 0.4), 0.0), -20, lpf=650, p=-0.3, frame=494))
    add(Cue(fr(515), "steam_puffs", "@515-521 Griffin goes red, steam puffs from his ears (soft dark hiss, under 'British company')",
            lambda: (P.steam_hiss(0.85, rng(515), 1.0), 0.0), -19, lpf=1100, p=0.0, frame=515))
    add(Cue(17.91, "kettle_whistle", "@521 Griffin's steam whistle, kettle-like (moved +16 f into the gap after 'company,')",
            lambda: (P.steam_whistle(rng(537), 0.27), 0.0), -5, p=0.0, send=0.1, frame=F(17.91)))
    add(Cue(fr(566), "foot_stomp", "@566 Griffin stamps his foot (dark round thump, under 'Company')",
            lambda: (P.stomp(rng(566), 1.0), 0.0), -13, lpf=450, p=-0.1, frame=566))

    # ------------------------------------------------ shot 5: the landing, the warships, the Marines
    add(Cue(19.45, "rowing", "@602-662 the rowboat of American soldiers pulls in: oarlocks creak, oars dip (starts in the gap before 'Soon'; dark)",
            lambda: (P.rowing(2.2, rng(602), 0.95), 0.0), -22, lpf=1300, p=0.0, send=0.1, frame=F(19.45)))
    add(Cue(20.10, "boat_landing", "@602 the boat's keel grinds up the sand (dark, under 'Soon')",
            lambda: (P.boat_landing(rng(603)), 0.0), -18, lpf=800, send=0.08, frame=F(20.10)))
    add(Cue(fr(620), "boots_sand", "@615-662 boots on the sand as the soldiers leap out (dark thuds)",
            lambda: (P.boots_on_sand(1.1, rng(620), 5), 0.0), -22, lpf=700, frame=620))
    add(Cue(fr(645), "flag_plant", "@~640 Pickett plants the Stars and Stripes: a soft pole thunk (dark)",
            lambda: (W.sand_thud(rng(645), 0.9), 0.0), -17, lpf=500, p=0.0, frame=645))
    add(Cue(22.40, "ship_horn_toot", "@683 a short ship's horn toot as the warships appear (moved 11 f early into the gap before 'The British')",
            lambda: (P.ship_horn(rng(671), 0.26, 130.0), 0.0), -5, lpf=1000, p=0.0, send=0.15, frame=F(22.40)))
    add(Cue(fr(690), "ship_horn_long", "@690-712 a long low horn from the line of warships (very dark, under 'answered with three')",
            lambda: (P.ship_horn(rng(690), 1.2, 82.0), 0.0), -18, lpf=360, p=0.0, send=0.15, frame=690))
    add(Cue(fr(683), "funnel_chuffs", "@683-712 the three warships' steam funnels chuff in a line (soft, dark, L-C-R)",
            lambda: (P.funnel_chuffs(2.0, rng(683), 3, 2.4), 0.0), -24, lpf=700, send=0.1, frame=683))
    for k, tm in enumerate([24.80, 25.03, 25.27]):
        add(Cue(tm, "marines_stomp", f"@{[744, 751, 758][k]} the Marines stamp to attention in unison ({k + 1}/3, dark, under 'hundreds of Marines')",
                (lambda r=rr(): G.column_stomp(r, 0.9, 0, 26, 0.006, 0.7, 1.0)), -17 - k * 0.5, lpf=420, send=0.1, frame=F(tm)))
    add(Cue(25.62, "marines_stomp_big", "@769 the final big unison stamp in the gap after 'Marines.'",
            lambda: G.column_stomp(rng(769), 1.1, 1, 30, 0.006, 0.8, 1.0), -4, lpf=1800, send=0.12, frame=F(25.62)))

    # ------------------------------------------------ shot 6: the standoff
    for k, tm in enumerate([26.33, 26.55, 26.76]):
        add(Cue(tm, "shovel", f"@799-808 a shovel digs in ({k + 1}/3; dark, under 'dug in')",
                (lambda r=rr(): (W.shovel_scrape(r, 0.3), 0.0)), -26, p=[-0.5, 0.4, -0.1][k], lpf=700, frame=F(tm)))
    for k, tm in enumerate([26.62, 26.84, 27.02, 27.22]):
        add(Cue(tm, "sandbag", f"@785-816 a sandbag thuds onto the wall ({k + 1}/4; the last one in the gap)",
                (lambda r=rr(): (P.sandbag(r), 0.0)), -18 if k < 3 else -9, p=[-0.4, 0.45, -0.2, 0.35][k], lpf=450 if k < 3 else 900, frame=F(tm)))
    add(Cue(27.23, "fuse_sizzle1", "@836 the long fuse sputters on the American cannon, loud only in the gap before 'and not a single shot'",
            lambda: (P.fuse_sizzle(0.23, rng(816)), 0.0), -9, p=-0.4, send=0.05, frame=F(27.23)))
    add(Cue(27.55, "fuse_sizzle2", "@828-851 ...the sizzle carries on, dark and low, under 'not a single shot was'",
            lambda: (P.fuse_sizzle(0.82, rng(828)), 0.0), -25, lpf=1800, p=-0.4, send=0.05, frame=F(27.55)))
    add(Cue(fr(851), "fuse_stomp", "@851 a soldier calmly stamps the fuse out (dark thump, under 'was')",
            lambda: (P.stomp(rng(851), 0.8), 0.0), -14, lpf=450, p=-0.4, frame=851))
    add(Cue(28.36, "tumbleweed", "@856 a tumbleweed rolls across no-man's-land (dry rustle, very dark under 'was fired')",
            lambda: (P.tumbleweed(1.5, rng(856)), 0.0), -25, lpf=1200, p=0.2, frame=F(28.36)))
    add(Cue(28.62, "bird_tweet", "@856 a bird chirps (tiny, soft, under the tail of 'fired')",
            lambda: (P.bird_tweet(rng(857)), 0.0), -23, p=0.45, lpf=3500, frame=F(28.62)))

    # ------------------------------------------------ shot 7: the funeral and the surveyor
    add(Cue(29.00, "bugle_call", "@896 the funeral bugle's comic call (moved into the gap after 'Luckily,'): three notes and a droop",
            lambda: (P.bugle([(0.0, 0.08, 67), (0.10, 0.08, 67), (0.20, 0.13, 72)], rng(896), 0.55, "soft"), 0.0), -8, p=-0.1, send=0.2, frame=F(29.0)))
    add(Cue(29.46, "drum_roll", "@896-923 a muffled ceremonial drum roll under 'the pig was the only casualty' (dark, crescendo)",
            lambda: (P.drum_roll(1.7, rng(897), 0.25, 0.7), 0.0), -20, lpf=900, p=0.15, send=0.1, frame=F(29.46)))
    add(Cue(31.41, "drum_tap", "@923 a last soft drum tap after 'casualty.'",
            lambda: (P.drum_tap(rng(923), 0.7), 0.0), -12, p=0.15, lpf=2500, frame=F(31.40)))
    add(Cue(31.42, "halo_ting", "the halo-and-wings ghost: a tiny angelic 'ting' (gap after 'casualty.')",
            lambda: (P.halo_ting(rng(932)), 0.0), -9, p=0.3, send=0.3, frame=F(31.46)))
    add(Cue(31.45, "wing_flap", "...and a soft wing flap (gap)",
            lambda: (P.wing_flap(rng(933))[: ns(0.24)], 0.0), -17, p=-0.2, lpf=2500, frame=F(31.55)))
    add(Cue(32.30, "pencil_tap", "@973 the officers' pencil taps the table (moved +4 f into the gap before 'nobody')",
            lambda: (W.easel_tap(rng(968))[: ns(0.2)], 0.0), -7, p=-0.2, lpf=2500, frame=F(32.30)))
    add(Cue(34.30, "question_pop", "@1019 the big question mark pops up over the island: a rising 'huh?' + bubble (moved +10 f into the gap after 'island.')",
            lambda: (P.question_pop(rng(1029)), 0.0), -5, p=0.0, send=0.2, frame=F(34.30)))

    # ------------------------------------------------ shot 8: twelve years
    add(Cue(34.43, "leaves_a", "@1042 calendar leaves start flying off the wall (a first flurry in the gap before 'So for')",
            lambda: (P.leaf_flurry(0.15, rng(1042), 3), 0.0), -10, p=0.0, send=0.1, frame=F(34.49)))
    add(Cue(35.02, "leaves_b", "@1042-1065 more leaves flip off the wall (dark, low, under 'So for 12 years')",
            lambda: (P.leaf_flurry(0.55, rng(1044), 5), 0.0), -26, lpf=1800, send=0.05, frame=F(34.80)))
    add(Cue(35.69, "leaves_c", "@1065 the last leaves in the gap after 'years,'",
            lambda: (P.leaf_flurry(0.26, rng(1066), 5), 0.0), -9, p=0.0, send=0.1, frame=F(35.66)))
    add(Cue(37.30, "cards_shuffle", "@1118 soldiers shuffle cards (dark and low, under 'shared one')",
            lambda: (P.card_shuffle(rng(1118), 0.5), 0.0), -22, lpf=2200, p=-0.3, frame=F(37.30)))
    add(Cue(38.24, "cards_shuffle2", "@1135 one more shuffle in the gap after 'island,'",
            lambda: (P.card_shuffle(rng(1135), 0.3), 0.0), -12, lpf=4000, p=0.3, frame=F(38.24)))
    add(Cue(36.45, "friendly_laugh_far", "@1118-1135 a bit of trading and friendly chatter: a far 'hey!' (dark, under 'from both countries')",
            lambda: (lp(G.hurrah(rng(1090), 150, 1.0), 1600, 2) * 0.5, 0.0), -26, p=0.5, lpf=1500, send=0.2, frame=F(36.45)))

    # ------------------------------------------------ shot 9: the Kaiser
    add(Cue(41.16, "monocle_plink", "@1238-1265 the monocle glints: a tiny glassy 'plink' (moved into the micro-gap before 'they asked')",
            lambda: (P.monocle_plink(rng(1234)), 0.0), -13, p=0.25, send=0.2, frame=F(41.12)))
    add(Cue(fr(1282), "stamp_thud", "@1282 the Kaiser's big red STAMP: a dark round THUD (sub + desk; nothing above ~420 Hz), under 'settle'",
            lambda: (P.stamp_thud(rng(1282)), 0.0), -2, lpf=420, send=0.1, frame=1282))
    add(Cue(43.20, "dust_puff", "@1282 the dust puff off the map (moved into the gap after 'it.')",
            lambda: (P.dust_poof(rng(1283), 1.0), 0.0), -12, p=0.0, lpf=1500, frame=F(43.14)))
    add(Cue(43.27, "leaf_flip", "@1303 a calendar leaf flips (gap before '1872')",
            lambda: (P.leaf_flip(rng(1298), 1.0), 0.0), -11, p=0.1, frame=F(43.27)))
    add(Cue(45.25, "ship_bell_a", "@1365 a ship's bell rings (gap before 'the British Marines')",
            lambda: (fades(P.ship_bell(rng(1357), 2, 0.2)[: ns(0.3)], 0.0, 0.12), 0.0), -10, p=-0.3, send=0.2, frame=F(45.25)))
    add(Cue(45.20, "rowing_out", "@1365-1396 the Marines row away: oars creaking and dipping (dark, under 'the British Marines went home')",
            lambda: (P.rowing(1.9, rng(1365), 1.0), 0.0), -23, lpf=1100, p=0.0, send=0.1, frame=F(45.2)))
    add(Cue(45.95, "waves_goodbye", "@1376-1396 shakos wave goodbye (soft cloth swishes, dark, under 'Marines went home')",
            lambda: (P.flap_cloth(rng(1376), 0.8, 4), 0.0), -25, lpf=1100, p=0.3, frame=F(45.95)))
    add(Cue(46.90, "ship_bell_b", "@1396 the ships' bells clang farewell (gap after 'home.')",
            lambda: (fades(P.ship_bell(rng(1407), 2, 0.34, 880.0)[: ns(0.5)], 0.0, 0.2), 0.0), -9, p=0.35, send=0.25, frame=F(46.90)))
    add(Cue(46.92, "waves_goodbye2", "the Americans wave back from the shore (gap after 'home.')",
            lambda: (P.flap_cloth(rng(1408), 0.4, 3), 0.0), -15, lpf=3000, p=-0.4, frame=F(46.92)))

    # ------------------------------------------------ shot 10: the finale
    add(Cue(47.33, "flag_snap", "@1424 the American flag snaps (gap before 'Two'; 4 f early)",
            lambda: (P.flag_snap(rng(1419), 1.1), 0.0), -9, p=-0.45, frame=F(47.33)))
    add(Cue(47.41, "flag_snap", "@1424 and the Union Jack, right behind (gap, 2 f early)",
            lambda: (P.flag_snap(rng(1421), 1.1), 0.0), -9, p=0.45, frame=F(47.41)))
    add(Cue(48.40, "ship_horn_toot", "@1462 a line of warships: a short horn toot in the gap after 'powers,'",
            lambda: (P.ship_horn(rng(1452), 0.26, 110.0), 0.0), -6, lpf=1000, send=0.15, frame=F(48.40)))
    add(Cue(48.68, "funnel_chuffs", "@1462 warships steaming past (soft dark chuffs, under 'warships')",
            lambda: (P.funnel_chuffs(1.4, rng(1462), 3, 2.2), 0.0), -22, lpf=800, frame=F(48.68)))
    add(Cue(49.25, "marching", "@1499 a line of soldiers marches (first steps in the gap before 'soldiers', then dark and low under the words)",
            lambda: (P.marching(1.4, rng(1499), 2.1, 18), 0.0), -15, lpf=700, send=0.1, frame=F(49.25)))
    add(Cue(50.22, "war_swirl", "@1516-1526 the giant war cloud swirls: wind roar, low rumble, far thunder (dark, under 'a whole war')",
            lambda: (P.war_swirl(1.3, rng(1516)), 0.0), -14, lpf=650, send=0.12, frame=F(50.22)))
    add(Cue(53.30, "fanfare", "@1560-1588 the ceremonial fanfare for the pig monument, brass (in the gap after 'pig.')",
            lambda: (P.fanfare([(0.0, 0.18, 74), (0.2, 0.18, 78), (0.4, 0.7, 81)], rng(1595), 0.6), 0.0), -9, p=0.0, send=0.3, frame=F(53.16)))
    add(Cue(53.45, "applause_soft", "@1560-1588 a soft ripple of applause for the monument (after 'pig.')",
            lambda: (lp(G.applause(1.6, rng(1596), 16), 2800, 2) * np.hanning(ns(1.6))[None, :] ** 0.5, 0.0), -22, send=0.2, frame=F(53.25)))
    add(Cue(fr(1610), "wink_ting", "@1610 the real pig winks at the camera: a small, very high 'ting' (E8 over a soft E7)",
            lambda: (W.wink_ting(rng(1610)), 0.0), -3, p=0.3, send=0.25, frame=1610))
    add(Cue(53.90, "pig_oink_happy", "a tiny happy oink after the wink",
            lambda: (P.oink(rng(1617), 1.1, 0.34), 0.0), -10, p=0.1, send=0.2, frame=F(53.90)))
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
