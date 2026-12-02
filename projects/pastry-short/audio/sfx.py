# Every sound effect + ambience bed of "The War of the Bucket" as a cue list locked to the picture (timeline.py), rendered into one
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
import sfx_bucket as X
import timeline as T

N = ns(T.DUR)
SFX_DB = -6.0                      # chill style: SFX tamed; key hits get their level back via `naive`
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
    ("crowd cheer (clear, voiced)", "115", "4.10 s (f123), the gap after 'battle,'", 8, "voiced hurrahs on 'a battle'; a dark murmur of cheering stays on 115"),
    ("bucket handle clank", "162", "5.60 s (f168), the gap after 'bucket.'", 6, "tonal iron clank on 'a bucket'; the dark thud stays on 155"),
    ("cute 'ting' on the lift", "162", "5.68 s (f170), the gap after 'bucket.'", 8, "bell tone on the word 'bucket'"),
    ("steam puffs at the rival cities", "281-292", "dark on the frames", 0, "kept dark and low under 'rival cities'"),
    ("domino clatter (bright half)", "605-612", "20.86 s (f626), the gap after 'anyway,'", 21, "metal helmet bongs + rolling helmet on 'lost anyway'; a dark clatter stays on 605"),
    ("boing of the little army", "587", "19.27 s (f578), the gap before 'Unluckily'", -9, "tonal boing on 'Unluckily'"),
    ("trophy ping", "653", "22.15 s (f664), the gap after 'trophy,'", 11, "glock ping on 'trophy'; a dark cup pop stays on 653"),
    ("hook glow ting", "802", "27.17 s (f815), the gap after 'cathedral,'", 13, "bell tone on 'their cathedral'"),
    ("camera clicks (bright pair)", "830-864", "27.15-27.32 s (f815-820), the gap before 'Modena'", -12, "bright shutter transients on 'Modena still shows it off'; dark soft clicks stay on 830-862"),
    ("flag fwap + calendar flip (bright)", "929 / 953", "31.33 / 31.50 s (f940 / f945), the gap after 'castle,'", 11, "paper / cloth transients on 'castle' and 'three'; dark versions stay on the frames"),
    ("quill flourish (bright)", "1036", "35.00 s (f1050), the gap after 'funnier.'", 14, "scratch band on 'funnier'; a dark scratch stays on 1036"),
    ("page sparkle", "1118", "37.62 s (f1129), the gap after 'war,'", 11, "tonal sparkle on 'the whole war'; a dark dust puff stays on 1118"),
    ("curtain rise (bright)", "1177", "39.00 s (f1170), the gap before 'Even'", -7, "cloth swish on 'Even'"),
    ("applause (bright half)", "1211", "40.95 s (f1228), the gap after 'it.'", 17, "hand claps on 'made about it'; a dark applause stays on 1211"),
    ("aria 'ahh' hint", "1186", "39.54 s (f1186) ON the word 'opera', soft and dark", 0, "no gap exists; a synthesized 'ahh' held >= 12 dB under the voice"),
]


