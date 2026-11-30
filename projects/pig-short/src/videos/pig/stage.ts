// Per-segment staging of "The Pig War": every character card and effect card of segment `id` at time t (a pure function of id + t).
// Cast: THE PIG (square cards: side view, CU face, tumble, angel ghost), Lyman Cutlar, Charles Griffin, Captain Pickett, American
// soldiers (blue coats, kepis), British Royal Marines (red coats, tall shakos) + an officer with a monocle, Kaiser Wilhelm I.
// No words, no digits. CONTRACT with world.ts: stage(id, t, cam) -> { places, fx, lights }.
import * as THREE from "three";
import { Outfit, Expr, FrontOpts, SKINS, SKIN, fxNote, fxBurst, fxStars, fxPoof, fxDustCloud } from "./toon";
import { Stage, CamInfo, person, blob, stand, lidAt, q, hh, W_, puff, sparkle, poof, stars, fxc, item, bigCloud, setLight, findSun, SUNV, light2D, Place, steam, act, Beat, tier } from "./cast";
import { V3, SPOT, SHOTS, EV, smooth, glide, lerp, clamp01, easeOut, bayY, farmY, valleyY, islandY, shipPose, boatPose, marineBoat, deckPt, DECK_Y2, fuseK, stampK } from "./story";
import { smokeToon, pigDraw, pigFace, PigOpts, fxSpud, ribbonDraw, questionDraw, leafDraw, calendarDraw, mapSheetDraw, tumbleDraw, birdDraw, warCloud, shovelDraw, jugDraw, loafItem, stampItem, leafFlip, driftDraw, cardDraw } from "./pig";
import { fusePt, FUSE_N } from "./s_land";

// ---------------- outfits ----------------
const O = new Map<string, Outfit>(); const memo = (k: string, f: () => Outfit) => { let o = O.get(k); if (!o) { o = f(); O.set(k, o); } return o; };
const HEADS = ["standard", "bean", "bun"] as const;
const HAIRC = ["#4a3020", "#2a2020", "#7a4a2a", "#a8682e", "#d9b070"];
/** American infantry: dark-blue coat, sky-blue trousers, white cross-belts, a blue kepi with a black peak, a rifle */
export const US = (v: number): Outfit => memo("us" + v, () => ({ jacket: ["#2c5cb4", "#2754a8", "#3364bc"][v % 3], pants: "#82aadc", boots: "#2a2430", hat: "peaked", cap: ["#2c54a0", "#2a4c94"][v % 2], band: "#1a3678", peak: "#1a1a22",
  belt: "#f6f2e6", buttons: "#e8c45a", rifle: true, skin: SKINS[v % 4], moustache: v % 4 === 1 ? "#4a3426" : undefined, beard: v % 7 === 3 ? "#5a3a24" : undefined, beardStyle: "full",
  hair: HAIRC[v % 5], headType: HEADS[v % 3], build: v % 5 === 2 ? "stout" : "adult" }));
/** Royal Marines: scarlet coat, white cross-belts, dark-blue trousers, a tall black shako with a white pom, a rifle */
export const MAR = (v: number): Outfit => memo("mar" + v, () => ({ jacket: ["#d2352f", "#c8302a", "#d83a32"][v % 3], pants: "#2c3252", boots: "#1e1a22", hat: "shako_tall", plume: "#fbf6ea",
  belt: "#f6f2e6", buttons: "#e8c45a", rifle: true, skin: SKINS[(v + 1) % 4], moustache: v % 3 === 0 ? "#6a4a30" : undefined, hair: HAIRC[(v + 2) % 5], headType: HEADS[(v + 1) % 3], build: v % 5 === 1 ? "stout" : "adult" }));
const BR_OFFICER: Outfit = { jacket: "#c42d2a", pants: "#2c3252", boots: "#1e1a22", hat: "shako_tall", plume: "#e83a32", sash: "#e8c040", sword: true, moustache: "#6a4a30", monocle: true, buttons: "#e8c45a", belt: null,
  hair: "#4a3020", headType: "standard", build: "stout", collar: "tunic", skin: SKIN };
const US_OFFICER: Outfit = { jacket: "#2a58a8", pants: "#82aadc", boots: "#1a1620", hat: "peaked", cap: "#2a4c94", band: "#1a3678", peak: "#1a1a22", sash: "#e8c040", sword: true, moustache: "#8a4a22", buttons: "#e8c45a",
  hair: "#8a4a22", headType: "bean", build: "adult", collar: "tunic", skin: SKIN };
const CUTLAR: Outfit = { jacket: "#e2d2a8", pants: "#5a4a3a", boots: "#4a3020", hat: "straw", cap: "#e4c568", band: "#6a3a22", overall: "#4a72b0", collar: "open", beard: "#7a4a28", beardStyle: "full", hair: "#7a4a28", headType: "standard", build: "stout", buttons: "none", skin: SKINS[1] };
const GRIFFIN = (red: number): Outfit => memo("gr" + red, () => ({ jacket: "#2e5a60", pants: "#3a3a48", boots: "#1e1a22", hat: "bowler", cap: "#2a2426", waistcoat: "#d9a83a", collar: "shirt", tie: "#2a2430", beard: "#c0662e", beardStyle: "chops", hair: "#c0662e", headType: "standard", build: "stout", buttons: "none",
  skin: ["#fbf7f2", "#ffd8cc", "#ff9c86", "#f0604a"][red] }));
const PICKETT: Outfit = { jacket: "#2a5ab0", pants: "#82aadc", boots: "#1a1620", hat: "plume", cap: "#243068", plume: "#fbf6ea", hair: "#8a4a22", hairStyle: "curls", sash: "#e8c040", sword: true, moustache: "#8a4a22", buttons: "#e8c45a", collar: "tunic", belt: null,
  headType: "standard", build: "adult", skin: SKIN };
const KAISER: Outfit = { jacket: "#23387a", pants: "#2a2a3a", boots: "#1a1620", hat: "pickel", cap: "#2a2630", beard: "#f2f0ea", beardStyle: "chops", moustache: "#f2f0ea", hair: "#f2f0ea", monocle: true, bigSash: "#c8232c", medals: true, collar: "tunic", buttons: "#e8c45a", sash: "#e8c040",
  headType: "bean", build: "stout", skin: SKIN };
const CLERK = (v: number): Outfit => memo("clerk" + v, () => ({ jacket: ["#5a4a6a", "#4a5a4a"][v % 2], pants: "#3a3a48", boots: "#1e1a22", hat: "bowler", cap: "#3a3438", waistcoat: "#e8e0c8", collar: "shirt", tie: "#c8232c", hair: "#3a2a20", moustache: v % 2 ? "#3a2a20" : undefined, headType: HEADS[v % 3], build: "adult", buttons: "none", skin: SKINS[v % 4] }));

// ---------------- helpers ----------------
const g3 = (p: V3, y = 0): V3 => [p[0], p[1] + y, p[2]];
const RIGHT = new THREE.Vector3();
type Ctx = { out: Stage; cam: CamInfo; t: number; f: number; F: number };
const faceAway = (cam: CamInfo, p: V3, dir: V3 | [number, number]) => (((dir[0] - p[0]) * cam.right.x + (dir[1] ?? 0) * 0 + ((dir as number[])[2] - p[2]) * cam.right.z) >= 0 ? 1 : -1) as -1 | 1;

