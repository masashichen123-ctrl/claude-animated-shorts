// Per-segment staging of "The Great Moon Hoax": every character card and effect card of segment `id` at time t (a pure function of id + t).
// Cast: newsboys, New Yorkers (top hats, bonnets), Sir John Herschel (wild white hair, spectacles), Richard Adams Locke (green eyeshade, quill),
// pressmen and cape workers, a modern person on a park bench, the cute MAN-BATS (square cards), the unicorn, a cricket. Props as cards: the
// newspaper, the sun-face masthead, the coin-bag crown, the phone feed, thought bubbles, hearts, the invention mark. No words, no digits.
// CONTRACT with world.ts: stage(id, t, cam) -> { places, fx, lights }.
import * as THREE from "three";
import { Outfit, Expr, FrontOpts, SKINS, SKIN, fxNote, fxDrop, fxStars } from "./toon";
import { Stage, CamInfo, blob, stand, lidAt, q, puff, sparkle, fxc, item, setLight, findSun, SUNV, light2D, act, Beat, steam, sitter, faceTo } from "./cast";
import { V3, SPOT, SHOTS, EV, smooth, glide, lerp, clamp01, easeOut, boyZ, moonSkyY, stackH, PAPER_F, paperK } from "./story";
import { mbDraw, MbOpts, unicornDraw, UniOpts, cricketDraw, heartDraw, sunFaceDraw, newspaperDraw, bagDraw, inventionMark, thoughtDraw, phoneDraw, eyeDraw, inkSplat, questionDraw, leafFlip, hatItem, dingDraw } from "./art";
import { STREET_DOORS } from "./s_town";
import { capeY, lunarY } from "./s_cape";

// ---------------- outfits ----------------
const O = new Map<string, Outfit>(); const memo = (k: string, f: () => Outfit) => { let o = O.get(k); if (!o) { o = f(); O.set(k, o); } return o; };
const HEADS = ["standard", "bean", "bun"] as const;
const HAIRC = ["#4a3020", "#2a2020", "#7a4a2a", "#a8682e", "#d9b070"];
/** a New York gentleman of 1835: a black top hat, a frock coat, a bright waistcoat, a cravat */
export const NYM = (v: number): Outfit => memo("nym" + v, () => ({ jacket: ["#2c3a5a", "#5a3a32", "#3a3a44", "#4a2f52", "#2f5a4a", "#6a4a2c"][v % 6], pants: "#4a4a58", boots: "#241a1a", hat: "tophat", waistcoat: ["#e8d8a0", "#c04a4a", "#d9c88a", "#7aa0c8", "#e8e0d0"][v % 5],
  collar: "shirt", tie: ["#a02a30", "#2a3a6a", "#f0e8d0"][v % 3], hair: HAIRC[v % 5], moustache: v % 3 === 0 ? "#3a2a20" : undefined, beard: v % 7 === 4 ? "#6a4a2a" : undefined, beardStyle: "chops",
  headType: HEADS[v % 3], build: v % 4 === 1 ? "stout" : "adult", skin: SKINS[v % 4], buttons: "#e8c45a" }));
/** a lady in a bonnet and a long dress */
export const NYW = (v: number): Outfit => memo("nyw" + v, () => ({ jacket: ["#7a4a62", "#4a6a8a", "#6a8a52", "#a8604a"][v % 4], pants: "#3a3a48", boots: "#2a2024", hat: "bonnet", cap: ["#e9cf8f", "#f2c8d4", "#c8dcf0", "#f6f0e0"][v % 4],
  dress: ["#c25a7a", "#5a8fc2", "#d9a441", "#7a5ac9", "#5aa878"][v % 5], longDress: true, hair: HAIRC[(v + 1) % 5], headType: HEADS[(v + 1) % 3], build: "adult", skin: SKINS[(v + 1) % 4] }));
const NEWSBOY = (v = 0): Outfit => memo("nb" + v, () => ({ jacket: ["#8a5a44", "#5a7a98"][v % 2], pants: "#6a5a46", boots: "#3a2a22", hat: "flatcap", cap: ["#b08a3a", "#5a6a7a"][v % 2], hair: "#8a4a22", collar: "open", braces: "#a0352e", build: "kid", shorts: "#6a5a46", skin: SKINS[1 + (v % 2)] }));
const KID: Outfit = { jacket: "#d9a441", pants: "#4a5a7a", boots: "#3a2a22", hat: "hair", hairStyle: "spiky", hair: "#7a4a2a", build: "kid", skin: SKINS[2], collar: "open" };
const HERSCHEL: Outfit = { jacket: "#2f4a5a", pants: "#3a3a48", boots: "#1e1a22", hat: "hair", hairStyle: "wild", hair: "#f6f2ea", glasses: true, waistcoat: "#d9c88a", collar: "shirt", tie: "#f6f0e0", beard: "#f6f2ea", beardStyle: "chops",
  headType: "standard", build: "stout", buttons: "#e8c45a", skin: SKIN };
const LOCKE: Outfit = { jacket: "#ece4cc", pants: "#4a4258", boots: "#2a2024", hat: "eyeshade", cap: "#3f9a5a", hair: "#3a2a20", quill: true, waistcoat: "#4a3a62", collar: "shirt", bowtie: "#a02a30", moustache: "#3a2a20",
  headType: "bean", build: "slim", skin: SKINS[2], buttons: "#e8c45a" };
const PRESSMAN = (v: number): Outfit => memo("pm" + v, () => ({ jacket: ["#8a9ab8", "#c8b890"][v % 2], pants: "#4a4258", boots: "#2a2024", hat: "flatcap", cap: ["#3a3a44", "#6a4a2c"][v % 2], overall: v % 2 ? "#3a5a8a" : "#5a4a3a", collar: "open", hair: HAIRC[v % 5],
  moustache: v % 2 ? "#3a2a20" : undefined, headType: HEADS[v % 3], build: v % 2 ? "stout" : "adult", skin: SKINS[v % 4] }));
