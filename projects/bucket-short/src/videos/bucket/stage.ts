// Per-segment staging of "The War of the Bucket": every character card, effect card, bucket and rope of segment `id` at time t (a pure function of id + t).
// Cast: Bologna's huge red army (tabards with a white cross, steel round helmets, spears) and its pompous captain (feathered golden helmet, long red cape);
// Modena's few scrappy blue-green soldiers (golden bucket on the tabard) and the small sly Modenese captain; cathedral workers; modern tourists; the poet
// Tassoni (beret, long cloak, quill); the opera singer and the tiny opera crowd. The hero prop is the 3D oak bucket (props.ts): this file poses it.
// No words, no digits: pictograms only. CONTRACT with world.ts: stage(id, t, cam) -> { places, fx, lights, buckets, ropes }.
import * as THREE from "three";
import { Outfit, Expr, FrontOpts, SKINS, SKIN, fxNote, fxDrop, fxStars, bodyFront, fxBurst } from "./toon";
import { Stage, CamInfo, blob, lidAt, q, puff, sparkle, fxc, item, setLight, findSun, SUNV, light2D, act, Beat, person, W_, bigCloud, hh } from "./cast";
import { V3, SPOT, SHOTS, EV, smooth, glide, lerp, clamp01, easeOut, TOWNS, FPS } from "./story";
import { flagDraw, helmetDraw, cupDraw, bulbDraw, calendarDraw, seasonDraw, stickerDraw, phoneDraw, powDraw, frownDraw, bunting } from "./art";
import { valleyY, hillY, townPt, castleY, CASTLE, TENTS } from "./valley";
import { TW } from "./square";
import { OP } from "./rooms";
import type { BucketPose, RopePose } from "./props";

// ---------------- outfits ----------------
const O = new Map<string, Outfit>(); const memo = (k: string, f: () => Outfit) => { let o = O.get(k); if (!o) { o = f(); O.set(k, o); } return o; };
const HEADS = ["standard", "bean", "bun"] as const;
const HAIRC = ["#4a3020", "#2a2020", "#7a4a2a", "#a8682e", "#d9b070"];
const STEEL = ["#a4aebc", "#98a4b4", "#b0b8c4", "#8f9aaa"];
/** a Bologna soldier: red tabard with the white cross, a steel round helmet, a spear */
export const BOLS = (v: number): Outfit => memo("bols" + (v % 8), () => ({ jacket: "#cf3631", pants: "#4a3f55", boots: "#3a2a22", hat: "helm", cap: STEEL[v % 4], emblem: "cross", spear: true, rifle: true, buttons: "none", collar: "tunic",
  hair: HAIRC[v % 5], moustache: v % 3 === 0 ? "#3a2a20" : undefined, headType: HEADS[v % 3], build: v % 4 === 1 ? "stout" : "adult", skin: SKINS[v % 4], belt: "#5a3a22" }));
/** the pompous Bolognese captain: a golden feathered helmet, a long dark-red cape, a rich red tunic with the cross, a big chest */
export const BOLCAP: Outfit = { jacket: "#e04a3a", pants: "#4a3f55", boots: "#2a1c1a", hat: "helm", cap: "#e8be4a", plume: "#fffaf0", emblem: "cross", cape: "#a8222a", capeLong: true, buttons: "none", collar: "tunic",
  moustache: "#2a2020", headType: "standard", build: "stout", skin: SKINS[1], belt: "#e8c040", bigSash: "#f2c23a", medals: true };
/** a scrappy Modena soldier: blue-green tabard with the golden bucket, mismatched helmets and caps */
export const MODS = (v: number): Outfit => memo("mods" + (v % 8), () => ({ jacket: "#1f9a8c", pants: "#5a4a3a", boots: "#4a3626", hat: v % 3 === 0 ? "feltcap" : v % 3 === 1 ? "helm" : "flatcap", cap: v % 3 === 0 ? "#c49a4a" : v % 3 === 1 ? "#b9a98c" : "#7a5a3a",
  emblem: "bucket", spear: v % 2 === 0, rifle: v % 2 === 0, buttons: "none", collar: "open", hair: HAIRC[(v + 2) % 5], moustache: v % 4 === 1 ? "#3a2a20" : undefined, headType: HEADS[(v + 1) % 3], build: v % 3 === 0 ? "kid" : "slim", skin: SKINS[(v + 1) % 4] }));
/** the small sly Modenese captain: teal tunic with a golden bucket, a short teal cape, a dented helmet with a small plume */
export const MODCAP: Outfit = { jacket: "#1f9a8c", pants: "#4a3f55", boots: "#3a2a22", hat: "helm", cap: "#c9ad6a", plume: "#f2b82a", emblem: "bucket", cape: "#157a6e", buttons: "none", collar: "tunic", moustache: "#3a2a20",
  headType: "bean", build: "kid", skin: SKINS[2], belt: "#e8c040" };
/** the poet Tassoni: a beret, a long plum cloak, a wry grin, a quill */
export const TASSONI: Outfit = { jacket: "#6a3f8a", pants: "#3a2a4a", boots: "#2a1c22", hat: "beret", cap: "#c0452e", hair: "#3a2a20", cape: "#47295e", capeLong: true, quill: true, collar: "shirt", tie: "#f4ecd8", moustache: "#3a2a20",
  headType: "bean", build: "slim", skin: SKINS[1], buttons: "#e8c45a" };
const WORKER = (v: number): Outfit => memo("wk" + v, () => ({ jacket: ["#c8a868", "#8a6a4a", "#d8c8a0", "#7a8a5a"][v % 4], pants: ["#5a4a3a", "#3a4a5a"][v % 2], boots: "#3a2a22", hat: v % 2 ? "straw" : "flatcap", cap: ["#e4c568", "#6a5a42"][v % 2], collar: "open", braces: "#7a3a2a",
  hair: HAIRC[v % 5], moustache: v % 3 === 0 ? "#3a2a20" : undefined, headType: HEADS[v % 3], build: v % 3 === 1 ? "stout" : "adult", skin: SKINS[(v + 1) % 4] }));
const TOURIST = (v: number): Outfit => memo("tr" + v, () => ({ jacket: ["#e8764a", "#3a8ad0", "#f0c030", "#7a5ac9", "#4aa878", "#d94a6a"][v % 6], pants: ["#3a5a8a", "#4a4a54", "#6a5a3a"][v % 3], boots: "#f4f0ea", hat: v % 2 ? "cap" : "hair", hairStyle: (["bowl", "side", "spiky", "crop"] as const)[v % 4], cap: ["#d63a3a", "#2a7ad0", "#f0f0f0"][v % 3],
  hair: HAIRC[v % 5], collar: "open", build: v % 5 === 3 ? "kid" : "adult", skin: SKINS[v % 4], headType: HEADS[v % 3], dress: v % 4 === 2 ? "#e94a8a" : undefined }));
const GUIDE: Outfit = { jacket: "#f0c030", pants: "#2a3a5a", boots: "#f4f0ea", hat: "cap", cap: "#d63a3a", hair: "#4a3020", collar: "open", build: "adult", skin: SKINS[2], headType: "standard", glasses: true };
const SINGER: Outfit = { jacket: "#c25a7a", pants: "#3a3a48", boots: "#2a2024", hat: "plume", cap: "#243068", plume: "#fbf6ea", dress: "#c25a7a", longDress: true, collar: "shirt", hair: "#d9b070", build: "stout", skin: SKINS[1], headType: "standard", bigSash: "#f2c23a" };
const OPERA = (v: number): Outfit => memo("op" + v, () => ({ jacket: ["#2c3a5a", "#7a4a62", "#4a6a8a", "#a8604a", "#2f5a4a"][v % 5], pants: "#3a3a48", boots: "#241a1a", hat: v % 2 ? "plume" : v % 3 ? "lady" : "tophat", cap: ["#e9cf8f", "#f2c8d4", "#c8dcf0", "#243068", "#2c2a36"][v % 5],
  plume: "#fbf6ea", dress: v % 2 ? ["#c25a7a", "#5a8fc2", "#d9a441"][v % 3] : undefined, longDress: v % 2 === 1, hair: HAIRC[v % 5], collar: "shirt", tie: "#f4ecd8", build: v % 4 === 1 ? "stout" : "adult", skin: SKINS[v % 4], headType: HEADS[v % 3], moustache: v % 2 ? undefined : "#3a2a20" }));
