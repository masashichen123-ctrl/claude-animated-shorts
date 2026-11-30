// Per-shot staging of "The Dancing Plague": every character card and effect card of shot `id` at time t (a pure function of
// id + t). Cast: Frau Troffea, the townsfolk (a baker, a cobbler, a child, merchants, hundreds of dancers), the council chief and the
// red-robed councillors, the physicians, the band, the professional dancers, the carpenters, the crier, the historian.
// No words, no digits. CONTRACT with world.ts: stage(id, t, cam) -> { places, fx, lights }.
import * as THREE from "three";
import { Outfit, Expr, FrontOpts, SKIN, fxNote, fxBoater, fxBurst, fxStars, fxPlank } from "./toon";
import { Stage, CamInfo, person, blob, stand, lidAt, q, hh, W_, puff, sparkle, poof, stars, zzz, fxc, item, bigCloud, setLight, findSun, SUNV, SHOTS, EV, clamp01, Place } from "./cast";
import { V3, SPOT, smooth, glide, lerp, wagonS } from "./story";
import { calSunDraw, scrollDraw, chartDraw, drumXDraw, signDraw, histDraw, loafDraw, wagonDraw, bootDraw } from "./props";
import { roadAt, hillH } from "./town";
import { EASEL } from "./rooms";
import { horseDraw } from "./toon";

// ---------------- outfits ----------------
const O = new Map<string, Outfit>(); const memo = (k: string, f: () => Outfit) => { let o = O.get(k); if (!o) { o = f(); O.set(k, o); } return o; };
const HEADS = ["standard", "bean", "bun"] as const;
const TROFFEA: Outfit = { jacket: "#3f6fb5", dress: "#3f6fb5", longDress: true, pants: "#3b3f52", boots: "#4a3426", hat: "bonnet", cap: "#fbf8f0", band: "#e8e2d4", waistcoat: "#fbf8f0", collar: "shirt", buttons: "none", hair: "#6a4a2a", headType: "standard" };
const CHIEF: Outfit = { jacket: "#b8282e", dress: "#b8282e", longDress: true, pants: "#2a2430", boots: "#2a2220", hat: "councilhat", cap: "#1e1a22", chain: "#e8c040", beard: "#6a4a2a", moustache: "#6a4a2a", build: "stout", headType: "bean", collar: "shirt", buttons: "none" };
const REDS = ["#b8282e", "#c4322c", "#a82a3a", "#c8402e"];
const councillor = (v: number): Outfit => memo("cn" + v, () => ({ jacket: REDS[v % 4], dress: REDS[v % 4], longDress: true, pants: "#2a2430", boots: "#2a2220", hat: "councilhat", cap: "#1e1a22", chain: "#e8c040", collar: "shirt", buttons: "none",
  hair: ["#3a2a20", "#c8c0b0", "#7a4a2a"][v % 3], beard: v % 2 ? ["#3a2a20", "#c8c0b0", "#7a4a2a"][v % 3] : undefined, moustache: v % 3 === 0 ? "#3a2a20" : undefined, headType: HEADS[v % 3], build: v % 2 ? "stout" : "adult" }));
const ROBES = ["#2e3a5a", "#3a2e48", "#2e4a40", "#40303a"];
const physician = (v: number): Outfit => memo("ph" + v, () => ({ jacket: ROBES[v % 4], dress: ROBES[v % 4], longDress: true, pants: "#2a2430", boots: "#2a2220", hat: "tallhat", cap: ["#2a2a46", "#3a2430", "#243a30", "#2a2a2a"][v % 4], collar: "shirt", buttons: "none",
  hair: "#b8b0a0", beard: v % 3 === 2 ? undefined : "#b8b0a0", glasses: v % 2 === 0, headType: HEADS[(v + 1) % 3], build: v % 2 ? "adult" : "slim", waistcoat: "#d9a83a" }));
const FIDDLER: Outfit = { jacket: "#e8b030", pants: "#2e6ab5", boots: "#3a2a22", hat: "feltcap", cap: "#c0352e", collar: "shirt", buttons: "none", hair: "#3a2a20", moustache: "#3a2a20", headType: "standard", build: "slim", waistcoat: "#2f9a5a" };
const PIPER: Outfit = { jacket: "#2fa05a", pants: "#c0352e", boots: "#3a2a22", hat: "feltcap", cap: "#e8b030", collar: "shirt", buttons: "none", hair: "#8a4a2a", beard: "#8a4a2a", headType: "bean", build: "stout", waistcoat: "#e8b030" };
const DRUMMER: Outfit = { jacket: "#d9423a", pants: "#e8b030", boots: "#3a2a22", hat: "beret", cap: "#2f6ab5", collar: "shirt", buttons: "none", hair: "#3a2a20", headType: "bun", build: "adult", waistcoat: "#f6f2e6" };
const CORNETT: Outfit = { jacket: "#2f6ab5", pants: "#d9423a", boots: "#3a2a22", hat: "feltcap", cap: "#2fa05a", collar: "shirt", buttons: "none", hair: "#3a2a20", moustache: "#3a2a20", headType: "standard", build: "slim", waistcoat: "#e8b030" };
const PRO = (v: number): Outfit => memo("pro" + v, () => ({ jacket: ["#e8458a", "#f08a1a", "#1fb0b8", "#7a4ac8"][v % 4], pants: "#2a2430", boots: "#f6f2e6", hat: "beret", cap: ["#f2c23a", "#e8458a", "#ffffff", "#f08a1a"][v % 4], sash: ["#f2c23a", "#ffffff", "#e8458a", "#1fb0b8"][v % 4],
  scarf: undefined, collar: "open", buttons: "none", hair: "#3a2a20", headType: HEADS[v % 3], build: "slim", dress: v % 2 ? ["#e8458a", "#7a4ac8"][v % 2] : undefined, longDress: false }));