const WORKER = (v: number): Outfit => memo("wk" + v, () => ({ jacket: ["#c8a868", "#8a6a4a", "#d8c8a0", "#7a8a5a"][v % 4], pants: ["#5a4a3a", "#3a4a5a"][v % 2], boots: "#3a2a22", hat: v % 2 ? "straw" : "flatcap", cap: ["#e4c568", "#6a5a42"][v % 2], collar: "open", braces: "#7a3a2a",
  hair: HAIRC[v % 5], moustache: v % 3 === 0 ? "#3a2a20" : undefined, headType: HEADS[v % 3], build: v % 3 === 1 ? "stout" : "adult", skin: SKINS[(v + 1) % 4] }));
const MODERN: Outfit = { jacket: "#e8764a", pants: "#3a5a8a", boots: "#f4f0ea", hat: "hair", hairStyle: "bowl", hair: "#2a2020", collar: "open", build: "adult", skin: SKINS[3], headType: "bean" };

// ---------------- helpers ----------------
type Ctx = { out: Stage; cam: CamInfo; t: number; f: number; F: number };
const S = (c: Ctx, i: number, o: Outfit, key: string, p: V3, fo: FrontOpts, sc = 1) => stand(c.out, c.cam, i, o, key, p, { blink: lidAt(c.t, i), ...fo }, c.t, sc);
const A = (c: Ctx, i: number, o: Outfit, key: string, p: V3, beats: Beat[], facing: -1 | 1, extra: (fo: FrontOpts) => FrontOpts = (x) => x, sc = 1) => {
  const { fo, swaps } = act(beats, c.F, facing, i);
  stand(c.out, c.cam, i, o, key, p, { blink: lidAt(c.t, i, swaps), ...extra({ ...fo, facing }) }, c.t, sc, swaps);
};
const SIT = (c: Ctx, i: number, o: Outfit, key: string, p: V3, beats: Beat[], facing: -1 | 1, extra: (fo: FrontOpts) => FrontOpts = (x) => x, sc = 1) =>
  sitter(c.out, c.cam, i, o, key, p, beats, c.t, facing, extra, sc, false);
const cardPx = (cam: CamInfo, p: V3, size: number) => { const d = cam.pos.distanceTo(new THREE.Vector3(p[0], p[1], p[2])), px = (size / Math.max(0.05, d)) * 1900 * 1.33; return px > 700 ? 1024 : px > 150 ? 512 : 256; };
/** a man-bat card: `feet` = the point under its feet, size = the card side in metres */
const bat = (c: Ctx, feet: V3, size: number, o: MbOpts, roll = 0, mirror = false) => {
  const { out, cam } = c, cw = cardPx(cam, feet, size), po: MbOpts = { ...o, light: light2D(cam, mirror) };
  out.places.push({ key: `MB|${JSON.stringify(po)}`, draw: (pn) => mbDraw(pn, po), x: feet[0], y: feet[1] + 0.408 * size, z: feet[2], scale: size, sq: true, billboard: true, mirror, roll, size: [cw, cw, cw / 600] });
};
const unicorn = (c: Ctx, feet: V3, size: number, o: UniOpts, mirror = false) => {
  const { out, cam } = c, cw = cardPx(cam, feet, size);
  out.places.push({ key: `UNI|${JSON.stringify(o)}`, draw: (pn) => unicornDraw(pn, o), x: feet[0], y: feet[1] + 0.408 * size, z: feet[2], scale: size, sq: true, billboard: true, mirror, size: [cw, cw, cw / 600] });
  blob(out, feet[0], feet[1], feet[2], size * 0.8);
};
const FT = (c: Ctx, from: V3, to: V3) => faceTo(c.cam, from, to);
const paper = (c: Ctx, p: V3, size: number, roll = 0, fold = 0) => item(c.out, "news" + fold, (pn) => newspaperDraw(pn, { fold }), p, size, roll, 512);
const heart = (c: Ctx, p: V3, size: number, roll = 0) => item(c.out, "heart", (pn) => heartDraw(pn), p, size, roll, 256);
const wob = (F: number, k = 1, ph = 0) => Math.sin(F * 0.7 * k + ph);