/** the silhouette army of the ending: the same soldiers in dusk-dark plum, no faces to read */
const SIL = (v: number): Outfit => memo("sil" + (v % 6), () => ({ jacket: "#3a3050", pants: "#2c2640", boots: "#241c34", hat: "helm", cap: "#4a4262", spear: true, rifle: true, buttons: "none", collar: "tunic", hair: "#2a2438", headType: HEADS[v % 3], build: v % 3 === 1 ? "stout" : "adult", skin: "#6a5a7a", belt: "#3a3050" }));

// ---------------- helpers ----------------
type Ctx = { out: Stage; cam: CamInfo; t: number; f: number; F: number; id: number };
/** a card: like cast.stand() but the contact blob is optional (crowds skip it) */
const P = (c: Ctx, i: number, o: Outfit, key: string, p: V3, fo: FrontOpts, sc = 1, bl = true) => {
  const facing = fo.facing ?? ((p[0] - c.cam.pos.x) * c.cam.right.x + (p[2] - c.cam.pos.z) * c.cam.right.z > 0 ? -1 : 1);
  const { roll, ...fo2 } = fo as FrontOpts & { roll?: number };
  const pl = person(c.cam, W_(i, o, key), p[0], p[1], p[2], { side: false, mirror: false }, { mode: "stand", blink: lidAt(c.t, i), ...fo2, facing }, {}, sc);
  if (roll) pl.roll = roll;
  c.out.places.push(pl);
  if (bl && !roll) blob(c.out, p[0], p[1], p[2], sc);
};
const A = (c: Ctx, i: number, o: Outfit, key: string, p: V3, beats: Beat[], facing: -1 | 1, extra: (fo: FrontOpts) => FrontOpts = (x) => x, sc = 1, bl = true) => {
  const { fo, swaps } = act(beats, c.F, facing, i);
  c.out.places.push(person(c.cam, W_(i, o, key), p[0], p[1], p[2], { side: false, mirror: false }, extra({ blink: lidAt(c.t, i, swaps), ...fo, facing }), {}, sc));
  if (bl) blob(c.out, p[0], p[1], p[2], sc);
};
const camX = (c: Ctx, p: V3) => (p[0] - c.cam.pos.x) * c.cam.right.x + (p[2] - c.cam.pos.z) * c.cam.right.z;
/** face toward the middle of the picture */
const inward = (c: Ctx, p: V3): -1 | 1 => (camX(c, p) > 0 ? -1 : 1);
const cardPx = (cam: CamInfo, p: V3, size: number) => { const d = cam.pos.distanceTo(new THREE.Vector3(p[0], p[1], p[2])), px = (size / Math.max(0.05, d)) * 1900 * 1.33; return px > 700 ? 1024 : px > 150 ? 512 : 256; };
/** a flag on a pole whose BASE is at `base`; size = card side in metres */
const flag = (c: Ctx, base: V3, size: number, col: "red" | "teal", f: number, w = 1, ph0 = 0) => {
  const ph = q(((f / 24 + ph0) % 1 + 1) % 1, 8), ww = q(w, 8), right = c.cam.right;
  const p: V3 = [base[0] + right.x * 0.29 * size, base[1] + 0.483 * size, base[2] + right.z * 0.29 * size];
  item(c.out, `flag${col}${ph}${ww}`, (pn) => flagDraw(pn, { c: col, ph, w: ww }), p, size, 0, cardPx(c.cam, p, size));
};
const bucketRope = (c: Ctx, b: BucketPose) => { void c; void b; };
const wob = (F: number, k = 1, ph = 0) => Math.sin(F * 0.7 * k + ph);
/** ease helpers */
const E = (f: number, a: number, d: number) => glide((f - a) / d);
const SC = { x: 0 };
void SC; void bucketRope;

