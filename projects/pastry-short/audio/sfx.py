# Every sound effect + ambience bed of "The Pastry War" as a cue list locked to the picture (timeline.py), rendered into one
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
import sfx_pastry as Y
import timeline as T

N = ns(T.DUR)
SFX_DB = -3.0                      # chill style: SFX tamed; key hits get their level back via `naive`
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
    ("pastry boing (bright)", "139-165", "5.18 s (f155), the gap after 'pastries.'", 16, "tonal springy boing on 'pastries'; a dark soft pat stays on the frames"),
    ("tray crash, clear half + shop doorbell", "376", "13.23 / 13.26 s (f397 / f398), the gap after 'it.'", 21, "tinny tray clatter and bell jangle on 'damaged'; a dark thump + muffled splat stay on 376"),
    ("alarm bell rings (clear)", "449-498", "17.22 s (f517), the gap after 'emergency.'", 19, "tonal bell on 'decided that was a national emergency'; a dark siren wail stays on the frames"),
    ("coin cascade (bright)", "596", "20.45 s (f614), on the quiet word 'and', low-passed", 18, "bright clinks on 'pesos'; the dark coin tower stays on 559-596"),
    ("bill stamp, slap half", "669", "22.53 s (f676), the gap after 'bill.'", 7, "slap + ink 'chk' on 'bill'; the dark thud stays on 669"),
    ("ship horn toot", "776", "26.22 s (f787), the gap after 'ports.'", 11, "tonal horn on 'ports'; dark hull knocks stay on 752-776"),
    ("cricket chirp", "939", "31.68 s (f950), the gap after 'navy.'", 11, "4.5 kHz chirp on 'navy'; the lone-rowboat water creak stays on 922-939"),
    ("bricks landing (clear half)", "994-1013", "34.36 s (f1031), the gap after 'port.'", 18, "stone tonks on 'fortress and took'; a dark shower stays on the frames"),
    ("cheer (clear)", "1013-1024", "34.40 s (f1032), the gap after 'port.'", 19, "voiced hurrahs on 'took the port'; a dark murmur of cheering stays on the frames"),
    ("tea cup clink", "1051-1066", "34.85 s (f1045), the gap before 'Finally'", -6, "china clink on 'Finally, Britain'"),
    ("coin bag jingle (clear)", "1148", "38.56 s (f1157), the gap after 'pay.'", 9, "coin chk-ching on 'pay'; the dark thud stays on 1148"),
    ("relieved sigh (clear)", "1120-1148", "38.80 s (f1164), the gap after 'pay.'", 16, "a dark sigh stays under 'Mexico agreed to pay'; the clear breath lands in the gap"),
    ("montage ticks (clear)", "1181 / 1203 / 1233", "39.28 / 39.93 / 40.97 s (f1178 / f1198 / f1229)", -3, "clear ticks land just before each cut, inside the gaps; dark ticks stay on the frames"),
    ("montage shrink pops (clear)", "1195-1260", "40.55 / 41.70 s (f1216 / f1251)", 0, "icon pops inside the gaps before / after 'bombardment'"),
]