/** a pig: a square billboard card of `size` m whose paws stand on ground point g; dir = travel / facing direction in the world */
const pig = (c: Ctx, g: V3, dir: V3, o: PigOpts, size = 1.4, roll = 0, key = "pig", lift = 0) => {
  const { out, cam } = c, d = cam.pos.distanceTo(new THREE.Vector3(g[0], g[1] + 0.4, g[2])), px = (size / Math.max(0.05, d)) * 1900 * 1.33;
  const cw = px > 700 ? 1024 : px > 330 ? 512 : 256;
  const mirror = dir[0] * cam.right.x + dir[2] * cam.right.z < 0, light = light2D(cam, mirror);
  const po: PigOpts = { ...o, light, phase: q(o.phase ?? 0, 12) };
  out.places.push({ key: `PIG|${JSON.stringify(po)}`, draw: (pn) => pigDraw(pn, po), x: g[0], y: g[1] + 0.408 * size + lift, z: g[2], scale: size, sq: true, billboard: true, mirror, roll, size: [cw, cw, cw / 600] });
  void key;
  if (o.pose !== "angel") blob(out, g[0], g[1], g[2], size * 0.85);
};
const pigFaceCard = (c: Ctx, p: V3, size: number, chew: number, look: number, blink: number, pose?: "chew" | "wink" | "angel") => {
  const { out, cam } = c, light = light2D(cam, false), o = { chew: q(chew, 16), look: q(look, 6), light, blink: q(blink, 2), pose };
  out.places.push({ key: `PIGF|${JSON.stringify(o)}`, draw: (pn) => pigFace(pn, o), x: p[0], y: p[1], z: p[2], scale: size, sq: true, billboard: true, size: [1024, 1024, 1024 / 600] });
};
const S = (c: Ctx, i: number, o: Outfit, key: string, p: V3, fo: FrontOpts, sc = 1) => stand(c.out, c.cam, i, o, key, p, { blink: lidAt(c.t, i), ...fo }, c.t, sc);
/** an acting-track character */
const A = (c: Ctx, i: number, o: Outfit, key: string, p: V3, beats: Beat[], facing: -1 | 1, extra: (fo: FrontOpts) => FrontOpts = (x) => x, sc = 1) => {
  const { fo, swaps } = act(beats, c.F, facing, i);
  stand(c.out, c.cam, i, o, key, p, { blink: lidAt(c.t, i, swaps), ...extra({ ...fo, facing }) }, c.t, sc);
};
/** a seated character */
const SIT = (c: Ctx, i: number, o: Outfit, key: string, p: V3, fo: FrontOpts, sc = 1) => {
  const { out, cam, t } = c;
  out.places.push(person(cam, W_(i, o, key), p[0], p[1], p[2], { side: false, mirror: false }, { mode: "sit", blink: lidAt(t, i), facing: 1, ...fo }, {}, sc));
};
const jig = (f: number, i: number, amp = 1) => amp * Math.sin(f * 0.7 + i * 2.1);
const talkBob = (F: number, i: number) => Math.abs(Math.sin(F * 0.55 + i));

/** rising smoke puffs from a point (funnels, campfires) */
const smokeUp = (out: Stage, F: number, pos: (g: number) => V3, n: number, size: number, tint: string, every = 5, rise = 1.4, drift: V3 = [0.3, 0, 0], seed = 0) => {
  for (let k = 0; k < n; k++) {
    const g = Math.floor(F / every) * every - k * every, s = (F - g) / 30; if (s < 0) continue;
    const p0 = pos(g), life = (n * every) / 30;
    puff(out, [p0[0] + drift[0] * s, p0[1] + rise * s, p0[2] + drift[2] * s], s, size * (0.7 + 0.6 * (s / life)), life, g + seed, tint);
  }
};
/** a flying item along a parabola: from p0 with velocity v (m/s) from frame f0 */
const ballistic = (p0: V3, v: V3, f: number, f0: number, gy = 9.8): V3 => { const s = (f - f0) / 30; return [p0[0] + v[0] * s, p0[1] + v[1] * s - 0.5 * gy * s * s, p0[2] + v[2] * s]; };

/** ordered rows of soldiers (US blue or British red) */
const SOLDIERS = (c: Ctx, base: number, list: [number, number][], kind: "us" | "br", y: (x: number, z: number) => number, fo: (k: number) => FrontOpts, sc = 1, facing: (k: number) => -1 | 1 = () => 1) => {
  list.forEach(([x, z], k) => S(c, base + k, kind === "us" ? US(k + base) : MAR(k + base), (kind === "us" ? "us" : "mar") + ((k + base) % 8), [x, y(x, z), z], { ...fo(k), facing: facing(k) }, sc));
};