/** the oak bucket's size in the world (a cartoon "huge" bucket) */
export const BS = 1.5;
/** bucket hanging at the well: bottom point, handle apex */
const WELL_B: V3 = [SPOT.WELL[0], 1.2, SPOT.WELL[2]];
const ROLLER: V3 = [SPOT.WELL[0], 2.95, SPOT.WELL[2]];

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [], lights: [], buckets: [], ropes: [] };
  const s = SHOTS[id - 1], f = t * 30, F = Math.round(f);
  setLight(s.light); findSun(cam, SUNV);
  const c: Ctx = { out, cam, t, f, F, id };
  const L = F;
  void SKIN; void easeOut; void clamp01; void smooth; void lerp; void fxDrop; void fxStars; void bodyFront; void fxBurst; void light2D; void fxNote; void sparkle; void fxc; void bigCloud; void powDraw; void hh;
  switch (id) {
    // ================================================================ 1: the clash in the valley (hook, part one)
    case 1: {
      const BF = SPOT.BF, jig = (i: number, k = 1) => 0.22 * k * Math.sin(F * 0.55 + i * 1.7);
      const tumble = (i: number, row: number) => glide((L - EV.TUMBLE1 - row * 1.3) / 16);
      // red army (left): 5 rows of 4, the captain in the middle row
      let n = 0;
      for (let r = 0; r < 5; r++) for (let k = 0; k < 4; k++) {
        const i = n++, cap = r === 2 && k === 3, z = BF[2] - 3.4 + r * 1.9 + 0.3 * (k % 2), x0 = -4.0 + k * 0.98 + (r % 2) * 0.35, tu = tumble(i, r + k * 0.5);
        const x = x0 + 0.4 * glide(F / 70) + jig(i) - 3.4 * tu, y = 0.9 * Math.sin(Math.PI * tu) * (tu > 0 && tu < 1 ? 1 : 0);
        const fallen = tu > 0.02;
        const o = cap ? BOLCAP : BOLS(i);
        P(c, i, o, cap ? "bolcap" : "bols" + (i % 8), [x, y, z], { mode: fallen ? "fall" : "run", phase: q((f / 8 + i * 0.13) % 1, 8), expr: fallen ? "shock" : cap ? "yell" : "stern", lean: fallen ? 0 : -3, facing: 1, roll: fallen ? 0.9 * tu * (i % 2 ? 1 : -1) : 0, armR: fallen ? undefined : undefined } as FrontOpts, cap ? 1.7 : 1.55, !fallen);
        void jig;
      }
      // Modena (right): 3 rows of 3, cheerful, cheering after the red tumble
      for (let r = 0; r < 3; r++) for (let k = 0; k < 3; k++) {
        const i = 40 + r * 3 + k, cap = r === 1 && k === 0, z = BF[2] - 2.2 + r * 2.2, x = 0.9 + k * 1.02 + (r % 2) * 0.3 + jig(i, 0.8) + 0.25 * glide((L - 90) / 14);
        const ch = L >= EV.CHEER1 - 3, hop = ch ? 0.22 * Math.abs(Math.sin((F - 98) * 0.45 + i)) : 0;
        P(c, i, cap ? MODCAP : MODS(i), cap ? "modcap" : "mods" + (i % 8), [x, hop, z], { mode: "run", phase: q((f / 8 + i * 0.2) % 1, 8), expr: ch ? "laugh" : "yell", lean: 3, facing: -1, armR: ch ? "up" : undefined, armL: ch && k !== 1 ? "up" : undefined, wave: ch ? q(0.5 + 0.5 * Math.sin(f * 0.8 + i), 6) : undefined } as FrontOpts, cap ? 1.35 : 1.5, true);
      }
      // banners: red high on the left, teal with the golden bucket on the right
      flag(c, [-3.6, 2.4, BF[2] - 0.6], 4.2, "red", f); flag(c, [-1.4, 2.6, BF[2] - 4.4], 3.8, "red", f, 1, 0.3); flag(c, [2.9, 2.0, BF[2] - 2.6], 3.6, "teal", f, 1, 0.5);
      // the comic cloud over the scuffle: soft dust lobes, stars and a pow flash that cycle; it thins out as the red army tumbles
      const dissolve = 1 - clamp01((L - 96) / 26);
      if (dissolve > 0.02) for (let k = 0; k < 4; k++) {
        const cyc = 26, g0 = Math.floor((F + k * 7) / cyc) * cyc - k * 7, s0 = (F - g0) / FPS, sz = (5.4 + 1.2 * (k % 2)) * (0.45 + 0.55 * dissolve);
        puff(out, [-1.6 + k * 1.1 + 0.25 * Math.sin(g0), 1.5 + 0.5 * (k % 2), BF[2] + 0.2 - k * 0.3], s0, sz, 0.9, g0 + k, "#e8dcc4");
      }
      if (L < 100) { const k = q((f / 18) % 1, 10); fxc(out, `stars${k}`, 420, 210, (p) => fxStars(p, k), [-0.2, 3.6, BF[2] - 0.5], 3.0, 1.5); }
      if (L % 22 < 9 && L < 88) item(out, "pow", (p) => powDraw(p), [0.1 + 0.6 * ((L / 22) % 2 - 0.5), 2.4 + 0.3 * (Math.floor(L / 22) % 3), BF[2] + 1.2], 2.2 + 0.4 * (L % 22) / 9, 0.1 * (Math.floor(L / 22) % 3 - 1), 512);
      // helmets flying off
      if (L >= EV.TUMBLE1 - 2) for (let k = 0; k < 6; k++) {
        const u = (f - EV.TUMBLE1 - k * 2.2) / 30; if (u < 0 || u > 1) continue;
        const x = -2.4 - 1.2 * k + 5 * u * (k % 2 ? 1 : -0.6) - 1.5 * u, y = 1.6 + (6 - 0.8 * k) * u - 9 * u * u + 0.6;
        item(out, "helmet", (p) => helmetDraw(p), [x, y, BF[2] - 1.5 + k * 0.3], 1.1, u * 8 * (k % 2 ? 1 : -1), 256);
      }
      break;
    }
    // ================================================================ 2-3: the well in Bologna's square, the bucket is lifted and hugged
    case 2: case 3: {
      const W = SPOT.WELL, rest = WELL_B;
      c.out.lights.push({ p: [1.5, 3.5, 2.5], I: id === 3 ? 4 : 2, col: id === 3 ? "#ffb868" : "#ffe0b0", d: 12 });
      const lift = E(f, EV.LIFT, 10), hug = id === 3 ? 1 : E(f, 153, 9);
      // the thief: sneaks in (stroll, tiptoe lean) from the right, lifts, then hugs the bucket to his chest and grins at us
      const sx = lerp(3.2, 1.05, E(f, 138, 12)), sz = lerp(-0.2, -1.55, E(f, 138, 12)), sp = id === 3 ? [1.05, -1.55] : [sx, sz];
      const grin = L >= 156 || id === 3;
      const tiptoe = id === 2 && L < 150;
      A(c, 7, MODS(2), "thief", [sp[0], 0, sp[1]], [{ f: 0, expr: "nervous" }, { f: 148, expr: "smile" }, { f: 156, expr: "grin" }], -1, (fo) => ({ ...fo, mode: tiptoe ? "stroll" : "stand", phase: tiptoe ? q((f / 20) % 1, 12) : 0, lean: tiptoe ? 5 : 0, armR: lift > 0.3 ? "hold" : "hang", armL: lift > 0.3 ? "hold" : "hang", facing: grin ? 0 : -1, gaze: grin ? 0 : 0 }), 1.12);
      if (id === 2) {
        // lookouts
        A(c, 8, MODS(3), "look1", [3.0 - 0.5 * E(f, 138, 12), 0, 0.2], [{ f: 0, expr: "nervous" }, { f: 152, expr: "grin", armF: "up" }], 1, (fo) => ({ ...fo, mode: L < 150 ? "stroll" : "stand", phase: q((f / 22) % 1, 12), lean: 4 }), 1.1);
        A(c, 9, MODCAP, "capm", [4.2, 0, -0.6], [{ f: 0, expr: "smile_closed" }, { f: 150, expr: "grin", armF: "point" }], 1, (fo) => ({ ...fo, mode: "stand" }), 1.05);
      }
      // the bucket: hangs, is lifted off the rope, then hugged (handle flopped to the side)
      const hugP: V3 = [sp[0] - 0.02, 0.72, sp[1] + 0.34], hang = lift < 0.01;
      const bp: V3 = hang ? rest : [lerp(rest[0], hugP[0], lift), lerp(rest[1], hugP[1], lift) + 0.25 * Math.sin(Math.PI * lift), lerp(rest[2], hugP[2], lift)];
      const sc = id === 3 ? BS * 1.15 : BS;
      out.buckets.push({ p: bp, s: id === 3 ? sc : BS, rz: hang ? 0 : lerp(0, 0.14, lift), rx: hang ? 0 : lerp(0, 0.22, lift), ry: hang ? 0 : lerp(0, 0.35, lift) });
      // rope: roller -> handle apex while hung, then it dangles and swings
      if (hang) out.ropes.push({ a: ROLLER, b: [rest[0], rest[1] + 0.8 * BS, rest[2]] });
      else { const sw = Math.sin((f - EV.LIFT) * 0.4) * 0.25 * Math.exp(-(f - EV.LIFT) / 24); out.ropes.push({ a: ROLLER, b: [W[0] + sw, 2.0, W[2]] }); }
      if (id === 2 && L >= 152) sparkle(out, [hugP[0] - 0.5, 1.4, hugP[2] + 0.2], f, 152, 1.3, 1.3);
      if (id === 3) {
        // glowing rim light behind the bucket + sparkles pinging round it, a drop falling from its base
        out.lights.push({ p: [hugP[0] - 0.2, 1.5, hugP[2] - 1.4], I: 9, col: "#ffcf70", d: 5, halo: L >= 179 ? 3.8 : 2.2 });
        for (let k = 0; k < 4; k++) sparkle(out, [hugP[0] + 0.7 * Math.cos(k * 1.9 + 0.6), 0.9 + 0.6 * Math.sin(k * 2.7 + 1.2), hugP[2] + 0.5 + 0.1 * k], f, EV.GLOW + k * 13 + (L >= 179 ? 0 : 99), 1.0 + 0.2 * k, 1.5);
        for (let k = 0; k < 2; k++) { const u = (((f + k * 11) / 24) % 1); item(out, "drop", fxDrop, [hugP[0] + 0.12 - 0.2 * k, 0.55 - 0.45 * u, hugP[2] + 0.45], 0.1 * (1 - 0.3 * u), 0, 256); }
      }
      break;
    }
    // ================================================================ 4: the two rival cities across the valley
    case 4: {
      const bf = TOWNS[4].bol!, mo = TOWNS[4].mod!;
      void bf; void mo;
      const bTop = townPt(4, "bol", -4.5, 10 + 24, -3), mTop = townPt(4, "mod", -4.5, 8 + 22 + 8, 2.5);
      // steam puffing from both cities, frowning faces on the two big towers
      const stem = (p: V3, k: number) => { for (let j = 0; j < 4; j++) { const g0 = Math.floor((F + j * 6) / 24) * 24 - j * 6, s0 = (F - g0) / FPS; if (L >= EV.STEAM - 3) puff(out, [p[0] + (j - 1.5) * 1.1, p[1] + 1.4, p[2]], s0, 11 * (0.7 + 0.3 * k), 0.8, g0 + j + k, "#f4ece4"); } };
      stem(bTop, 1); stem(mTop, 1);
      if (L >= EV.STEAM - 6) {
        const pop = E(f, EV.STEAM - 6, 8);
        const fb = townPt(4, "bol", -4.5, 10 + 14, -3 + 2.2), fm = townPt(4, "mod", -4.5, 8 + 12, 2.5 + 2.2);
        item(out, "frown", (p) => frownDraw(p), [fb[0], fb[1], fb[2]], 14 * pop, 0, 512); item(out, "frown", (p) => frownDraw(p), [fm[0], fm[1], fm[2]], 12.5 * pop, 0, 512);
      }
      // banners over each city (pop when named)
      const fl1 = townPt(4, "bol", -4.5, 10 + 24 + 4, -3), fl2 = townPt(4, "mod", -4.5, 8 + 22 + 11, 2.5);
      if (L >= EV.FLAGR - 2) flag(c, fl1, 16 * (0.35 + 0.65 * E(f, EV.FLAGR - 2, 10)), "red", f);
      if (L >= EV.FLAGT - 2) flag(c, fl2, 14 * (0.35 + 0.65 * E(f, EV.FLAGT - 2, 10)), "teal", f, 1, 0.4);
      break;
    }
    // ================================================================ 5-6: Bologna's army marches out of the gate; the captain wags a finger at Modena
    case 5: case 6: {
      const T = TOWNS[id].bol!, mk = (lx: number, r: number): V3 => { const y = Math.max(0, hillY("bol", r)) + (r > 15.2 ? 0.07 : 0); return townPt(id, "bol", lx, y, r); };
      void T;
      const adv = id === 6 ? 0.1 * (F - EV.MARCH + 24) : 0;
      const wag = id === 6 ? L >= EV.WAG - 3 : false;
      const capR = id === 5 ? 24 : 24 + adv * 1.0;
      const cap: V3 = mk(0.8, capR);
      // the army: columns of 9 behind and around the captain, rows of 2.0 m, rising up to the gate
      const cols = 9, nrows = id === 5 ? 18 : 22;
      let n = 0;
      for (let r = 0; r < nrows; r++) for (let k = 0; k < cols; k++) {
        const i = n++, rr = capR + 3.2 + r * 2.1 + adv + 0.5 * (k % 2), lx = -4.8 + k * 1.2 + 0.4 * Math.sin(i * 2.1) + (r % 2) * 0.5;
        if (rr > 75) continue;
        const p = mk(lx, rr), marching = id === 6, ph = q((f / 14 + (k % 3) * 0.08 + r * 0.0) % 1, 6);
        const o = BOLS(i);
        P(c, i, o, "bols" + (i % 8), p, { mode: marching ? "march" : "stand", phase: marching ? ph : 0, expr: "stern", lift: 55, facing: k % 2 ? 1 : -1, look: 0 }, 1.3 + 0.0 * r, id === 6 && r < 3);
      }
      // the captain
      const ex: Expr = wag ? "proud" : "proud";
      A(c, 3, BOLCAP, "bolcap", cap, [{ f: 355, expr: "proud", armF: "hip", armB: "hip" }, { f: EV.WAG, expr: ex, armF: "point", armB: "hip" }], -1,
        (fo) => ({ ...fo, mode: id === 6 && L < EV.WAG - 6 ? "march" : "stand", phase: q((f / 14) % 1, 6), lift: 55, lean: wag ? -3 : 2, wave: wag ? q(0.5 + 0.5 * Math.sin(f * 0.75), 8) : undefined, headTilt: wag ? 4 : 0 }), 1.8);
      // banners above the army
      for (let k = 0; k < 5; k++) { const rr = capR + 6 + k * 7 + adv, p = mk(-3.6 + k * 1.9, rr); flag(c, [p[0], p[1] + 2.0, p[2]], 4.4, "red", f, 1, k * 0.2); }
      if (id === 6) {
        // stomping dust at the feet of the front rows + the gate's dark opening
        for (let k = 0; k < 4; k++) { const p = mk(-3 + k * 2, capR + 3.2 + 0.3 * k + adv); const g0 = Math.floor((F + k * 5) / 14) * 14 - k * 5; puff(out, [p[0], p[1] + 0.2, p[2] + 0.4], (F - g0) / FPS, 1.8, 0.5, g0 + k, "#d8bf94"); }
      }
      break;
    }
    // ================================================================ 7: the red army charges proudly toward us, banners high
    case 7: {
      const BF = SPOT.BF;
      let n = 0;
      const rows = 9, cols = 7;
      for (let r = 0; r < rows; r++) for (let k = 0; k < cols; k++) {
        const i = n++, cap = r === 0 && k === 3, x = -4.4 + k * 1.45 + (r % 2) * 0.5 + 0.3 * Math.sin(i * 1.3);
        const o = cap ? BOLCAP : BOLS(i);
        // advance toward the camera (-z)
        const zNow = BF[2] + 14 + r * 2.2 - 0.17 * (F - EV.CHARGE + 6);
        P(c, i, o, cap ? "bolcap" : "bols" + (i % 8), [x, 0, zNow], { mode: "run", phase: q((f / 8 + (k % 3) * 0.15) % 1, 8), expr: cap ? "proud" : "yell", lean: -3, facing: k % 2 ? 1 : -1, armR: cap ? "up" : undefined, wave: cap ? q(0.5 + 0.5 * Math.sin(f * 0.7), 6) : undefined }, cap ? 1.75 : 1.45, r < 3);
        if ((F + k) % 5 === 0 && r === 0) puff(out, [x, 0.3, zNow + 0.8], 0.15, 1.6, 0.6, F + k, "#d8b88a");
      }
      for (let k = 0; k < 4; k++) { const zNow = BF[2] + 14 + 3 + k * 4.4 - 0.17 * (F - EV.CHARGE + 6); flag(c, [-4.0 + 2.6 * k, 2.4, zNow - 1.6], 4.6, "red", f, 1, k * 0.25); }
      break;
    }
    // ================================================================ 8: the little army pops up; the red front rows tumble like dominoes
    case 8: {
      const BF = SPOT.BF;
      // Modena pops out of the ground behind hills and bushes with a bounce
      const pops: [number, number, number, number][] = [[-7.6, -34.6, 0, 0], [-4.6, -33.4, 1, 3], [6.2, -35.0, 2, 1], [3.4, -33.8, 3, 4], [9.4, -34.0, 4, 6], [-10.2, -33.8, 5, 5], [0.4, -36.4, 6, 2]];
      for (const [x, z, k, dl] of pops) {
        const u = clamp01((f - EV.POPUP - dl) / 9), bounce = u < 1 ? Math.sin(u * Math.PI * 1.25) * 0.28 : 0.1 * Math.abs(Math.sin((f - EV.POPUP) * 0.5 + k)), y = -1.9 + 1.9 * easeOut(u) + bounce;
        P(c, 60 + k, k === 6 ? MODCAP : MODS(k), k === 6 ? "modcap" : "mods" + (k % 8), [x, y, z], { mode: "stand", expr: L >= EV.TUMBLE2 - 6 ? "laugh" : "grin", armR: "up", armL: k % 2 ? "up" : undefined, wave: q(0.5 + 0.5 * Math.sin(f * 0.8 + k), 6), facing: x > 0 ? -1 : 1 }, 1.55, false);
      }
      // the red front rows trip and tumble like dominoes (starting on the right, flowing left); the captain's feather droops
      let n = 0;
      for (let r = 0; r < 6; r++) for (let k = 0; k < 6; k++) {
        const i = n++, cap = r === 0 && k === 2, x = -4.6 + k * 1.75 + (r % 2) * 0.6, z = -29.4 + r * 2.6 + 0.3 * (k % 2) - 0.05 * (F - EV.POPUP);
        const d = (5 - k) * 1.6 + r * 1.2, tu = glide((L - EV.TUMBLE2 - d) / 12), fallen = tu > 0.02;
        const y = (fallen ? 0.35 * Math.sin(Math.PI * Math.min(1, tu * 1.1)) : 0) - (tu >= 1 ? 0.0 : 0);
        const o = cap ? BOLCAP : BOLS(i);
        P(c, 100 + i, o, cap ? "bolcap2" : "bols" + (i % 8), [x + 0.5 * tu, y, z + 0.7 * tu], { mode: fallen ? "fall" : "run", phase: q((f / 8 + k * 0.1) % 1, 8), expr: fallen ? "dazed" : cap ? "proud" : "yell", lean: fallen ? 0 : -3, facing: k % 2 ? 1 : -1,
          roll: fallen ? 1.35 * tu * (k % 2 ? 1 : -1) : 0, hatTilt: cap && L >= EV.TUMBLE2 - 2 ? 0.5 : 0, hatLift: cap && L >= EV.TUMBLE2 - 2 ? 0.2 : 0 } as FrontOpts, cap ? 1.7 : 1.45, !fallen);
        if (fallen && tu < 1) puff(out, [x + 0.5 * tu, 0.4, z + 0.7 * tu], (F - EV.TUMBLE2 - d) / FPS, 2.2, 0.5, i, "#d9b98a");
        if (tu >= 0.5) { const u2 = clamp01((f - EV.TUMBLE2 - d - 6) / 40); if (u2 > 0 && u2 < 1 && k % 2 === 0) item(out, "helmet", (p) => helmetDraw(p), [x + 1.4 * u2 + 0.4, 0.4 + 2.2 * Math.sin(Math.PI * u2) * (1 - 0.3 * u2), z + 0.6], 0.8, u2 * 9, 256); }
      }
      if (L >= EV.TUMBLE2 && L < EV.TUMBLE2 + 22) { const k = q(((f - EV.TUMBLE2) / 22), 16); fxc(out, `stars${k}`, 420, 210, (p) => fxStars(p, k), [-0.5, 3.4, -29], 3.0, 1.5); }
      break;
    }
    // ================================================================ 9-10: the trophy, the Modenese captain strolls away with the bucket, the empty well
    case 9: case 10: {
      const W = SPOT.WELL;
      c.out.lights.push({ p: [1.5, 3.5, 2.5], I: 3, col: "#ffcf90", d: 14 });
      // walk toward the lens: from the well (z -1.6) at 677 to z 4.2 at 760
      const wk = clamp01((f - EV.STROLL) / 90), capZ = lerp(-1.6, 4.4, wk) + (L < EV.STROLL ? 0 : 0), capX = lerp(0.5, 1.9, wk) + 0.04 * Math.sin(f * 0.2);
      const ph = q(((f - EV.STROLL) / 16) % 1, 12), walking = L >= EV.STROLL - 2;
      A(c, 9, MODCAP, "modcap", [capX, 0, walking ? capZ : -1.5], [{ f: 630, expr: "grin" }, { f: EV.CUP, expr: "proud" }, { f: EV.STROLL, expr: "whistle" }, { f: 705, expr: "smile_closed" }], 1,
        (fo) => ({ ...fo, mode: walking ? "stroll" : "stand", phase: ph, lean: 2, armR: walking ? "raise" : "hang", armL: walking ? "hip" : "hang", facing: 1 }), 0.95);
      // a pair of grinning soldiers with a banner trail him
      for (let k = 0; k < 2; k++) { const zk = capZ - 1.4 - k * 1.3; if (walking || L < EV.STROLL) A(c, 20 + k, MODS(k + 2), "mods" + (k + 2), [capX + (k ? -0.9 : 0.9), 0, zk], [{ f: 630, expr: "laugh" }], k ? -1 : 1, (fo) => ({ ...fo, mode: walking ? "stroll" : "stand", phase: ph, armR: k ? "up" : undefined, wave: q(0.5 + 0.5 * Math.sin(f * 0.6), 6) }), 1.0); }
      // the bucket on its rope, swinging from his hand
      const grab = E(f, EV.STROLL - 8, 10);
      const sw = 0.16 * Math.sin((f - EV.STROLL) * 0.17) * (walking ? 1 : 0.3);
      const hand: V3 = [capX + 0.5, 1.5, capZ + 0.12];
      const len = 0.2, apex: V3 = [hand[0] + len * Math.sin(sw), hand[1] - len * Math.cos(sw), hand[2]], carry: V3 = [apex[0] + 0.8 * BS * Math.sin(sw) * 0.5, apex[1] - 0.8 * BS * Math.cos(sw), apex[2] + 0.1];
      const bpos: V3 = [lerp(WELL_B[0], carry[0], grab), lerp(WELL_B[1], carry[1], grab) + 0.2 * Math.sin(Math.PI * grab), lerp(WELL_B[2], carry[2], grab)];
      out.buckets.push({ p: bpos, s: BS, rz: -sw * 0.9 * grab, ry: 0.3 * grab });
      if (grab < 0.02) out.ropes.push({ a: ROLLER, b: [WELL_B[0], WELL_B[1] + 0.8 * BS, WELL_B[2]], r: 0.025 });
      else out.ropes.push({ a: hand, b: [bpos[0] + 0.8 * BS * Math.sin(sw) * 0.5, bpos[1] + 0.8 * BS, bpos[2] - 0.1], r: 0.02 });
      if (grab > 0.5) {
        out.lights.push({ p: [bpos[0] - 0.2, bpos[1] + 0.9, bpos[2] - 1.2], I: id === 10 ? 8 : 4, col: "#ffcf70", d: 4.5, halo: id === 10 ? 3.0 : 0 });
        for (let k = 0; k < 2; k++) { const u = ((f + k * 11) / 22) % 1; item(out, "drop", fxDrop, [bpos[0] + 0.1 - 0.2 * k, bpos[1] + 0.05 - 0.55 * u, bpos[2] + 0.35], 0.11 * (1 - 0.3 * u), 0, 256); }
        if (id === 10) for (let k = 0; k < 3; k++) sparkle(out, [bpos[0] + 0.55 * Math.cos(k * 2.3 + 0.4), bpos[1] + 0.3 + 0.3 * Math.sin(k * 3.1), bpos[2] + 0.5], f, EV.BUCKET_CU + k * 14, 0.8 + 0.2 * k, 1.5);
      }
      // the well: sad and empty, the rope dangling and swaying
      const swR = 0.22 * Math.sin(f * 0.13) * (1 - 0.3 * clamp01((f - 700) / 60));
      if (grab >= 0.02) out.ropes.push({ a: ROLLER, b: [W[0] + swR, 1.55, W[2]], r: 0.025 });
      if (id === 9) {
        // the golden trophy cup pops above the scene
        if (L >= EV.CUP - 2) { const u = E(f, EV.CUP - 2, 9), bob = 0.06 * Math.sin(f * 0.2); item(out, "cup", (p) => cupDraw(p), [-1.7, 2.5 + bob, 1.0], 1.7 * (0.3 + 0.7 * u) * (L > EV.CUP + 30 ? 1 : 1), 0.08 * Math.sin(f * 0.15), 512); }
        if (L >= EV.CUP - 2 && L < EV.CUP + 24) sparkle(out, [-1.7, 2.5, 1.4], f, EV.CUP - 2, 2.8, 1.5);
      }
      if (id === 10 && L >= EV.WELL_SAD - 3) { /* a drip of sadness: a single rain-cloud-less droop is the rope itself */ }
      break;
    }
    // ================================================================ 11-12: the cathedral tower of Modena: the bucket is hauled up and hung; tourists gaze up
    case 11: case 12: {
      const P0: V3 = [TW.x, TW.winY + TW.WH + 0.28, TW.z + TW.w / 2 + 1.35], hook: V3 = [TW.x, TW.winY + TW.WH - 0.3, TW.z + TW.w / 2 - 0.5];
      const rise = E(f, EV.HAUL, 20), inw = E(f, EV.HAUL + 20, 6), hung = L >= EV.HUNG + 4;
      const bs = id === 12 ? 2.9 : 2.2, top = 0.8 * bs;
      c.out.lights.push({ p: [TW.x, TW.winY + 1.6, TW.z + 3.5], I: L >= EV.GLOWT ? 12 : 5, col: "#ffcf70", d: 9, halo: L >= EV.HUNG ? 4 : 0 });
      let bp: V3;
      if (id === 11) {
        if (!hung) { const y = lerp(0.2, TW.winY - 0.1 + 0.4, rise), z = lerp(P0[2], hook[2], inw); bp = [TW.x, y, z]; out.buckets.push({ p: bp, s: bs, ry: 0.0, rz: 0.05 * Math.sin(f * 0.3) * (1 - rise) }); out.ropes.push({ a: P0, b: [bp[0], bp[1] + top, bp[2]] }); }
        else { bp = [hook[0], hook[1] - top - 0.1, hook[2]]; const sw = 0.05 * Math.sin((f - EV.HUNG) * 0.25) * Math.exp(-(f - EV.HUNG) / 40); out.buckets.push({ p: bp, s: bs, rz: sw }); out.ropes.push({ a: [hook[0], hook[1], hook[2]], b: [bp[0], bp[1] + top, bp[2]] }); }
        if (L >= EV.HUNG && L < EV.HUNG + 24) sparkle(out, [TW.x, TW.winY + 1.2, TW.z + 3.8], f, EV.HUNG + 6, 3.0, 1.6);
        if (L >= EV.GLOWT && L < EV.GLOWT + 24) sparkle(out, [TW.x + 0.9, TW.winY + 2.2, TW.z + 3.8], f, EV.GLOWT, 3.4, 1.6);
        // rope down to the workers + the workers hauling in a line (lean back, pull, step)
        const hands: V3 = [TW.x, 1.25, TW.z + 4.4 - 0.0];
        if (!hung) out.ropes.push({ a: P0, b: hands, r: 0.025 });
        for (let k = 0; k < 4; k++) {
          const hp = hung ? 0 : Math.sin(f * 0.45 + k * 0.9);
          A(c, 40 + k, WORKER(k), "wk" + k, [TW.x + (k % 2 ? 0.9 : -0.9) + 0.25 * k - 0.3, 0, TW.z + 4.6 + k * 1.3], [{ f: 755, expr: "pained" }, { f: EV.HAUL + 20, expr: "grin" }, { f: EV.HUNG, expr: "laugh", armF: "up" }], -1,
            (fo) => ({ ...fo, mode: "stand", armR: !hung ? "pull" : "up", armL: !hung ? "pull" : "up", lean: hung ? 0 : 5 + 2 * hp, wave: hung ? q(0.5 + 0.5 * Math.sin(f * 0.8 + k), 6) : undefined, sweat: !hung && k === 1 ? q(((f - 770) % 30) / 30, 14) : undefined }), 1.35);
        }
      } else {
        bp = [hook[0], hook[1] - top - 0.1, hook[2]]; out.buckets.push({ p: bp, s: bs }); out.ropes.push({ a: hook, b: [bp[0], bp[1] + top, bp[2]] });
        sparkle(out, [TW.x + 0.7, TW.winY + 1.4, TW.z + 3.6], f, 830 + Math.floor((f - 830) / 18) * 18, 3.0, 1.5);
        // tourists in modern clothes file in (stroll from the left), then gaze up and snap pictures
        const arrive = E(f, 826, 22);
        for (let k = 0; k < 9; k++) {
          const x0 = -9 - k * 1.4, tx = -1.8 + 0.95 * (k % 5) + 0.3 * (k > 4 ? 1 : 0), z = 5.0 + (k % 3) * 1.1 + (k > 4 ? 2.4 : 0), x = lerp(x0, tx, arrive), walking = arrive < 0.98;
          const guide = k === 0, o = guide ? GUIDE : TOURIST(k);
          A(c, 70 + k, o, guide ? "guide" : "tr" + k, [x, 0, z], [{ f: 820, expr: "smile_closed" }, { f: 846 + k, expr: "awe", armF: k % 3 === 0 ? "up" : undefined }], 1,
            (fo) => ({ ...fo, mode: walking ? "stroll" : "stand", phase: q(((f / 18) + k * 0.2) % 1, 12), gaze: walking ? 0 : -1, look: walking ? 0 : 0.8, headTilt: walking ? 0 : -8, prop: guide ? "flagPole" : k === 3 || k === 6 ? "phone" : null, armR: guide ? "up" : (!walking && (k === 3 || k === 6 || k === 8)) ? "up" : undefined }), 1.0);
          if (!walking && (k === 3 || k === 6 || k === 8) && L > 850 && (L + k * 5) % 24 < 3) sparkle(out, [x + 0.45, 2.1, z + 0.1], f, L - (L + k * 5) % 24, 0.6, 1.8);
        }
      }
      break;
    }
    // ================================================================ 13-14: the castle: the flag flips from red to blue-green; the seasons whirl
    case 13: case 14: {
      const C = SPOT.CASTLE, base = [C[0], CASTLE.H, C[2]] as V3, wy = CASTLE.H + CASTLE.wallH + 0.2;
      const flipU = clamp01((f - EV.FLAGFLIP) / 11), teal = flipU >= 0.5, w = Math.max(0.12, Math.abs(Math.cos(flipU * Math.PI)));
      if (id === 13) {
        const top: V3 = [C[0], CASTLE.H + 14.5 + 3.8, C[2] - 1.5];
        flag(c, top, 13, teal ? "teal" : "red", f, flipU > 0 && flipU < 1 ? w : 1);
        // tiny cheering Modena soldiers appear along the wall walk after the flip starts
        for (let k = 0; k < 9; k++) {
          const x = C[0] - 9 + k * 2.25, z = C[2] + CASTLE.R - 0.5, show = L >= EV.CASTLE + 12 + k * 2, u = E(f, EV.CASTLE + 12 + k * 2, 8);
          if (!show) continue;
          const hop = L >= EV.FLAGFLIP - 2 ? 0.45 * Math.abs(Math.sin(f * 0.4 + k * 1.3)) : 0;
          P(c, 90 + k, k === 4 ? MODCAP : MODS(k), k === 4 ? "modcap" : "mods" + (k % 8), [x, wy + hop - 1.2 * (1 - u), z], { mode: "stand", expr: "laugh", armR: "up", armL: "up", wave: q(0.5 + 0.5 * Math.sin(f * 0.8 + k), 6), facing: k % 2 ? 1 : -1 }, 2.4, false);
        }
      } else {
        // the calendar leaf flips again and again while season icons orbit and the days whirl
        const k0 = F - EV.CAL, per = 8, n = Math.floor(k0 / per), u = (k0 % per) / (per - 1);
        const kind = Math.max(0, n) % 4, pos: V3 = [cam.pos.x + 0, cam.pos.y + 0, cam.pos.z + 0];
        void pos;
        const center: V3 = [0, 20.2 + 0.3 * Math.sin(f * 0.1), -14];
        item(out, `cal${kind}_${q(clamp01(u * 1.15), 7)}`, (p) => calendarDraw(p, { k: clamp01(u * 1.15), kind }), center, 8.0, 0.04 * Math.sin(f * 0.2), 1024);
        for (let k = 0; k < 8; k++) { const a = f * 0.09 + (k * Math.PI) / 4, r = 6.4 + 0.8 * Math.sin(k); item(out, "season" + (k % 4), (p) => seasonDraw(p, { kind: k }), [center[0] + Math.cos(a) * r, center[1] + Math.sin(a) * r * 0.62, center[2] - 0.5 * Math.sin(a)], 2.2, f * 0.06, 256); }
      }
      break;
    }
    // ================================================================ 15: Tassoni at his desk: the idea, the giggle, the flourish, the glowing page
    case 15: {
      const D = SPOT.DESK, seat: V3 = [0, 0.42, D[2] - 1.45];
      out.lights.push({ p: [-1.3, 1.5, D[2] - 0.4], I: 4.5, col: "#ffc878", d: 6, halo: 0.5 }, { p: [2.6, 2.8, -7.4], I: 6, col: "#fff0c8", d: 8 });
      const writing = L >= EV.WRITE - 2 && L < EV.PAGE + 14, giggle = L >= EV.BULB + 18 && L < EV.WRITE + 6;
      A(c, 5, TASSONI, "tassoni", seat, [{ f: 997, expr: "smile_closed" }, { f: EV.BULB, expr: "awe", armF: "up" }, { f: EV.BULB + 16, expr: "laugh", armF: "hang" }, { f: EV.WRITE, expr: "proud", armF: "pull" }], -1,
        (fo) => ({ ...fo, mode: "sit", armR: writing ? "pull" : fo.armR, prop: writing || L >= 1030 ? "pen" : null, lean: giggle ? 2 * Math.sin(f * 1.3) : 0, shrug: giggle ? 0.5 + 0.5 * Math.sin(f * 1.3) : 0, expr: giggle && Math.floor(f / 3) % 2 ? "laugh" : fo.expr }), 1.12, false);
      // the lightbulb pops over his head, flickers, goes
      if (L >= EV.BULB - 2 && L < EV.BULB + 38) { const u = E(f, EV.BULB - 2, 8), fl = 1 + 0.35 * Math.sin(f * 1.2); item(out, "bulb", (p) => bulbDraw(p), [0.35, 2.55, D[2] - 1.5], 1.5 * (0.3 + 0.7 * u) * (L > EV.BULB + 30 ? 1 - (L - EV.BULB - 30) / 8 : 1), 0.12 * Math.sin(f * 0.3), 512); void fl; }
      if (L >= EV.BULB && L < EV.BULB + 22) sparkle(out, [0.35, 2.55, D[2] - 1.3], f, EV.BULB, 2.4, 1.6);
      // the page comes alive: a tiny bucket pops out of it and hovers
      if (L >= EV.PAGE) {
        const u = E(f, EV.PAGE, 14), p0: V3 = [0.0, 0.98, D[2] + 0.1], pop = easeOut(u);
        out.buckets.push({ p: [p0[0], p0[1] + 0.05 + 0.22 * pop + 0.02 * Math.sin(f * 0.2), p0[2] - 0.05], s: 0.18 + 0.2 * pop, ry: f * 0.04 });
        out.lights.push({ p: [0, 1.25, D[2] + 0.1], I: 5, col: "#ffe090", d: 4, halo: 1.6 });
        if (L < EV.PAGE + 26) sparkle(out, [0.0, 1.35, D[2] + 0.35], f, EV.PAGE, 1.4, 1.5);
      }
      break;
    }
    // ================================================================ 16: the poem's page: the golden bucket grows between the armies; the stamp
    case 16: {
      const PB = SPOT.PAGEB, grow = E(f, EV.GROW, 14), over = grow < 1 ? 1 + 0.18 * Math.sin(grow * Math.PI) : 1, bs = 2.6 * (0.06 + 0.94 * easeOut(grow)) * over;
      out.lights.push({ p: [0, 3.2, PB[2] + 2.5], I: 6, col: "#ffe6a0", d: 12 }, { p: [PB[0], 1.4, PB[2] - 1.2], I: 8, col: "#ffcf70", d: 6, halo: 4.6 * grow });
      out.buckets.push({ p: [PB[0], 0.12, PB[2]], s: bs, gold: true, ry: 0.4 + 0.02 * Math.sin(f * 0.1), rz: 0.0 });
      // the two armies (toy-soldier scale on the page), red left, blue-green right, pointing at the bucket
      const sc = 0.62;
      for (let r = 0; r < 3; r++) for (let k = 0; k < 3; k++) {
        const i = r * 3 + k, x = -3.9 + k * 0.82 + (r % 2) * 0.3, z = PB[2] - 0.9 + r * 1.1, cap = r === 1 && k === 2;
        P(c, 120 + i, cap ? BOLCAP : BOLS(i), cap ? "bolcap" : "bols" + (i % 8), [x, 0.1, z], { mode: "stand", expr: L >= 1096 ? "annoyed" : "awe", facing: 1, armR: cap || k === 1 ? "point" : undefined, lean: 2 }, sc * (cap ? 1.2 : 1), true);
      }
      for (let r = 0; r < 2; r++) for (let k = 0; k < 3; k++) {
        const i = 30 + r * 3 + k, x = 1.9 + k * 0.82 + (r % 2) * 0.3, z = PB[2] - 0.6 + r * 1.2, cap = r === 0 && k === 0;
        P(c, 120 + i, cap ? MODCAP : MODS(i), cap ? "modcap" : "mods" + (i % 8), [x, 0.1, z], { mode: "stand", expr: L >= 1096 ? "grin" : "awe", facing: -1, armR: k === 1 || cap ? "point" : undefined, lean: 2 }, sc * (cap ? 1.05 : 1), true);
      }
      flag(c, [-3.2, 0.1, PB[2] - 1.6], 2.0, "red", f, 1, 0.1); flag(c, [3.5, 0.1, PB[2] - 1.2], 1.8, "teal", f, 1, 0.5);
      if (L >= EV.GROW && L < EV.GROW + 20) sparkle(out, [PB[0] + 0.9, 1.9, PB[2] + 0.8], f, EV.GROW, 2.2, 1.6);
      if (L >= EV.DUSTP) for (let k = 0; k < 3; k++) puff(out, [PB[0] + (k - 1) * 1.1, 0.4, PB[2] + 0.9], (F - EV.DUSTP) / FPS, 2.0, 0.8, k + 2, "#efe0bd");
      // the sticker stamps onto the page: a big red thumbtack sticker slams over the bucket
      if (L >= EV.STICK) { const u = E(f, EV.STICK - 2, 6), sz = lerp(5.0, 1.6, u), roll = 0.2 * (1 - u); item(out, "sticker", (p) => stickerDraw(p), [PB[0] + 0.8, 1.9, PB[2] + 1.5], sz, roll, 512); }
      if (L >= EV.STICK && L < EV.STICK + 14) sparkle(out, [PB[0] + 0.8, 1.9, PB[2] + 1.9], f, EV.STICK, 3.2, 1.6);
      break;
    }
    // ================================================================ 17-18: the little opera house: the curtain rises, the aria, the applause
    case 17: case 18: {
      const sy = OP.sy, ST = SPOT.STAGE, up = E(f, EV.CURTAIN, 24);
      out.lights.push({ p: [0, 5.5, 2.0], I: 10, col: "#ffd8a0", d: 14 }, { p: [0, 6.4, 5.0], I: 4, col: "#ffe0a8", d: 8, halo: 1.4 });
      const sing = L >= EV.ARIA - 3, notes = L >= EV.NOTES - 2;
      const sg = 1.55, face: -1 | 1 = -1;
      void face;
      if (L >= EV.CURTAIN + 8) A(c, 6, SINGER, "singer", [0, sy, ST[2] + 0.6], [{ f: 1180, expr: "proud" }, { f: EV.ARIA, expr: "yell", armF: "up", armB: "out" }], -1, (fo) => ({ ...fo, mode: "stand", expr: sing && Math.floor(f / 4) % 3 !== 2 ? "yell" : sing ? "grin" : fo.expr, armR: sing ? "up" : "hold", armL: sing ? "out" : "hold", lean: sing ? 3 * Math.sin(f * 0.25) : 0, headTilt: sing ? -5 : 0, wave: q(0.5 + 0.5 * Math.sin(f * 0.5), 6) }), sg, true);
      // the bucket prop on a little pedestal, held high in the singer's free hand
      if (L >= EV.CURTAIN + 8) out.buckets.push({ p: [1.3, sy + 2.2 + 0.08 * Math.sin(f * 0.18), ST[2] + 1.0], s: 1.3, ry: 0.3 + f * 0.01, rz: -0.12 });
      // musical notes float up from the stage
      for (let k = 0; k < 5; k++) { const g0 = EV.NOTES + k * 7, u = (f - g0) / 40; if (u < 0 || u > 1 || !notes) continue; item(out, "note" + (k % 2), (p) => fxNote(p, k % 2), [-0.6 + 0.6 * k - 1.0 + 1.2 * Math.sin(u * 5 + k), sy + 2.6 + 4.0 * u, ST[2] + 0.8], 0.9 * (1 - 0.4 * u), 0.2 * Math.sin(u * 6), 256); }
      // the tiny crowd in the balconies: both sides, clapping from the applause on
      const clap = L >= EV.APPLAUSE - 2;
      for (const sx of [-1, 1]) for (let lv = 0; lv < 2; lv++) for (let k = 0; k < 4; k++) {
        const i = 200 + (sx > 0 ? 40 : 0) + lv * 8 + k, x = sx * (8.0 + 0.3 * (k % 2)), y = (lv ? 4.6 : 2.2) + 0.52, z = -0.6 + k * 1.5, hop = clap ? 0.12 * Math.abs(Math.sin(f * 0.5 + i)) : 0;
        P(c, i, OPERA(i + lv), "op" + ((i + lv) % 5), [x, y + hop, z], { mode: "stand", expr: clap ? "laugh" : "awe", facing: -sx as -1 | 1, armR: clap ? "up" : undefined, armL: clap ? "up" : undefined, wave: clap ? q(0.5 + 0.5 * Math.sin(f * 0.9 + i), 6) : undefined }, 0.62, false);
        if (clap && (L + i) % 17 === 0) sparkle(out, [x, y + 1.3, z], f, L, 0.7, 1.5);
      }
      void up; void bunting;
      break;
    }
    // ================================================================ 19-21: the valley at dusk, the army fades away, one bucket remains
    case 19: case 20: case 21: {
      const BF = SPOT.BF;
      c.out.lights.push({ p: [0, 5, 10], I: 1, col: "#ffb860", d: 2 });
      if (id === 19) {
        // camp banners over the tents + a few quiet figures resting by them; a wide sweep
        TENTS.forEach((t, k) => { if (k % 2 === 0 || t.r > 3.4) flag(c, [t.x, valleyY(t.x, t.z) + t.r * 1.5 + 0.7, t.z], 4.6, t.red ? "red" : "teal", f, 1, k * 0.17); });
        TENTS.forEach((t, k) => { if (k % 3 !== 0) return; const x = t.x + (t.x < 0 ? 3.6 : -3.6), z = t.z + 1.2; P(c, 300 + k, t.red ? BOLS(k) : MODS(k), "x" + k, [x, valleyY(x, z), z], { mode: "stand", expr: "smile_closed", facing: t.x < 0 ? 1 : -1, armR: k % 2 ? "up" : undefined, wave: q(0.5 + 0.5 * Math.sin(f * 0.6 + k), 6) }, 1.6, true); });
      }
      if (id === 20) {
        // a sea of tiny soldiers silhouetted against the low sun: rows of dark cards, spears like a forest
        let n = 0;
        for (let r = 0; r < 15; r++) for (let k = 0; k < 17; k++) {
          const i = n++, x = -30 + k * 3.7 + (r % 2) * 1.8 + 0.6 * Math.sin(i * 2.3), z = -13 - r * 4.0 - 0.5 * Math.cos(i * 1.7), bob = 0.05 * Math.sin(f * 0.3 + i);
          P(c, 400 + i, SIL(i), "sil" + (i % 6), [x, valleyY(x, z) + bob, z], { mode: "stand", expr: "blank", facing: i % 2 ? 1 : -1, lean: 1 }, 1.75, false);
        }
      }
      if (id === 21) {
        // the soldiers fade/shrink to nothing, leaving one big oak bucket in the foreground
        const fade = clamp01((f - EV.FADE) / 26);
        if (fade < 1) {
          let n = 0;
          for (let r = 0; r < 9; r++) for (let k = 0; k < 14; k++) {
            const i = n++, d = hh(i, 3) * 0.55, sc = 1.75 * (1 - clamp01((fade - d) / 0.45)); if (sc < 0.05) continue;
            const x = -24 + k * 3.7 + (r % 2) * 1.5 + 0.8 * Math.sin(i * 2.3), z = -16 - r * 5.2;
            P(c, 400 + i, SIL(i), "sil" + (i % 6), [x, valleyY(x, z), z], { mode: "stand", expr: "blank", facing: i % 2 ? 1 : -1 }, sc, false);
          }
        }
        // the bucket (foreground hero) with a hero rim light, a final glint, the captain winking over its rim
        const B: V3 = [0.0, 0, -0.2], bs = 3.5, pk = E(f, EV.PEEK, 8), top = 0.46 * bs;
        out.buckets.push({ p: B, s: bs, ry: 0.35, rz: 0.0 });
        out.lights.push({ p: [-0.5, 1.4, B[2] - 2.0], I: 10, col: "#ffb860", d: 7, halo: 3.2 });
        if (L >= EV.PEEK - 2) {
          const wink = L >= EV.WINK - 1 && L < EV.WINK + 14, o = MODCAP;
          A(c, 9, o, "modcap", [0.12, top - 1.62 * 0.95 + lerp(-0.8, 0.0, pk), B[2] - 0.9], [{ f: EV.PEEK, expr: "grin" }, { f: EV.WINK, expr: "wink" }, { f: EV.WINK + 16, expr: "grin" }], 1,
            (fo) => ({ ...fo, mode: "stand", facing: 0, armR: undefined, expr: wink ? "wink" : fo.expr, headTilt: wink ? -6 : 0 }), 0.95, false);
        }
        if (L >= EV.GLINT - 1 && L < EV.GLINT + 24) sparkle(out, [0.9, top + 0.1, B[2] + 1.0], f, EV.GLINT, 1.9, 1.7);
        if (L >= EV.WINK && L < EV.WINK + 18) sparkle(out, [-0.7, top + 0.8, B[2] + 0.9], f, EV.WINK, 1.5, 1.6);
        for (const k of [0, 1]) { const u = (((f + k * 13) / 26) % 1); item(out, "drop", fxDrop, [0.35 - 0.7 * k, 0.1 + 0.0 - 0.0 * u, B[2] + 1.4 - 0 * u], 0.0001, 0, 64); }
      }
      break;
    }
    default: break;
  }
  void blob; void hillY; void castleY; void SKINS;
  return out;
};