const CARP = (v: number): Outfit => memo("cp" + v, () => ({ jacket: ["#efe8d4", "#d4dce4", "#e0d0b0"][v % 3], pants: "#4a4034", boots: "#3a2a22", hat: "feltcap", cap: ["#7a5a3a", "#5a6a4a", "#8a6a44"][v % 3], collar: "open", braces: ["#8a3a2e", "#2e4a6a"][v % 2], hair: "#3a2a20", moustache: v % 2 ? "#3a2a20" : undefined, headType: HEADS[v % 3], build: v % 3 === 1 ? "stout" : "adult", shortSleeve: true, buttons: "none" }));
const BAKER: Outfit = { jacket: "#f6f2e6", pants: "#6a5a4a", boots: "#3a2a22", hat: "tallhat", cap: "#fbf8f0", collar: "open", waistcoat: "#fbf8f0", moustache: "#c8b090", hair: "#c8b090", headType: "bean", build: "stout", buttons: "none", shortSleeve: true };
const COBBLER: Outfit = { jacket: "#7a5a3a", pants: "#3b3f52", boots: "#3a2a22", hat: "feltcap", cap: "#5a6a4a", collar: "open", waistcoat: "#8a5a34", beard: "#6a4a2a", hair: "#6a4a2a", headType: "standard", build: "adult", buttons: "none" };
const CHILD: Outfit = { jacket: "#e8b030", pants: "#3b3f52", boots: "#4a3426", hat: "feltcap", cap: "#d9423a", collar: "open", hair: "#8a4a2a", headType: "bean", build: "kid", buttons: "none" };
const MERCHANT = (v: number): Outfit => ({ jacket: ["#7a3a8a", "#1f7a6a"][v % 2], dress: ["#7a3a8a", "#1f7a6a"][v % 2], longDress: true, pants: "#2a2430", boots: "#2a2220", hat: "feltcap", cap: ["#e8b030", "#c0352e"][v % 2], collar: "shirt", chain: "#e8c040", beard: v ? undefined : "#3a2a20", moustache: "#3a2a20", headType: HEADS[v % 3], build: "stout", buttons: "none" });
const HISTORIAN: Outfit = { jacket: "#6a3a5a", dress: "#6a3a5a", longDress: true, pants: "#2a2430", boots: "#2a2220", hat: "hair", hairStyle: "wild", hair: "#b8b0a0", glasses: true, collar: "shirt", bowtie: "#d9423a", moustache: "#b8b0a0", headType: "bean", build: "slim", buttons: "none" };
const CRIER: Outfit = { jacket: "#2f6ab5", pants: "#c0352e", boots: "#3a2a22", hat: "feltcap", cap: "#c0352e", collar: "tunic", buttons: "#e8c45a", sash: "#e8c45a", hair: "#3a2a20", moustache: "#3a2a20", headType: "standard", build: "stout" };
// the townsfolk: 32 variants (men in felt caps, women in bonnets, bright aprons and jackets)
const COATS = ["#3f6fb5", "#d9423a", "#4a9a4a", "#e8a030", "#2f8f9a", "#8a5ac9", "#e0703a", "#c25a7a"];
const BONN = ["#fbf8f0", "#f4e6c4", "#fbf8f0", "#e8f0f8"];
export const folk = (c: number): Outfit => memo("folk" + c, () => {
  const sk = [SKIN, "#f5c9a0", "#ecd0b6", "#e0b890"][c % 4];
  if (c % 2) return { jacket: COATS[c % 8], dress: COATS[(c + 3) % 8], longDress: true, pants: "#3b3f52", boots: "#4a3426", hat: "bonnet", cap: BONN[c % 4], band: "#e0d4b4", waistcoat: c % 3 === 0 ? "#fbf8f0" : undefined, skin: sk, collar: "shirt", buttons: "none", hair: "#6a4a2a", headType: HEADS[c % 3] };
  return { jacket: COATS[(c + 5) % 8], pants: ["#3b3f52", "#5a4a3a", "#4a5a6a"][c % 3], boots: "#4a3426", hat: c % 4 === 0 ? "bowler" : "feltcap", cap: ["#7a5a3a", "#5a4a6a", "#8a4a3a", "#3a5a4a"][c % 4], skin: sk, collar: c % 4 ? "open" : "shirt", braces: c % 4 === 2 ? "#8a3a2e" : undefined, waistcoat: c % 4 === 1 ? "#e8d4a6" : undefined,
    moustache: c % 3 === 0 ? "#3a2a20" : undefined, beard: c % 5 === 0 ? "#6a4a2a" : undefined, hair: "#3a2a20", headType: HEADS[(c + 1) % 3], build: c % 7 === 3 ? "stout" : "adult", buttons: "none", shortSleeve: c % 2 === 0 };
});
const dark = (c: number): Outfit => memo("silh" + c, () => ({ ...folk(c), jacket: "#2a2438", dress: "#2a2438", pants: "#2a2438", skin: "#3a3248", cap: "#2a2438", band: "#2a2438", waistcoat: undefined }));

// ---------------- dancing ----------------
const EX: Expr[] = ["blank", "dazed", "pant", "grin", "blank", "yell", "dazed", "laugh"];
const EXW: Expr[] = ["yell", "laugh", "grin", "yell"];
const ARM = ["up", "raise", "flail", "wave", "up", "out"] as const;
type Dop = { rate?: number; hopK?: number; roll?: number; scale?: number; expr?: Expr; wild?: boolean; cap?: boolean; lowres?: boolean; shadow?: boolean };
/** one dancer: 6 body phases x 32 variants (shared canvases), hop / sway / mirror on the card itself */
const dancer = (out: Stage, cam: CamInfo, i: number, c: number, p: V3, f: number, t: number, o: Dop = {}) => {
  const rate = o.rate ?? 1, ph = (f * rate / 14 + hh(i, 3) * 6) % 1, s = Math.floor(ph * 6), sc = o.scale ?? 1;
  const outfit = c >= 100 ? dark(c - 100) : folk(c % 32), ci = c % 32;
  const fo: FrontOpts = { mode: "stroll", phase: q(s / 6, 6), lift: o.wild ? 60 : 52, lean: o.wild ? 12 : 4, expr: o.expr ?? (o.wild ? EXW[ci % 4] : EX[ci % 8]), facing: hh(i, 5) > 0.5 ? 1 : -1, armR: ARM[(s + ci) % 6], armL: ARM[(s + ci + 3) % 6], wave: q(0.5 + 0.5 * Math.sin((s / 6) * 6.28 + ci), 4), look: 0.3 };
  const pl = person(cam, W_(ci, outfit, "f" + (c >= 100 ? "d" : "") + ci), p[0], p[1], p[2], { side: false, mirror: false }, fo, {}, sc) as Place;
  if (pl.size && pl.size[0] > 1080) pl.size = [1080, 1800, 1.8];
  const jump = Math.abs(Math.sin(ph * Math.PI * 2)), k = o.hopK ?? 1;
  pl.y += 0.2 * k * jump * sc; pl.roll = (o.roll ?? 0.1) * Math.sin(ph * Math.PI * 2 + hh(i, 7) * 6);
  pl.mirror = o.wild ? (Math.floor(f * rate / 2.2) + i) % 2 === 0 : hh(i, 9) > 0.5;
  out.places.push(pl);
  if (o.shadow !== false) { const d = cam.pos.distanceTo(new THREE.Vector3(p[0], p[1], p[2])); if (d < 16) blob(out, p[0], p[1], p[2], sc); }
  void t;
};
/** a crowd of n dancers filling a rectangle (excluding `avoid`), appearing after `spawn(i)` */
const crowd = (out: Stage, cam: CamInfo, f: number, t: number, n: number, x0: number, x1: number, z0: number, z1: number, o: Dop & { avoid?: (x: number, z: number) => boolean; spawn?: (i: number) => number; seed?: number; maxD?: number; minD?: number } = {}) => {
  for (let i = 0; i < n; i++) {
    const g = (o.seed ?? 0) + i;
    const x = x0 + (x1 - x0) * hh(g, 11) + 0.45 * Math.sin(f * 0.05 + g), z = z0 + (z1 - z0) * Math.sqrt(hh(g, 12)) * 0 + (z0 + (z1 - z0) * hh(g, 13) - z0);
    if (o.avoid?.(x, z)) continue;
    const sp = o.spawn?.(g);
    if (sp !== undefined && f < sp) continue;
    const d = cam.pos.distanceTo(new THREE.Vector3(x, 1, z));
    if (d > (o.maxD ?? 80) || d < (o.minD ?? 5.5)) continue;
    const pop = sp !== undefined ? clamp01((f - sp) / 7) : 1;
    dancer(out, cam, g, g * 7 % 32, [x, 0, z], f, t, { ...o, scale: (o.scale ?? 1) * (0.7 + 0.3 * pop) * (0.94 + 0.12 * hh(g, 15)), shadow: d < 14 });
  }
};
const inBox = (x: number, z: number, x0: number, x1: number, z0: number, z1: number) => x > x0 && x < x1 && z > z0 && z < z1;
const STAGE_BOX = (x: number, z: number) => inBox(x, z, -6.4, 6.4, -17.6, -10.2);
const POD_BOX = (x: number, z: number) => inBox(x, z, 9.4, 18.6, -10.5, -5.2);
const SITF = 0.23;
const sit = (out: Stage, cam: CamInfo, i: number, o: Outfit, okey: string, p: V3, fo: FrontOpts, t: number, scale = 1) => {
  out.places.push(person(cam, W_(i, o, okey), p[0], p[1] + SITF * scale, p[2], { side: false, mirror: false }, { mode: "sit", blink: lidAt(t, i), ...fo }, {}, scale));
  blob(out, p[0], p[1] - 0.05 * scale, p[2], scale * 1.1);
};
const lying = (out: Stage, cam: CamInfo, i: number, o: Outfit, okey: string, c: V3, fo: FrontOpts, t: number, head: -1 | 1 = -1, scale = 1) => {
  const off = 0.95 * scale, px = c[0] - head * cam.right.x * off, pz = c[2] - head * cam.right.z * off;
  const pl = person(cam, W_(i, o, okey), px, c[1] + 0.28 * scale, pz, { side: false, mirror: false }, { mode: "stand", blink: lidAt(t, i), ...fo }, {}, scale) as Place;
  pl.roll = -head * Math.PI / 2; out.places.push(pl);
};
const note = (out: Stage, c: V3, f: number, f0: number, seed: number, size = 0.9) => {
  const u = (f - f0) / 34; if (u < 0 || u > 1) return;
  const col = ["#e8455a", "#f2a21a", "#2f8ad8", "#1faa5a", "#a04ac8", "#1f2a44"][seed % 6], k = seed % 2, a = hh(seed, 3) * 6.28;
  fxc(out, `note${k}${col}`, 260, 260, (p) => fxNote(p, k, col), [c[0] + 1.6 * Math.cos(a) * u, c[1] + 2.8 * u, c[2] + 1.0 * Math.sin(a) * u], size * (0.5 + 0.5 * Math.min(1, u * 4)), size * (0.5 + 0.5 * Math.min(1, u * 4)), { glow: 1.1, rot: 0.3 * Math.sin(u * 9 + seed) });
};
const sweatAt = (f: number, i: number) => { const u = ((f + i * 7) % 26) / 26; return u < 0.9 ? q(u / 0.9, 14) : undefined; };