// =====================================================================================================================
export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [], lights: [] };
  const s = SHOTS[id - 1], f = t * 30, F = Math.round(f);
  setLight(s.light); findSun(cam, SUNV);
  const c: Ctx = { out, cam, t, f, F };
  const L = c.F;
  void RIGHT; void faceAway; void talkBob; void g3; void fxNote; void fxBurst; void fxStars; void fxPoof; void SKIN; void sparkle; void poof; void steam; void tier; void clamp01; void fxSpud; void lerp;
  switch (id) {
    // ---------------------------------------------------------------- 1: THE HOOK: two camps and a warship glare at each other, the pig trots in
    case 1: {
      const gl = L >= EV.FLAGS1 + 4 ? 1 : 0, shock = L >= EV.PIG1 - 1;
      const exprUS = (k: number): Expr => (shock ? "jawdrop" : gl ? (k % 2 ? "annoyed" : "stern") : "neutral");
      const hill: [number, number][] = [[-3.4, -6.6], [-4.6, -5.4], [-3.0, -9.2], [-5.6, -8.2], [-6.8, -5.2], [-7.2, -10.0], [-4.4, -11.0], [-1.6, -9.8]];
      hill.forEach(([x, z], k) => S(c, 20 + k, US(k), "us" + k, [x, bayY(x, z), z], { expr: exprUS(k), facing: 1, armR: gl && k % 3 === 0 ? "hip" : undefined, shrug: shock ? 1 : 0, lean: gl ? 2 : 0, gaze: 0 }, 1.55));
      // two gunners beside the cannon
      for (const [k, x, z] of [[0, -2.6, -2.9], [1, -0.4, -3.0]] as number[][]) S(c, 40 + k, US(10 + k), "us" + (10 + k), [x, bayY(x, z), z], { expr: exprUS(k + 1), facing: 1, armR: k ? "hip" : undefined, lean: gl ? 3 : 0 }, 1.55);
      // Marines on the warship's near rail
      const dps = shipPose(0, L), sc = dps.s;
      [-4.3, -2.9, -1.5, -0.1, 1.3, 2.7, 4.1].forEach((lx, k) => {
        const p = deckPt(0, L, lx, DECK_Y2 + 0.05, -1.25 + 0.15 * (k % 2));
        S(c, 60 + k, MAR(k), "mar" + k, p, { expr: shock ? "jawdrop" : gl ? (k % 2 ? "annoyed" : "stern") : "neutral", facing: -1, armR: undefined, shrug: shock ? 1 : 0, lean: gl ? -2 : 0 }, 1.12 * sc);
      });
      { const p = deckPt(0, L, 2.2, DECK_Y2 + 0.05, 0.0); S(c, 70, BR_OFFICER, "bro", p, { expr: shock ? "jawdrop" : gl ? "annoyed" : "stern", facing: -1, armR: "hip" }, 1.15 * sc); }
      smokeUp(out, L, (g) => deckPt(0, g, 1.3, DECK_Y2 + 3.6, 0), 6, 1.4, "#d8d4d8", 6, 1.2, [-0.5, 0, 0.3], 3);
      smokeUp(out, L, (g) => [-4.9, bayY(-4.9, -9.2) + 0.5, -9.2], 6, 1.0, "#bdb6b8", 6, 1.3, [0.3, 0, -0.2], 7);
      // the pig trots in from the right along the shore and stops in the exact middle
      const u1 = smooth((L - 100) / 34), px = -0.7 + 9.4 * (1 - u1), pz = 2.6 + 3.0 * smooth((L - 100) / 48);
      if (L >= 98) pig(c, [px, bayY(px, pz), pz], [-1, 0, 0.1], { pose: L < 134 ? "trot" : "chew", phase: (f / 7) % 1, potato: true }, 2.1, 0);
      break;
    }
    // ---------------------------------------------------------------- 2: the pig CU, chewing, a long deadpan look to camera @164
    case 2: {
      const look = smooth((L - EV.CU2 - 1) / (EV.LOOK2 - EV.CU2 + 2)), chew = L < EV.LOOK2 + 6 ? (f / 9) % 1 : (f / 22) % 1;
      pigFaceCard(c, [0, 1.2, 8.9], 1.05, chew, look, lidAt(t, 77) >= 1 ? 1 : 0);
      break;
    }
    case 3: case 4: break;
    // ---------------------------------------------------------------- 5: two officers tug the island map
    case 5: {
      const H = SPOT.HILL, y = islandY(H[0], -37), tug = 0.14 * Math.sin(f * 0.8);
      const ox = tug, z = -37.2;
      A(c, 80, US_OFFICER, "uso", [H[0] - 1.18 + ox, y, z], [{ f: 270, expr: "stern", armF: "pull" }, { f: EV.PULL2, expr: "annoyed", lean: 6 + 4 * Math.sin(f * 0.8) }], 1, (fo) => ({ ...fo, armR: "pull", lean: 6 + 6 * Math.sin(f * 0.8) }), 1.12);
      A(c, 81, BR_OFFICER, "bro", [H[0] + 1.18 + ox, y, z], [{ f: 270, expr: "stern" }, { f: EV.PULL2, expr: "annoyed", lean: 6 }], -1, (fo) => ({ ...fo, armR: "pull", lean: 6 - 6 * Math.sin(f * 0.8) }), 1.12);
      item(out, "mapsheet" + Math.round(4 * Math.sin(f * 0.8)), (pn) => mapSheetDraw(pn, { wob: Math.round(4 * Math.sin(f * 0.8)) / 4 }), [H[0] + ox, y + 1.25, z + 0.12], 1.15, 0, 512);
      break;
    }
    // ---------------------------------------------------------------- 6-9: Cutlar's potato garden
    case 6: case 7: {
      const CU = SPOT.CUTLAR, proud = L >= 340;
      A(c, 90, CUTLAR, "cut", [CU[0], farmY(CU[0], CU[2]), CU[2]], [{ f: 310, expr: "smile_closed" }, { f: 320, expr: "neutral", headTilt: -3 }, { f: 340, expr: "proud", headTilt: 2 }, { f: 356, expr: "proud", headTilt: 0, lean: -2 }], 1, (fo) => ({ ...fo, prop: "hoe", armR: undefined, lean: (fo.lean ?? 0) + (proud ? 0 : 1.5 * Math.sin(f * 0.2)) }), 1.18);
      break;
    }
    case 8: {
      const P0 = SPOT.PIG_ROOT, bob = Math.sin(f * 0.9), rooting = L >= EV.ROOT3 - 10;
      A(c, 90, CUTLAR, "cut", [0.5, farmY(0.5, -1.3), -1.3], [{ f: 382, expr: "shock", look: 0.4 }, { f: 400, expr: "stern" }, { f: 430, expr: "annoyed" }], 1, (fo) => ({ ...fo, prop: "hoe" }), 1.18);
      pig(c, [P0[0], farmY(P0[0], P0[2]), P0[2]], [1, 0, 0], { pose: rooting ? "root" : "chew", phase: (f / 6) % 1, potato: false }, 1.5, 0.05 * bob);
      // spuds fly out of the soil from 396, six of them, and dirt puffs
      if (L >= EV.ROOT3 - 2) {
        const snout: V3 = [P0[0] + 0.95, 0.35, P0[2] + 0.1];
        for (let k = 0; k < 7; k++) {
          const f0 = EV.ROOT3 + k * 5 + (k % 2) * 2; if (L < f0 || L > f0 + 26) continue;
          const v: V3 = [-1.6 + 0.9 * k - (k % 3) * 0.6, 5.2 + 0.4 * (k % 3), -1.0 + 0.5 * (k % 4)], p = ballistic(snout, v, L, f0);
          item(out, "spud" + (k % 3), (pn) => fxSpud(pn, k % 3), p, 0.42, f * 0.2 + k, 256);
        }
        for (let k = 0; k < 8; k++) { const g = EV.ROOT3 + k * 4; if (L >= g && L < g + 14) puff(out, [snout[0], 0.3, snout[2]], (L - g) / 30, 0.7, 0.45, g, "#7a5234"); }
      }
      for (const [x, z, k] of [[1.6, -1.2, 0], [3.9, -0.4, 1], [4.4, -2.4, 2], [2.2, -3.0, 0]] as number[][]) if (L >= EV.ROOT3 + 16 + 3 * k) item(out, "spuds" + k, (pn) => fxSpud(pn, k), [x, farmY(x, z) + 0.17, z], 0.34, 0.5 * k, 256);
      break;
    }
    case 9: {
      const CUp: V3 = [-1.5, farmY(-1.5, 0.3), 0.3], aim = L >= EV.AIM3, bang = L >= EV.BANG3, rec = bang ? Math.max(0, 1 - (L - EV.BANG3) / 8) : 0;
      A(c, 90, CUTLAR, "cut", CUp, [{ f: 451, expr: "annoyed", armF: "out" }, { f: 456, expr: "stern" }, { f: EV.BANG3 - 1, expr: "shock", lean: -8, dur: 3 }], 1, (fo) => ({ ...fo, prop: "musketAim", armR: "out", lean: (aim ? 2 : 0) - 10 * rec }), 1.18);
      const P9: V3 = [1.7, farmY(1.7, -2.4), -2.4];
      if (L < EV.BANG3 + 5) pig(c, P9, [1, 0, 0], { pose: bang ? "startled" : "root", phase: (f / 6) % 1, potato: false }, 1.5, 0);
      if (bang) { // the white puff of gun smoke fills the frame, then clears
        const M: V3 = [0.5, 1.45, 0.4];
        const bk = clamp01((L - EV.BANG3) / 4), fade = 1 - clamp01((L - (EV.BANG3 + 4)) / 8);
        if (fade > 0) for (const [dx, dy, dz, sz, sd] of [[0.2, 1.5, 2.2, 4.6, 1], [-0.4, 1.7, 2.6, 4.0, 2], [0.9, 1.3, 2.4, 3.8, 3]] as number[][]) {
          const kq = Math.round(bk * 4) / 4;
          fxc(out, `toon${sd}_${kq}`, 600, 600, (pn) => smokeToon(pn, { k: kq, seed: sd }), [M[0] + dx - 0.3, dy, dz], sz * fade * (0.5 + 0.5 * bk), sz * fade * (0.5 + 0.5 * bk), {});
        }
        if (L >= EV.TUMBLE3 - 1) { // the pig tumbles away over the fence, swirl eyes, the spud still in its mouth
          const u = (L - (EV.TUMBLE3 - 2)) / 12, pp: V3 = [1.7 + 2.6 * u, farmY(1.7, -2.4) + 0.4 + 1.6 * Math.sin(Math.min(1, u) * Math.PI), -2.4 - 0.4 * u];
          pig(c, pp, [1, 0, 0], { pose: "tumble", phase: 0, potato: true }, 1.45, -f * 0.55, "pigT", 0);
          stars(out, [pp[0], pp[1] + 0.9, pp[2]], 0.8, f);
        }
      }
      break;
    }
    // ---------------------------------------------------------------- 10-14: the Hudson's Bay trading post
    case 10: case 11: case 12: case 13: case 14: {
      const G = SPOT.GRIFFIN, red = L >= EV.RED4 + 5 ? 3 : L >= EV.RED4 + 2 ? 2 : L >= EV.RED4 - 1 ? 1 : 0, steamOn = L >= EV.RED4;
      let gp: V3 = [G[0], 0, G[2]]; if (id === 12) gp = [62.4, 0, 8.4]; if (id === 13) gp = [65.2, 0, 3.0]; if (id === 10) gp = [60.0, 0, 3.6];
      const stomp = id === 14 && L >= EV.STOMP4 - 1 ? Math.max(0, 1 - (L - EV.STOMP4) / 6) : 0, lift = id === 14 && L >= EV.STOMP4 - 8 && L < EV.STOMP4 ? 0.14 * ((L - (EV.STOMP4 - 8)) / 8) : 0;
      const exprG = L < EV.RIBBON4 - 2 ? "proud" : L < EV.RED4 - 2 ? "shock" : L < EV.RED4 + 8 ? "annoyed" : "yell";
      const gbeats: Beat[] = [{ f: 475, expr: "proud" }, { f: 494, expr: "shock", armF: "up" }, { f: 507, expr: "annoyed" }, { f: EV.RED4, expr: "yell", armF: "hip", armB: "hip" }, { f: 547, expr: "proud", armF: "point", armB: "hip" }, { f: 560, expr: "annoyed", armF: "hip" }, { f: EV.STOMP4, expr: "yell", armF: "hip" }];
      const gy = gp[1] + lift;
      A(c, 100, GRIFFIN(red), "grf" + red, [gp[0], farmY(gp[0], gp[2]) + gy, gp[2]], gbeats, 1, (fo) => ({ ...fo, prop: id === 10 ? "book" : null, armR: id === 10 ? "hold" : fo.armR, lean: (fo.lean ?? 0) + (id === 14 ? 3 * Math.sin(f * 1.3) * (L >= EV.STOMP4 ? 1 : 0) : 0), expr: id === 11 || id === 12 || id === 13 || id === 14 ? (exprG as Expr) : fo.expr }), 1.2);
      if (id === 10) { // two clerks on the porch
        S(c, 101, CLERK(0), "cl0", [56.2, 0.35, 2.1], { expr: "smile_closed", facing: 1 }, 1.1); S(c, 102, CLERK(1), "cl1", [64.4, 0.35, 1.8], { expr: "neutral", facing: -1, armR: "hip" }, 1.1);
      }
      if (id === 11 && L >= EV.RIBBON4 - 1 && L < EV.RED4 + 4) item(out, "ribbon", (pn) => ribbonDraw(pn), [gp[0] + 0.62 + 0.04 * Math.sin(f * 0.5), 1.6 + 0.04 * Math.sin(f * 0.3), gp[2] + 0.55], 0.62, 0.1 * Math.sin(f * 0.4), 256);
      if (steamOn && id >= 11) {
        const hp: V3 = [gp[0], 1.72 + gy, gp[2]];
        for (const sd of [-1, 1]) smokeUp(out, L, () => [hp[0] + sd * 0.34, hp[1], hp[2] + 0.1], 5, 0.5, sd > 0 ? "#ff7a5a" : "#ff6a4a", 3, 1.5, [sd * 0.5, 0, 0], sd + 8);
        if (id === 12 && L >= EV.WHISTLE4 - 2 && L < EV.WHISTLE4 + 24) bigCloud(out, [hp[0], hp[1] + 0.5, hp[2] + 0.2], 1.2, f, EV.WHISTLE4 - 1, 0.7, 5, "#fff2e8", 0.9);
      }
      if (id === 14 && L >= EV.STOMP4) puff(out, [gp[0], 0.3, gp[2] + 0.2], (L - EV.STOMP4) / 30, 1.4, 0.6, 3, "#d8c8a8");
      void stomp;
      break;
    }
    // ---------------------------------------------------------------- 15-16: the landing
    case 15: case 16: {
      const bp = boatPose(f), cy = Math.cos(bp.ry), sy = Math.sin(bp.ry);
      const bw = (lx: number, lz: number): V3 => [bp.x + lx * cy + lz * sy, 0.5, bp.z - lx * sy + lz * cy];
      const land = L >= EV.LAND5, crew: [number, number][] = [[-1.4, -0.45], [-1.4, 0.45], [-0.3, -0.45], [-0.3, 0.45], [0.8, 0.45]];
      const target = (k: number): V3 => [0.2 + 1.6 * k + (k % 2) * 0.3, bayY(0.2 + 1.6 * k, -0.6 + 0.9 * (k % 3)) , -0.4 + 0.9 * (k % 3)];
      if (id === 15) {
        crew.forEach(([lx, lz], k) => {
          const t0 = EV.PICK5 + 4 + 5 * k, u = clamp01((L - t0) / 14);
          if (u <= 0) { SIT(c, 120 + k, US(k + 3), "us" + ((k + 3) % 8), bw(lx, lz), { expr: land ? "grin" : "smile", armR: undefined }); return; }
          const a = bw(lx, lz), b = target(k), pos: V3 = [lerp(a[0], b[0], u), lerp(a[1], b[1], easeOut(u)) + 0.8 * Math.sin(u * Math.PI), lerp(a[2], b[2], u)];
          S(c, 120 + k, US(k + 3), "us" + ((k + 3) % 8), pos, { expr: "grin", facing: 1, armR: u < 1 ? "up" : "wave", wave: q(0.5 + 0.5 * Math.sin(f * 0.6 + k), 8) }, 1.1);
        });
        // Pickett leaps out first and runs up the beach with the flag
        const bow = bw(1.8, 0), pu = clamp01((L - EV.PICK5) / 16), fin = SPOT.PLANT;
        const pk: V3 = pu <= 0 ? [bow[0], 0.55, bow[2]] : [lerp(bow[0], fin[0] - 0.6, pu), lerp(0.55, bayY(fin[0], fin[2]), easeOut(pu)) + 0.9 * Math.sin(Math.min(1, pu * 1.6) * Math.PI), lerp(bow[2], fin[2], pu)];
        S(c, 130, PICKETT, "pick", pk, { expr: "grin", facing: 1, armR: "up", armL: "hip" }, 1.18);
      } else {
        const fp = SPOT.PLANT, y = bayY(fp[0], fp[2]), u = clamp01((L - EV.PLANT5) / 10);
        A(c, 130, PICKETT, "pick", [fp[0] - 0.75, y, fp[2] + 0.1], [{ f: 640, expr: "grin", armF: "up" }, { f: 652, expr: "proud", armF: "hip", armB: "hip", look: 0.3 }, { f: 664, expr: "proud", headTilt: -4 }], 1, (fo) => ({ ...fo, lean: -2 + 3 * (1 - u) }), 1.22);
        [[-1.0, -0.6], [-1.9, 0.5], [1.2, -0.4], [2.2, 0.9]].forEach(([dx, dz], k) => S(c, 140 + k, US(k + 1), "us" + (k + 1), [fp[0] + dx - 0.2, bayY(fp[0] + dx, fp[2] + dz), fp[2] + dz - 1.6], { expr: "laugh", facing: 1, armR: "wave", wave: q(0.5 + 0.5 * Math.sin(f * 0.7 + k * 1.7), 8), armL: k % 2 ? "up" : undefined }, 1.12));
      }
      break;
    }
    // ---------------------------------------------------------------- 17: three warships steam in line
    case 17: {
      for (let k = 0; k < 3; k++) {
        const p = shipPose(k, L);
        smokeUp(out, L, (g) => deckPt(k, g, 1.3, DECK_Y2 + 3.6, 0), 6, 1.6, "#d4d0d4", 6, 1.4, [-0.8, 0, 0.2], 11 * k);
        // wake foam behind each hull
        out.fx.push({ key: "wake", cw: 256, ch: 256, draw: (pn) => fxDustCloud(pn, 0.25, 1, "#ffffff"), x: p.x - 9.5, y: 0.07, z: p.z + 0.8, w: 11, h: 3.2, flat: true, soft: true, rot: 0.28 });
        out.fx.push({ key: "bow", cw: 256, ch: 256, draw: (pn) => fxDustCloud(pn, 0.3, 2, "#ffffff"), x: p.x + 6.8, y: 0.07, z: p.z - 0.6, w: 4.2, h: 2.6, flat: true, soft: true, rot: 0.28 });
        [-4.0, -2.4, -0.8, 0.8, 2.4, 4.0].forEach((lx, j) => S(c, 150 + k * 10 + j, MAR(j + k), "mar" + ((j + k) % 8), deckPt(k, L, lx, DECK_Y2 + 0.05, -1.3 + 0.12 * (j % 2)), { expr: "stern", facing: 1, armR: undefined }, 1.12));
        S(c, 190 + k, BR_OFFICER, "bro", deckPt(k, L, 2.1, DECK_Y2 + 0.05, 0.1), { expr: "proud", facing: 1, armR: "hip" }, 1.15);
      }
      break;
    }
    // ---------------------------------------------------------------- 18: ranks of Marines on the deck stamping to attention
    case 18: {
      const hop = (g: number) => { const k = L - g; return k >= 0 && k < 6 ? 0.1 * Math.sin((k / 6) * Math.PI) : 0; };
      const hopA = hop(EV.STAMP5) + hop(EV.STAMP5 + 7) + hop(EV.STAMP5 + 14) + hop(769);
      for (let r = 0; r < 8; r++) for (let cc = 0; cc < 4; cc++) {
        const lx = -0.2 - r * 1.05, lz = -1.45 + cc * 0.97, k = r * 4 + cc, p = deckPt(0, L, lx, DECK_Y2 + 0.02, lz);
        const fo: FrontOpts = { mode: "stand", expr: L >= EV.STAMP5 ? "stern" : "neutral", facing: 1, armR: undefined };
        S(c, 200 + k, MAR(k), "mar" + (k % 8), [p[0], p[1] + hopA, p[2]], fo, 1.1);
      }
      { const p = deckPt(0, L, -5.2, DECK_Y2 + 0.02, 0.0); S(c, 240, BR_OFFICER, "bro", p, { expr: "annoyed", facing: -1, armR: "hip" }, 1.15); }
      smokeUp(out, L, (g) => deckPt(0, g, 1.3, DECK_Y2 + 3.6, 0), 5, 1.4, "#d4d0d4", 6, 1.4, [-0.8, 0, 0.2], 3);
      break;
    }
    // ---------------------------------------------------------------- 19-20: the standoff: trenches going up; the fuse
    case 19: case 20: {
      const US_Z = SPOT.US_LINE_Z, BR_Z = SPOT.BR_LINE_Z, dig = id === 19, relief = L >= EV.BIRD6 + 3;
      const row = (kind: "us" | "br", z: number, base: number, n: number) => {
        for (let k = 0; k < n; k++) {
          const x = -7.8 + k * (15.6 / (n - 1)), i = base + k, o = kind === "us" ? US(i) : MAR(i), ph = (f / 6 + k * 0.37) % 1, y = valleyY(x, z);
          if (dig) {
            const d = k % 3 !== 2, sw = Math.sin(ph * Math.PI * 2);
            S(c, i, o, (kind === "us" ? "us" : "mar") + (i % 8), [x, y, z], { expr: "pant", facing: kind === "us" ? 1 : -1, prop: d ? "shovel" : null, armR: d ? undefined : "up", lean: d ? 10 * sw : 4 * sw, mode: "stand", sweat: sweatf(L, 800 + k * 3) }, 1.12);
            if (d && ph < 0.14) puff(out, [x + 0.5, y + 1.1, z], ph * 3, 0.55, 0.45, i * 7 + Math.floor(f / 6), "#8a6a44");
          } else S(c, i, o, (kind === "us" ? "us" : "mar") + (i % 8), [x, y, z], { expr: relief ? "relief" : "stern", facing: kind === "us" ? 1 : -1, armR: relief ? (k % 2 ? "palm" : "hip") : undefined, shrug: relief ? 1 : 0, lean: relief ? -4 : 0, sweat: relief ? sweatf(L, EV.BIRD6 + 4 + k) : undefined }, 1.12);
        }
      };
      row("us", US_Z, 300, 8); row("br", BR_Z, 320, 8);
      // gunners at each cannon
      for (const [z, kind, base] of [[6.6, "us", 340], [-12.4, "br", 345]] as [number, "us" | "br", number][]) for (let k = 0; k < 2; k++) {
        const x = (k ? 1 : -1) * 1.9, o = kind === "us" ? US(base + k) : MAR(base + k);
        S(c, base + k, o, (kind === "us" ? "us" : "mar") + ((base + k) % 8), [x, valleyY(x, z), z], { expr: L >= EV.CANN6 ? (relief ? "relief" : "stern") : "pant", facing: kind === "us" ? 1 : -1, armR: relief ? "palm" : undefined, lean: relief ? -4 : 2 }, 1.12);
      }
      if (dig) for (let k = 0; k < 3; k++) { const f0 = EV.DIG6 + 14 + k * 4; if (L >= f0 && L < f0 + 28) { const v: V3 = [(k - 1) * 1.8, 7, -1], p = ballistic([(k - 1) * 3 + 1, 1.4, 8.5], v, L, f0); item(out, "shovelf", (pn) => shovelDraw(pn), p, 0.9, f * 0.35 + k, 256); } }
      if (id === 20) {
        const fk = fuseK(L), sp = fusePt(Math.max(0.02, fk));
        if (L < EV.OUT6) { // the fuse sputters: sparks at its burning end
          out.fx.push({ key: "fusespk" + (L % 3), cw: 200, ch: 200, draw: (pn) => { const g = pn.g; g.save(); g.scale(0.4, 0.4); fxBurst(pn, 0.3 + 0.2 * (L % 3), "#ffd23a", 8, 30, 200); g.restore(); }, x: sp[0], y: sp[1] + 0.15, z: sp[2], w: 0.9, h: 0.9, glow: 2.4 });
          smokeUp(out, L, () => [sp[0], sp[1] + 0.2, sp[2]], 3, 0.35, "#8a8288", 4, 0.9, [0, 0, 0], 5);
        }
        // a soldier calmly stamps it out
        const sx = 2.3, sz = 11.0, stampY = L >= EV.OUT6 - 4 && L < EV.OUT6 ? 0.12 * ((L - (EV.OUT6 - 4)) / 4) : 0;
        S(c, 360, US(21), "us5", [sx, valleyY(sx, sz) + stampY, sz], { expr: L >= EV.OUT6 ? "relief" : "blank", facing: -1, armR: relief ? "palm" : undefined, lean: L >= EV.OUT6 ? -3 : 0 }, 1.15);
        if (L >= EV.OUT6) puff(out, [fusePt(0.45)[0], fusePt(0.45)[1] + 0.2, fusePt(0.45)[2]], (L - EV.OUT6) / 30, 1.2, 0.6, 2, "#cdbf9c");
        // a tumbleweed rolls across no-man's-land, a bird chirps
        if (L >= EV.BIRD6 - 4) { const u = (L - (EV.BIRD6 - 4)) / 60, x = -9 + 18 * u; item(out, "tumbleweed", (pn) => tumbleDraw(pn, { rot: 0 }), [x, valleyY(x, -3) + 0.55, -3], 1.1, -f * 0.18, 256); }
        if (L >= EV.BIRD6) {
          item(out, "bird" + (L % 12 < 6 ? 0 : 1), (pn) => birdDraw(pn, { beak: L % 12 < 6 ? 1 : 0 }), [-1.6, valleyY(-1.6, 7.2) + 1.15, 7.2], 0.5, 0, 256);
          item(out, "note" + (L % 24 < 12 ? 0 : 1), (pn) => fxNote(pn, L % 24 < 12 ? 0 : 1, "#2a4a9a"), [-1.2, valleyY(-1.6, 7.2) + 1.8 + 0.2 * Math.sin(f * 0.4), 7.2], 0.5, 0.2, 256);
        }
      }
      break;
    }
    // ---------------------------------------------------------------- 21-22: the funeral (golden hour)
    case 21: case 22: {
      const CO = SPOT.COFFIN, sal = L >= EV.COFF7 - 2;
      const rows: [number, number][] = [[-2.4, -1.6], [-2.4, -2.8], [-2.4, -4.0], [-2.4, -5.2], [-2.4, -6.4]];
      rows.forEach(([x, z], k) => S(c, 400 + k, US(k + 5), "us" + ((k + 5) % 8), [x, valleyY(x, z), z], { expr: "stern", facing: 1, salute: sal, armR: undefined, mode: "stand" }, 1.15));
      rows.forEach(([x, z], k) => S(c, 410 + k, MAR(k + 4), "mar" + ((k + 4) % 8), [-x, valleyY(-x, z), z], { expr: "stern", facing: -1, salute: sal, armR: undefined, mode: "stand" }, 1.15));
      // the bugler at the head of the coffin
      S(c, 420, US(30), "us6", [0.0, valleyY(0, -7.6), -7.6], { expr: "whistle", facing: 1, prop: "bugle", armR: "drink", lean: id === 21 ? 1.5 * Math.sin(f * 0.8) : 0 }, 1.15);
      if (id === 21 && L < 896) fxc(out, "bnote" + (L % 24 < 12 ? 0 : 1), 256, 256, (pn) => fxNote(pn, L % 24 < 12 ? 2 : 3, "#e8bf42"), [0.9, 2.5 + 0.2 * Math.sin(f * 0.3), -7.4], 0.7, 0.7, {});
      if (id === 21) { S(c, 430, PICKETT, "pick", [-1.2, valleyY(-1.2, -0.4), -0.4], { expr: "stern", facing: 1, salute: sal }, 1.2);
      S(c, 431, BR_OFFICER, "bro", [1.2, valleyY(1.2, -0.4), -0.4], { expr: "stern", facing: -1, salute: sal }, 1.2); }
      // the pig's halo-and-wings ghost floats up over the coffin and gives a thumbs-up
      if (L >= 903) {
        const u = smooth((L - 903) / 24), thumb = L >= 938, y = valleyY(CO[0], CO[2]) + 1.7 + 0.35 * u + 0.08 * Math.sin(f * 0.14);
        pig(c, [CO[0], y - 0.55, CO[2]], [1, 0, 0], { pose: "angel", phase: (f / 20) % 1, potato: false, medal: true, thumb }, 1.3 * (0.4 + 0.6 * u), 0.04 * Math.sin(f * 0.1), "ghost", 0);
        if (L >= 944 && L < 962) { const k = (L - 944) / 18; fxc(out, "tingstars" + Math.round(k * 10), 300, 300, (pn) => { const g = pn.g; g.save(); g.scale(0.5, 0.5); fxBurst(pn, k, "#fff3b0", 8, 40, 180); g.restore(); }, [CO[0] + 0.1, y + 0.9, CO[2] + 0.1], 1.1, 1.1, { glow: 1.5 }); }
      }
      break;
    }
    // ---------------------------------------------------------------- 23: the surveyor's table
    case 23: {
      const TB = SPOT.TABLE, z = TB[2] - 1.7, lookm = L >= EV.QUEST7 - 3;
      A(c, 440, US_OFFICER, "uso", [TB[0] - 1.3, valleyY(TB[0], z), z], [{ f: 952, expr: "neutral", armF: "point", look: 0.2 }, { f: EV.MARK7 - 3, expr: "nervous", armF: "palm", headTilt: -6 }, { f: 1000, expr: "sheepish", armF: "palm" }], 1, (fo) => ({ ...fo }), 1.15);
      A(c, 441, BR_OFFICER, "bro", [TB[0] + 1.3, valleyY(TB[0], z), z], [{ f: 952, expr: "annoyed", armF: "point" }, { f: EV.MARK7 - 1, expr: "nervous", armF: "palm", headTilt: 6 }, { f: 1000, expr: "sheepish", armF: "palm" }], -1, (fo) => ({ ...fo }), 1.15);
      if (lookm) { const k = clamp01((L - (EV.QUEST7 - 3)) / 10), bounce = 1 + 0.18 * Math.sin(Math.min(1, k) * Math.PI * 2) * (1 - k); item(out, "quest", (pn) => questionDraw(pn, { k: 1 }), [TB[0], valleyY(TB[0], TB[2]) + 3.2 + 0.1 * Math.sin(f * 0.15), TB[2] + 0.2], 1.7 * Math.min(1, easeOut(k * 1.3)) * bounce, 0, 512); }
      break;
    }
    // ---------------------------------------------------------------- 24-27: the seasons turn behind the flying calendar leaves
    case 24: case 25: case 26: case 27: {
      const season = id - 24, CAL: V3 = [-1.5, islandY(-1.5, 28.4) + 1.85, 28.4];
      item(out, "cal" + Math.min(4, Math.floor((L - 1030) / 14)), (pn) => calendarDraw(pn, { n: 4 - Math.min(3, Math.floor((L - 1030) / 14)) }), CAL, 1.5, 0, 512);
      for (let k = 0; k < 9; k++) {
        const f0 = EV.CAL8 - 6 + k * 4; if (L < f0) continue; const s2 = (L - f0) / 30; if (s2 > 1.6) continue;
        const dir = k % 2 ? 1 : -1, p: V3 = [CAL[0] + (0.9 + 2.4 * s2) * 1.0 + 0.4 * Math.sin(s2 * 7 + k), CAL[1] + 0.4 - 0.5 * s2 + 1.6 * s2 * (k % 3) * 0.4 + 0.3 * Math.sin(s2 * 9 + k), CAL[2] - 1.5 * s2 - 0.3 * k * 0.05];
        item(out, "leaf" + (k % 2), (pn) => leafDraw(pn, { s: k % 2 }), p, 0.42, dir * (0.6 + s2 * 6 + k), 256);
      }
      // drifting petals / sun sparkles / leaves / snow
      for (let k = 0; k < 26; k++) {
        const ph = (f * (0.012 + 0.006 * hh(k, 3)) + hh(k, 1)) % 1, x = -4.5 + 9 * hh(k, 2) + 0.7 * Math.sin(f * 0.05 + k), z = 17.5 + 13 * hh(k, 4), y = 6.5 * (1 - ph);
        item(out, "dr" + season + (k % 3), (pn) => driftDraw(pn, { kind: season, v: k % 3 }), [x, islandY(x, z) + y + 0.1, z], 0.18, f * 0.1 + k, 128);
      }
      // a soldier by the tent reacts to each season
      const sx = 1.0, sz = 24.6;
      const ex: Expr = [("smile" as Expr), ("pant" as Expr), ("neutral" as Expr), ("pained" as Expr)][season];
      S(c, 500, US(7), "us" + 7 % 8, [sx, islandY(sx, sz), sz], { expr: ex, facing: -1, armR: season === 1 ? "palm" : season === 3 ? "hold" : undefined, armL: season === 3 ? "hold" : undefined, sweat: season === 1 ? sweatf(L, 1042) : undefined, shrug: season === 3 ? 0.8 : 0, lean: season === 3 ? 2.5 * Math.sin(f * 1.6) : 0 }, 1.15);
      S(c, 501, US(8), "us" + 8 % 8, [-6.4, islandY(-6.4, 25.4), 25.4], { expr: ex, facing: 1, armR: season === 0 ? "wave" : undefined, wave: q(0.5 + 0.5 * Math.sin(f * 0.5), 8), shrug: season === 3 ? 0.8 : 0 }, 1.15);
      if (season === 3) for (const sd of [1.0, -6.4]) smokeUp(out, L, () => [sd + 0.2, islandY(sd, sd > 0 ? 24.6 : 25.4) + 1.6, sd > 0 ? 24.6 : 25.4], 3, 0.3, "#ffffff", 8, 0.4, [0, 0, 0], 2);
      break;
    }
    // ---------------------------------------------------------------- 28: the island split in two
    case 28: {
      const hf = islandY, play = L >= EV.CARDS8 - 6;
      // the American camp: a card game at the plank, soldiers by the fire, one on guard
      SIT(c, 520, US(11), "us3", [-2.8, hf(-2.8, 24.0) + 0.48, 24.0], { expr: play ? "grin" : "smile", facing: 1, armR: "hold" }, 1.1);
      SIT(c, 521, US(12), "us4", [-1.0, hf(-1.0, 24.0) + 0.48, 24.0], { expr: "smile_closed", facing: -1, armR: "hold" }, 1.1);
      [[2.9, 26.4], [-5.4, 27.4], [4.8, 31.6], [-3.6, 33.6], [0.3, 36.0], [-7.4, 33.4]].forEach(([x, z], k) => S(c, 522 + k, US(k + 13), "us" + (k + 5) % 8, [x, hf(x, z), z], { expr: k % 2 ? "smile" : "grin", facing: x > 0 ? -1 : 1, armR: k === 2 ? "wave" : undefined, wave: q(0.5 + 0.5 * Math.sin(f * 0.5 + k), 8) }, 1.15));
      // the British camp far away
      [[-2.6, -26.6], [3.6, -24.2], [-5.6, -31], [4.8, -31.6], [0.6, -35.6], [-1.4, -23.4]].forEach(([x, z], k) => S(c, 540 + k, MAR(k + 3), "mar" + (k + 3) % 8, [x, hf(x, z), z], { expr: k % 2 ? "smile" : "grin", facing: x > 0 ? -1 : 1, armR: k === 4 ? "wave" : undefined, wave: q(0.5 + 0.5 * Math.sin(f * 0.5 + k), 8) }, 1.15));
      smokeUp(out, L, () => [2.2, hf(2.2, 27) + 0.5, 27], 6, 1.0, "#bdb6b8", 6, 1.2, [0.3, 0, 0], 3); smokeUp(out, L, () => [-2.6, hf(-2.6, -27) + 0.5, -27], 6, 1.0, "#bdb6b8", 6, 1.2, [0.3, 0, 0], 8);
      break;
    }
    // ---------------------------------------------------------------- 29: the middle line: cards, trading, waving
    case 29: {
      const hf = islandY, zz = (z: number) => hf(0, z);
      const wv = (k: number) => q(0.5 + 0.5 * Math.sin(f * 0.6 + k), 8);
      S(c, 560, US(15), "us1", [-0.4, zz(1.6), 1.6], { expr: "grin", facing: -1, armR: "wave", wave: wv(0) }, 1.15);
      S(c, 561, MAR(9), "mar1", [0.4, zz(-1.6), -1.6], { expr: "grin", facing: 1, armR: "wave", wave: wv(1) }, 1.15);
      S(c, 562, US(16), "us2", [0.5, zz(3.4), 3.4], { expr: "laugh", facing: -1, armR: "offer" }, 1.15);
      S(c, 563, MAR(10), "mar2", [-0.5, zz(-3.2), -3.2], { expr: "smile", facing: 1, armR: "offer" }, 1.15);
      // a jug goes one way and a loaf the other across the line
      if (L >= EV.CARDS8 - 2) { const u = clamp01((L - (EV.CARDS8 - 2)) / 30), s1 = Math.sin(u * Math.PI);
        item(out, "jug", (pn) => jugDraw(pn), [lerp(0.3, -0.3, u), zz(0) + 1.5 + 0.4 * s1, lerp(2.4, -2.3, u)], 0.38, 0.2 * u, 256);
        item(out, "loaf", (pn) => loafItem(pn), [lerp(-0.2, 0.3, u), zz(0) + 1.4 + 0.4 * s1, lerp(-2.4, 2.3, u)], 0.4, -0.2 * u, 256); }
      // two sitters with cards on a barrel off to the side
      SIT(c, 564, US(17), "us3", [-1.6, zz(5.8) + 0.48, 5.8], { expr: "smile_closed", facing: 1, armR: "hold" }, 1.1);
      SIT(c, 565, MAR(11), "mar3", [-0.6, zz(5.8) + 0.48, 6.6], { expr: "grin", facing: -1, armR: "hold" }, 1.1);
      break;
    }
    // ---------------------------------------------------------------- 30: the slow pan across the island, the garden between the camps
    case 30: {
      const hf = islandY, wv = (k: number) => q(0.5 + 0.5 * Math.sin(f * 0.5 + k), 8);
      [[-2.2, 24.0], [1.6, 22.4], [-0.6, 18.2]].forEach(([x, z], k) => S(c, 580 + k, US(k + 20), "us" + (k + 2) % 8, [x, hf(x, z), z], { expr: "smile", facing: x > 0 ? -1 : 1, armR: k === 1 ? "wave" : undefined, wave: wv(k) }, 1.15));
      S(c, 584, US(25), "us5", [-3.0, hf(-3.0, 11.0), 11.0], { expr: "grin", facing: 1, prop: "hoe" }, 1.15);
      S(c, 585, MAR(15), "mar4", [3.0, hf(3.0, -10.0), -10.0], { expr: "grin", facing: -1, prop: "hoe" }, 1.15);
      S(c, 586, US(26), "us6", [-1.0, hf(0, 2.0), 2.0], { expr: "proud", facing: 1, prop: "hoe" }, 1.15); S(c, 587, MAR(16), "mar5", [1.0, hf(0, -2.0), -2.0], { expr: "proud", facing: -1, prop: "hoe" }, 1.15);
      [[-2.4, -22.4], [1.8, -20.6], [-0.4, -25.6], [3.4, -27.0]].forEach(([x, z], k) => S(c, 590 + k, MAR(k + 20), "mar" + (k + 6) % 8, [x, hf(x, z), z], { expr: "smile", facing: x > 0 ? -1 : 1, armR: k === 2 ? "wave" : undefined, wave: wv(k) }, 1.15));
      smokeUp(out, L, () => [2.2, hf(2.2, 27) + 0.5, 27], 6, 1.0, "#bdb6b8", 6, 1.2, [0.3, 0, 0], 3); smokeUp(out, L, () => [-2.6, hf(-2.6, -27) + 0.5, -27], 6, 1.0, "#bdb6b8", 6, 1.2, [0.3, 0, 0], 8);
      break;
    }
    // ---------------------------------------------------------------- 31-33: the Kaiser's study
    case 31: case 32: case 33: {
      const K = SPOT.KAISER, studying = L >= EV.MAP9 - 2 && L < EV.STAMP9 - 18, raise = L >= EV.STAMP9 - 16;
      const kb: Beat[] = [{ f: 1210, expr: "neutral", look: 0.2 }, { f: 1224, expr: "stern", look: 0 }, { f: EV.MAP9, expr: "stern", gaze: 0.8, headTilt: 8 }, { f: 1270, expr: "annoyed", gaze: 0.5 }, { f: EV.STAMP9 - 14, expr: "stern", gaze: 0.6, headTilt: 3 },
        { f: EV.STAMP9 + 4, expr: "proud", gaze: 0.2, headTilt: 0 }, { f: EV.CALF9, expr: "neutral", look: -0.3, headTilt: -3 }];
      const sk = stampK(f), dust = L >= EV.STAMP9;
      A(c, 600, KAISER, "kai", [K[0], 0, K[2]], kb, 1, (fo) => ({ ...fo, armR: raise ? (["up", "out", clamp01(sk)] as unknown as FrontOpts["armR"]) : studying ? "hold" : "hip", armL: "hip", lean: 0, expr: fo.expr }), 1.28);
      if (raise && L < EV.STAMP9 + 22) item(out, "stamp", (pn) => stampItem(pn), [K[0] + 0.58, 1.48 - 0.38 * sk, K[2] + 0.75], 0.62, 0, 256);
      if (dust) { bigCloud(out, [K[0] + 0.73, 1.2, K[2] + 0.9], 1.6, f, EV.STAMP9, 0.5, 2, "#eadfc8", 0.5); if (L < EV.STAMP9 + 10) fxc(out, "seal" + L, 300, 300, (pn) => { const g = pn.g; g.save(); g.scale(0.5, 0.5); fxBurst(pn, (L - EV.STAMP9) / 10, "#fff3b0", 8, 40, 200); g.restore(); }, [K[0] + 0.73, 1.2, K[2] + 0.9], 1.2, 1.2, { glow: 1.3 }); }
      if (L >= 1234 && L < 1244) { const k = (L - 1234) / 10; fxc(out, "plink" + Math.round(k * 6), 300, 300, (pn) => { const g = pn.g; g.save(); g.scale(0.5, 0.5); fxBurst(pn, k, "#ffffff", 6, 20, 120); g.restore(); }, [K[0] + 0.22, 1.82, K[2] + 0.5], 0.5, 0.5, { glow: 1.6 }); }
      // the calendar on the desk, a leaf flips @1303
      item(out, "calD", (pn) => calendarDraw(pn, { n: 4 }), [-1.7, 1.55, -3.9], 1.1, 0, 512);
      if (L >= EV.CALF9 - 2 && L < EV.CALF9 + 16) { const k = (L - (EV.CALF9 - 2)) / 16; item(out, "flip" + Math.round(k * 8), (pn) => leafFlip(pn, { k: Math.round(k * 8) / 8 }), [-1.7, 1.8, -3.82], 0.7, 0, 256); }
      break;
    }
    // ---------------------------------------------------------------- 34: the bay at morning: the Marines row home
    case 34: {
      for (let j = 0; j < 3; j++) {
        const mb = marineBoat(j, L), cy = Math.cos(mb.ry), sy = Math.sin(mb.ry);
        const bw = (lx: number, lz: number): V3 => [mb.x + lx * cy + lz * sy, 0.5, mb.z - lx * sy + lz * cy];
        [[-1.2, -0.45], [-1.2, 0.45], [-0.1, -0.45], [-0.1, 0.45]].forEach(([lx, lz], k) => SIT(c, 620 + j * 6 + k, MAR(j * 4 + k), "mar" + (j * 4 + k) % 8, bw(lx, lz), { expr: "grin", armL: "wave", prop: "shako", wave: q(0.5 + 0.5 * Math.sin(f * 0.6 + k + j), 8) }, 1.0));
      }
      // Marines at the ship rails wave their shakos too
      for (let k = 0; k < 3; k++) [-3.0, -1.4, 0.2, 1.8].forEach((lx, j) => S(c, 650 + k * 8 + j, MAR(j + k), "mar" + (j + k) % 8, deckPt(k, L, lx, DECK_Y2 + 0.05, -1.3), { expr: "grin", facing: 1, armL: "wave", prop: "shako", wave: q(0.5 + 0.5 * Math.sin(f * 0.6 + k + j), 8) }, 1.1));
      // the Americans on the shore wave back
      [[-3.8, 1.8], [-2.2, 2.6], [-0.6, 1.6], [-5.2, 3.0], [0.9, 2.8]].forEach(([x, z], k) => S(c, 680 + k, US(k + 2), "us" + (k + 2) % 8, [x, bayY(x, z), z], { expr: "grin", facing: 1, armR: "wave", wave: q(0.5 + 0.5 * Math.sin(f * 0.55 + k * 1.3), 8) }, 1.15));
      break;
    }
    // ---------------------------------------------------------------- 35-38: two great powers, warships, soldiers, a whole war
    case 35: {
      S(c, 700, US(1), "us1", [-4.8, bayY(-4.8, 4.0), 4.8], { expr: "stern", facing: 1, salute: true }, 1.2); S(c, 701, MAR(2), "mar2", [4.6, bayY(4.6, 4.0), 4.8], { expr: "stern", facing: -1, salute: true }, 1.2);
      break;
    }
    case 36: {
      for (let k = 0; k < 3; k++) {
        smokeUp(out, L, (g) => deckPt(k, g, 1.3, DECK_Y2 + 3.6, 0), 6, 1.6, "#d4d0d4", 6, 1.4, [-0.8, 0, 0.2], 11 * k);
        [-4.0, -2.4, -0.8, 0.8, 2.4, 4.0].forEach((lx, j) => S(c, 710 + k * 10 + j, MAR(j + k), "mar" + ((j + k) % 8), deckPt(k, L, lx, DECK_Y2 + 0.05, -1.3 + 0.12 * (j % 2)), { expr: "stern", facing: 1 }, 1.12));
      }
      break;
    }
    case 37: {
      for (let k = 0; k < 12; k++) {
        const x = -8.2 + ((f - 1499) * 0.3 + k * 1.55) % 18.6 - 0.0, ph = (f / 12 + k * 0.17) % 1, z = 2.4 + 0.2 * (k % 2);
        S(c, 730 + k, k % 2 ? MAR(k) : US(k), (k % 2 ? "mar" : "us") + k % 8, [x - 4.0, bayY(x - 4, z), z], { mode: "march", phase: q(ph, 12), expr: "stern", facing: 1, lift: 70 }, 1.15);
      }
      break;
    }
    case 38: {
      const k = smooth((L - EV.CLOUD10) / 10), spin = (f / 36) % 1, flash = L % 6 < 3 ? 1 : 0;
      fxc(out, "war" + Math.round(spin * 24) + "_" + flash, 600, 600, (pn) => warCloud(pn, { t: Math.round(spin * 24) / 24 }), [0, 4.4, -4], 9.6 * (0.3 + 0.7 * k), 9.6 * (0.3 + 0.7 * k), { rot: 0.05 * Math.sin(f * 0.3) });
      break;
    }
    // ---------------------------------------------------------------- 39-40: the monument at golden hour; the real pig winks
    case 39: case 40: {
      const MO = SPOT.MONUMENT, hf = islandY, wink = L >= EV.WINK10 - 6;
      const side: [number, number, number][] = [[-29.4, -5.6, 0], [-29.2, -4.2, 1], [-29.0, -2.8, 0], [-29.4, 2.8, 1], [-29.2, 4.2, 0], [-29.0, 5.6, 1]];
      side.filter(([, z]) => id !== 40 || z < 0).forEach(([x, z, br], k) => S(c, 760 + k, br ? MAR(k) : US(k), (br ? "mar" : "us") + k % 8, [x, hf(x, z), z], { expr: "proud", facing: -1, salute: true, mode: "stand" }, 1.18));
      const px = id === 40 ? -30.6 : -29.8, pz = id === 40 ? 1.0 : 1.6;
      pig(c, [px, hf(px, pz), pz], [1, 0, -0.5], { pose: wink ? "wink" : "chew", phase: (f / 16) % 1, potato: true, medal: true }, id === 40 ? 1.7 : 1.3, 0);
      void MO;
      break;
    }
    default: break;
  }
  return out;
};
const sweatf = (f: number, f0: number) => { const u = (f - f0) / 14; return u > 0 && u < 1 ? q(u, 14) : undefined; };
void smooth; void glide; void fusePt; void FUSE_N; void stand; void q; void hh; void cardDraw; void stampK; void farmY; void lerp; void SHOTS; void fxSpud; void SKINS;