def cues():
    C = []
    R = rng(1838)
    rr = lambda: rng(int(R.integers(1 << 30)))
    add = C.append
    F = lambda t: int(round(t * T.FPS))
    K = X

    def ev(t, name, desc, gen, naive, **kw):
        kw.setdefault("frame", F(t))
        add(Cue(t, name, desc, gen, naive, **kw))

    def tr(x, a, fo=0.1):
        """trim a clip to its first `a` seconds with a fade-out"""
        return fades(np.asarray(x)[..., : ns(a)], 0.0005, fo)

    # ------------------------------------------------ ambience beds (integrated loudness vs the voice stem)
    beds = [
        (0.0, 5.95, "amb_sea", "the open sea: swells, a breeze, a creaking hull (shot 1)", [surf(0.7, 0.9), wind(0.5, 600)], -37),
        (5.75, 13.45, "amb_street", "a sunny Mexico City street: a hushed breeze, sparrows, a far murmur (shot 2)", [wind(0.3, 500), birds(0.8, 0.45), chatter(5, 0.4)], -40),
        (13.25, 17.95, "amb_court", "the shop, then the king's court: room tone, a few murmuring ministers (shot 3)", [room(450, 1.0), chatter(4, 0.4)], -41),
        (17.7, 23.1, "amb_council", "the council room: hushed room tone, a murmur of officials (shot 4)", [room(500, 0.9), chatter(7, 0.5)], -41),
        (22.9, 26.4, "amb_harbour", "the balcony, then the blockaded harbour: sea swell + wind (shot 5)", [surf(0.9, 0.9), wind(0.45, 650)], -38),
        (26.2, 29.7, "amb_fortress", "the fortress on its reef: waves against rock, a breeze, flags (shot 6)", [surf(0.6, 0.8), wind(0.5, 600)], -39),
        (29.5, 32.3, "amb_rowboat", "the empty harbour: lapping water, a thin breeze (shot 6)", [surf(0.4, 0.7), wind(0.25, 500)], -41),
        (32.0, 35.1, "amb_smoke", "the smoky bombarded harbour: a low wind, fading crowd (shot 7)", [wind(0.55, 550), chatter(6, 0.4)], -40),
        (34.8, 39.3, "amb_tea", "the diplomat's tea table: room tone, a clock, a sparrow (shot 8)", [room(450, 0.9), clock(0.8, 0.4), birds(0.4, 0.25)], -42),
        (39.0, 42.2, "amb_montage", "the montage: a hushed room tone (shot 9)", [room(450, 0.7)], -45),
        (42.0, T.DUR, "amb_shop", "Remontel's shop, warm and quiet: room tone, a slow clock (shot 9)", [room(500, 1.0), clock(0.7, 0.4)], -42),
    ]
    for i, (a, b, name, desc, parts, lvl) in enumerate(beds):
        g = _bed(b - a, 0.35 if a > 0 else 0.4, 0.35 if b < T.DUR - 0.01 else 0.8, parts)
        add(Cue(a, name, desc, (lambda g=g, sd=100 + i: g(sd)), lvl, "bed", send=0.0))

    # ------------------------------------------------ XF air swells
    for f in T.XF:
        add(Cue(fr(f), "xf_air", f"soft air swell through the dissolve @{f}",
                (lambda r=rr(): (G.whoosh(0.7, r, 0.3, 300, 1500, 0.9, 0.2, 0.08), 0.3)), -23, send=0.15, frame=f, lpf=1200))

    # ------------------------------------------------ shot 1: the hook (0-176)
    ev(0.02, "sails_creak", "@0-71 the frigate's timbers and rigging creak as it rolls (dark, low, under 'In 1838')",
       lambda: (Y.sails_creak(2.3, rng(1)), 0.0), -26, lpf=650, send=0.1)
    ev(fr(71), "flags_wave", "@71-100 the flags wave (a soft dark flutter, under 'France went to war with Mexico')",
       lambda: (fades(lp(G.flag_flutter(1.5, rng(71)), 1500, 1) * 0.5, 0.2, 0.3), 0.0), -29, lpf=800, p=0.3, frame=71)
    ev(fr(139), "cannon_boom", "@139 the ship's cannon fires a puff at the pastry tray: a soft cartoon 'whoomp' (sub only, under 'pastries')",
       lambda: (Y.cannon_boom(rng(139), 1.0, 1.0), 0.0), -9, lpf=420, send=0.1, frame=139)
    ev(fr(139) + 0.03, "cannon_puff", "@139 the cannon's puff of smoke (dark, airy, under 'pastries')",
       lambda: (Y.smoke_whoomf(rng(140), 0.9), 0.0), -27, lpf=650, p=-0.3, send=0.1)
    for k, tm in enumerate([4.80, 4.95]):
        ev(tm, "pastry_pat", f"@{F(tm)} the pastries wobble on the tray ({k + 1}/2; a dark soft pat, under 'some pastries')",
           (lambda r=rr(): (K.wood_thud(r, 0.5, 170.0), 0.0)), -29, lpf=550, p=[-0.2, 0.2][k])
    ev(5.18, "pastry_boing", "@139-165 the pastries bounce: a cute springy boing (moved 16 f into the gap after 'pastries.')",
       lambda: (Y.pastry_boing(rng(155)), 0.0), -16, p=0.2, send=0.15)
    ev(fr(T.FLASH), "flash_swell", "reverse air swell into the white FLASH @176 (peaks on the frame, in the gap)",
       lambda: (G.whoosh(0.5, rng(176), 0.42, 500, 3500, 0.9, 0.04, 0.3), 0.42), -9, frame=T.FLASH)
    ev(fr(T.FLASH) + 0.02, "flash_pff", "on the flash: a soft muffled 'pfoomf' (sub + dark air), not a bang",
       lambda: (np.pad(B.kick_thump(rng(177), 1.0), (0, ns(0.2))) + lp(B.poof(rng(178)), 900, 2) * 0.5, 0.0), -7, lpf=300, frame=T.FLASH)

    # ------------------------------------------------ shot 2: the shop (176-400)
    for k, tm in enumerate([6.62, 6.98, 7.34]):
        ev(tm, "cook_step", f"@{F(tm)} Remontel steps out of his shop ({k + 1}/3; a dark soft step, under 'French pastry cook named')",
           (lambda r=rr(): (G.stroll_step(r, 0.3), 0.0)), -29, lpf=650, p=[-0.2, 0.1, -0.1][k])
    ev(fr(270), "street_pan", "@270-296 the camera pans along the arched street: a soft dark air drift (under 'shop near Mexico City')",
       lambda: (G.whoosh(0.9, rng(270), 0.4, 250, 1100, 0.9, 0.3, 0.1), 0.3), -29, lpf=800, p=0.2, frame=270)
    ev(fr(331), "door_burst", "@331 the officers burst in: a dark wooden bump (under 'Mexican')",
       lambda: (Y.door_burst(rng(331)), 0.0), -26, lpf=500, send=0.1, frame=331)
    ev(fr(335), "officer_laugh", "@331-356 the officers laugh guiltily (a dark low murmur of chuckles, under 'Mexican army officers')",
       lambda: (fades(M.laugh(0.9, rng(335), 120.0, 5.0, 0.8, 0.6), 0.05, 0.3), 0.0), -31, lpf=800, p=0.2, send=0.12, frame=335)
    ev(fr(376), "tray_crash_low", "@376 the tray of pastries goes flying: a dark thump + muffled splat (under 'damaged')",
       lambda: (Y.tray_crash(rng(376), "low"), 0.0), -15, lpf=380, send=0.1, frame=376)
    ev(13.23, "tray_crash_high", "@376 the tray's tinny clatter + squishy splat (moved 21 f into the gap after 'it.')",
       lambda: (tr(Y.tray_crash(rng(397), "high"), 0.24, 0.1), 0.0), -14, p=-0.1, send=0.15)
    ev(13.26, "shop_doorbell", "@376 the shop doorbell jangles as the door swings (moved 22 f into the gap after 'it.')",
       lambda: (tr(Y.doorbell(rng(398), 0.5), 0.2, 0.1), 0.0), -22, p=0.3, send=0.2)

    # ------------------------------------------------ shot 3: the demand (400-535)
    ev(fr(407), "coin_bag_shake", "@407-415 Remontel shakes his coin bag: a dark chink (under 'wanted money')",
       lambda: (lp(M.coin_clink(rng(407)), 1100, 2), 0.0), -29, lpf=900, p=-0.2, frame=407)
    ev(fr(440), "king_gasp", "@440 the king gasps: a soft breath-in (dark, under 'France')",
       lambda: (lp(P.gasp(rng(440), 0.3, 1.0), 800, 2), 0.0), -29, lpf=800, frame=440)
    ev(fr(449), "siren_wail", "@449-498 the alarm siren wails (a rounded wail, low-passed, under 'decided that was a national')",
       lambda: (Y.siren(1.6, rng(449), 380.0, 620.0, 1.3), 0.0), -24, lpf=700, p=0.1, send=0.15, frame=449)
    ev(fr(452), "alarm_dark", "@449-498 the red alarm bell rings (a dark ringing clapper, under 'decided that was a national')",
       lambda: (Y.alarm_bell(1.4, rng(452), 12.0, 1130.0), 0.0), -27, lpf=900, p=-0.2, send=0.15, frame=452)
    ev(fr(487), "excl_pop", "@487-498 a giant exclamation pictogram pops: a dark round 'bloop' (under 'national emergency')",
       lambda: (W.bloop(rng(487)), 0.0), -29, lpf=900, p=0.1, frame=487)
    ev(fr(480), "ministers_rush", "@487-498 ministers rush around with scrolls: soft dark scurrying (under 'national')",
       lambda: (W.scatter(1.2, rng(480), 6, 0.8), 0.0), -33, lpf=700, send=0.1, frame=480)
    ev(17.22, "alarm_clear", "@449-498 the alarm bell rings out clear (moved 19 f into the gap after 'emergency.')",
       lambda: (tr(Y.alarm_bell(0.62, rng(517), 12.5, 1130.0), 0.60, 0.2), 0.0), -17, p=-0.2, send=0.2)

    # ------------------------------------------------ shot 4: the bill (535-690)
    ev(fr(541), "scroll_unroll", "@541-559 the official unrolls the giant scroll across the floor (a dark papery whirr, under 'France demanded')",
       lambda: (Y.scroll_unroll(0.75, rng(541)), 0.0), -25, lpf=900, p=0.1, frame=541)
    ev(fr(559), "coin_tower", "@559-596 big gold coins stack into a tower (dark soft clinks climbing, under '600,000')",
       lambda: (Y.coin_tower(1.15, rng(559), 13), 0.0), -26, lpf=1500, p=0.2, send=0.12, frame=559)
    ev(20.45, "coin_cascade", "@596 the last coins clatter on the tower (moved 18 f onto the quiet word 'and', low-passed)",
       lambda: (Y.coin_cascade(rng(614)), 0.0), -23, lpf=3000, p=-0.2, send=0.12)
    ev(fr(629), "check_tick", "@629-640 the pastry-shop line item is ticked off (a dark tiny 'tk', under 'pastry shop')",
       lambda: (Y.montage_tick(rng(629), 1.0), 0.0), -29, lpf=1500, p=0.2, frame=629)
    ev(fr(669), "bill_stamp_low", "@669 the bill stamp slams down: a dark round THUD (nothing above ~350 Hz, under 'bill')",
       lambda: (Y.bill_stamp_low(rng(669)), 0.0), -7, lpf=330, send=0.1, frame=669)
    ev(22.53, "bill_stamp_high", "@669 the stamp's slap and ink 'chk' (moved 7 f into the gap after 'bill.')",
       lambda: (Y.bill_stamp_high(rng(676)), 0.0), -12, send=0.1)

    # ------------------------------------------------ shot 5: the blockade (690-795)
    ev(fr(693), "head_shake", "@691-710 the official shakes his head and crosses his arms (a dark cloth swish, under 'Mexico said no')",
       lambda: (P.flap_cloth(rng(693), 0.45, 2), 0.0), -29, lpf=800, p=-0.3, frame=693)
    ev(fr(710), "x_pop", "@710 the big X pictogram pops: a dark round 'bloop' (under 'no')",
       lambda: (W.bloop(rng(710)), 0.0), -28, lpf=900, p=0.2, frame=710)
    ev(fr(733), "harbour_surf", "@733-776 the harbour opens: rolling waves under the line of warships (dark, under 'French warships blockaded')",
       lambda: (Y.harbour_waves(2.0, rng(733)), 0.0), -28, lpf=900, send=0.12, frame=733)
    for k, f_ in enumerate([745, 757, 766]):
        ev(fr(f_), "hull_knock", f"@{f_} warship hulls knock together as the wall forms ({k + 1}/3; dark timber knock, under 'blockaded its')",
           (lambda r=rr(), k=k: (Y.hull_knock(r, 0.8 + 0.1 * k), 0.0)), -23 + k, lpf=450, p=[-0.5, 0.0, 0.5][k], send=0.1, frame=f_)
    ev(26.22, "ship_horn", "@776 the fleet's wall is complete: a warm low ship's horn toot (moved 11 f into the gap after 'ports.')",
       lambda: (tr(P.ship_horn(rng(787), 0.8, 98.0, 0.04), 0.42, 0.15), 0.0), -14, lpf=1800, p=0.0, send=0.2)

    # ------------------------------------------------ shot 6: the fortress (795-960)
    ev(fr(801), "fortress_flag", "@801-868 the Mexican flag flaps over the fortress (a soft dark flutter, under 'Luckily, Mexico had a fortress')",
       lambda: (fades(lp(G.flag_flutter(2.0, rng(801)), 1400, 1) * 0.55, 0.2, 0.3), 0.0), -29, lpf=800, p=-0.3, frame=801)
    ev(fr(846), "commander_salute", "@847 the commander salutes: a dark heel click and swish (under 'fortress')",
       lambda: (E.salute(rng(846)), 0.0), -29, lpf=900, p=0.1, frame=846)
    ev(fr(922), "rowboat_creak", "@922-939 the lone rowboat drifts: a soft oarlock creak and lapping (dark, under 'almost no')",
       lambda: (K.rope_creak(0.7, rng(922), 70, 120, 0.7), 0.0), -29, lpf=600, p=-0.2, send=0.1, frame=922)
    ev(fr(931), "plume_droop", "@931 the commander's plume droops: a soft airy sigh (dark, under 'no')",
       lambda: (lp(G.whoosh(0.5, rng(931), 0.15, 300, 900, 0.9, 0.3, 0.05), 700, 2), 0.0), -29, lpf=700, p=0.3, frame=931)
    ev(31.68, "cricket", "@939 a single cricket chirps in the emptiness (moved 11 f into the gap after 'navy.')",
       lambda: (tr(G.crickets(0.5, rng(950), 1) * 0.8, 0.40, 0.08), 0.0), -18, p=-0.3, send=0.15)

    # ------------------------------------------------ shot 7: the bombardment (960-1045)
    for k, (f_, sz, pp) in enumerate([(966, 1.0, -0.5), (974, 0.9, 0.4), (981, 1.0, -0.2), (988, 0.85, 0.5)]):
        ev(fr(f_), "broadside_boom", f"@{f_} warship cannon {k + 1}/4 fires a cartoon broadside: a round soft 'whoomp' (sub only, under 'French bombarded the fortress')",
           (lambda r=rr(), sz=sz: (Y.cannon_boom(r, sz, 1.0), 0.0)), -11 - 1.0 * k, lpf=420, p=pp, send=0.1, frame=f_)
        ev(fr(f_) + 0.04, "broadside_puff", f"@{f_} the cannon's big cartoon smoke puff {k + 1}/4 (dark, airy)",
           (lambda r=rr(), sz=sz: (Y.smoke_whoomf(r, sz), 0.0)), -28, lpf=700, p=pp, send=0.1)
    ev(fr(994), "bricks_dark", "@994-1013 stone-block bricks pop out of the fortress like toys (a dark pattering of tonks, under 'fortress and took')",
       lambda: (Y.brick_shower(0.62, rng(994), 14, True), 0.0), -25, lpf=800, send=0.1, frame=994)
    ev(fr(1013), "flag_raise", "@1013-1024 the French flag is hauled up the harbour tower (a dark pulley ratchet + cloth snap, under 'took the')",
       lambda: (Y.flag_raise(0.5, rng(1013)), 0.0), -27, lpf=800, p=0.2, frame=1013)
    ev(fr(1015), "sailors_cheer_dark", "@1013-1024 the sailors cheer (a dark murmur of hurrahs, under 'took the port')",
       lambda: (K.cheer(0.9, rng(1015), 7), 0.0), -29, lpf=1000, p=0.1, send=0.15, frame=1015)
    ev(34.36, "bricks_land", "@994-1013 the last bricks land (moved 18 f into the gap after 'port.')",
       lambda: (tr(Y.brick_shower(0.4, rng(1031), 7), 0.50, 0.15), 0.0), -20, send=0.12)
    ev(34.40, "cheer_clear", "@1013-1024 the cheer opens up (moved 19 f into the gap after 'port.')",
       lambda: (tr(K.cheer(0.62, rng(1032), 6), 0.60, 0.15), 0.0), -16, p=0.1, send=0.2)

    # ------------------------------------------------ shot 8: the tea table (1045-1175)
    ev(34.85, "cup_clink", "@1051-1066 the diplomat's teacup clinks on its saucer (moved 6 f early into the gap before 'Finally')",
       lambda: (Y.cup_set(rng(1045)), 0.0), -17, p=0.2, send=0.2)
    for k, tm in enumerate([35.12, 35.38]):
        ev(tm, "diplomat_step", f"@{F(tm)} the diplomat strolls in with his umbrella ({k + 1}/2; a dark step + tap, under 'Finally, Britain')",
           (lambda r=rr(): (G.stroll_step(r, 0.3), 0.0)), -29, lpf=650, p=[0.1, 0.3][k])
    ev(fr(1095), "handshake", "@1095 the admiral and commander shake hands over the treaty (a dark cloth grab + pumps, under 'peace')",
       lambda: (Y.handshake(rng(1095)), 0.0), -28, lpf=700, p=0.0, send=0.1, frame=1095)
    ev(fr(1108), "dove_wings", "@1100-1120 the dove pictogram appears (a dark soft wing flap, under 'and Mexico')",
       lambda: (P.wing_flap(rng(1108), 3), 0.0), -30, lpf=800, p=0.3, frame=1108)
    ev(fr(1125), "sigh_dark", "@1120-1148 the Mexican official sighs and pushes the coin bag (a dark breath, under 'Mexico agreed to')",
       lambda: (Y.sigh(rng(1125), 0.85, 1.0), 0.0), -29, lpf=700, p=0.2, send=0.12, frame=1125)
    ev(fr(1148), "bag_thud", "@1148 the coin bag thuds on the table: a dark round thud (sub only, under 'pay')",
       lambda: (Y.coin_bag_low(rng(1148)), 0.0), -10, lpf=300, send=0.1, frame=1148)
    ev(38.56, "coin_jingle", "@1148 the coins jingle in the bag (moved 9 f into the gap after 'pay.')",
       lambda: (tr(M.coin_clink(rng(1157)), 0.5, 0.15), 0.0), -15, p=-0.2, send=0.15)
    ev(38.80, "sigh_clear", "@1148-1175 the relieved sigh, clear (moved 16 f into the gap after 'pay.')",
       lambda: (Y.sigh(rng(1164), 0.55, 1.0), 0.0), -22, p=0.2, send=0.15)

    # ------------------------------------------------ shot 9: the montage and the cake (1175-1380)
    for k, (f_, tm) in enumerate([(1181, 39.28), (1203, 39.93), (1233, 40.97)]):
        ev(fr(f_), "tick_dark", f"@{f_} montage tick {k + 1}/3 on the cut (dark, soft, under the word)",
           (lambda r=rr(): (Y.montage_tick(r, 1.0), 0.0)), -29, lpf=1100, p=[-0.3, 0.0, 0.3][k], frame=f_)
        ev(tm, "tick_clear", f"@{f_} montage tick {k + 1}/3, clear (moved {F(tm) - f_} f into the gap before the word)",
           (lambda r=rr(): (Y.montage_tick(r, 1.0), 0.0)), -17, p=[-0.3, 0.0, 0.3][k], send=0.12)
    for k, tm in enumerate([40.55, 41.70]):
        ev(tm, "shrink_pop", f"@{F(tm)} a montage picture shrinks into a tiny icon ({k + 1}/2; a quick 'bwip', in a gap)",
           (lambda r=rr(): (Y.shrink_pop(r), 0.0)), -20, p=[-0.2, 0.2][k], send=0.12)
    ev(fr(1262), "pullback", "@1262-1287 the camera pulls back to the tiny table (a soft dark air drift, under 'all because somebody')",
       lambda: (G.whoosh(0.9, rng(1262), 0.4, 250, 1100, 0.9, 0.3, 0.1), 0.3), -28, lpf=800, frame=1262)
    ev(fr(1308), "candle_glow", "@1308-1317 the lone cream pastry's candle glows (a dark tiny shimmer, under 'a pastry shop')",
       lambda: (K.page_glow(1.0, rng(1308)), 0.0), -30, lpf=1400, send=0.2, frame=1308)
    ev(44.50, "cook_pop", "@1335 Remontel pops up behind the pastry (a round 'bloop', after the last word)",
       lambda: (K.bucket_pop(rng(1335)), 0.0), -20, lpf=1500, p=0.1, send=0.12)
    ev(fr(1340), "bite_crunch", "@1340 Remontel's satisfied bite: a crisp flaky crunch, a cream squish and a chomp (after the last word)",
       lambda: (Y.bite_crunch(rng(1340)), 0.0), -8, p=0.0, send=0.12, frame=1340)
    ev(fr(1360), "wink_ting", "@1360 Remontel winks at the camera: a small, very high 'ting' (E8) over a cute bell (A6)",
       lambda: (ssum(W.wink_ting(rng(1360)), K.ting(rng(1361), 1760.0, 1.4, 0.8) * 0.8), 0.0), -4, p=0.3, send=0.25, frame=1360)
    ev(45.62, "wink_sparkle", "a tiny trail of bells after the wink (the end gap)",
       lambda: (M.rainbow_sparkle(rng(1370), 4), 0.0), -16, p=-0.2, send=0.3)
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