// ---------------- the shots ----------------
export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [], lights: [] };
  const s = SHOTS[id - 1], f = t * 30, F = Math.round(f);
  setLight(s.light); findSun(cam, SUNV);
  const S = (i: number, o: Outfit, key: string, p: V3, fo: FrontOpts, sc = 1) => stand(out, cam, i, o, key, p, { blink: lidAt(t, i), ...fo }, t, sc);
  switch (id) {
    case 1: { // HOOK: hundreds dancing in the square; the chief on the podium wipes his brow @119, hands the purse @134, the band strikes up @149
      const fast = F >= EV.BAND1;
      const ff = fast ? EV.BAND1 * 1 + (F - EV.BAND1) * 2 : F;
      crowd(out, cam, ff, t, 800, -24, 24, -12, 28, { avoid: POD_BOX, maxD: 70, seed: 0, wild: fast, minD: F >= 84 ? 9.5 : 11 });
      if (F < 90) [[-4.6, 25.6, 1], [-2.5, 24.7, 6], [-4.7, 23.4, 10], [-1.1, 22.3, 15], [-3.0, 20.8, 20], [-3.1, 26.0, 27]].forEach(([hx, hz, c], k) => dancer(out, cam, 700 + k, c, [hx, 0, hz], f, t, { rate: 1.5, wild: true, hopK: 1.5, roll: 0.2, scale: 1.0, expr: (["laugh", "grin", "yell", "laugh", "grin", "yell"] as Expr[])[k] }));
      const pp = SPOT.PODIUM, py = pp[1];
      // the chief
      const wipe = F >= EV.WIPE1 - 2 && F < EV.PURSE1 - 2, give = F >= EV.PURSE1 - 2;
      S(1, CHIEF, "chief", [pp[0] - 1.4, py, pp[2] + 0.2], { expr: wipe ? "pant" : give ? "grin" : F < EV.WIPE1 - 2 ? "smile" : "grin", armR: wipe ? "salute" : give ? "offer" : "hip", armL: "hip", prop: give ? "purse" : null, facing: 1, sweat: wipe ? sweatAt(F, 1) : undefined, lean: give ? 6 : 0, headTilt: 3 * Math.sin(f * 0.2) }, 1.0);
      if (give && F < EV.BAND1) { /* the purse is in the chief's hand */ }
      const playing = F >= EV.BAND1 - 2, bob = playing ? 0.05 * Math.abs(Math.sin(f * 0.8)) : 0;
      const musos: [Outfit, string, number, FrontOpts][] = [
        [FIDDLER, "fid", -0.2, { armR: playing ? "drink" : "hang", armL: playing ? "point" : "hang", prop: playing ? "fiddle" : null }],
        [PIPER, "pip", 0.9, { armR: playing ? "hold" : "hang", prop: playing ? "bagpipe" : null }],
        [DRUMMER, "drm", 2.0, { armR: playing ? "raise" : "hang", prop: playing ? "drum" : null }],
        [CORNETT, "cor", 3.0, { armR: playing ? "drink" : "hang", prop: playing ? "cornett" : null }],
      ];
      musos.forEach(([o, k, dx, fo], j) => S(10 + j, o, k, [pp[0] + dx, py + bob, pp[2] + 0.4], { expr: playing ? "grin" : (j === 0 && give ? "grin" : "smile"), facing: j % 2 ? -1 : 1, ...fo, lean: playing ? 5 * Math.sin(f * 0.5 + j) : 0 }, 1.0));
      for (let k = 0; k < 3; k++) S(20 + k, councillor(k), "cn" + k, [pp[0] - 3.4 + k * 1.3, py, pp[2] - 1.0], { expr: k === 1 ? "pant" : "grin", facing: 1, armR: k === 2 ? "wave" : "hang", wave: q(0.5 + 0.5 * Math.sin(f * 0.4), 4) }, 1.0);
      if (F >= EV.BAND1) for (let k = 0; k < 18; k++) note(out, [pp[0] + 0.5 + hh(k, 1) * 3.2, py + 1.6, pp[2] + 0.4], F, EV.BAND1 + (k % 6) * 4, k + 3, 1.0 + 0.6 * hh(k, 4));
      if (F >= EV.BAND1 && F < EV.BAND1 + 18) sparkle(out, [pp[0] + 1.3, py + 2.0, pp[2] + 0.4], F, EV.BAND1, 3.0);
      if (F >= EV.DANCE1 - 30 && F < EV.BAND1) for (let k = 0; k < 6; k++) note(out, [-8 + k * 3.2, 3, 8 - 2 * k], F, EV.DANCE1 + k * 8, k + 40, 0.9);
      break;
    }
    case 2: { // the street at dawn: a calendar page flips to a sun @198, the spire @217, Frau Troffea steps out and dances
      const dx = SPOT.DOOR[0], dz = SPOT.DOOR[2];
      if (F >= EV.CAL2 - 3 && F < EV.SPIRE2 - 2) {
        const k = glide((F - EV.CAL2 + 3) / 18), kk = q(k, 14);
        fxc(out, `cal${kk}`, 600, 700, (p) => calSunDraw(p, { k: kk }), [0, 2.9, 0], 3.2, 3.73, {});
      }
      // neighbours on the balconies stare
      const stare = F >= EV.EYES2;
      const BAL: [number, number, number, number][] = [[-3.7, 3.42, -1.5, 1], [3.7, 3.42, -9.5, -1], [-3.7, 3.42, -15.5, 1], [3.7, 3.42, 2.5, -1]];
      BAL.forEach(([x, y, z, fc], k) => { if (F < 196 && k > 1) return; S(60 + k, folk(2 + 4 * k), "nb" + k, [x, y, z], { expr: stare ? (["shock", "jawdrop", "awe", "shock"] as Expr[])[k] : "smile_closed", facing: fc as -1 | 1, armR: stare && k % 2 ? "point" : undefined, look: 0.3 }, 1.0); });
      // Troffea: wide-eyed in the doorway, steps out, kicks her heels, dances
      if (F >= EV.DOOR2) {
        const walk = glide((F - EV.STEP2) / 34), x = lerp(dx + 0.55, dx + 3.6, walk), kick = F >= EV.KICK2 - 2, dance = F >= EV.SWIRL2 - 3;
        const ph = dance ? ((f - EV.SWIRL2) / 10) % 1 : kick ? ((f - EV.KICK2) / 14) % 1 : (f - EV.STEP2) / 22 % 1;
        const moving = F >= EV.STEP2 - 2;
        const fo: FrontOpts = moving
          ? { mode: "stroll", phase: q(ph < 0 ? 0 : ph, 8), lift: dance ? 56 : kick ? 48 : 36, expr: dance ? "blank" : "shock", facing: -1, armR: dance ? ARM[Math.floor(ph * 6) % 6] : "hang", armL: dance ? ARM[(Math.floor(ph * 6) + 3) % 6] : "hang", lean: dance ? 8 : 3, wave: q(0.5 + 0.5 * Math.sin(ph * 6.28), 4) }
          : { mode: "stand", expr: F >= EV.EYES2 - 2 ? "shock" : "neutral", facing: -1, look: 0.4 };
        const hop = dance ? 0.2 * Math.abs(Math.sin(ph * Math.PI * 2)) : kick ? 0.12 * Math.abs(Math.sin(ph * Math.PI)) : 0;
        stand(out, cam, 70, TROFFEA, "troff", [x, 0.12 * (1 - walk) + hop, dz + (dance ? 0.6 * Math.sin((f - EV.SWIRL2) / 20) : 0)], fo, t, 1.0);
        if (dance && F < EV.SWIRL2 + 40) puff(out, [x, 0.3, dz], (F - EV.SWIRL2 + 3) / 30, 1.6, 1.0, 5, "#e8d4b8");
      }
      break;
    }
    case 3: { // the square: Troffea dances tirelessly; a baker, a cobbler, a child, two merchants join with a jolt; then hundreds
      const sw = F >= EV.SWEAT3 - 2 ? sweatAt(F, 3) : undefined;
      dancer(out, cam, 900, 1, [0, 0, 0], f, t, { rate: 1.3, wild: true, expr: "blank" });
      // swap the generic variant for Troffea herself: draw her over it
      out.places.pop();
      const ph = (f / 11) % 1, s6 = Math.floor(ph * 6);
      stand(out, cam, 70, TROFFEA, "troff", [0, 0.2 * Math.abs(Math.sin(ph * Math.PI * 2)), 0], { mode: "stroll", phase: q(s6 / 6, 6), lift: 56, expr: "blank", facing: -1, armR: ARM[s6 % 6], armL: ARM[(s6 + 3) % 6], lean: 8, sweat: sw, wave: q(0.5 + 0.5 * Math.sin(ph * 6.28), 4) }, t, 1.0);
      const join = (i: number, o: Outfit, key: string, p: V3, f0: number, extra: FrontOpts = {}, scale = 1) => {
        if (F < f0 - 2) return;
        const u = clamp01((F - f0 + 2) / 6), jolt = F < f0 + 5 ? 0.35 * Math.sin(((F - f0 + 2) / 7) * Math.PI) : 0, ph2 = ((f + i * 3) / 11) % 1, s2 = Math.floor(ph2 * 6);
        const start = F < f0 + 3;
        stand(out, cam, i, o, key, [p[0], p[1] + jolt + (start ? 0 : 0.2 * Math.abs(Math.sin(ph2 * Math.PI * 2))), p[2]], { mode: "stroll", phase: q(s2 / 6, 6), lift: 52, expr: start ? "shock" : "blank", facing: i % 2 ? 1 : -1, armR: start ? "up" : ARM[s2 % 6], armL: start ? "up" : ARM[(s2 + 2) % 6], lean: 6 * u, ...extra }, t, scale);
      };
      join(71, BAKER, "baker", [-2.2, 0, 0.5], EV.BAKER3, {}, 1.0);
      if (F >= EV.BAKER3 - 2 && F < EV.BAKER3 + 20) { const u = (F - EV.BAKER3 + 2) / 18; item(out, "loaf", loafDraw, [-2.0 + 0.5 * u, 1.3 - 1.2 * u * u + 0.4 * u * (1 - u) * 3, 0.9], 0.8, 6 * u, 300); }
      if (F >= EV.BAKER3 + 20) item(out, "loaf", loafDraw, [-1.6, 0.18, 0.9], 0.7, 0.3, 300);
      join(72, COBBLER, "cobbler", [2.3, 0, 0.3], EV.COBBLER3, { prop: F >= EV.COBBLER3 && F < EV.COBBLER3 + 8 ? ["hammer", 0.5] : null }, 1.0);
      join(73, CHILD, "child", [-0.9, 0, 1.7], EV.CHILD3, {}, 1.0);
      join(74, MERCHANT(0), "mer0", [-1.4, 0, 2.5], EV.MERCH3, { armR: undefined }, 1.0);
      join(75, MERCHANT(1), "mer1", [1.4, 0, 2.5], EV.MERCH3, {}, 1.0);
      if (F >= EV.MERCH3 + 4) { for (const [x, sd] of [[-1.4, 1], [1.4, -1]] as number[][]) { /* hands joined: arms toward each other */ void x; void sd; } }
      if (F >= EV.CRANE3 - 2) {
        const ramp = (g: number) => EV.CRANE3 + 28 * hh(g, 21);
        crowd(out, cam, f, t, 1000, -17, 17, -8, 15, { avoid: (x, z) => inBox(x, z, -3.4, 3.4, -1.2, 3.8), spawn: ramp, maxD: 90, seed: 100 });
      }
      for (const [x, z, k] of [[-1.0, 0.2, 0], [1.0, 0.1, 1]] as number[][]) if (F > 380 && F < 410) puff(out, [x, 0.2, z], ((F - 378) % 20) / 20, 1.0, 1.0, k, "#e8d4b8");
      break;
    }
    case 4: case 5: { // the council chamber
      const z4 = [-6.4, -3.9, -1.4, 1.1];
      const chiefStands = id === 5;
      const PEOPLE = () => {
        z4.forEach((z, k) => {
          const conf = id === 4 && F >= EV.CONF4 - 2 && F < EV.JIG4 - 2;
          // councillors (left)
          const c = councillor(k);
          const smileF = id === 5 && F >= EV.CUT5 - 1;
          sit(out, cam, 80 + k, c, "cn" + k, [-1.95, 0.47, z], { expr: id === 5 ? (F < EV.CUT5 - 2 ? "grin" : F >= 788 && k === 1 ? "gulp" : "smile_closed") : F >= EV.JIG4 - 2 ? "shock" : "stern", facing: 1, armR: id === 5 && F < EV.CUT5 - 2 ? "wave" : undefined, wave: q(0.5 + 0.5 * Math.sin(f * 0.6 + k), 4), look: 0.4, sweat: smileF && F >= 786 && k === 1 ? sweatAt(F, k) : undefined, headTilt: 3 * Math.sin(f * 0.1 + k) }, t);
          // physicians (right)
          const jig = id === 4 && F >= EV.JIG4 - 2;
          if (jig) {
            const ph = ((f - EV.JIG4) / 8 + k * 0.25) % 1, s6 = Math.floor(ph * 6);
            stand(out, cam, 90 + k, physician(k), "ph" + k, [1.55, 0.15 * Math.abs(Math.sin(ph * Math.PI * 2)), z], { mode: "stroll", phase: q(s6 / 6, 6), lift: 52, expr: "grin", facing: -1, armR: ARM[s6 % 6], armL: ARM[(s6 + 3) % 6], lean: 6 }, t, 1.0);
          } else {
            const hold = id === 4 && k === 1 && F >= EV.CHART4 - 8 && F < EV.JIG4 - 2;
            sit(out, cam, 90 + k, physician(k), "ph" + k, [1.95, 0.47, z], { expr: conf || id === 5 ? "neutral" : "stern", facing: -1, armR: conf && k % 2 === 0 ? "hold" : hold ? "raise" : undefined, armL: undefined, look: conf ? (k % 2 ? -0.5 : 0.5) : 0.3, headTilt: conf ? 4 * Math.sin(f * 0.12 + k) : 2 * Math.sin(f * 0.1 + k), prop: id === 4 && k === 3 && !conf ? "uroscope" : id === 4 && k === 0 && !conf ? "scroll" : null }, t);
          }
        });
      };
      PEOPLE();
      // the chief at the head
      if (!chiefStands) {
        const lean = F >= EV.LEAN4 - 2 && F < EV.CONF4 ? 10 : 0, blinkNow = F >= EV.BLINK4 - 2 && F < EV.BLINK4 + 6;
        sit(out, cam, 81, CHIEF, "chief", [0, 0.47, -9.2], { expr: F >= EV.LEAN4 - 2 && F < EV.CONF4 ? "nervous" : F >= EV.BLINK4 - 2 ? "neutral" : "smile", facing: 0, lean, armR: F >= EV.LEAN4 - 2 && F < EV.CONF4 ? "offer" : undefined, armL: F >= EV.LEAN4 - 2 && F < EV.CONF4 ? "offer" : undefined, headTilt: 4 * Math.sin(f * 0.15), blink: blinkNow ? 1 : lidAt(t, 81) }, t);
        if (F >= EV.CHART4 - 8 && F < EV.JIG4 - 2) { const u = clamp01((F - EV.CHART4 + 8) / 6); fxc(out, "chart", 520, 620, chartDraw, [1.6, 2.3, z4[1] - 0.35], 1.5 * (0.6 + 0.4 * u), 1.79 * (0.6 + 0.4 * u), {}); }
      } else {
        const open = glide((F - EV.UNROLL5) / 15), beam = F >= EV.BEAM5 - 2;
        const close = F >= EV.CUT5 - 2;
        S(81, CHIEF, "chief", [0, 0, -8.6], { expr: close ? "proud" : beam ? "laugh" : "smile", armR: close ? "point" : beam ? "offer" : "hip", armL: close ? "hip" : beam ? "offer" : "hip", facing: 0, lean: 4, headTilt: 3 * Math.sin(f * 0.2) }, 1.0);
        if (F >= EV.UNROLL5 - 2) {
          const k = q(open, 12), pict = F >= EV.UNROLL5 + 12 ? 1 : 0;
          if (!close) fxc(out, `scr${k}${pict}`, 900, 620, (p) => scrollDraw(p, { open: k, pict }), [0, 0.62, -6.6], 1.7, 1.17, {});
          else if (F < EV.PICT5 + 3) fxc(out, "scrFull", 900, 620, (p) => scrollDraw(p, { open: 1, pict: 1 }), [0, 1.15, -5.4], 2.5, 1.72, {});
        }
      }
      break;
    }
    case 6: { // guildhall doors boom open; carpenters build the stage; the band arrives; professional dancers pirouette
      const gx = -11, gz = -30;
      crowd(out, cam, f, t, 420, -22, 22, -9, 22, { avoid: (x, z) => inBox(x, z, -6.4, 6.4, -17.6, -9), maxD: 60, seed: 300, rate: 0.9, minD: 10 });
      if (F >= EV.DOORS6 - 1 && F < EV.DOORS6 + 40) bigCloud(out, [gx, 1.2, gz + 2], 4.5, F, EV.DOORS6, 1.4, 3, "#f4e0b8", 0.5);
      if (F >= EV.LIGHT6) { const u = clamp01((F - EV.LIGHT6) / 14); fxc(out, "spill", 256, 256, (p) => { const g = p.g, gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, "rgba(255,226,140,0.9)"); gr.addColorStop(1, "rgba(255,226,140,0)"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); }, [gx, 0.1, gz + 6], 10 * u, 12 * u, { soft: true, flat: true, glow: 1.2 }); }
      // officials by the doors
      for (let k = 0; k < 3; k++) S(110 + k, councillor(k + 1), "cn" + (k + 1), [gx - 5.2 + k * 1.2 + (k === 2 ? 8.6 : 0), 0.6, gz + 3.2], { expr: F >= EV.DOORS6 ? "grin" : "smile_closed", facing: 1, armR: F >= EV.DOORS6 && k !== 1 ? "out" : undefined }, 1.0);
      // carpenters on the stage frame
      const sp = SPOT.STAGE, H = SPOT.STAGE_H;
      if (F >= EV.CUT6 - 4 && F < EV.MUS6 + 40) {
        const CP: [number, number, number][] = [[-3.5, 0, 1.3], [-1.2, 0, 0.5], [1.4, 0, 1.2], [3.6, 0, 0.4], [-2.3, 1, 0.9], [2.6, 1, 1.4]];
        CP.forEach(([dx, up, dz], k) => {
          const ph = ((f + k * 5) / 9) % 1, strike = ph < 0.5 ? ph * 2 : 2 - ph * 2, onDeck = F >= EV.CUT6 + 6;
          S(120 + k, CARP(k), "cp" + k, [sp[0] + dx, onDeck ? H : up ? H * 0.5 : 0, sp[2] + dz], { expr: k % 2 ? "grin" : "pant", facing: k % 2 ? 1 : -1, armR: "hold", prop: k % 3 === 2 && onDeck ? "plank" : ["hammer", q(strike, 4)], lean: 6 }, 1.0);
          if (ph < 0.1 && F >= EV.CUT6 - 2) puff(out, [sp[0] + dx, H + 0.4, sp[2] + dz + 0.4], ph * 3, 0.7, 0.5, k, "#e8c890");
        });
        for (let k = 0; k < 7; k++) { const u = ((f - EV.CUT6 + k * 5) % 24) / 24, a = hh(k, 2) * 6; if (F < EV.CUT6) break; fxc(out, "plank", 320, 100, fxPlank, [sp[0] - 4 + 8 * hh(k, 3), H + 0.8 + 2.6 * u * (1 - u) * 3, sp[2] + 1 + hh(k, 4)], 1.1, 0.34, { rot: a + u * 6 }); }
      }
      // the band arrives and tunes up
      if (F >= EV.MUS6 - 12) {
        const mus: [Outfit, string, string, FrontOpts][] = [[FIDDLER, "fid", "fiddle", { armR: "drink", armL: "point" }], [PIPER, "pip", "bagpipe", { armR: "hold" }], [DRUMMER, "drm", "drum", { armR: "raise" }], [CORNETT, "cor", "cornett", { armR: "drink" }]];
        mus.forEach(([o, k, pr, fo], j) => {
          const arrive = clamp01((F - (EV.MUS6 - 12 + j * 3)) / 26), x = lerp(-14 - j * 1.6, sp[0] - 4.8 + j * 1.5, glide(arrive)), z = lerp(-4, -8.4, glide(arrive)), walking = arrive < 1;
          const ph = (f / 12) % 1;
          if (walking) stand(out, cam, 130 + j, o, k, [x, 0, z], { mode: "stroll", phase: q(ph, 8), lift: 40, expr: "smile_closed", facing: 1, prop: null }, t, 1.0);
          else S(130 + j, o, k, [x, 0, z], { expr: "grin", facing: j % 2 ? -1 : 1, prop: pr as FrontOpts["prop"], ...fo, lean: 3 * Math.sin(f * 0.4 + j) }, 1.0);
          if (!walking && F >= EV.PRO6 - 10) note(out, [x, 1.8, z], F, EV.PRO6 - 10 + (F % 9 < 5 ? 0 : 0) + j * 5, 5 * j + 2, 0.8);
        });
      }
      // professional dancers leap onto the stage and pirouette
      if (F >= EV.PRO6 - 8) for (let k = 0; k < 4; k++) {
        const t0 = EV.PRO6 - 8 + k * 3, u = clamp01((F - t0) / 14), x = sp[0] - 3 + k * 2, spin = F >= EV.PIRO6 - 6;
        const py = u < 1 ? H + 3.0 * u * (1 - u) * 1.6 * 2 + (1 - u) * 0.0 : H + (spin ? 0.25 * Math.abs(Math.sin(f * 0.5 + k)) : 0.0);
        const ph = (f / 5 + k * 0.3) % 1, s6 = Math.floor(ph * 6);
        const pl = person(cam, W_(140 + k, PRO(k), "pro" + k), x, py, sp[2] + 0.6, { side: false, mirror: false }, { mode: "stroll", phase: q(s6 / 6, 6), lift: 50, expr: spin ? "laugh" : "grin", facing: spin ? ((Math.floor(f / 3) + k) % 2 ? 1 : -1) : 1, armR: "up", armL: spin ? "up" : "raise", lean: 4 }, {}, 1.0) as Place;
        out.places.push(pl);
        if (spin) { sparkle(out, [x, H + 2.2, sp[2] + 0.6], F, EV.PIRO6 - 6 + k * 4, 1.6, 1.2); fxc(out, "ribbon" + k, 400, 400, (p) => fxBurst(p, ((f - EV.PIRO6 + 6) % 20) / 20, ["#f2c23a", "#e8458a", "#1fb0b8", "#ffffff"][k], 8, 30, 160), [x, H + 1.8, sp[2] + 0.7], 1.5, 1.5, { glow: 1.0 }); }
      }
      break;
    }
    case 7: { // the band plays faster; the whole crowd whirls into chaos; then individual dancers wobble, swirl and flop
      const chaos = F >= EV.CHAOS7 - 4, sp = SPOT.STAGE, H = SPOT.STAGE_H;
      if (F < EV.CUT7 - 2) {
        const rate = F < EV.FAST7 ? 1.2 : F < EV.CHAOS7 ? 2 : 2.8;
        crowd(out, cam, f * rate / 1.2, t, 760, -22, 22, -9.2, 24, { avoid: STAGE_BOX, maxD: 80, minD: 9, seed: 500, wild: chaos, roll: chaos ? 0.25 : 0.12, hopK: chaos ? 1.6 : 1.1 });
        for (let k = 0; k < 4; k++) { const pro = [PRO(k), FIDDLER, PIPER, DRUMMER, CORNETT][0]; void pro; }
        [[-2.0, 5.0, 2], [0.2, 4.2, 7], [2.2, 5.4, 12], [-0.9, 2.2, 17], [1.5, 1.6, 22], [-2.4, 0.6, 25]].forEach(([hx, hz, c], k) => dancer(out, cam, 740 + k, c, [hx, 0, hz], F < EV.FAST7 ? f : f * 2, t, { rate: chaos ? 1.9 : 1.3, wild: F >= EV.FAST7 - 4, hopK: 1.8, roll: 0.35, expr: (["yell", "laugh", "grin", "yell", "laugh", "grin"] as Expr[])[k] }));
        const mus: [Outfit, string, string, FrontOpts][] = [[FIDDLER, "fid", "fiddle", { armR: "drink", armL: "point" }], [PIPER, "pip", "bagpipe", { armR: "hold" }], [DRUMMER, "drm", "drum", { armR: "raise" }], [CORNETT, "cor", "cornett", { armR: "drink" }]];
        mus.forEach(([o, k, pr, fo], j) => S(150 + j, o, k, [sp[0] - 4.4 + j * 1.6, H + 0.05 * Math.abs(Math.sin(f * 0.9 + j)), sp[2] + 0.2], { expr: "yell", facing: j % 2 ? -1 : 1, prop: pr as FrontOpts["prop"], ...fo, lean: 6 * Math.sin(f * 0.9 + j) }, 1.0));
        for (let k = 0; k < 4; k++) { const pph = (f / 4 + k * 0.3) % 1; stand(out, cam, 160 + k, PRO(k), "pro" + k, [sp[0] - 3 + k * 2, H + 0.25 * Math.abs(Math.sin(f * 0.6 + k)), sp[2] + 1.4], { mode: "stroll", phase: q(pph, 6), lift: 54, expr: "laugh", facing: (Math.floor(f / 3) + k) % 2 ? 1 : -1, armR: "up", armL: "up", lean: 4 }, t, 1.0); }
        if (F >= EV.FAST7) for (let k = 0; k < 14; k++) note(out, [sp[0] - 4 + hh(k, 1) * 8, H + 1.8, sp[2] + 0.5], F, EV.FAST7 + (k % 7) * 4 + Math.floor((F - EV.FAST7) / 30) * 30, k + 9, 1.1);
        if (F >= EV.FAST7 - 2) for (let k = 0; k < 22; k++) { const u = ((f - EV.CHAOS7 + k * 6) % 40) / 40, ox = -10 + 20 * hh(k, 3), oz = k < 12 ? 3 + 5 * hh(k, 4) : -8 + 8 * hh(k, 4); item(out, "hat" + k % 4, (p) => fxBoater(p, ["#c0352e", "#2f6ab5", "#e8b030", "#3a8a4e"][k % 4]), [ox + 3 * u, 1.8 + 5.5 * u * (1 - u) * 2.2, oz], 0.8, 6 * u * (k % 2 ? 1 : -1), 400); }
      } else {
        // close-ups: dancers wobble, eyes swirl, sweat flies, they flop onto benches and the ground with stars circling
        const flopT = (k: number) => [1015, 1024, 1034, 1048, 1062, 1075][k];
        const SPOTS: [number, number, number, number][] = [[-2.2, 0, 0.5, 1], [-0.4, 0, 0.1, -1], [1.4, 0, 0.4, 1], [-1.0, 0.45, -1.0, 1], [1.6, 0.45, -1.3, -1], [0.3, 0, 1.6, 1]];
        SPOTS.forEach(([x, yy, z, hd], k) => {
          const ft = flopT(k), wobble = F < ft - 2, ph = (f / 7 + k * 0.2) % 1, s6 = Math.floor(ph * 6);
          const o = k === 0 ? BAKER : k === 2 ? CHILD : k === 4 ? COBBLER : folk(k * 5 + 2);
          if (wobble) {
            const pl = person(cam, W_(170 + k, o, "wb" + k), x, yy + 0.06 * Math.abs(Math.sin(f * 0.5 + k)), z, { side: false, mirror: false }, { mode: "stroll", phase: q(s6 / 6, 6), lift: 40, expr: "dazed", facing: hd as -1 | 1, armR: ARM[(s6 + k) % 6], armL: "hang", lean: 6 + 6 * Math.sin(f * 0.3 + k), tilt: 4 * Math.sin(f * 0.3 + k), sweat: sweatAt(F, k) }, {}, 1.0) as Place;
            pl.roll = 0.18 * Math.sin(f * 0.3 + k); out.places.push(pl); blob(out, x, yy, z, 1.0);
          } else {
            const tt = clamp01((F - ft) / 10);
            if (k === 5) { // the child sleeps on a drum
              item(out, "drum", (p) => { p.poly([[40, 70], [220, 70], [220, 190], [40, 190]], "#f1ece0", 9); p.poly([[32, 58], [228, 58], [228, 86], [32, 86]], "#c9373a", 8); p.poly([[32, 176], [228, 176], [228, 204], [32, 204]], "#c9373a", 8); p.line([[52, 88], [82, 172], [112, 88], [142, 172], [172, 88], [202, 172]], INK_, 6); p.ell(130, 58, 98, 18, "#f7f3ea", 8); }, [x, 0.38, z], 1.0, 0, 260);
              lying(out, cam, 170 + k, o, "fl" + k, [x, 0.74, z], { expr: "sleep", facing: 1 }, t, 1, 0.7);
              zzz(out, [x, 1.1, z], F, ft + 6, 0.6);
            } else {
              lying(out, cam, 170 + k, o, "fl" + k, [x, yy + 0.0 * tt, z], { expr: "dazed", facing: hd as -1 | 1 }, t, hd as -1 | 1, 1.0);
              if (k === 0) item(out, "loaf", loafDraw, [x + 0.2, yy + 0.62, z + 0.2], 0.6, 0.1, 300);
              stars(out, [x - hd * 0.9, yy + 0.7, z + 0.3], 0.9, F);
            }
          }
        });
        // a few more crowd members still wobbling far behind
        crowd(out, cam, f * 0.6, t, 120, -20, 20, -10, -3, { maxD: 80, seed: 700, shadow: false, rate: 0.5, expr: "dazed" });
      }
      break;
    }
    case 8: { // dusk: the exhausted chief; the red X on the drum; the stage torn down; the crier's sign
      const pp = SPOT.PODIUM, sp = SPOT.STAGE, H = SPOT.STAGE_H;
      // the survivors: many sit or lie about, a few sway
      for (let k = 0; k < 90; k++) {
        const x = -22 + 44 * hh(k + 800, 1), z = -8 + 32 * hh(k + 800, 2);
        if (STAGE_BOX(x, z) && F < EV.CRASH8 + 6 || POD_BOX(x, z) || inBox(x, z, -3.6, 3.6, -2.2, 5.2)) continue;
        const d = cam.pos.distanceTo(new THREE.Vector3(x, 1, z)); if (d > 70) continue;
        const c = (k * 7) % 32, kind = k % 3;
        if (kind === 0) lying(out, cam, c, folk(c), "ly" + c, [x, 0, z], { expr: k % 2 ? "dazed" : "sleep", facing: 1 }, t, k % 2 ? 1 : -1, 1.0);
        else if (kind === 1) sit(out, cam, c, folk(c), "st" + c, [x, 0.0, z], { expr: k % 2 ? "pant" : "dazed", facing: k % 2 ? 1 : -1, headTilt: 3 * Math.sin(f * 0.07 + k), lean: 4 }, t);
        else dancer(out, cam, 900 + k, c, [x, 0, z], f, t, { rate: 0.35, hopK: 0.3, roll: 0.06, expr: "dazed", shadow: d < 14 });
      }
      // the council steps: the chief and two councillors
      const wipe = F >= EV.WIPE8 - 2 && F < EV.SHAKE8 - 4, shake = F >= EV.SHAKE8 - 4;
      S(1, CHIEF, "chief", [pp[0] - 1.0, pp[1], pp[2] + 0.4], { expr: wipe ? "pant" : shake ? "annoyed" : "sick", armR: wipe ? "salute" : "hang", armL: "hang", facing: 1, headTilt: shake ? 7 * Math.sin((f - EV.SHAKE8) / 5) : 3, sweat: wipe ? sweatAt(F, 1) : undefined, lean: -3, look: shake ? 0.9 * Math.sin((f - EV.SHAKE8) / 5) : 0 }, 1.0);
      for (let k = 0; k < 2; k++) S(20 + k, councillor(k + 2), "cn" + (k + 2), [pp[0] + 1.4 + k * 1.5, pp[1], pp[2] - 0.2], { expr: "sick", facing: -1, headTilt: 4, lean: 3 }, 1.0);
      for (let k = 0; k < 4; k++) { const mu = [FIDDLER, PIPER, DRUMMER, CORNETT][k]; if (F < EV.SLAP8 - 4) sit(out, cam, 10 + k, mu, ["fid", "pip", "drm", "cor"][k], [pp[0] - 1.5 + k * 1.6, pp[1], pp[2] - 0.8], { expr: "sick", facing: 1, headTilt: 6 }, t, 1.0); }
      // the red X on the drum (close-up)
      if (F >= EV.SLAP8 - 3 && F < EV.TEAR8 - 4) {
        const x = clamp01((F - 1176) / (EV.DRUMX8 - 1176)), kk = q(x, 10);
        S(180, DRUMMER, "drm", [0.2, 0, -2.4], { expr: F >= EV.DRUMX8 ? "shock" : "stern", facing: 0, prop: "drum", armR: "raise", look: 0.4 }, 1.0);
        fxc(out, `drumx${kk}`, 520, 520, (p) => drumXDraw(p, { x: kk }), [-0.1, 1.15, -0.7], 1.7, 1.7, {});
        if (F >= EV.DRUMX8 && F < EV.DRUMX8 + 14) fxc(out, "bx" + F % 14, 400, 400, (p) => fxBurst(p, (F - EV.DRUMX8) / 14, "#ffe27a", 10, 40, 200), [-0.1, 1.15, -0.6], 2.6, 2.6, { glow: 1.1 });
      }
      // the stage comes down: carpenters with crowbars, planks fly, a dust cloud on the crash
      if (F >= EV.TEAR8 - 8 && F < EV.CRASH8 + 12) {
        for (let k = 0; k < 4; k++) { const ph = ((f + k * 4) / 8) % 1; S(190 + k, CARP(k + 3), "cp" + (k + 3), [sp[0] - 3.6 + k * 2.4, F < EV.CRASH8 - 4 ? H : 0, sp[2] + 1.0], { expr: "yell", facing: k % 2 ? 1 : -1, armR: "hold", prop: "crowbar", lean: 6 * Math.sin(ph * 6.28) }, 1.0); }
        for (let k = 0; k < 9; k++) { const u = ((f - EV.TEAR8 + k * 3) % 26) / 26; if (F < EV.TEAR8) break; fxc(out, "plank", 320, 100, fxPlank, [sp[0] - 4 + 8 * hh(k, 3) + 2 * u, H + 1.2 - 3.2 * u * u + 2.6 * u * (1 - u), sp[2] + 0.6 + hh(k, 5)], 1.3, 0.4, { rot: hh(k, 2) * 6 + u * 8 }); }
      }
      if (F >= EV.CRASH8 - 1) { bigCloud(out, [sp[0] - 2, 1.4, sp[2] + 1.2], 6.5, F, EV.CRASH8, 1.8, 1, "#d8b890", 0.6); bigCloud(out, [sp[0] + 2.4, 1.2, sp[2] + 1.0], 5.5, F, EV.CRASH8 + 3, 1.6, 2, "#d8b890", 0.6); }
      // the crier nails up a sign
      if (F >= EV.CRIER8 - 8) {
        const sx = 1.8, sz = -1.0, u = clamp01((F - EV.CRIER8 - 8) / 14);
        S(200, CRIER, "crier", [sx - 1.6, 0, sz + 0.5], { expr: "yell", facing: 1, armR: "hold", prop: ["hammer", q(((f / 6) % 1) < 0.5 ? 0.2 : 0.9, 4)], armL: "up", lean: 4 }, 1.0);
        if (F >= EV.CRIER8 + 8) fxc(out, "sign", 400, 900, signDraw, [sx, 1.4 * Math.min(1, 0.4 + u), sz], 1.45, 3.25, {});
      }
      break;
    }
    case 9: { // the wagon of weary dancers rolls to the hilltop chapel at golden hour
      const s0 = wagonS(F), w = roadAt(s0), w2 = roadAt(s0 + 0.01), dir = new THREE.Vector3(w2[0] - w[0], 0, w2[2] - w[2]).normalize();
      const mirror = dir.x * cam.right.x + dir.z * cam.right.z < 0;
      const atChapel = F >= EV.PRAY9 - 3;
      if (!atChapel) {
        const wy = w[1] + 0.1;
        item(out, "wagon" + q(((F / 14) % 1), 8), (p) => wagonDraw(p, { ph: q(((F / 14) % 1), 8) }), [w[0], wy + 0.3, w[2]], 3.7, 0, 1024);
        out.places[out.places.length - 1].mirror = mirror;
        const sgn = mirror ? -1 : 1;
        const base: V3 = [w[0], wy - 0.12, w[2]];
        for (let k = 0; k < 5; k++) {
          const tw = Math.sin(f * 0.7 + k * 2.1) > 0.8, off = (k - 2) * 0.62 * sgn;
          sit(out, cam, 210 + k, folk(k * 3 + 4), "wg" + k, [base[0] + off * cam.right.x * 1.0, base[1], base[2] + off * cam.right.z * 1.0], { expr: k % 3 === 2 ? "blank" : "dazed", facing: k % 2 ? 1 : -1, armR: tw ? "up" : "hang", armL: tw && k % 3 === 0 ? "raise" : "hang", headTilt: 9 * Math.sin(f * 0.25 + k * 1.3), lean: 7 + (tw ? 4 : 0) }, t, 0.95);
        }
        { const tp = Math.sin(f * 0.9) > 0 ? 0.35 : 0, bx = w[0] + cam.right.x * 1.75 * sgn, bz = w[2] + cam.right.z * 1.75 * sgn; item(out, "boot" + q(tp, 4), bootDraw, [bx, wy - 0.1, bz], 0.5, -tp, 300); }
        // the horse in front
        const hx = w[0] + dir.x * 3.6, hz = w[2] + dir.z * 3.6, hy = roadAt(s0 + 0.04)[1];
        const ph = q((F / 24) % 1, 10);
        out.places.push({ key: `H|1024|${ph}`, draw: (pn) => { const g2 = pn.g; g2.save(); g2.translate(150, 387); g2.scale(0.8, 0.8); horseDraw(pn, { phase: ph, col: "#8a5a34", mane: "#2a2020" }); g2.restore(); }, x: hx, y: hy + 0.25 * 2.8 + 0.05, z: hz, scale: 2.8, sq: true, billboard: true, mirror, size: [1024, 1024, 1024 / 600] });
        puff(out, [w[0] - dir.x * 3.4, w[1] + 0.3, w[2] - dir.z * 3.4], (F % 18) / 18, 1.2, 1.0, 3, "#e8c890");
        puff(out, [w[0] - dir.x * 4.6, w[1] + 0.3, w[2] - dir.z * 4.6], ((F + 9) % 18) / 18, 1.4, 1.0, 1, "#e8c890");
      } else {
        const cx = 7, cz = -50.4, cy = hillH(7, -50.4) + 0.15;
        for (let k = 0; k < 5; k++) {
          const x = cx - 2.4 + k * 1.2, still = F >= EV.PRAY9;
          sit(out, cam, 210 + k, folk(k * 3 + 4), "wg" + k, [x, hillH(x, cz) - 0.05, cz + 0.3 * (k % 2)], { expr: still ? "relief" : "dazed", facing: 1, armR: still ? "hold" : "up", armL: still ? "hold" : undefined, headTilt: -6, lean: 4 }, t, 0.95);
        }
        const tap = Math.sin(f * 0.9) > 0 ? 0.35 : 0;
        item(out, "boot" + q(tap, 4), bootDraw, [cx - 3.5, cy + 0.2, cz + 1.7], 0.7, -tap, 300);
        for (let k = 0; k < 3; k++) sparkle(out, [cx, cy + 12, -56], F, EV.PRAY9 + k * 10, 3.0, 1.1);
      }
      break;
    }
    case 10: { // the library: a historian, his big book and pointer, four pictograms
      const hx = -0.25, hz = -5.7, n = F >= EV.NOD10 - 2;
      const point = F >= EV.CROWD10 - 3 && F < EV.NOD10 - 2;
      S(220, HISTORIAN, "hist", [hx - 0.1, 0, hz + 0.3], { expr: n ? "stern" : point ? "speak" : "neutral", armR: point ? "point" : "hold", prop: point ? "pointer" : "book", facing: 1, headTilt: n ? 6 * Math.sin((f - EV.NOD10) / 3) : 2 * Math.sin(f * 0.1), lean: 3, look: 0.5, gaze: n ? 0.5 : 0 }, 1.3);
      const kinds: [number, number][] = [[0, EV.CROWD10], [1, EV.BOWL10], [2, EV.SICK10], [3, EV.STRESS10]];
      let cur = -1; for (const [kd, f0] of kinds) if (F >= f0 - 3) cur = kd;
      if (cur >= 0) {
        const f0 = kinds[cur][1], u = clamp01((F - f0 + 3) / 7), pop = 1 + 0.14 * Math.sin(u * Math.PI) * (u < 1 ? 1 : 0), tt = q((f / 30) % 1, 10);
        fxc(out, `hist${cur}${cur === 0 || cur === 3 ? tt : 0}`, 560, 560, (p) => histDraw(p, { kind: cur, t: tt }), [EASEL[0], EASEL[1], EASEL[2] + 0.3], 2.75 * pop * u, 2.75 * pop * u, {});
      }
      break;
    }
    case 11: { // the quiet square at dusk; a lone foot taps; a tiny crowd sways; the miniature stage joke
      const mini = F >= EV.CUTSTAGE11 - 2;
      if (!mini) {
        // lone figure
        const tapT = F >= EV.LONE11 - 2, tap = tapT ? Math.abs(Math.sin(f * 0.5)) * 0.04 : 0;
        const pl = person(cam, W_(230, folk(7), "lone"), 13.2, tap, -1, { side: false, mirror: false }, { mode: "stand", expr: tapT ? "smile_closed" : "neutral", facing: 1, lean: tapT ? 3 + 2 * Math.sin(f * 0.5) : 0, armR: tapT ? "wave" : undefined, wave: q(0.5 + 0.5 * Math.sin(f * 0.5), 6), look: 0.4 }, {}, 1.0) as Place;
        pl.roll = tapT ? 0.04 * Math.sin(f * 0.5) : 0; out.places.push(pl); blob(out, 13.2, 0, -1, 1.0);
        // tiny silhouette crowd begins to sway
        const sway = F >= EV.SWAY11 - 3;
        if (F >= EV.LONE11) for (let k = 0; k < 14; k++) {
          const x = 11 + 11 * hh(k + 60, 1), z = -14 + 8 * hh(k + 60, 2), ph = (f / 24 + k * 0.17) % 1;
          const pl2 = person(cam, W_(100 + k, dark(k * 3), "sil" + k % 6), x, 0, z, { side: false, mirror: false }, { mode: "stand", expr: "neutral", facing: k % 2 ? 1 : -1, lean: sway ? 8 * Math.sin(ph * 6.28) : 0, armR: sway && k % 2 ? "up" : undefined }, {}, 1.0) as Place;
          pl2.roll = sway ? 0.09 * Math.sin(ph * 6.28 + k) : 0; pl2.mirror = k % 3 === 0; out.places.push(pl2);
        }
      } else {
        const m = SPOT.MINI, py = 0.55;
        const hope: Expr = "proud";
        const mus: [Outfit, string, number, FrontOpts][] = [[FIDDLER, "fid", -1.3, { armR: "drink", armL: "point", prop: "fiddle" }], [PIPER, "pip", 0, { armR: "hold", prop: "bagpipe" }], [DRUMMER, "drm", 1.3, { armR: "raise", prop: "drum", expr: F >= EV.WINK11 - 2 ? "wink" : hope }]];
        mus.forEach(([o, k, dx, fo], j) => S(240 + j, o, k, [m[0] + dx, py, m[2] - 0.2], { expr: hope, facing: 0, ...fo, lean: 2 * Math.sin(f * 0.3 + j), headTilt: 2 }, 1.0));
        const face = F >= EV.HAND11 - 2, shrug = F >= EV.SHRUG11 - 2, peek = F >= EV.HAND11 + 12;
        S(250, CHIEF, "chief", [m[0] + 2.6, 0, m[2] + 0.4], { expr: shrug ? "sheepish" : peek ? "sheepish" : face ? "annoyed" : "smile", armR: face && !peek ? "palm" : undefined, armL: shrug ? "shrug" : undefined, shrug: shrug ? 0.8 : 0, facing: -1, headTilt: face && !peek ? 8 : 0, look: peek ? -0.9 : 0, lean: face && !peek ? 8 : 0 }, 1.0);
      }
      break;
    }
  }
  return out;
};
const INK_ = "#241726";
void smooth; void poof; void fxStars; void zzz; void sparkle;