// =====================================================================================================================
export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [], lights: [] };
  const s = SHOTS[id - 1], f = t * 30, F = Math.round(f);
  setLight(s.light); findSun(cam, SUNV);
  const c: Ctx = { out, cam, t, f, F };
  const L = c.F;
  void fxStars; void SKIN; void easeOut; void lerp; void clamp01; void steam; void hatItem; void bagDraw; void glide; void smooth;
  switch (id) {
    // ---------------------------------------------------------------- 1: THE HOOK, part one: a newsboy sprints down the street waving a paper
    case 1: {
      const bz = boyZ(f), brake = L >= 80, yell = L >= EV.BOY1 - 3;
      const bx = -0.3 + 0.35 * Math.sin(f * 0.12) * (brake ? 0 : 1);
      S(c, 1, NEWSBOY(0), "boy", [bx, 0, bz], { mode: brake ? "stand" : "run", phase: q((f / 9) % 1, 12), expr: "grin", prop: "paper", armR: "up", armL: brake ? "up" : undefined, wave: brake ? q(0.5 + 0.5 * Math.sin(f * 0.9), 6) : undefined, facing: 0,
        lean: brake ? 0 : -4, headTilt: brake ? 0 : 3 }, 1.15);
      // second boy far behind, chasing
      S(c, 2, NEWSBOY(1), "boy2", [0.9, 0, boyZ(Math.max(0, f - 14)) - 5], { mode: L >= 94 ? "stand" : "run", phase: q(((f + 4) / 9) % 1, 12), expr: "yell", prop: "paper", armR: "up", facing: 0 }, 1.15);
      // the crowd spills out of the doors, the New Yorkers crowd round, and look at the boy
      const picks = [[-1, 3, 0], [1, 3, 8], [-1, 4, 16], [1, 4, 6], [-1, 2, 12], [1, 5, 20], [-1, 5, 4], [1, 2, 18]];
      picks.forEach(([sd, di, dly], k) => {
        const zd = STREET_DOORS[di] ?? -4, t0 = 28 + dly + k * 3, u = glide((L - t0) / 26);
        if (L < t0 - 2) return;
        const tx = sd * (3.0 + 0.5 * (k % 3)), x = lerp(sd * 6.5, tx, u), z = zd + (k % 2 ? 0.8 : -0.8) + 1.5 * u;
        const m = k % 2 === 0, o = m ? NYM(k) : NYW(k);
        const shock = L >= EV.BOY1;
        S(c, 10 + k, o, (m ? "nym" : "nyw") + k, [x, 0, z], { mode: "stand", expr: shock ? "awe" : u < 1 ? "neutral" : "smile", facing: FT(c, [x, 0, z], [0, 0, bz]), armR: shock && k % 3 === 0 ? "up" : undefined, shrug: shock && k % 2 ? 0.6 : 0 }, 1.0);
      });
      if (!brake) for (let k = 0; k < 3; k++) puff(out, [bx + (k - 1) * 0.15, 0.1, bz - 0.4 * k - 0.3], (f % 18 + k * 6) / 30, 0.45, 0.6, k + 1, "#e8d4b0");
      void sparkle;
      break;
    }
    // ---------------------------------------------------------------- 2: the huge Moon rises over the rooftops; a cute man-bat pops over its rim and waves
    case 2: {
      const cy = moonSkyY(f), R = SPOT.R_MOON_SKY, size = 15, bx = 2.8, rimY = cy + Math.sqrt(R * R - bx * bx);
      const pop = glide((L - EV.BAT1) / 12), settle = glide((L - EV.BAT1 - 12) / 8);
      if (L >= EV.BAT1 - 1) {
        const feetY = rimY - 0.98 * size + 0.5 * size * pop + 0.04 * size * settle;
        bat(c, [bx, feetY, SPOT.MOON_SKY[2] - 0.8], size, { armR: "wave", armL: "down", wave: q(0.5 + 0.5 * Math.sin((L - EV.BATWAVE1) * 0.6), 8), wing: 0.2, mouth: "open", eyes: "open", blink: lidAt(t, 5) }, 0.06 * Math.sin(f * 0.3) * pop);
        sparkle(out, [bx + 0.5, rimY + 1.5, SPOT.MOON_SKY[2] + 1], f, EV.BAT1 + 6, 3.2, 1.3);
      }
      break;
    }
    // ---------------------------------------------------------------- 3-5: the press room
    case 3: case 4: case 5: {
      out.lights.push({ p: [-3.4, 6.8, -2.2], I: 7, col: "#ffc878", d: 14 }, { p: [3.2, 6.8, -2.2], I: 7, col: "#ffc878", d: 14 });
      const op = (i: number, x: number, z: number, beats: Beat[], facing: -1 | 1, extra?: (fo: FrontOpts) => FrontOpts) => A(c, 30 + i, PRESSMAN(i), "pm" + i, [x, 0, z], beats, facing, extra, 1.0);
      const lever = L >= EV.PRESS2;
      op(0, -3.6, -3.7, [{ f: 227, expr: "smile_closed" }, { f: EV.PRESS2, expr: "grin", armF: "pull" }], 1, (fo) => ({ ...fo, lean: lever ? 5 * Math.sin(f * 0.45) : 0 }));
      op(1, 2.6, -3.7, [{ f: 227, expr: "smile_closed" }, { f: EV.RAN2, expr: "grin", armF: "up" }, { f: EV.CAL2, expr: "grin", armF: "hold" }], -1,
        (fo) => (id === 5 && L >= EV.DING2 - 4 ? { ...fo, prop: "bell", armR: "up", lean: 4 * Math.sin(f * 1.5) } : fo));
      if (id === 3) {
        // the sun-face masthead slams down @245 (a big pictogram, no words)
        const k = glide((L - 236) / 9), hit = L >= EV.SUNSTAMP2, sz = hit ? lerp(3.0, 2.5, glide((L - EV.SUNSTAMP2) / 14)) : lerp(4.6, 3.0, k), sq = hit && L < EV.SUNSTAMP2E + 4 ? 1 + 0.06 * Math.sin((L - EV.SUNSTAMP2) * 2) : 1;
        if (L >= 236) item(out, "sunface", (pn) => sunFaceDraw(pn), [0.0, 2.55, -3.1], sz * sq, 0.05 * (1 - k), 512);
        if (L >= EV.SUNSTAMP2 && L < EV.SUNSTAMP2 + 12) sparkle(out, [0.0, 2.55, -2.9], f, EV.SUNSTAMP2, 4.4, 1.4);
        if (L >= EV.SUNSTAMP2 && L < EV.SUNSTAMP2 + 14) puff(out, [0, 1.0, -3.8], (L - EV.SUNSTAMP2) / 30, 3.4, 0.5, 1, "#e8dcc0");
      }
      if (id === 4) {
        for (let k = 0; k < 6; k++) {
          const u = paperK(k, f); if (u <= 0 || u >= 1) continue;
          const st = stackH(PAPER_F[k] + 11), a: V3 = [SPOT.DELIVERY[0] + 0.2, SPOT.DELIVERY[1] + 0.5, SPOT.DELIVERY[2] + 0.9], b2: V3 = [SPOT.STACK[0], 0.3 + st + 0.4, SPOT.STACK[2] + 0.6];
          const e = glide(u), p: V3 = [lerp(a[0], b2[0], e), lerp(a[1], b2[1], e) + 1.5 * Math.sin(e * Math.PI), lerp(a[2], b2[2], e)];
          paper(c, p, 1.7, 0.6 * (1 - e) - 0.25, k % 2);
        }
        for (let k = 0; k < 6; k++) { const u = (f - PAPER_F[k] - 10) / 12; if (u > 0 && u < 1) sparkle(out, [SPOT.STACK[0], 0.4 + stackH(PAPER_F[k] + 11), SPOT.STACK[2] + 0.7], f, PAPER_F[k] + 10, 1.0, 1.2); }
      }
      if (id === 5) {
        // the calendar leaf pops in, flips @326-331 (marks only); a bell dings
        const kk = clamp01((L - EV.LEAF2) / 6), pop = glide((L - 301) / 8), flip = kk;
        if (L >= 301) item(out, "leaf" + Math.round(flip * 6), (pn) => leafFlip(pn, { k: flip }), [2.6, 2.7, -3.6 + 0.0], 3.1 * (0.4 + 0.6 * pop), 0.08 * Math.sin(f * 0.15), 512);
        if (L >= EV.DING2 && L < EV.DING2 + 14) item(out, "ding" + Math.round(((L - EV.DING2) / 14) * 6), (pn) => dingDraw(pn, { k: (L - EV.DING2) / 14 }), [1.4, 3.9, -3.4], 1.8, 0, 256);
      }
      break;
    }
    // ---------------------------------------------------------------- 6-8: the observatory at the Cape, then the giant telescope
    case 6: case 7: case 8: case 9: {
      const D = SPOT.OBS_DOOR;
      if (id === 6) {
        // Herschel steps out proudly from the portico (412-423), hands on hips
        if (L >= 404) {
          const u = glide((L - 404) / 32), z = lerp(-13.6, -3.4, u), x = lerp(-14, -11.0, u), y = z < -11.0 ? 0.75 : lerp(0.75, 0.0, clamp01((z + 11.0) / 1.8));
          A(c, 40, HERSCHEL, "her", [x, y, z], [{ f: 404, expr: "proud", armF: "hip", armB: "hip" }, { f: 430, expr: "smile_closed", lean: 2 }], 1, undefined, 1.2);
        }
        S(c, 41, WORKER(2), "wk2", [-6.2, 0, -8.0], { expr: "smile_closed", facing: -1, armR: "hip" }, 1.0);
        void D;
      }
      if (id === 7) {
        // workers heave on the ropes while the giant telescope is hoisted; the foreman points
        const ropeFoot: V3 = [10.0, 0, 7.6];
        for (let k = 0; k < 5; k++) {
          const x = ropeFoot[0] + 0.5 + 0.95 * k, z = ropeFoot[2] + 0.35 * k - 0.4, hv = Math.sin(f * 0.42 + k * 0.6);
          A(c, 50 + k, WORKER(k), "wk" + k, [x, capeY(x, z), z], [{ f: 451, expr: "yell", armF: "pull", armB: "pull" }], -1, (fo) => ({ ...fo, lean: 7 + 6 * hv, expr: L >= EV.TELE3 ? "grin" : "yell" }), 1.0);
          if (k % 2 === 0) puff(out, [x - 0.4, 0.2, z + 0.2], ((f + k * 5) % 24) / 30, 0.8, 0.8, k, "#d8b86a");
        }
        A(c, 56, WORKER(1), "wk1", [8.0, capeY(8.0, 8.0), 8.0], [{ f: 451, expr: "proud", armF: "point" }, { f: EV.TELE3, expr: "shock", armF: "up" }], 1, undefined, 1.05);
      }
      if (id === 8 || id === 9) {
        // Herschel at the side eyepiece, leaning in
        const lean = id === 9 ? 6 : 4;
        A(c, 40, HERSCHEL, "her", [3.2, 0.9, 10.5], [{ f: 496, expr: "proud", look: 0.4 }, { f: 505, expr: "awe", lean, look: 0.9 }], 1, (fo) => ({ ...fo, facing: 1, prop: id === 8 ? undefined : undefined, armR: "hip" }), 1.0);
        if (id === 9) {
          const open = clamp01(0.45 + 0.55 * glide((L - 534) / 8));
          item(out, "eye" + Math.round(open * 8), (pn) => eyeDraw(pn, { open, look: 0.5 }), [3.2, 2.55, 11.2], 1.6, 0, 512);
        }
      }
      break;
    }
    // ---------------------------------------------------------------- 10-11 (and 18): the eyepiece view of the Moon
    case 10: case 11: case 18: {
      if (id === 18) {
        // the plain, empty, cratered Moon: only a small pebble tumbles and a lone dust puff drifts
        puff(out, [-4, 0.3, -12], ((f % 60) / 60) * 1.0, 3.0, 1.0, 2, "#c8c4be");
        break;
      }
      const U = SPOT.UNI, uph = (f / 40) % 1;
      unicorn(c, [U[0], lunarY(U[0], U[2]) + 0.05, U[2]], 3.2, { pose: "graze", phase: q(uph, 10), blink: 0 }, false);
      if (id === 10) {
        // a few friendly man-bats already about: one perched on a crystal waving, two gliding far off
        bat(c, [2.2, lunarY(2.2, -6.6) + 0.1, -6.6], 1.7, { armR: "wave", wave: q(0.5 + 0.5 * Math.sin(f * 0.5), 8), wing: 0.3, mouth: "smile", blink: lidAt(t, 9) });
        for (let k = 0; k < 2; k++) bat(c, [-11 + 22 * ((f * 0.011 + 0.4 * k) % 1), 7.5 + 1.6 * k + 0.5 * Math.sin(f * 0.2 + k), -14 - 3 * k], 2.4, { wing: 0.9, flap: q(Math.sin(f * 0.55 + k * 2), 6), armR: "down", mouth: "smile" }, 0.1 * Math.sin(f * 0.2));
        for (const [x, z] of [[-2.4, -6.2], [1.5, -8.6], [0.4, -5.4]] as number[][]) sparkle(out, [x, 2.0 + 0.4 * Math.sin(f * 0.3 + x), z], f, Math.floor(f / 18) * 18, 0.7, 1.3);
      }
      if (id === 11) {
        // the flock: seven man-bats flap across the sky, one waves and does a loop-de-loop
        for (let k = 0; k < 7; k++) {
          const u = (((L - EV.BATS4 + 12 + k * 9) % 84) + 84) % 84 / 84, x = lerp(-9, 9, u) + 1.6 * Math.sin(k * 2.3), y = 5.6 + 1.9 * Math.sin(k * 1.7) + 0.7 * Math.sin(f * 0.14 + k), z = -9 - 1.3 * k;
          if (k === 0) continue;
          bat(c, [x, y, z], 2.6 - 0.1 * k, { wing: 0.9, flap: q(Math.sin(f * 0.6 + k * 1.9), 6), armR: k % 2 ? "wave" : "down", wave: q(0.5 + 0.5 * Math.sin(f * 0.5 + k), 8), mouth: k % 2 ? "open" : "smile" }, 0.12 * Math.sin(f * 0.17 + k));
        }
        // the show-off in front: loop-de-loop @608-622, a wave afterwards
        const u0 = clamp01((L - 586) / 90), lp = glide((L - EV.LOOP4) / 14), bx = lerp(-6.5, 4.5, u0), by = 4.4 + 1.4 * Math.sin(u0 * 3) + 1.6 * Math.sin(lp * Math.PI), bz = -6.0;
        bat(c, [bx, by, bz], 3.2, { wing: 0.95, flap: q(Math.sin(f * 0.6), 6), armR: lp > 0.95 || L < EV.LOOP4 ? "wave" : "down", wave: q(0.5 + 0.5 * Math.sin(f * 0.6), 8), mouth: "grin", eyes: lp > 0 && lp < 1 ? "happy" : "open" }, -Math.PI * 2 * lp);
        if (lp > 0 && lp < 1) sparkle(out, [bx - 1.4, by + 1.6, bz], f, EV.LOOP4, 2.2, 1.4);
      }
      break;
    }
    // ---------------------------------------------------------------- 12-13 and 21-22: the editor's office
    case 12: case 13: case 21: case 22: {
      out.lights.push({ p: [-1.4, 1.9, -3.7], I: 5, col: "#ffe09a", d: 7 }, { p: [1.0, 3.8, -1.0], I: 4, col: "#fff0d0", d: 10 });
      const LK = SPOT.LOCKE, seat: V3 = [LK[0], 0.5, LK[2] + 0.1];
      if (id === 12) {
        const scrib = L >= EV.SCRIBBLE5 && L < 700, wink = L >= EV.WINK5 - 3;
        SIT(c, 60, LOCKE, "lock", seat, [{ f: 660, expr: "smile_closed" }, { f: EV.SCRIBBLE5, expr: "grin" }, { f: EV.THOUGHT5, expr: "laugh", look: 0.5 }, { f: EV.WINK5, expr: "wink" }], 1,
          (fo) => ({ ...fo, prop: "pen", armR: "hold", lean: scrib ? 3 + 5 * Math.sin(f * 1.7) : 0, headTilt: scrib ? 3 * Math.sin(f * 0.9) : 0 }), 1.25);
        void wink;
        if (L >= EV.THOUGHT5) { const k = glide((L - EV.THOUGHT5) / 10); item(out, "thought" + Math.round(k * 8), (pn) => thoughtDraw(pn, { k }), [0.9, 3.15, -3.9], 3.2, 0.04 * Math.sin(f * 0.1), 1024); }
        if (L >= EV.SCRIBBLE5 && L < EV.THOUGHT5 + 4) for (let k = 0; k < 3; k++) { const g = Math.floor(L / 6) * 6 - k * 6, u = (L - g) / 24; if (u > 0 && u < 1) item(out, "inkd", (pn) => inkSplat(pn, { k: 0.45 }), [0.9 + 0.3 * k, 1.5 + 1.2 * u, -3.2], 0.34, 0, 128); }
      }
      if (id === 13) {
        SIT(c, 60, LOCKE, "lock", seat, [{ f: 700, expr: "wink" }, { f: 712, expr: "grin" }, { f: EV.PAGES5, expr: "laugh" }], 1, (fo) => ({ ...fo, prop: "pen", armR: L < 708 ? "up" : "hold", lean: L >= EV.PAGES5 ? 3 * Math.sin(f * 1.5) : 0 }), 1.25);
        if (L < 742) { const k = 1 - glide((L - 722) / 18); if (k > 0.02) item(out, "thought" + Math.round(k * 8), (pn) => thoughtDraw(pn, { k }), [0.9, 3.15, -3.9], 3.2 * (0.6 + 0.4 * k), 0, 1024); }
        // pages and ink splatters pile up around him
        for (let k = 0; k < 11; k++) {
          const t0 = EV.PAGES5 + k * 2.4; if (L < t0) continue;
          const u = clamp01((L - t0) / 8), rest: V3 = [(k % 2 ? 1 : -1) * (0.85 + 0.2 * Math.floor(k / 2)) + 0.08 * Math.sin(k * 2.7), 1.05 + 0.05 * (k % 3), -2.9 + 0.4 * Math.sin(k * 1.3)];
          paper(c, [rest[0], lerp(rest[1] + 3.2, rest[1], easeOut(u)), rest[2]], 0.95, 0.5 * Math.sin(k * 2.1) + 0.5 * (1 - u), k % 2);
        }
        for (let k = 0; k < 4; k++) { const t0 = EV.PAGES5 + 6 + k * 6; if (L >= t0 && L < t0 + 22) item(out, "splat" + k, (pn) => inkSplat(pn, { k: 1 }), [(k % 2 ? 1 : -1) * (0.8 + 0.4 * (k >> 1)), 1.7 + 0.3 * (k % 2), -2.6], 0.7 * (1 - (L - t0) / 40), 0.5 * k, 256); }
      }
      if (id === 21) {
        const sheep = L >= EV.HAND9 - 3;
        SIT(c, 60, LOCKE, "lock", seat, [{ f: 1085, expr: "neutral" }, { f: 1100, expr: "nervous" }, { f: EV.HAND9, expr: "sheepish" }], 1, (fo) => ({ ...fo, prop: "paper", armR: sheep ? "raise" : "hold", armL: sheep ? undefined : "hold", lean: 0 }), 1.25);
        const k = clamp01((L - 1085) / 12), g = clamp01((L - 1088) / 14);
        item(out, "leaf" + Math.round(g * 6), (pn) => leafFlip(pn, { k: g }), [-2.3, 3.0, -4.0], 2.7 * (0.5 + 0.5 * glide(k)), 0.06 * Math.sin(f * 0.1), 512);
      }
      if (id === 22) {
        const hit = L >= EV.STAMP9, down = glide((L - (EV.STAMP9 - 8)) / 8) * (L < EV.STAMP9 + 6 ? 1 : 1 - glide((L - EV.STAMP9 - 6) / 10));
        SIT(c, 60, LOCKE, "lock", seat, [{ f: 1144, expr: "proud", armF: "raise" }, { f: EV.THOUGHT9 - 6, expr: "grin" }, { f: EV.THOUGHT9 + 14, expr: "sheepish", shrug: 1, armF: "shrug", armB: "shrug" }], 1,
          (fo) => ({ ...fo, prop: L < EV.THOUGHT9 - 4 ? "stamp" : null, armR: L < EV.THOUGHT9 - 4 ? (down > 0.5 ? "out" : "raise") : fo.armR, lean: L < EV.THOUGHT9 - 4 ? 5 * down : 0 }), 1.25);
        if (hit) { const k = glide((L - EV.STAMP9) / 8); item(out, "mark", (pn) => inventionMark(pn), [0.75, 1.3, -2.4], 1.4 * (0.55 + 0.45 * k), 0.12, 512); if (L < EV.STAMP9 + 12) puff(out, [0.75, 1.0, -2.6], (L - EV.STAMP9) / 30, 2.2, 0.45, 2, "#f4e8d0"); }
        if (L >= EV.THOUGHT9) { const k = glide((L - EV.THOUGHT9) / 10); item(out, "thought" + Math.round(k * 8), (pn) => thoughtDraw(pn, { k }), [-0.5, 3.0, -3.9], 3.0, 0.04 * Math.sin(f * 0.1), 1024); }
      }
      break;
    }
    // ---------------------------------------------------------------- 14-15 and 25: the newspaper stand, the crowd of New Yorkers
    case 14: case 15: {
      const ST = SPOT.STAND, gasp = L >= EV.GASP6, k0 = L >= EV.HEARTS6;
      // vendor boy at the stand, the crowd round it reading
      S(c, 70, NEWSBOY(1), "boyv", [ST[0] + 1.5, 0, ST[2] + 2.3], { expr: "yell", prop: "paper", armR: "up", facing: -1, lean: 2 * Math.sin(f * 0.5) }, 0.92);
      const ppl: [string, number, number, number, number][] = [["M", 0, -3.4, 1.2, 0], ["W", 0, -2.5, 2.6, 1], ["M", 1, -3.3, 4.0, 2], ["W", 1, -1.6, 1.4, 3], ["M", 2, -1.7, 3.8, 4], ["K", 0, -2.6, 4.6, 5], ["W", 2, -1.0, 2.8, 6], ["M", 3, -0.6, 0.0, 7]];
      ppl.forEach(([kind, v, x, z, i]) => {
        const o = kind === "M" ? NYM(v + 2) : kind === "W" ? NYW(v + 1) : KID, sc = kind === "K" ? 0.78 : 1.0, fc = FT(c, [x, 0, z], [ST[0], 0, ST[2]]);
        const gp = L >= EV.GASP6 + i;
        let expr: Expr = gp ? "awe" : "smile_closed", beats: Beat[] = [{ f: 776, expr: "smile_closed" }, { f: EV.GASP6 + i, expr: "awe", shrug: 0.7 }, { f: EV.HEARTS6 + 6, expr: "relief" }];
        let ex = (fo: FrontOpts): FrontOpts => ({ ...fo, prop: kind !== "K" && !(id === 15 && (i === 1 || i === 4 || i === 5)) ? "paper" : null, armR: kind !== "K" && !(id === 15 && (i === 1 || i === 4 || i === 5)) ? "hold" : fo.armR });
        if (id === 15) {
          if (i === 1) { beats = [{ f: 825, expr: "nervous", armF: "up" }, { f: EV.FAN6, expr: "relief", armF: "point", armB: "up", look: 0.6 }]; ex = (fo) => ({ ...fo, wave: q(0.5 + 0.5 * Math.sin(f * 1.2), 6), headTilt: 4 }); }
          else if (i === 4) { beats = [{ f: 825, expr: "proud" }, { f: EV.TIP6, expr: "proud", look: 0.6, lean: -2 }]; ex = (fo) => ({ ...fo, prop: null, armR: undefined, hatLift: L >= EV.TIP6 - 2 && L < EV.TIP6 + 26 ? q(0.5 * glide((L - EV.TIP6 + 2) / 6) * (1 - glide((L - EV.TIP6 - 16) / 10)), 10) : 0, headTilt: L >= EV.TIP6 ? -4 : 0 }); }
          else if (i === 5) { beats = [{ f: 825, expr: "grin" }, { f: EV.TIP6 - 6, expr: "laugh", armF: "wave" }]; ex = (fo) => ({ ...fo, wave: q(0.5 + 0.5 * Math.sin(f * 1.1), 6) }); }
        }
        A(c, 80 + i, o, `crd${kind}${v}`, [x, 0, z], beats, fc, ex, sc);
        void expr; void gasp;
      });
      // hearts float up
      if (id === 14 && k0) for (let k = 0; k < 7; k++) { const t0 = EV.HEARTS6 + k * 4, u = (L - t0) / 34; if (u > 0 && u < 1) heart(c, [-3.2 + 0.7 * k + 0.2 * Math.sin(L * 0.2 + k), 2.2 + 3.2 * u, 3.4 + 0.5 * Math.sin(k)], 0.5 + 0.2 * Math.sin(k), 0.15 * Math.sin(L * 0.2 + k)); }
      break;
    }
    case 25: {
      // 1835 again: the crowd nods over a paper; hats lifted to the Moon one after another
      const row: [string, number, number, number][] = [["M", 0, -2.0, 1.4], ["W", 0, -0.6, 2.6], ["M", 1, 0.8, 0.8], ["W", 1, 2.0, 2.4], ["M", 2, -3.0, 3.6], ["K", 0, 0.4, 3.8], ["M", 3, 2.8, 3.8], ["W", 2, -1.6, 4.6]];
      row.forEach(([kind, v, x, z], i) => {
        const o = kind === "M" ? NYM(v + 4) : kind === "W" ? NYW(v + 2) : KID, sc = kind === "K" ? 0.78 : 1.0, tip0 = EV.HATS10 + i * 8;
        const nod = L < EV.HATS10 ? 3 * Math.sin(f * 0.35 + i) : 0, up = kind === "M" ? clamp01(glide((L - tip0) / 8)) * (L < 1394 ? 1 : 1 - glide((L - 1394 - i * 2) / 8)) : 0;
        A(c, 90 + i, o, `crd${kind}${v}`, [x, 0, z], [{ f: 1299, expr: "smile_closed" }, { f: EV.HATS10 + i * 6, expr: "awe", look: 0.0, gaze: -1 }, { f: 1394 + i * 2, expr: "smile" }], FT(c, [x, 0, z], [0, 0, -4]),
          (fo) => ({ ...fo, prop: L < EV.HATS10 && kind !== "K" ? "paper" : null, armR: L < EV.HATS10 && kind !== "K" ? "hold" : kind === "W" || kind === "K" ? "wave" : fo.armR, wave: q(0.5 + 0.5 * Math.sin(f * 0.8 + i), 6),
            hatLift: q(0.6 * up, 10), headTilt: nod + (L >= EV.HATS10 ? -5 : 0), lean: L >= EV.HATS10 ? -2 : 0 }), sc);
      });
      break;
    }
    // ---------------------------------------------------------------- 16: the stack of papers climbs past the ceiling, a coin-bag crown pops on top
    case 16: {
      out.lights.push({ p: [-3.4, 6.8, -2.2], I: 7, col: "#ffc878", d: 14 }, { p: [3.2, 6.8, -2.2], I: 7, col: "#ffc878", d: 14 });
      const gp = (x: number, i: number) => A(c, 100 + i, PRESSMAN(i), "pm" + i, [x, 0, -3.0], [{ f: 874, expr: "awe", gaze: -1, headTilt: -8, shrug: 0.6 }, { f: EV.CROWN7, expr: "jawdrop", armF: "up" }], 1, undefined, 1.0);
      gp(1.9, 0); gp(3.4, 1);
      const top = 0.2 + stackH(f), k = glide((L - EV.CROWN7) / 6);
      if (L >= EV.CROWN7) { const sz = 2.4 * (k * (1 + 0.25 * Math.sin(clamp01((L - EV.CROWN7) / 14) * Math.PI))); item(out, "bag", (pn) => bagDraw(pn), [SPOT.STACK[0], top + 0.55 * sz, SPOT.STACK[2] + 0.2], Math.max(0.05, sz), 0.12 * Math.sin(f * 0.3), 512); sparkle(out, [SPOT.STACK[0] + 0.3, top + 1.4, SPOT.STACK[2] + 0.4], f, EV.CROWN7 + 2, 3.6, 1.4); }
      for (let k2 = 0; k2 < 4; k2++) { const g = EV.STACK7 + k2 * 6, u = (L - g) / 20; if (u > 0 && u < 1) paper(c, [SPOT.STACK[0] + (k2 - 1.5) * 0.7, 1.4 + 6 * u, SPOT.STACK[2] + 1.4], 0.9, 0.5 * Math.sin(k2 + f * 0.1), k2 % 2); }
      break;
    }
    // ---------------------------------------------------------------- 17, 19, 20: Herschel's study
    case 17: {
      out.lights.push({ p: [-2.6, 1.9, -6.0], I: 5, col: "#ffd890", d: 7 });
      const brows = L >= EV.BROWS7 - 3;
      SIT(c, 110, HERSCHEL, "her", [SPOT.DESK_S[0] + 0.1, 0.55, SPOT.DESK_S[2] - 1.5], [{ f: 929, expr: "neutral", look: 0.3, gaze: 0.6 }, { f: 940, expr: "neutral", gaze: 0.8 }, { f: EV.BROWS7, expr: "shock", gaze: 0.2, shrug: 0.4 }, { f: 965, expr: "shock" }], 1,
        (fo) => ({ ...fo, prop: "cup", armR: "hold", headTilt: brows ? -3 : 2 }), 1.2);
      paper(c, [SPOT.DESK_S[0] - 0.4, 1.12, SPOT.DESK_S[2] + 0.05], 1.1, -0.2, 0);
      steam(out, [SPOT.DESK_S[0] + 0.55, 1.55, SPOT.DESK_S[2] - 0.9], 0.5, f);
      break;
    }
    case 19: {
      out.lights.push({ p: [-3.0, 2.2, -1.0], I: 5, col: "#ffd890", d: 8 });
      const sh = L >= EV.SHRUG7 - 2;
      A(c, 111, HERSCHEL, "her", [-3.4, 0, -1.4], [{ f: 995, expr: "neutral" }, { f: 1001, expr: "sheepish", shrug: 1, armF: "shrug", armB: "shrug", dur: 6 }], 1, (fo) => ({ ...fo, facing: 1 }), 1.0);
      const ck = (f / 6) % 1;
      item(out, "cricket" + Math.round(ck * 6), (pn) => cricketDraw(pn, { ph: Math.round(ck * 6) / 6 }), [-2.5, 0.3, -0.3], 0.85, 0, 256);
      if (L >= 996) fxc(out, "note" + (Math.floor(f / 7) % 3), 200, 260, (pn) => fxNote(pn, Math.floor(f / 7) % 3), [-2.0 + 0.1 * Math.sin(f * 0.4), 0.95 + 0.15 * ((f % 14) / 14), -0.2], 0.5, 0.6);
      void sh;
      break;
    }
    case 20: {
      out.lights.push({ p: [3.0, 1.0, -8.6], I: 6, col: "#ff9a4a", d: 8 }, { p: [3.5, 2.6, -3.2], I: 3, col: "#ffe0a0", d: 8 });
      const AR = SPOT.ARMCHAIR, ch = L >= EV.CHUCKLE8, lau = L >= EV.LAUGH8, shake = lau ? 4 * Math.sin(f * 1.7) : ch ? 1.8 * Math.sin(f * 1.4) : 0;
      SIT(c, 112, HERSCHEL, "her", [AR[0], 0.62, AR[2] + 0.2], [{ f: 1017, expr: "neutral", look: 0.3 }, { f: EV.CHUCKLE8, expr: "grin" }, { f: EV.LAUGH8, expr: "laugh", shrug: 0.6 }], 1,
        (fo) => ({ ...fo, prop: lau ? null : "paper", armR: lau ? "hip" : "hold", armL: lau ? "hip" : undefined, lean: shake, headTilt: lau ? -5 : 1 }), 1.0);
      if (lau) { paper(c, [AR[0] + 0.6, 1.05 + 0.05 * Math.sin(f * 1.7), AR[2] + 0.8], 1.2, 0.2 * Math.sin(f * 1.7), 0); for (const sd of [-1, 1]) { const u = ((L - EV.LAUGH8 + (sd > 0 ? 3 : 0)) % 12) / 12; item(out, "tear" + sd, (pn) => fxDrop(pn), [AR[0] + sd * (0.34 + 0.4 * u), 1.7 - 0.3 * u * u, AR[2] + 0.9], 0.22, 0, 128); } }
      break;
    }
    // ---------------------------------------------------------------- 23-24: the modern bench, the phone, the wild post
    case 23: case 24: {
      const B = SPOT.BENCH, raise = L >= EV.WILD10 + 6;
      SIT(c, 120, MODERN, "mod", [B[0] - 0.02, 0.36, B[2] + 0.12], [{ f: 1198, expr: "neutral", gaze: 0.7 }, { f: EV.PHONE10, expr: "smile_closed", gaze: 0.7 }, { f: EV.WILD10 + 6, expr: "stern", gaze: 0.2, headTilt: 5 }, { f: EV.QUEST10 - 2, expr: "annoyed", look: 0.2 }], 1,
        (fo) => ({ ...fo, prop: "phone", armR: "hold" }), 1.3);
      const sc = (f - 1198) / 16, wild = L >= EV.WILD10, slide = glide((L - EV.WILD10) / 10);
      if (id === 23) item(out, "phoneCard" + Math.round(sc * 4) + (wild ? "w" + Math.round(slide * 6) : ""), (pn) => phoneDraw(pn, { sc: Math.round(sc * 4) / 4, wild: wild && slide > 0.02 }), [0.95, 1.65, -2.2], 1.5, -0.05, 1024);
      if (id === 24) {
        item(out, "phoneCard2" + Math.round(sc * 4), (pn) => phoneDraw(pn, { sc: Math.round(sc * 4) / 4, wild: true }), [0.9, 1.6, -2.2], 1.45, -0.04, 1024);
        const k = glide((L - EV.QUEST10) / 10);
        if (L >= EV.QUEST10 - 2) item(out, "q" + Math.round(k * 8), (pn) => questionDraw(pn, { k }), [0.0, 2.6, -2.6], 1.5 * (0.3 + 0.7 * k), 0.06 * Math.sin(f * 0.2), 512);
      }
      void raise;
      break;
    }
    // ---------------------------------------------------------------- 26-27: the big Moon and the man-bat who reads the newspaper
    case 26: case 27: {
      const M = SPOT.MOON_SKY, R = SPOT.R_MOON_SKY;
      if (id === 26) {
        const size = 18, bx = 1.4, rimY = M[1] + Math.sqrt(R * R - bx * bx), pop = glide((L - EV.BATUP10) / 12);
        const feetY = rimY - 0.98 * size + 0.55 * size * pop;
        if (L >= EV.BATUP10 - 1) {
          bat(c, [bx, feetY, M[2] - 0.8], size, { armR: "wave", armL: "down", wave: q(0.5 + 0.5 * Math.sin((L - EV.BATUP10) * 0.55), 8), wing: 0.25, mouth: "open", blink: lidAt(t, 6) });
          sparkle(out, [bx + 0.6, rimY + 1.8, M[2] + 1], f, EV.BATUP10 + 4, 3.6, 1.3);
        }
      } else {
        // the newspaper floats up toward the Moon; the man-bat flies out from behind the rim, catches it @1488, reads, thumbs-up and winks @1500
        const size = 18, fly = glide((L - 1466) / 20), catchK = glide((L - EV.CATCH10) / 6);
        const bx = lerp(1.6, 0.0, fly), feetY = lerp(M[1] + R - 0.45 * size, M[1] - 0.95, fly);
        const reading = L >= EV.CATCH10 + 2, thumb = L >= 1497, wink = L >= EV.WINK10 - 1 && L < EV.WINK10 + 12;
        bat(c, [bx, feetY, lerp(M[2] - 0.8, M[2] + 2.0, fly)], size, { armR: thumb ? "thumb" : reading ? "hold" : "wave", armL: reading && !thumb ? "hold" : "down", paper: reading && !thumb, wave: q(0.5 + 0.5 * Math.sin(f * 0.55), 8), wing: reading ? 0.12 : 0.55, flap: q(fly < 1 ? Math.sin(f * 0.6) : 0, 6), mouth: thumb ? "grin" : "smile", eyes: wink ? "wink" : "open", blink: lidAt(t, 7) }, 0.03 * Math.sin(f * 0.1));
        if (L >= 1470 && L < EV.CATCH10 + 4) {
          const u = clamp01((L - 1470) / 18), e = glide(u), pp: V3 = [lerp(3.0, bx, e), lerp(M[1] - 14, feetY + 0.42 * size, e), lerp(M[2] + 20, M[2] + 3, e)];
          paper(c, pp, 2.3 * (0.8 + 0.4 * e), 0.5 * Math.sin(f * 0.2) * (1 - e), 0);
        }
        if (L >= EV.CATCH10 && L < EV.CATCH10 + 10) sparkle(out, [bx, feetY + 0.4 * size, M[2] + 3], f, EV.CATCH10, 4.6, 1.4);
        if (L >= EV.WINK10 && L < EV.WINK10 + 14) sparkle(out, [bx - 1.2, feetY + 0.55 * size, M[2] + 3], f, EV.WINK10, 3.0, 1.4);
        void catchK; void thumb;
      }
      break;
    }
    default: break;
  }
  void blob;
  return out;
};