def cues():
    C = []
    R = rng(1325)
    rr = lambda: rng(int(R.integers(1 << 30)))
    add = C.append
    F = lambda t: int(round(t * T.FPS))
    K = X

    def ev(t, name, desc, gen, naive, **kw):
        kw.setdefault("frame", F(t))
        add(Cue(t, name, desc, gen, naive, **kw))

    # ------------------------------------------------ ambience beds (integrated loudness vs the voice stem)
    beds = [
        (0.0, 5.0, "amb_battlefield", "the muddy valley: a breeze, a far crowd, a distant shout (shot 1)", [wind(0.5, 600), chatter(9, 0.7)], -38),
        (4.85, 8.10, "amb_well_square", "the red city's square: a hushed breeze, sparrows (shot 1)", [wind(0.35, 500), birds(0.8, 0.45), chatter(3, 0.4)], -40),
        (7.85, 12.0, "amb_two_cities", "two hill-top cities across the valley: wind, far birds (shot 2)", [wind(0.5, 600), birds(0.6, 0.35)], -41),
        (11.75, 16.9, "amb_gate", "Bologna's gate: a big army's murmur and spear rattle (shot 3)", [chatter(14, 0.9), wind(0.35, 600)], -37),
        (16.6, 21.2, "amb_charge", "the battlefield: wind, distant banners (shot 4)", [wind(0.55, 700), chatter(8, 0.6), grass(0.3)], -39),
        (20.95, 25.3, "amb_well", "the well in the square: a hush, birds, a distant crowd (shot 5)", [wind(0.3, 500), birds(0.7, 0.4), chatter(4, 0.4)], -41),
        (25.1, 29.2, "amb_cathedral", "Modena's cathedral tower: bells far off, a crowd murmur, a breeze (shot 6)", [wind(0.4, 600), chatter(6, 0.6), birds(0.5, 0.3)], -40),
        (28.95, 33.4, "amb_castle", "the hill-top castle: wind and flags, sparrows (shot 7)", [wind(0.6, 650), birds(0.5, 0.3)], -41),
        (33.1, 35.5, "amb_desk", "the poet's desk: room tone, a slow clock (shot 7)", [room(450, 1.0), clock(0.8, 0.5)], -42),
        (35.3, 39.1, "amb_page", "the glowing page: a hushed airy hum (shot 8)", [wind(0.25, 400), room(420, 0.6)], -45),
        (38.9, 41.3, "amb_opera", "the little opera house: a hall murmur, room tone (shot 9)", [chatter(8, 0.6), room(500, 0.8)], -41),
        (41.1, T.DUR, "amb_dusk", "the quiet valley at dusk: a soft breeze, far crickets (shot 10)", [wind(0.4, 500), crick(0.35, 2)], -41),
    ]
    for i, (a, b, name, desc, parts, lvl) in enumerate(beds):
        g = _bed(b - a, 0.35 if a > 0 else 0.4, 0.35 if b < T.DUR - 0.01 else 0.8, parts)
        add(Cue(a, name, desc, (lambda g=g, sd=100 + i: g(sd)), lvl, "bed", send=0.0))

    # ------------------------------------------------ XF air swells
    for f in T.XF:
        add(Cue(fr(f), "xf_air", f"soft air swell through the dissolve @{f}",
                (lambda r=rr(): (G.whoosh(0.7, r, 0.3, 300, 1500, 0.9, 0.2, 0.08), 0.3)), -23, send=0.15, frame=f, lpf=1200))

    # ------------------------------------------------ shot 1: the hook (0-248)
    ev(0.02, "battle_clash", "@0-115 the two armies clash in a comic cloud: bonking shields and helmets (dark, low, under '1325, an Italian army lost a battle')",
       lambda: (K.clash_cloud(3.85, rng(1), 4.5, 1.0), 0.0), -23, lpf=900, send=0.12)
    ev(fr(115), "cheer_dark", "@115 the little blue-green army cheers: a dark murmur of hurrahs (under 'a battle')",
       lambda: (K.cheer(1.0, rng(115), 6), 0.0), -27, lpf=1000, send=0.15, frame=115)
    ev(4.10, "cheer_gap", "@115 the cheer's clear voiced hurrahs (moved 8 f into the gap after 'battle,')",
       lambda: (fades(K.cheer(0.40, rng(123), 5)[:, : ns(0.30)], 0.01, 0.12), 0.0), -14, send=0.2)
    for k, tm in enumerate([4.68, 4.86, 5.04]):
        ev(tm, "tiptoe_step", f"@{F(tm)} tiptoeing steps toward the well {k + 1}/3 (soft dark pats, under 'the winners stole')",
           (lambda r=rr(): (G.stroll_step(r, 0.2), 0.0)), -29, lpf=700, p=[-0.2, 0.1, -0.1][k])
    ev(fr(145), "rope_creak", "@145-155 the rope creaks as the bucket is lifted (dark, under 'stole a')",
       lambda: (K.rope_creak(0.6, rng(145), 45, 90), 0.0), -24, lpf=650, p=-0.1, send=0.1)
    ev(fr(155), "bucket_thud", "@155 the bucket's wooden thud as it is hugged (dark, under 'a')",
       lambda: (K.wood_thud(rng(155), 1.0, 130.0), 0.0), -25, lpf=380, send=0.1)
    ev(5.66, "bucket_clank", "@162 the iron handle clanks and drips (moved 6 f into the gap after 'bucket.')",
       lambda: (K.bucket_clank(rng(168)), 0.0), -19, p=0.1, send=0.2)
    ev(5.62, "lift_ting", "@162 a cute bell 'ting' as the bucket fills the frame (moved 8 f into the gap after 'bucket.')",
       lambda: (K.ting(rng(170), 1975.5, 1.0), 0.0), -12, p=0.25, send=0.25)
    ev(fr(179), "glow_swell", "@179-225 the bucket glows: a hushed airy swell with soft glints (dark, under 'People still call it the war')",
       lambda: (M.magic_swell(1.6, rng(179), 5), 0.0), -24, lpf=1500, send=0.25, frame=179)
    ev(fr(T.FLASH), "flash_swell", "reverse air swell into the white FLASH @238 (peaks on the frame, in the gap)",
       lambda: (G.whoosh(0.5, rng(238), 0.42, 500, 3500, 0.9, 0.04, 0.3), 0.42), -9, frame=T.FLASH)
    ev(fr(T.FLASH) + 0.02, "flash_pff", "on the flash: a soft muffled 'pfoomf' (sub + dark air), not a bang",
       lambda: (np.pad(B.kick_thump(rng(239), 1.0), (0, ns(0.2))) + lp(B.poof(rng(240)), 900, 2) * 0.5, 0.0), -7, frame=T.FLASH)

    # ------------------------------------------------ shot 2: the two cities (248-355)
    for k, f_ in enumerate([281, 288]):
        ev(fr(f_), "steam_puff", f"@{f_} the cities puff steam at each other ({k + 1}/2; dark soft hiss, under 'rival cities')",
           (lambda r=rr(): (P.steam_hiss(0.5, r, 1.0), 0.0)), -26, lpf=800, p=[-0.5, 0.5][k], frame=f_)
    ev(fr(317), "banner_bologna", "@317 the red banner waves over Bologna (dark cloth 'fwap', under 'Bologna')",
       lambda: (P.flag_snap(rng(317), 1.0), 0.0), -26, lpf=800, p=-0.5, frame=317)
    ev(fr(334), "banner_modena", "@334 the blue-green banner with a golden bucket over Modena (dark 'fwap', under 'Modena')",
       lambda: (P.flag_snap(rng(334), 1.0), 0.0), -26, lpf=800, p=0.5, frame=334)

    # ------------------------------------------------ shot 3: the march (355-500)
    ev(fr(377), "spear_forest", "@377-410 the camera pulls back on the sea of spears: a soft rattle (dark, under 'army several times bigger')",
       lambda: (fades(G.rattle(1.2, rng(377), 28, np.exp(-np.linspace(0, 1, ns(1.2)) * 1.2), heavy=True) * 0.5, 0.2, 0.3), 0.0), -26, lpf=1100, send=0.1, frame=377)
    for k in range(5):
        tm = fr(437) + 0.37 * k
        ev(tm, "army_stomp", f"@{F(tm)} the army stomps out of the gate ({k + 1}/5; dark boot thumps, under 'marched out to teach')",
           (lambda r=rr(), k=k: (K.stomps_col(r, 18, 0.8 + 0.06 * k))), -22 + k * 0.7, lpf=550, p=[-0.1, 0.1, 0.0, 0.1, -0.1][k], send=0.08)
    ev(fr(458), "finger_wag", "@458-482 the captain wags a gloved finger (a dark cloth swish, under 'teach Modena')",
       lambda: (P.flap_cloth(rng(458), 0.5, 2), 0.0), -28, lpf=900, p=-0.2, frame=458)

    # ------------------------------------------------ shot 4: the battlefield (500-630)
    ev(fr(505), "charge_march", "@505-575 the red army charges proudly (dark marching thumps, under 'Luckily for Bologna, they had the bigger army')",
       lambda: (P.marching(2.2, rng(505), 2.3, 22), 0.0), -23, lpf=500, send=0.1, frame=505)
    ev(19.27, "pop_boing", "@587 the little army pops up with a bounce (moved 9 f early into the gap before 'Unluckily'; picture @587)",
       lambda: (fades(E.spring_boing(rng(578), 0.3)[: ns(0.28)], 0.003, 0.08), 0.0), -13, p=0.2, send=0.12)
    ev(fr(605), "domino_dark", "@605-612 the red soldiers tumble like dominoes: a dark comic clatter (under 'lost anyway')",
       lambda: (K.domino_clatter(rng(605), 0.9), 0.0), -22, lpf=650, send=0.12, frame=605)
    ev(20.86, "domino_bright", "@605-612 the last bongs and the rolling helmets (moved 21 f into the gap after 'anyway,')",
       lambda: (fades(K.domino_clatter(rng(626), 0.5)[:, ns(0.18): ns(0.5)], 0.01, 0.1), 0.0), -14, p=0.0, send=0.15)
    ev(fr(612), "feather_droop", "@612 the captain's feather droops: a soft airy sigh (dark, under 'anyway')",
       lambda: (lp(G.whoosh(0.5, rng(612), 0.15, 300, 900, 0.9, 0.3, 0.05), 700, 2), 0.0), -28, lpf=700, p=0.3, frame=612)

    # ------------------------------------------------ shot 5: the well (630-755)
    ev(fr(653), "cup_pop", "@653 the little trophy cup pops up: a dark round 'bloop' (under 'trophy')",
       lambda: (W.bloop(rng(653)), 0.0), -27, lpf=800, p=0.1, frame=653)
    ev(22.15, "trophy_ping", "@653 the golden trophy ping (moved 11 f into the gap after 'trophy,')",
       lambda: (K.trophy_ping(rng(664)), 0.0), -15, p=0.15, send=0.25)
    for k, tm in enumerate([22.62, 22.97, 23.32, 23.67]):
        ev(tm, "captain_step", f"@{F(tm)} the captain strolls with the bucket swinging ({k + 1}/4; a dark soft step, under 'winners took home a wooden')",
           (lambda r=rr(): (G.stroll_step(r, 0.3), 0.0)), -28, lpf=650, p=[-0.2, 0.0, 0.2, 0.0][k])
    for k, tm in enumerate([22.80, 23.45]):
        ev(tm, "bucket_swing", f"@{F(tm)} the bucket swings on its rope: a dark handle clank (under 'took home' / 'wooden')",
           (lambda r=rr(): (K.bucket_clank(r, 0.8), 0.0)), -27, lpf=1000, p=0.15, send=0.1)
    ev(fr(703), "bucket_drip", "@703-709 close-up of the dripping bucket: soft water drips (dark, under 'wooden bucket')",
       lambda: (fades(G.bubbles(0.8, rng(703), 5.0, 600, 2200, (0.006, 0.02), rise=(4, 10)) * 0.8, 0.02, 0.3), 0.0), -29, lpf=1500, frame=703)
    ev(fr(729), "empty_well", "@729-742 the sad empty well: a dangling rope creaks (dark, low, under 'a Bologna well')",
       lambda: (K.rope_creak(0.9, rng(729), 30, 55), 0.0), -26, lpf=500, p=-0.2, send=0.1, frame=729)

    # ------------------------------------------------ shot 6: the tower (755-872)
    ev(fr(765), "tower_hoist", "@765-802 workers haul the bucket up the tower: a rope + pulley creak and timber thumps (dark, under 'hung it in the tower of their')",
       lambda: (M.hoist(1.6, rng(765)), 0.0), -21, lpf=650, send=0.1, frame=765)
    ev(fr(790), "hook_thunk", "@785-802 the bucket settles on its hook: a dark wooden knock (under 'tower of their')",
       lambda: (K.wood_thud(rng(790), 0.9, 110.0), 0.0), -18, lpf=450, send=0.1, frame=790)
    ev(27.17, "hook_ting", "@802 the bucket glows on its hook: a cute 'ting' (moved 13 f into the gap after 'cathedral,')",
       lambda: (K.ting(rng(815), 1568.0, 1.0), 0.0), -15, p=-0.2, send=0.25)
    for k, tm in enumerate([27.22, 27.36]):
        ev(tm, "click_bright", f"@{F(tm)} a tourist's phone shutter, clear (moved 12-15 f early into the gap before 'Modena')",
           (lambda r=rr(): (K.shutter(r, 1.0), 0.0)), -14, p=[-0.4, 0.4][k], send=0.1)
    for k, f_ in enumerate([830, 838, 846, 852, 858, 863]):
        ev(fr(f_), "click_dark", f"@{f_} tourist shutter clicks ({k + 1}/6; dark, soft, under 'Modena still shows it off today')",
           (lambda r=rr(): (K.shutter(r, 1.0), 0.0)), -28, lpf=1300, p=[-0.5, 0.4, -0.2, 0.5, 0.0, -0.4][k], frame=f_)
    ev(fr(840), "crowd_filein", "@830-864 the crowd files in: soft footsteps and a murmur (dark, under 'Modena still shows')",
       lambda: (W.crowd(1.2, rng(840), 6, 1.0), 0.0), -31, lpf=1100, send=0.15, frame=840)

    # ------------------------------------------------ shot 7: the castle, the poet (872-1030)
    ev(fr(895), "flag_flip", "@895-929 the castle flag flips from red to blue-green: a dark cloth flap (under 'real war was about a')",
       lambda: (K.flag_flip(rng(897), 1.0), 0.0), -28, lpf=750, p=0.1, send=0.1, frame=895)
    ev(fr(915), "flag_flip2", "@915 the flag snaps taut: a second dark fwap (under 'about a')",
       lambda: (K.flag_flip(rng(915), 1.0), 0.0), -26, lpf=700, p=0.1, frame=915)
    ev(fr(906), "castle_cheer", "@906-929 tiny Modena soldiers cheer on the walls (a dark far murmur, under 'about a castle')",
       lambda: (K.cheer(1.0, rng(906), 6), 0.0), -29, lpf=900, p=0.3, send=0.2, frame=906)
    ev(31.33, "flag_fwap_clear", "@929 the last flag fwap (moved 11 f into the gap after 'castle,')",
       lambda: (K.flag_flip(rng(940), 0.8), 0.0), -15, p=0.2, send=0.12)
    ev(31.50, "calendar_flip_clear", "@953 the calendar leaf flips, clear (moved 7 f early into the gap after 'castle,')",
       lambda: (P.leaf_flip(rng(945), 1.0), 0.0), -13, p=0.2, send=0.1)
    ev(fr(960), "season_whirl", "@953-971 seasons and decades whirl: leaves flurry + a soft whoosh (dark, under 'three centuries later')",
       lambda: (ssum(P.leaf_flurry(0.6, rng(960), 6), G.whoosh(0.9, rng(961), 0.5, 250, 1200, 0.9, 0.3, 0.1) * 0.5), 0.0), -27, lpf=900, p=0.0, frame=960)
    ev(fr(1010), "bulb_bwip", "@1004-1022 the lightbulb pictogram lights up: a tiny dark 'bwip' (under 'decided the')",
       lambda: (W.bloop(rng(1010)), 0.0), -28, lpf=900, p=-0.2, send=0.1, frame=1010)
    ev(fr(1036), "quill_dark", "@1036 the poet writes with a flourish: a dark steel-nib scratch (under 'funnier')",
       lambda: (E.pen_scratch(0.45, rng(1036), 7.0), 0.0), -22, lpf=2600, p=-0.2, frame=1036)
    ev(35.00, "quill_flourish", "@1036 the flourish's clear scratch + full stop (moved 14 f into the gap after 'funnier.')",
       lambda: (E.pen_flourish(rng(1050), 0.34), 0.0), -12, p=0.0, send=0.1)

    # ------------------------------------------------ shot 8: the page (1030-1170)
    ev(fr(1064), "page_glow", "@1064 the poet's page glows: a hushed airy shimmer (dark, under 'poem made the')",
       lambda: (K.page_glow(1.4, rng(1064)), 0.0), -23, lpf=1500, send=0.25, frame=1064)
    ev(fr(1083), "bucket_pop", "@1083 the tiny bucket pops out of the page (a dark round pop, under 'bucket')",
       lambda: (K.bucket_pop(rng(1083)), 0.0), -26, lpf=900, p=0.1, send=0.12, frame=1083)
    ev(fr(1090), "bucket_grow", "@1083-1096 the bucket swells into a huge golden one: a dark low 'whoomp' (under 'cause')",
       lambda: (lambda w_: (fades(w_[0][:, : ns(1.2)], 0.0, 0.3), w_[1]))(B.whoomp(rng(1090))), -24, lpf=420, send=0.1, frame=1090)
    ev(fr(1118), "dust_puff", "@1118 a puff of cartoon dust (dark, under 'war')",
       lambda: (P.dust_poof(rng(1118), 1.0), 0.0), -24, lpf=900, frame=1118)
    ev(37.62, "page_sparkle", "@1118 a tiny sparkle trail after the puff (moved 11 f into the gap after 'war,')",
       lambda: (M.rainbow_sparkle(rng(1129), 5), 0.0), -20, p=-0.2, send=0.3)
    ev(38.33, "sticker_stamp", "@1144-1152 the sticker is stamped onto the page: a dark round THUD (nothing above ~420 Hz, under 'stuck')",
       lambda: (fades(P.stamp_thud(rng(1150))[: ns(0.4)], 0.0, 0.18), 0.0), -7, lpf=330, send=0.1, frame=1150)

    # ------------------------------------------------ shot 9: the opera (1170-1235)
    ev(38.94, "curtain_rise", "@1170-1177 the curtain rises: a cloth swish + a rope pull (moved 7 f early into the gap before 'Even')",
       lambda: (ssum(G.whoosh(0.5, rng(1170), 0.3, 250, 2000, 0.9, 0.25, 0.1) * 0.8, K.rope_creak(0.4, rng(1171), 80, 140, 0.5)), 0.0), -19, lpf=2500, send=0.15)
    ev(fr(1186), "aria", "@1186 the singer belts out an aria: a soft synthesized soprano 'ahh' (held under 'opera was made about')",
       lambda: (K.aria(1.74, rng(1186)), 0.0), -14, lpf=2200, p=0.0, send=0.35, frame=1186)
    for k, tm in enumerate([fr(1205), fr(1205) + 0.15, fr(1205) + 0.3]):
        ev(tm, "note_pip", f"@{F(tm)} a musical-note pictogram floats up ({k + 1}/3; dark round pip, under 'made about')",
           (lambda r=rr(): (M.pip(r), 0.0)), -28, lpf=900, p=[-0.4, 0.0, 0.4][k])
    ev(fr(1211), "applause_dark", "@1211 the tiny balcony crowd applauds: a dark patter of claps (under 'about it')",
       lambda: (K.applause_swell(0.55, rng(1211), 28, 0.3), 0.0), -34, lpf=800, send=0.12, frame=1211)
    ev(41.03, "applause_clear", "@1211 the applause opens up (moved 17 f into the gap after 'it.', fading before 'real')",
       lambda: (fades(K.applause_swell(0.26, rng(1228), 34, 0.3), 0.01, 0.08), 0.0), -19, send=0.15)

    # ------------------------------------------------ shot 10: dusk, the bucket (1235-1440)
    ev(fr(1272), "tents_flap", "@1242-1286 the armies' tents and banners flap in the dusk: a soft flutter (dark, under 'thousands of soldiers')",
       lambda: (fades(lp(G.flag_flutter(1.4, rng(1272)), 1500, 1) * 0.5, 0.2, 0.3), 0.0), -29, lpf=900, p=0.3, frame=1272)
    ev(fr(1318), "soldiers_fade", "@1318-1344 the soldiers shrink away to nothing: a soft falling whoosh (dark, under 'the only thing anyone')",
       lambda: (G.whoosh(0.9, rng(1318), 0.2, 1200, 250, 0.9, 0.5, 0.1), 0.2), -26, lpf=800, frame=1318)
    ev(fr(1370), "glint_ting", "@1370 the bucket's final glint: a tiny very high 'ting' (E8, above the speech band, under 'bucket.')",
       lambda: (W.wink_ting(rng(1370)), 0.0), -12, p=-0.2, send=0.25, frame=1370)
    ev(fr(1385), "peek_thud", "@1385 the little captain peeks over the rim: a soft wooden knock (after the last word)",
       lambda: (K.wood_thud(rng(1385), 0.7, 200.0), 0.0), -22, lpf=900, p=0.2, frame=1385)
    ev(fr(1400), "wink_ting", "@1400 the captain winks at the camera: a small, very high 'ting' (E8) over a cute bell (A6)",
       lambda: (ssum(W.wink_ting(rng(1400)), K.ting(rng(1401), 1760.0, 1.4, 0.8) * 0.8), 0.0), -4, p=0.3, send=0.25, frame=1400)
    ev(47.0, "wink_sparkle", "a tiny trail of bells after the wink (the end gap)",
       lambda: (M.rainbow_sparkle(rng(1410), 4), 0.0), -15, p=-0.2, send=0.3)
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
