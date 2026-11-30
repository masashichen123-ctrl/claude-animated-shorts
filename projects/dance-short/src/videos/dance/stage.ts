// Per-segment staging of "The Great Stink": every character card and effect card of segment `id` at time t (a pure function of
// id + t). Cast: the MPs (top hats, frock coats, whiskers, clothes pegs), Disraeli, Bazalgette, navvies, the doctor, the sick,
// townsfolk, the treasurer, the fish in a top hat. No words, no digits. CONTRACT with world.ts: stage(id, t, cam) -> { places, fx, lights }.
import * as THREE from "three";
import { Outfit, Expr, FrontOpts, fxStink, fxSun, fxBurst, fxSparkle, fxFlame, fxBubble, fxSwirl, fxMud, fxCoin, fxSteam } from "./toon";
import { townsfolk } from "./toon";
import {
  Stage, CamInfo, person, blob, stand, heat, lidAt, q, hh, W_, Who, puff, sparkle, poof, stink, steam, fxc, item, bigCloud, setLight, findSun, SUNV, SHOTS, EV, clamp01,
} from "./cast";
import { V3, SPOT, smooth, glide, lerp, step } from "./story";
import { fxStinkCloud, fishDraw, styxBubble, calendarDraw, sackDraw, chequeDraw, billDraw, stampDraw, topHatDraw, fingerDraw, pourDraw, hearseDraw, breathDraw, glintDraw, curtainDraw, paperDraw, pegDraw, pickDraw, gloopDraw } from "./props";
import { BAYS, BARGES, bargeX } from "./sets";
import { potBarge, cutPath } from "./sets2";
import { fxHeat, fxCough } from "./toon";

const F5 = (n: number) => Math.round(n * 5) / 5;
// ---------------- outfits ----------------
const COAT = ["#2c2c3a", "#3a2e34", "#2a3a40", "#3e3630", "#2e2e2e", "#34344a"];
export const mp = (v: number): Outfit => ({ jacket: COAT[v % 6], pants: COAT[(v + 3) % 6], boots: "#1a1618", hat: "tophat", hair: ["#3a2a20", "#7a4a2a", "#c8c0b0", "#2a2020"][v % 4], collar: "shirt",
  tie: ["#c8282e", "#2a2a40", "#e0b050", "#2f7a4a"][v % 4], waistcoat: ["#c8a050", "#8a2a3a", "#4a6a8a", "#6a8a4a"][v % 4], moustache: v % 3 !== 1 ? ["#3a2a20", "#c8c0b0", "#7a4a2a"][v % 3] : undefined,
  beard: v % 2 === 0 ? ["#6a5a48", "#c8c0b0", "#3a2a20"][v % 3] : undefined, headType: (["standard", "bean", "bun"] as const)[v % 3], build: v % 2 ? "stout" : "adult", buttons: "#e8c45a" });
const DISRAELI: Outfit = { jacket: "#1e1a24", pants: "#2a2630", boots: "#1a1618", hat: "hair", hairStyle: "side", hair: "#1a1216", collar: "shirt", tie: "#9a1e2a", waistcoat: "#d8b04a", moustache: "#1a1216", beard: "#1a1216",
  headType: "standard", build: "slim", buttons: "#e8c45a" };
const BAZALGETTE: Outfit = { jacket: "#2f3a34", pants: "#35353c", boots: "#1a1618", hat: "tophat", hair: "#7a6a58", collar: "shirt", tie: "#6a2a2e", waistcoat: "#c8a050", moustache: "#7a6a58", beard: "#7a6a58",
  headType: "standard", build: "stout", buttons: "#e8c45a" };
const NAVVY = (v: number): Outfit => ({ jacket: ["#efe8d4", "#d4dce4", "#e0d0b0", "#c4d4bc"][v % 4], pants: ["#3a3a46", "#4a4034", "#34404a"][v % 3], boots: "#3a2a22", hat: "flatcap", cap: ["#6a6458", "#8a7a5a", "#4a5262", "#7a4a3a"][v % 4],
  hair: "#3a2a20", collar: "open", braces: ["#3a3a40", "#8a3a2e", "#2e4a6a"][v % 3], shortSleeve: v % 2 === 0, buttons: "none", moustache: v % 3 === 0 ? "#3a2a20" : undefined, headType: (["standard", "bean", "bun"] as const)[v % 3], build: v % 4 === 3 ? "stout" : "adult" });
const DOCTOR: Outfit = { jacket: "#2e2e38", pants: "#2e2e38", boots: "#1a1618", hat: "tophat", hair: "#7a6a58", collar: "shirt", bowtie: "#2a2a40", waistcoat: "#6a6a72", glasses: true, beard: "#7a6a58", headType: "bean", build: "adult", buttons: "none" };
const SICKSKIN = "#bfe08c";
const sick = (v: number): Outfit => {
  const t = townsfolk(v);
  const o: Outfit = { ...t, skin: SICKSKIN, collar: "shirt", buttons: "none", headType: (["standard", "bean", "bun"] as const)[v % 3] };
  if (v % 2) return { ...o, hat: "bonnet", dress: ["#d9a441", "#c25a7a", "#5a8fc2"][v % 3], longDress: true };
  return { ...o, hat: v % 4 === 0 ? "nightcap" : "bowler", cap: v % 4 === 0 ? "#f4f0ea" : "#3a3030", hair: "#3a2a20" };
};
const bonnetLady = (v: number): Outfit => ({ ...townsfolk(2 * v + 1), hat: "bonnet", dress: ["#d9a441", "#c25a7a", "#5a8fc2", "#8aa860"][v % 4], longDress: true, jacket: ["#8c3b4a", "#5d7a3a", "#2f5f6a"][v % 3], collar: "shirt", buttons: "none" });
const manTown = (v: number): Outfit => ({ jacket: ["#8a5a3a", "#5a6a4a", "#4a5a7a", "#7a6a48"][v % 4], pants: "#3a3a46", boots: "#3a2a22", hat: v % 3 === 0 ? "bowler" : v % 3 === 1 ? "flatcap" : "tophat", cap: ["#3a3030", "#6a5a48", "#4a4a52"][v % 3],
  hair: "#3a2a20", collar: "shirt", buttons: "none", moustache: v % 2 ? "#3a2a20" : undefined, headType: (["standard", "bean", "bun"] as const)[v % 3], build: v % 4 === 2 ? "stout" : "adult", waistcoat: v % 2 ? "#6a3a2a" : undefined });
const TREASURER: Outfit = { jacket: "#2f4a6a", pants: "#2a2a36", boots: "#1a1618", hat: "hair", hairStyle: "bowl", hair: "#c8c0b0", collar: "shirt", tie: "#c8282e", waistcoat: "#e0b040", glasses: true, moustache: "#c8c0b0", headType: "bean", build: "stout", buttons: "#e8c45a" };
const greenSkin = (o: Outfit, k: number): Outfit => (k > 0 ? { ...o, skin: k > 1 ? "#a8d070" : "#d8e8a8" } : o);

const O = new Map<string, Outfit>(); const memo = (k: string, f: () => Outfit) => { let o = O.get(k); if (!o) { o = f(); O.set(k, o); } return o; };
const mpO = (v: number, g = 0) => memo("mp" + v + "_" + g, () => greenSkin(mp(v), g));

// ---------------- helpers ----------------
const pulse = (f: number, i: number, per = 22) => q(0.5 + 0.5 * Math.sin((f / per) * 6.28 + i), 6);
const SW = (f: number, i: number) => { const u = ((f + i * 7) % 26) / 26; return u < 0.9 ? q(u / 0.9, 14) : undefined; };
/** a sitting person: p = the seat point (y = seat height) */
const sit = (out: Stage, cam: CamInfo, i: number, o: Outfit, okey: string, p: V3, fo: FrontOpts, t: number, scale = 1, shadow = true) => {
  out.places.push(person(cam, W_(i, o, okey), p[0], p[1] + 0.23 * scale, p[2], { side: false, mirror: false }, { mode: "sit", blink: lidAt(t, i), ...fo }, {}, scale));
  if (shadow) blob(out, p[0], p[1] - 0.05 * scale, p[2], scale * 1.1);
};
const cloud = (out: Stage, c: V3, w: number, f: number, seed: number, key = "") => {
  const ph = q(((f / 90 + seed * 0.21) % 1 + 1) % 1, 12);
  fxc(out, `scloud${key}${seed % 3}|${ph}`, 640, 420, (p) => fxStinkCloud(p, ph, seed % 3, seed % 2), c, w, w * 0.656);
};
const wavy = (out: Stage, c: V3, size: number, f: number, seed = 0) => stink(out, c, size, f, seed);
export const EXTRA = { cloud, sit, mpO, pulse, SW, wavy };

// ---------------- the segments ----------------
const TY = SPOT.TERRACE_Y;
/** a person card (stand / run / stroll) at p */
const pl = (out: Stage, cam: CamInfo, i: number, o: Outfit, key: string, p: V3, fo: FrontOpts, t: number, scale = 1, shadow = true) => {
  const facing = fo.facing ?? ((p[0] - cam.pos.x) * cam.right.x + (p[2] - cam.pos.z) * cam.right.z > 0 ? -1 : 1);
  out.places.push(person(cam, W_(i, o, key), p[0], p[1], p[2], { side: false, mirror: false }, { mode: "stand", blink: lidAt(t, i), ...fo, facing }, {}, scale));
  if (shadow) blob(out, p[0], p[1], p[2], scale);
};
/** a bench seat (x, y, z) of tier k on side s */
const seatP = (s: number, k: number, z: number): V3 => [s * (3.2 + 1.25 * k + 0.55), 0.57 + 0.5 * k, z];
const BCOL = (side: number, k: number, j: number) => 60 + (side > 0 ? 0 : 50) + k * 7 + j;
const mpSeats = (out: Stage, cam: CamInfo, t: number, F: number, opt: { sides?: number[]; tiers?: number; js?: number; exprOf: (i: number, j: number) => Expr; peg?: boolean; green?: number; extra?: (i: number, j: number, k: number, side: number) => FrontOpts; zOf?: (j: number) => number; scale?: number }) => {
  for (const side of opt.sides ?? [-1, 1]) for (let k = 0; k < (opt.tiers ?? 3); k++) for (let j = 0; j < (opt.js ?? 7); j++) {
    const i = BCOL(side, k, j), z = opt.zOf ? opt.zOf(j) : -12.6 + 1.55 * j, p = seatP(side, k, z);
    if (z > 2.4 && k === 0) continue;
    sit(out, cam, i, mpO(i, opt.green ?? 0), "mps" + i + "_" + (opt.green ?? 0), p, { expr: opt.exprOf(i, j), peg: opt.peg, facing: -side as -1 | 1, headTilt: 3 * Math.sin(F * 0.15 + i), look: -side * 0.3, ...(opt.extra ? opt.extra(i, j, k, side) : {}) }, t, opt.scale ?? 1.12);
  }
};
const stampBurst = (out: Stage, c: V3, f: number, f0: number, size: number, tint = "#fff3b0") => {
  const u = (f - f0) / 14; if (u < 0 || u >= 1) return; const k = q(u, 14);
  fxc(out, `burst${tint}${k}`, 500, 500, (p) => fxBurst(p, k, tint, 11, 50, 240), c, size, size, { glow: 1.3 });
};

export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [], lights: [] };
  const s = SHOTS[id - 1], f = t * 30, F = Math.round(f);
  setLight(s.light); findSun(cam, SUNV);
  void ([F5, hh, puff, sparkle, poof, steam, bigCloud, clamp01, step, fxStink, fxSun, fxSparkle, fxFlame, fxBubble, fxSwirl, fxMud, fxCoin, fxSteam, topHatDraw, stampDraw, glintDraw, EV, NAVVY, sick, bonnetLady, manTown, TREASURER, breathDraw, fxHeat, fxCough, lerp, smooth, item] as unknown[]);
  switch (id) {
    case 1: { // HOOK: the palace, the stink cloud rolls in @68-99, MPs at the windows pinch their noses with clothes pegs @99
      const FZ = SPOT.FACADE_Z, wins: [number, number][] = [[0, 0], [1, 1], [2, 2], [3, 3]];
      for (const [bi, k] of wins) {
        const x = BAYS[bi], at = 70 + k * 6, peg = F >= EV.PEG1 - 1 + (k % 3);
        const sk = F >= at ? (F >= EV.PEG1 - 2 ? 2 : 1) : 0;
        const ex: Expr = F < 60 ? (k % 2 ? "smile_closed" : "neutral") : F < EV.PEG1 - 4 + (k % 3) ? (k % 2 ? "nervous" : "sick") : "pained";
        out.places.push(person(cam, W_(40 + k, mpO(k, sk), "mpw" + k + "_" + sk), x + (k % 2 ? -0.2 : 0.25), 7.0, FZ + 0.5, { side: false, mirror: false },
          { mode: "stand", expr: ex, blink: lidAt(t, 40 + k), facing: k % 2 ? 1 : -1, armR: peg ? "pinch" : (F >= at ? "up" : undefined), peg, headTilt: 3 * Math.sin(f * 0.1 + k), sweat: SW(F, k) }, {}, 2.0));
      }
      const u = glide((F - 56) / 50);
      cloud(out, [30 - 24 * u, 3.6, FZ + 5], 15, F, 0, "h"); cloud(out, [-10 + 6 * u, 4.2, FZ + 7], 14, F, 1, "h"); cloud(out, [18 - 8 * u, 1.2, FZ + 12], 13, F, 2, "h"); cloud(out, [4 + 3 * u, 2.2, FZ + 9], 12, F, 3, "h"); cloud(out, [-4 + u * 2, 8.0, FZ + 3], 11, F, 4, "h");
      if (F >= 56) { wavy(out, [6, 7.5, FZ + 5], 4, F, 0); wavy(out, [14, 8.5, FZ + 5], 4, F, 1); wavy(out, [-3, 10, FZ + 5], 5, F, 2); wavy(out, [20, 8, FZ + 5], 4, F, 3); }
      break;
    }
    case 2: { // the debating chamber: every MP with a clothes peg on his nose; one rises and bangs the despatch box @118
      const bang = F >= EV.GAVEL1;
      mpSeats(out, cam, t, F, { sides: [1], tiers: 3, js: 7, exprOf: (i, j) => (F > EV.GAVEL1 - 1 ? (j % 2 ? "shock" : "pained") : (j % 2 ? "sick" : "pained")), peg: true, green: 1, extra: (i) => ({ armR: i % 3 === 0 ? "pinch" : undefined }) });
      mpSeats(out, cam, t, F, { sides: [-1], tiers: 3, js: 7, exprOf: (i, j) => (j % 2 ? "sick" : "pained"), peg: true, green: 2 });
      const hp: V3 = [0.9, 0, -6.0], BX = SPOT.BOX;
      pl(out, cam, 140, mpO(7, 2), "mphero", hp, { expr: bang ? "yell" : "stern", facing: 1, peg: true, armR: bang ? "hold" : "raise", prop: "gavel", lean: bang ? 6 : -4 }, t, 1.15);
      if (bang) { const u = (F - EV.GAVEL1) / 14; if (u < 1.2) { cloud(out, [BX[0] - 0.1, 1.5 + 1.0 * u, BX[2]], 0.8 + 2.8 * Math.min(1, u * 1.4), F, 5, "p"); stampBurst(out, [BX[0], 1.4, BX[2] + 0.3], F, EV.GAVEL1, 2.0, "#9ad648"); } }
      for (let k = 0; k < 4; k++) wavy(out, [-4 + 3 * k, 3.0, -9 - 2 * (k % 2)], 2.2, F, k);
      out.lights.push({ p: [0, 8, -4], I: 22, col: "#ffe6b0", d: 24 });
      break;
    }
    case 3: { // the Thames: barges with captains, stink lines rising @150-181, the fish clips a peg on its fin
      BARGES.forEach(([x0, z, v, L], i) => {
        const bx = bargeX(i, F, 3), dir = v > 0 ? 1 : -1;
        if (z > 26) return;
        pl(out, cam, 300 + i, manTown(i + 1), "cap" + i, [bx + dir * (-L / 2 + 4.6), 1.0, z], { expr: F > EV.STINK2 ? "sick" : "annoyed", facing: dir as -1 | 1, armR: F > EV.STINK2 + 6 ? "pinch" : "hold", peg: F > EV.STINK2 + 10 }, t, 1.2);
      });
      if (F >= EV.STINK2 - 4) for (let k = 0; k < 9; k++) { const u = (F - (EV.STINK2 - 4) - k * 3); if (u < 0) continue; wavy(out, [-6 + 3.8 * k + 2 * Math.sin(k), 1.2 + 2.5 * Math.min(1, u / 30), 6 + 6 * (k % 4)], 3.0, F, k); }
      const fp: V3 = [6.8, 0.15, 33.0], pegOn = F >= 190;
      const fk = q(((F / 40) % 1), 8);
      fxc(out, `fish3|${pegOn}|${fk}`, 600, 600, (p) => fishDraw(p, { peg: pegOn, wink: 0, sniff: 0, flick: fk }), [fp[0], fp[1] + 0.6, fp[2]], 2.6, 2.6);
      if (F >= 183 && F < 190) { const u = (F - 183) / 7; item(out, "peg3", pegDraw, [fp[0] - 0.2 + 0.5 * u, fp[1] + 2.4 - 1.5 * u, fp[2] + 0.3], 0.55, 0.6 * u, 256); }
      if (F >= 190 && F < 205) sparkle(out, [fp[0] - 0.1, fp[1] + 0.5, fp[2] + 0.3], F, 190, 1.0, 1.4);
      break;
    }
    case 4: { // the cutaway: three toilets flush (@209, @225, @240), the flow races down the pipes and pours into the river (bloop @233, @246, @257)
      const FL = [EV.FLUSH1, EV.FLUSH2, 240], AR = [EV.DRAIN, EV.BLOOP2, EV.POUR];
      SPOT.CUT_X.forEach((cx, i) => {
        const fl = FL[i];
        if (F >= fl && F < fl + 22) { const ph = q(((F - fl) / 22), 12); fxc(out, `flush${ph}`, 400, 400, (p) => fxSwirl(p, ph), [cx + 0.4, 4.95, -2.0], 0.9, 0.9, { flat: true }); }
        // the chain handle: a gold ball pulled down by the pen (shown as a puff of motion): sparkle
        if (F >= fl - 5 && F < fl) sparkle(out, [cx + 0.62, 5.4, -2.5], F, fl - 5, 0.7, 1.4);
        const path = cutPath(i), segs: number[] = []; let L = 0;
        for (let k = 1; k < path.length; k++) { const d = Math.hypot(path[k][0] - path[k - 1][0], path[k][1] - path[k - 1][1]); segs.push(d); L += d; }
        const v = L / (AR[i] - fl - 4);
        for (let k = 0; k < 3; k++) {
          const d = v * (F - fl - 4) - k * 1.7; if (d < 0 || d > L) continue;
          let a = d, si = 0; while (si < segs.length - 1 && a > segs[si]) { a -= segs[si]; si++; }
          const A = path[si], B = path[si + 1], u = a / segs[si];
          fxc(out, "gloop", 200, 200, gloopDraw, [A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, -1.5], 0.9, 0.9);
        }
      });
      const MX = 17.0;
      const pours = AR.filter((a) => F >= a);
      if (pours.length) { const ph = q(((F / 18) % 1), 8); fxc(out, `pour${ph}`, 240, 520, (p) => pourDraw(p, ph), [MX + 0.4, -2.5, -2.0], 1.5, 2.8); if (F >= EV.BLOOP2) fxc(out, `pourB${ph}`, 240, 520, (p) => pourDraw(p, q((ph + 0.4) % 1, 8)), [MX + 0.5, -2.2, -4.6], 1.3, 2.4); }
      AR.forEach((a) => { if (F >= a && F < a + 14) { const u = q((F - a) / 14, 14); fxc(out, `bloop${u}`, 400, 400, (p) => fxBubble(p, u), [MX + 0.6, -2.6, -1.4], 1.4 + 1.8 * u, 1.4 + 1.8 * u, { glow: 1.05 }); poof(out, [MX + 0.5, -2.4, -1.6], 2.6, F, a, 10); } });
      if (F >= EV.DRAIN) { for (let k = 0; k < 3; k++) wavy(out, [MX + 2 + 1.6 * k, -1.0, -6 + 1.5 * k], 1.8, F, k); const fk = q(((F / 40) % 1), 8); fxc(out, `fish4|${fk}`, 600, 600, (p) => fishDraw(p, { peg: true, wink: 0, sniff: 0, flick: fk }), [MX + 4.6, -2.7, -1.0], 2.4, 2.4); }
      break;
    }
    case 5: { // the blazing sun beats down @280-299; the thermometer shoots up and pops its bulb @299; barge captains fan themselves
      const pulse2 = q(((F / 60) % 1), 8);
      fxc(out, `sun5|${pulse2}`, 600, 600, (p) => fxSun(p, pulse2), [26, 36, -46], 26, 26, { glow: 1.7 });
      for (let k = 0; k < 4; k++) heat(out, cam, F, [[8 + 6 * k, 3 + 3 * k, 4 - 3 * k]], 14);
      BARGES.forEach(([x0, z, v, L], i) => { if (z > 36 || i > 3) return; const bx = bargeX(i, F, 5), dir = v > 0 ? 1 : -1;
        pl(out, cam, 320 + i, manTown(i + 3), "cap5" + i, [bx + dir * (-L / 2 + 4.6), 1.0, z], { expr: "pant", facing: dir as -1 | 1, armR: "wave", wave: pulse(F, i, 6), sweat: SW(F, i + 3) }, t, 1.25); });
      const TP: V3 = [SPOT.THERMO[0], 18.6, SPOT.THERMO[2] + 0.2];
      stampBurst(out, TP, F, EV.THERMO, 8, "#ff6a4a"); if (F >= 310 && F < 326) sparkle(out, [TP[0] + 1.2, TP[1] + 2.5, TP[2]], F, 310, 3.2, 1.6); if (F >= EV.THERMO && F < EV.THERMO + 16) sparkle(out, [TP[0], TP[1] + 1, TP[2]], F, EV.THERMO, 5, 1.5);
      break;
    }
    case 6: { // the river cauldron: bubbles, steam, flames, barge captains fanning
      const POT = SPOT.POT;
      for (let k = 0; k < 7; k++) { const per = 36 + 5 * k, u = ((((F - 316) - k * 9) % per) + per) % per / per; const g = q(u, 10), a = k * 1.9, rr = 0.6 + 2.7 * hh(k, 3);
        fxc(out, `cb${g}`, 400, 400, (p) => fxBubble(p, g), [POT[0] + Math.cos(a) * rr, 3.62 + 0.25 * g, POT[2] + Math.sin(a) * rr], 0.3 + 0.8 * g, 0.3 + 0.8 * g, { glow: 1.0 }); }
      for (let k = 0; k < 3; k++) steam(out, [POT[0] - 2 + 2 * k, 4.3, POT[2] + 0.5 * (k % 2)], 4.4, F + k * 9);
      for (let k = 0; k < 3; k++) wavy(out, [POT[0] - 3 + 3 * k, 5.2, POT[2] + 2.5], 3.2, F, k);
      for (let k = 0; k < 6; k++) { const ph = q(((F / 14 + k * 0.17) % 1), 8); fxc(out, `fl${ph}|${k % 3}`, 300, 400, (p) => fxFlame(p, ph, k % 3), [POT[0] - 3.4 + 1.4 * k, 1.0, POT[2] + 3.3 + 0.4 * (k % 2)], 1.9, 2.5, { glow: 1.3 }); }
      out.lights.push({ p: [POT[0], 1.6, POT[2] + 2], I: 30, col: "#ff8a30", d: 12 });
      for (let i = 0; i < 3; i++) { const [bx, by, bz] = potBarge(i, F); pl(out, cam, 340 + i, manTown(i + 1), "capp" + i, [bx, by + 0.18, bz], { expr: F > EV.COOK - 18 ? "pant" : "sick", armR: "wave", wave: pulse(F, i, 5), sweat: SW(F, i), facing: i % 2 ? 1 : -1 }, t, 0.34, false); }
      break;
    }
    case 7: { // up the riverbank: a stink cloud drifts across the terrace @426-458 and floats through the windows @465-473; an MP sniffs, goes green and runs off @473
      const FZ = SPOT.FACADE_Z, run = F >= EV.RUN4, u = clamp01((F - EV.RUN4) / 40);
      const sk = F >= EV.DRIFT4 + 20 ? (F >= EV.INSIDE4 ? 2 : 1) : 0, mx = 12.6 - (run ? 26 * u * u + 2 * u : 0);
      const ph = q(((F - EV.RUN4) / 7) % 1, 6);
      out.places.push(person(cam, W_(360, mpO(2, sk), "terraceMP" + sk), mx, TY + 0.14, -12.6, { side: false, mirror: false }, run ? { mode: "run", phase: ph, lift: 50, lean: 8, expr: "shock", facing: -1, armR: "pinch", peg: false, blink: lidAt(t, 360) } : { mode: "stand", expr: F < EV.DRIFT4 + 14 ? "smile" : F < EV.INSIDE4 - 6 ? "stern" : "sick", facing: 1, armR: F >= EV.INSIDE4 - 6 ? "pinch" : "hold", prop: F < EV.INSIDE4 - 6 ? "stick" : null, look: 0.4, blink: lidAt(t, 360), sweat: SW(F, 5) }, {}, 1.2));
      pl(out, cam, 361, bonnetLady(2), "terraceLady", [4.2, TY + 0.14, -12.0], { expr: F > EV.INSIDE4 ? "sick" : "smile", facing: 1, prop: "parasol", peg: F > EV.INSIDE4 }, t, 1.15);
      pl(out, cam, 362, mpO(5, 0), "terraceMP2", [18.5, TY + 0.14, -11.6], { expr: F > EV.INSIDE4 + 4 ? "pained" : "neutral", facing: -1, armR: F > EV.INSIDE4 ? "pinch" : undefined, peg: F > EV.INSIDE4 + 4 }, t, 1.2);
      const dr = glide((F - 410) / 48), inn = glide((F - 458) / 14);
      if (F >= 410) {
        cloud(out, [lerp(30, 14, dr) - 4 * inn, lerp(2.5, 6.4, dr) + 2 * inn, lerp(-5, -12, dr) - 2 * inn], lerp(7, 5, inn), F, 0, "d");
        cloud(out, [lerp(36, 18, dr) - 6 * inn, lerp(3.0, 7.6, dr) + 2 * inn, lerp(-4, -11, dr) - 2 * inn], lerp(6, 4, inn), F, 1, "d");
        cloud(out, [lerp(26, 9, dr) - 3 * inn, lerp(2, 5.4, dr) + 2 * inn, lerp(-6, -12, dr) - 2 * inn], lerp(6, 4, inn), F, 2, "d");
        for (let k = 0; k < 5; k++) wavy(out, [lerp(30, 12, dr) + 2.5 * k - 4 * inn, 4 + 2 * (k % 3) + 3 * dr, lerp(-1, -10, dr)], 2.4, F, k);
      }
      if (F >= 380) for (let k = 0; k < 5; k++) wavy(out, [2 + 6 * k, 1.2 + 1.5 * (k % 2), 4], 3.4, F + 5 * k, k);
      for (const [wx, k] of [[BAYS[1], 1], [BAYS[3], 3]] as [number, number][]) out.places.push(person(cam, W_(370 + k, mpO(k + 3, F > EV.INSIDE4 ? 2 : 0), "win7" + k + (F > EV.INSIDE4)), wx, 7.0, FZ + 0.5, { side: false, mirror: false }, { mode: "stand", expr: F > EV.INSIDE4 ? "pained" : "smile_closed", facing: k % 2 ? 1 : -1, armR: F > EV.INSIDE4 ? "pinch" : undefined, peg: F > EV.INSIDE4, blink: lidAt(t, 370 + k) }, {}, 1.9));
      break;
    }
    case 8: { // chamber window: two MPs dunk huge velvet curtains in buckets of glowing green chemical @515-552, hang them @563-577; CUT @600 a green finger tickles a nose
      const WZ = [SPOT.WINDOW_Z[1], SPOT.WINDOW_Z[0]];
      if (F < EV.CUT5) {
        WZ.forEach((wz, i) => {
          const d = i * 5, dun = glide((F - EV.DUNK5 - d) / 14), lift = glide((F - 552 - d) / 10), hang = F >= EV.HANG5 - 2 + i * 3;
          const soak = clamp01((F - EV.DUNK5 - d - 4) / 32), ty = lerp(2.9, 1.5, dun) + 1.2 * lift;
          const mx = -6.4, mz = wz + 0.5;
          pl(out, cam, 380 + i, mpO(i + 1, 0), "mp8" + i, [mx, 0, mz], { expr: F < EV.DUNK5 - 2 ? "proud" : F < 552 + d ? "grin" : (F < EV.HANG5 ? "grin" : "laugh"), facing: -1, armR: hang ? "up" : "out", armL: hang ? "raise" : "out", lean: -8 * dun, peg: true, headTilt: 3 * Math.sin(F * 0.12 + i) }, t, 1.5);
          if (!hang) { const sk = q(soak, 8), dr = F >= 552 + d ? q(((F / 8) % 1), 4) : 0; item(out, `curt${sk}|${dr}`, (p) => curtainDraw(p, { soak: sk, drip: dr }), [-8.1, ty, wz - 0.1], 2.6, 0, 400); }
          if (F >= EV.DUNK5 + d && F < 560) for (let k = 0; k < 2; k++) { const u = q((((F + k * 7) % 16) / 16), 8); fxc(out, `bk${u}`, 400, 400, (p) => fxBubble(p, u), [-8.2 + 0.3 * (k - 0.5), 1.1 + 0.4 * u, wz + 0.2], 0.3 + 0.5 * u, 0.3 + 0.5 * u, { glow: 1.2 }); }
          if (hang && F < EV.HANGEND5 + 18) sparkle(out, [SPOT.CURT_X + 0.6, 4.5, wz], F, EV.HANG5 - 2 + i * 3, 3.4, 1.4);
        });
        out.lights.push({ p: [-8.2, 1.4, WZ[0]], I: 14, col: "#7aff3a", d: 8 }, { p: [-8.2, 1.4, WZ[1]], I: 14, col: "#7aff3a", d: 8 });
        if (F >= 584) for (let k = 0; k < 4; k++) wavy(out, [-9.6, 1.5 + 2.2 * (k % 2), WZ[0] + 1.6 * k - 2.0], 1.8, F, k);
      } else {
        const hx = -9.1, hz = SPOT.WINDOW_Z[1] - 0.5, fu = clamp01((F - EV.FINGER5) / 8), hat = clamp01((F - EV.HAT5 + 2) / 10);
        pl(out, cam, 390, mpO(3, 1), "mp9", [hx, 0, hz], { expr: F < EV.FINGER5 - 2 ? "proud" : F < EV.HAT5 - 2 ? "nervous" : "shock", facing: -1, armR: F < EV.FINGER5 ? "hip" : undefined, peg: true, hatLift: 1.4 * Math.sin(hat * Math.PI) * (hat > 0 && hat < 1 ? 1 : 0), hatTilt: 0.5 * hat * (1 - hat), lean: F >= EV.HAT5 ? -6 : 0 }, t, 1.35);
        if (fu > 0) { const g = q(fu, 8), phs = q(((F / 12) % 1), 6); fxc(out, `fng${g}|${phs}`, 300, 500, (p) => fingerDraw(p, g, phs), [-9.68, 2.3, -7.07], 1.0, 1.7, { rot: -1.57 }); }
        if (F >= EV.HAT5 - 1 && F < EV.HAT5 + 12) stampBurst(out, [hx + 0.2, 2.9, hz + 0.3], F, EV.HAT5 - 1, 1.2, "#9ad648");
        if (F >= EV.HAT5 - 2 && F < EV.HAT5 + 30) { const u = (F - EV.HAT5 + 2) / 30; item(out, "hat8", topHatDraw, [hx + 0.6 * u, 3.0 + 3.4 * Math.sin(u * 3.1) , hz + 0.2], 0.9, 6 * u, 256); }
        for (let k = 0; k < 2; k++) wavy(out, [hx + 0.4, 3.4 + 0.5 * k, hz + 0.5 * k], 1.3, F, k);
      }
      mpSeats(out, cam, t, F, { sides: [1], tiers: 2, js: 5, exprOf: (i) => (F > EV.CUT5 + 8 ? "stern" : "smile_closed"), peg: true, green: 1, zOf: (j) => -11 + 2.2 * j, scale: 1.2 });
      break;
    }
    case 9: { // Disraeli: the Styx thought bubble @694, the ferryman, the monsters, the MPs gasp
      const D: V3 = [0.6, 0, -5.0];
      const talkE: Expr = F >= 655 && F < 770 && Math.floor(F / 4) % 3 !== 2 ? "speak" : "stern";
      pl(out, cam, 400, DISRAELI, "disraeli", D, { expr: F >= EV.GASP6 - 2 ? "yell" : talkE, facing: 1, armR: F >= EV.GASP6 - 2 ? "up" : F >= 673 ? "out" : "hip", armL: F >= EV.MON6 ? "up" : "hip", lean: F >= EV.MON6 ? -6 : 0, headTilt: 4 * Math.sin(f * 0.12), look: 0.5 }, t, 1.45);
      const op = clamp01((F - EV.STYX6) / 14), boat = clamp01((F - EV.STYX6) / 70), m1 = clamp01((F - EV.MON6) / 14), m2 = clamp01((F - EV.MON6B) / 14), m3 = clamp01((F - 758) / 14), ph = q(((F / 40) % 1), 8);
      if (F >= EV.STYX6 - 2) { const key = `styx|${q(op, 12)}|${q(boat, 14)}|${q(m1, 8)}|${q(m2, 8)}|${q(m3, 8)}|${ph}`; fxc(out, key, 700, 640, (p) => styxBubble(p, { open: q(op, 12), boat: q(boat, 14), m1: q(m1, 8), m2: q(m2, 8), m3: q(m3, 8), ph }), [D[0] + 0.5, 5.7, D[2] - 0.6], 5.4, 4.9); out.lights.push({ p: [D[0] + 1, 5.4, D[2] + 1], I: 10, col: "#9ad0ff", d: 8 }); }
      const gasp = F >= EV.GASP6 - 2;
      if (F >= 705 && F < 722) sparkle(out, [D[0] + 2.0 + 0.5 * glide((F - EV.STYX6) / 70), 5.0, D[2] + 0.5], F, 705, 1.2, 1.6);
      mpSeats(out, cam, t, F, { tiers: 3, js: 7, exprOf: (i, j) => (gasp ? "jawdrop" : F >= EV.MON6 ? "shock" : "stern"), peg: true, green: 1, extra: (i) => ({ armR: gasp ? "pinch" : i % 4 === 0 ? "pinch" : undefined }) });
      for (let k = 0; k < 4; k++) wavy(out, [-5 + 3.3 * k, 3.6, -9 - 2 * (k % 2)], 3.4, F, k);
      break;
    }
    case 10: { // the ward: the calendar flips back @798-815; the long ward @840; the doctor shakes his head @853; a hearse passes; the weak crowd waves @888
      if (F < EV.WARD7) {
        const k = F >= EV.CAL7 - 2 ? ((F - EV.CAL7 + 2) / 6) : 0, flip = k > 0 && k < 3 ? q(k % 1, 6) : 0, n = Math.floor(k);
        item(out, `cal${n}|${flip}`, (p) => calendarDraw(p, { k: flip, n }), [0, 3.4, -25.4], 4.6, 0, 512);
        pl(out, cam, 405, sick(1), "ward0", [3.2, 0, -21], { expr: "sick", facing: -1, prop: "thermo" }, t, 1.2);
      } else {
        SPOT.WARD_BED_Z.forEach((bz, bi) => { for (const sd of [-1, 1]) {
          const i = 410 + bi * 2 + (sd > 0 ? 1 : 0), x = sd * 4.9, shake = F >= EV.SHAKE7;
          sit(out, cam, i, sick(i), "wsick" + i, [x, 0.95, bz], { expr: (["sick", "pained", "nervous", "sick"] as Expr[])[i % 4], facing: -sd as -1 | 1, armR: "raise", prop: i % 3 === 0 ? "thermo" : null, headTilt: 3 * Math.sin(f * 0.15 + i), sweat: SW(F, i), look: 0.3 * Math.sin(i) }, t, 1.12);
          void shake; } });
        const dx = 1.3, dsh = F >= EV.SHAKE7 - 2 ? 10 * Math.sin((F - EV.SHAKE7) * 0.9) * Math.exp(-(F - EV.SHAKE7) / 24) : 0;
        pl(out, cam, 440, DOCTOR, "doc", [dx, 0, -6.2], { expr: F < EV.SHAKE7 - 2 ? "stern" : "nervous", prop: "chart", armR: "hold", headTilt: dsh, facing: -1, look: 0.4 }, t, 1.15);
        item(out, "dbag", (p) => { p.poly([[100, 280], [500, 280], [520, 440], [80, 440]], "#3a2a26", 16); p.stroke([[220, 280], [260, 200], [340, 200], [380, 280]], 22, "#5a463c"); }, [dx + 0.9, 0.3, -6.9], 0.45, 0, 256);
        if (F >= EV.CART7 - 6 && F < EV.CART7 + 52) { const u = (F - EV.CART7 + 6) / 58, ph = q(((F / 12) % 1), 6); fxc(out, `hearse${ph}`, 700, 420, (p) => hearseDraw(p, ph), [-9.6, 1.5, lerp(-1.5, -26, u)], 4.2, 2.5, { }); }
        if (F >= EV.WAVE7 - 18) {
          for (let k = 0; k < 8; k++) {
            const zt = -6.5 - 0.9 * (k % 3) - 0.5 * Math.floor(k / 3), xt = 0.2 + 0.9 * (k % 4) + 0.25 * (k % 2), wk2 = F < EV.WAVE7 - 2, zz = wk2 ? zt - (EV.WAVE7 - 2 - F) * 0.28 : zt;
            const o = sick(20 + k), ph2 = q(((-zz * 0.9) % 1 + 1) % 1, 12);
            if (wk2 && zz < -13) continue;
            out.places.push(person(cam, W_(450 + k, o, "wcrowd" + k), xt, 0, zz, { side: false, mirror: false }, wk2 ? { mode: "stroll", phase: ph2, lift: 36, expr: "sick", facing: 1, blink: lidAt(t, 450 + k) } : { mode: "stand", expr: (["sick", "pained", "relief"] as Expr[])[k % 3], facing: k % 2 ? 1 : -1, armR: "wave", wave: pulse(F * 0.5, k, 14), prop: k % 3 === 0 ? "thermo" : null, blink: lidAt(t, 450 + k), look: 0.3 * Math.sin(k) }, {}, 1.12));
            blob(out, xt, 0, zz, 1.12);
          }
        }
      }
      out.lights.push({ p: [0, 5.4, -8], I: 18, col: "#ffe6c0", d: 18 });
      break;
    }
    case 11: { // the lounging MPs sprint (stampede @954-1010); the calendar riffles + the bill is stamped; the coin bags crash; a hand points to the river
      if (F < EV.CALRIF8 - 2) {
        const lunge = F >= EV.LEAP8, leapT = (k: number) => F - EV.LEAP8 - (k % 4) * 3;
        for (const side of [-1, 1]) for (let k = 0; k < 3; k++) for (let j = 0; j < 6; j++) {
          const i = BCOL(side, k, j), z = -12.6 + 1.5 * j, base = seatP(side, k, z), lt = leapT(i);
          const o = mpO(i, 0), sleepy = F < EV.WHIFF8;
          if (!lunge || lt < 0) {
            const yawn = F >= 925 && F < 945 && i % 5 === 0, read = i % 7 === 3, whiff = F >= EV.WHIFF8 - 2;
            sit(out, cam, i, o, "mpl" + i, base, { expr: whiff ? "shock" : yawn ? "jawdrop" : sleepy ? (i % 3 ? "relief" : "smile_closed") : "nervous", facing: -side as -1 | 1, armR: yawn ? "up" : read ? "hold" : undefined, armL: yawn ? "up" : undefined, lean: -5, headTilt: 5 * Math.sin(F * 0.05 + i), look: -side * 0.3, peg: F >= EV.WHIFF8 + 2 + (i % 3), blink: undefined }, t, 1.12);
            if (read && F < EV.WHIFF8) item(out, "paper", paperDraw, [base[0] - side * 0.1, base[1] + 0.9, base[2] + 0.1], 0.9, 0.05 * side, 256);
          } else {
            const u = clamp01(lt / 18), run = lt >= 13 ? (lt - 13) : 0, x1 = lerp(base[0], 2.8, glide(lt / 14)), zz = base[2] + 0.42 * Math.max(0, lt - 13);
            const y = base[1] * (1 - glide(lt / 12)) + 1.4 * Math.sin(Math.PI * clamp01(lt / 14)) * (lt < 14 ? 1 : 0);
            const ph = q((lt / 8) % 1, 6);
            if (zz > 12) continue;
            out.places.push(person(cam, W_(i, o, "mpr" + i), x1, y, zz, { side: false, mirror: false }, { mode: "run", phase: ph, lift: 50, lean: 10, expr: "shock", facing: side > 0 ? 1 : -1, armR: "pinch", peg: true, blink: lidAt(t, i) }, {}, 1.12));
            if (lt === 14 || lt === 22) puff(out, [x1, 0.3, zz], 0, 1.4, 0.5, F + i, "#d8c8a0");
            void u; void run;
          }
        }
        if (F >= EV.LEAP8) for (let k = 0; k < 8; k++) { const u = (F - EV.LEAP8 - k * 2) / 40; if (u < 0 || u > 1) continue; item(out, "flyhat" + k, topHatDraw, [1.5 + 5 * hh(k, 1), 1.6 + 5 * Math.sin(u * 3.0), -11 + 6 * hh(k, 2) + 3 * u], 0.8, 8 * u * (k % 2 ? 1 : -1), 256); }
        if (F >= EV.WHIFF8 - 6) { cloud(out, [-8 + 1.2 * (F - EV.WHIFF8 + 6) * 0.35, 3.4, -4 - 2 * smooth((F - EV.WHIFF8) / 20)], 2.4 + 0.1 * (F - EV.WHIFF8 + 6), F, 1, "w"); for (let k = 0; k < 3; k++) wavy(out, [-6 + 1.4 * k, 3.0, -5], 2.4, F, k); }
      } else if (F < EV.BAGS8) {
        const flip = F < 1012, k = ((F - EV.CALRIF8) / 3), flp = q(k % 1, 6), n = Math.floor(k), bx = 0.0;
        if (flip) item(out, `calR${n % 5}|${flp}`, (p) => calendarDraw(p, { k: flp, n }), [bx - 0.8, 2.3, -8.8], 1.7, 0, 400);
        const sd = clamp01((F - EV.STAMP8 + 7) / 7), hit = F >= EV.STAMP8, sy = lerp(3.6, 1.35, glide(sd)) + (hit ? 0.1 * Math.max(0, 1 - (F - EV.STAMP8) / 4) : 0);
        fxc(out, `bill|${hit ? 1 : 0}`, 700, 520, (p) => billDraw(p, { stamp: hit ? 1 : 0 }), [0, 0.97, -7.6], 2.6, 1.9, { flat: true });
        if (F >= EV.STAMP8 - 8 && F < EV.STAMP8 + 60) item(out, "stamp", stampDraw, [0.2, sy + 0.7, -7.4], 1.25, 0, 400);
        stampBurst(out, [0, 1.3, -7.4], F, EV.STAMP8, 3.4, "#fff3b0"); if (F >= EV.STAMP8 && F < EV.STAMP8 + 16) puff(out, [0, 1.0, -7.4], (F - EV.STAMP8) / 30, 2.4, 0.6, 3, "#e8e0d0");
      } else if (F < EV.POINT8) {
        const landings: [number, number, number, number][] = [[-1.7, 0.5, -3.2, 1043], [-0.55, 0.5, -3.4, 1046], [0.6, 0.5, -3.1, 1048], [1.75, 0.5, -3.5, 1050], [-1.1, 1.4, -3.3, 1052], [0.05, 1.4, -3.2, 1054], [1.2, 1.4, -3.4, 1056], [-0.5, 2.3, -3.3, 1058], [0.6, 2.3, -3.3, 1059], [0.05, 3.2, -3.3, EV.CRASH8]];
        landings.forEach(([x, y, z, lf], k) => { const fall = (lf - F) / 10; if (F < lf - 10) return; const yy = fall > 0 ? y + 9 * fall * fall : y; const a = q(0.3 * Math.sin(k * 2.1), 20); item(out, `bag${k % 2}`, (p) => sackDraw(p, { tone: k % 2 }), [x, yy + 0.5, z], 1.7 * (k === 9 ? 1.25 : 1), a, 400); });
        if (F >= EV.CRASH8 && F < EV.CRASH8 + 18) { puff(out, [0, 0.5, -3.0], (F - EV.CRASH8) / 30, 5, 0.6, 1, "#d8c8a0"); for (let k = 0; k < 5; k++) { const ph = q((((F / 6) + k * 0.2) % 1), 8); fxc(out, `coin${ph}`, 300, 300, (p) => fxCoin(p, ph), [-1.5 + 0.8 * k, 3.4 + 1.5 * Math.sin((F - EV.CRASH8) * 0.3 + k), -2.8], 0.7, 0.7, { glow: 1.2 }); } }
        if (F >= EV.CRASH8 && F < EV.CRASH8 + 40) for (let k = 0; k < 4; k++) puff(out, [-2.2 + 1.5 * k, 0.4, -2.6], (F - EV.CRASH8) / 30 + 0.05 * k, 2.6, 0.9, k, "#e0cfa8");
      } else {
        pl(out, cam, 480, mpO(9, 0), "mpoint", [-8.6, 2.62, -3.4], { expr: F < EV.POINT8 + 10 ? "proud" : "grin", facing: 1, armR: "up", peg: false, lean: 4 }, t, 1.3);
        for (let k = 0; k < 3; k++) { const z = -7.5 - 2.2 * k; sit(out, cam, 490 + k, mpO(k + 2, 0), "mpc" + k, [-8.6, 2.62, z], { expr: "smile", facing: 1, armR: "up", peg: false }, t, 1.12); }
        if (F >= EV.POINT8 && F < EV.POINT8 + 16) sparkle(out, [-10.4, 5.9, -9], F, EV.POINT8, 4, 1.4);
      }
      out.lights.push({ p: [0, 8, -5], I: 22, col: "#ffe6b0", d: 24 });
      break;
    }
    case 12: { // the treasury: the treasurer beams, hugging sacks and waving a cheque; the map unrolls over his face @1195
      const Tz = -5.8, cheque = F >= EV.CHEQUE9 - 3;
      pl(out, cam, 500, TREASURER, "treas", [0, 0, Tz], { expr: F < EV.TREAS9 - 2 ? "neutral" : F < EV.MAP9 ? "laugh" : "shock", facing: 1, armR: cheque ? "wave" : "hold", wave: cheque ? pulse(F, 3, 8) : undefined, armL: "hold", lean: 2, look: 0.2 }, t, 1.2);
      item(out, "tsack", (p) => sackDraw(p, {}), [-0.4, 1.0, Tz + 0.4], 1.4, 0.0, 400);
      if (cheque) item(out, "cheque", chequeDraw, [0.95, 2.0 + 0.1 * Math.sin(F * 0.5), Tz + 0.3], 1.4, 0.3 * Math.sin(F * 0.5), 400);
      if (F >= EV.TREAS9 && F < EV.TREAS9 + 16) sparkle(out, [0.9, 2.2, Tz + 0.2], F, EV.TREAS9, 2, 1.4);
      if (F >= 1160 && F < 1180) sparkle(out, [1.3, 2.5, Tz + 0.3], F, 1160, 2.4, 1.7);
      for (let k = 0; k < 4; k++) { const ph = q((((F / 10) + k * 0.25) % 1), 8); fxc(out, `tcoin${ph}`, 300, 300, (p) => fxCoin(p, ph), [-1.8 + 1.2 * k, 2.8 + 0.2 * Math.sin(F * 0.2 + k), Tz - 0.4], 0.45, 0.45, { glow: 1.2 }); }
      out.lights.push({ p: [0, 5, -3], I: 20, col: "#ffe6b0", d: 20 });
      break;
    }
    case 13: { // the cross-section: a busy street on top; below, a blank dark void and a tiny worker with a pickaxe peering in; a gulp @1253
      const gulp = F >= EV.GULP9 - 2, peer = glide((F - EV.PEER9) / 20);
      for (let k = 0; k < 7; k++) {
        const x = -14 + 4.4 * k + 1.2 * Math.sin(f * 0.03 + k) + ((F - 1216) * 0.05 * (k % 2 ? -1 : 1)), o = k % 3 === 0 ? bonnetLady(k) : manTown(k + 1);
        out.places.push(person(cam, W_(520 + k, o, "xs" + k), x, 0.3, -1.6 - 0.6 * (k % 3), { side: false, mirror: false }, { mode: "stroll", phase: q(((x * 0.7) % 1 + 1) % 1, 12), lift: 36, expr: "smile", facing: k % 2 ? -1 : 1, prop: k % 3 === 0 ? "parasol" : null, blink: lidAt(t, 520 + k) }, {}, 1.35));
        blob(out, x, 0.3, -1.6 - 0.6 * (k % 3), 1.35);
      }
      const hp: V3 = [-5.4, -7.4, 0.9];
      pl(out, cam, 530, NAVVY(2), "xsworker", hp, { expr: gulp ? "gulp" : F >= EV.PEER9 ? "nervous" : "neutral", facing: 1, armR: "pull", prop: "candle", lean: 6 * peer, look: 0.5, gaze: 0.1, sweat: SW(F, 9), shrug: gulp ? 0.5 : 0 }, t, 1.7);
      item(out, "pick", pickDraw, [hp[0] - 0.9, hp[1] + 1.2, hp[2] + 0.1], 2.0, 0.15, 256);
      out.lights.push({ p: [hp[0] + 1.2, hp[1] + 2.2, hp[2] + 1.6], I: 26, col: "#ffc060", d: 18 });
      if (F >= EV.PEER9 - 4) { fxc(out, `lant${q((F / 20) % 1, 6)}`, 300, 300, (p) => fxSparkle(p, q(((F / 20) % 1), 6), "#ffe9a0"), [hp[0] + 1.3, hp[1] + 2.0, hp[2] + 1.2], 1.2, 1.2, { glow: 1.6 }); }
      if (gulp) sparkle(out, [hp[0] + 0.2, hp[1] + 3.6, hp[2] + 0.5], F, EV.GULP9, 1.6, 1.3);
      break;
    }
    case 14: { // Bazalgette strides in @1284, unrolls the drawing @1306-1348, chin up
      const w = glide((F - EV.STRIDE10 + 4) / 26), bx = lerp(-4.6, -0.6, w), moving = F < EV.UNROLL10 - 6, ph = q(((bx * 0.8) % 1 + 1) % 1, 12);
      const o = BAZALGETTE;
      if (F >= EV.STRIDE10 - 6) out.places.push(person(cam, W_(540, o, "baz"), bx, 0, -4.7, { side: false, mirror: false }, moving ? { mode: "stroll", phase: ph, lift: 36, expr: "stern", facing: 1, prop: "blueprint", blink: lidAt(t, 540) } : { mode: "stand", expr: F >= EV.DRAW10 - 2 ? "proud" : "stern", facing: 1, armR: F >= 1330 ? "hold" : "out", armL: "out", prop: F >= 1330 ? "watch" : null, gaze: F >= EV.DRAW10 - 2 ? -0.6 : 0, lean: 3, blink: lidAt(t, 540) }, {}, 1.2));
      if (F >= EV.STRIDE10 - 6) blob(out, bx, 0, -4.7, 1.2);
      if (F >= EV.UNROLL10 && F < EV.UNROLL10 + 16) sparkle(out, [-0.5, 1.4, -2.0], F, EV.UNROLL10, 1.6, 1.4);
      if (F >= EV.DRAW10 - 2 && F < EV.DRAW10 + 18) sparkle(out, [bx + 0.9, 2.6, -4.2], F, EV.DRAW10 - 2, 1.4, 1.5);
      out.lights.push({ p: [-2.2, 1.9, -3.0], I: 12, col: "#ffd890", d: 10 }, { p: [0, 3.6, -1.5], I: 10, col: "#ffe6c0", d: 10 });
      break;
    }
    case 15: { // the sewer: navvies on the walkways, the brown stream carries the flow past the camera
      const spec: [number, number, number][] = [[3.4, 5.6, 0], [-3.4, 2.8, 1], [3.4, -2, 2], [-3.4, -6, 3], [3.4, -11, 4], [-3.4, -16, 5], [3.4, -22, 6], [-3.4, -29, 7], [3.4, -37, 8], [-3.4, -45, 9]];
      spec.forEach(([x, z, k]) => { const sw = Math.sin(f * 0.3 + k * 1.3); pl(out, cam, 560 + k, NAVVY(k), "nv" + k, [x, 1.1, z], { expr: sw > 0.3 ? "pained" : "grin", armR: "hold", prop: "shovel", lean: 6 + 5 * sw, facing: x > 0 ? -1 : 1, sweat: SW(F, k), look: 0.3 }, t, 1.12); });
      for (let k = 0; k < 6; k++) { const z = 14 - ((F * 0.25 + k * 12) % 60), x = -1.3 + 2.6 * hh(k, 2); if (z < 12 && z > -50) fxc(out, "gloop", 200, 200, gloopDraw, [x, 0.4, z], 0.7, 0.7); }
      pl(out, cam, 580, NAVVY(6), "nvh", [2.7, 1.1, 5.0], { expr: "grin", armR: "hold", prop: "shovel", lean: 8, facing: -1, sweat: SW(F, 3), look: 0.3 }, t, 1.2);
      for (let k = 0; k < 4; k++) out.lights.push({ p: [(k % 2 ? 1 : -1) * 3.9, 3.7, 6 - 11 * k], I: 14, col: "#ffcf80", d: 14 });
      break;
    }
    case 16: { // the pumping station: the beam rocks, steam puffs, two engineers look up
      const P0 = SPOT.BEAM;
      steam(out, [-5.4, 5.6, P0[2] + 1.0], 5, F); steam(out, [5.0, 1.5, P0[2] + 1.6], 4, F + 7); steam(out, [-3, 1.2, P0[2] + 2.8], 4.4, F + 13);
      pl(out, cam, 570, NAVVY(1), "eng1", [-3.2, 0, -3.4], { expr: "awe", facing: 1, gaze: -0.8, armR: "point", look: 0.4 }, t, 1.2);
      pl(out, cam, 571, NAVVY(4), "eng2", [3.4, 0, -2.6], { expr: "grin", facing: -1, gaze: -0.6, armR: "hold", prop: "bucket", look: -0.3 }, t, 1.2);
      out.lights.push({ p: [0, 8, -4], I: 24, col: "#ffe0b0", d: 24 }, { p: [-6, 4, -6], I: 12, col: "#ffa850", d: 12 });
      break;
    }
    case 17: { // the green edge of London: smoke from the works' chimney, the outfall flowing into the clear estuary
      for (let k = 0; k < 6; k++) { const u = (F - 1487 + k * 9) % 54, s2 = u / 54; bigCloud(out, [6 + 3 * s2, 30.5 + 8 * s2, -26], 3.5 + 4 * s2, F, F - u, 1.8, k, "#eceae6", 1.5, [1.5, 0, 0]); }
      for (let k = 0; k < 5; k++) { const ph = q((((F / 24) + k * 0.2) % 1), 10); fxc(out, `glintc${ph}`, 200, 200, (p) => glintDraw(p, ph), [60 + 20 * k, 1.6, -12 - 14 * k], 4, 4, { glow: 1.4 }); }
      break;
    }
    case 18: { // the clean sunny Thames: MPs take tea and breathe deeply @1554; one tips his hat to the camera @1568
      const tables = [2, 8, 14, 20, 26];
      tables.slice(0, 3).forEach((tx, k) => { for (const side of [-1, 1]) {
        const i = 600 + k * 2 + (side > 0 ? 1 : 0), x = tx + side * 0.95, breathe = F >= EV.BREATH11 - 2, tip = i === 603 && F >= EV.TIP11 - 3;
        sit(out, cam, i, mpO(i % 9, 0), "tea" + i, [x, TY + 0.14 + 0.56, -11.6 + (side > 0 ? 0.1 : 0)], { expr: tip ? "grin" : breathe ? "relief_open" : "smile", facing: tip ? 1 : -side as -1 | 1, armR: tip ? "salute" : breathe ? "out" : "drink", armL: breathe && !tip ? "up" : undefined, headTilt: breathe ? -6 : 2 * Math.sin(f * 0.1 + i), gaze: breathe ? -0.5 : 0, hatLift: tip ? 0.6 * Math.sin(clamp01((F - EV.TIP11 + 3) / 14) * Math.PI) : 0, look: tip ? 0 : 0.2 }, t, 1.3);
        if (breathe && F < EV.BREATH11 + 24 && side > 0) { const u = q((F - EV.BREATH11 + 2) / 24, 10); fxc(out, `breath${u}`, 400, 300, (p) => breathDraw(p, u), [x - 0.7, TY + 2.6, -11.2], 1.8, 1.3, { soft: true }); }
      } });
      for (let k = 0; k < 24; k++) { const ph = q((((F / 26) + k * 0.13) % 1), 10); fxc(out, `gl18${k % 4}|${ph}`, 200, 200, (p) => glintDraw(p, ph), [-10 + 4.4 * k + 3 * hh(k, 1), 0.2, 8 + 70 * hh(k, 2)], 2.2, 2.2, { glow: 1.6 }); }
      if (F >= 1583 && F < 1600) sparkle(out, [8.0, TY + 1.9, -11.2], F, 1583, 1.1, 1.6);
      pl(out, cam, 620, bonnetLady(4), "lady18", [14.4, TY + 0.14, -11.0], { expr: "smile", facing: -1, prop: "parasol" }, t, 1.15);
      break;
    }
    case 19: { // the fish in the tiny top hat swims up, unpegs its fin @1601, sniffs and winks @1610
      const rise = glide((F - EV.FISH11) / 10), fy = lerp(-0.7, 0.72, rise), unp = F >= EV.UNPEG11, sniff = clamp01((F - EV.UNPEG11 - 1) / 8), wink = F >= EV.WINK11 - 1 ? 1 : 0;
      const fk = q(((F / 36) % 1), 8), sn = q(sniff, 8);
      fxc(out, `fish19|${unp}|${sn}|${wink}|${fk}`, 600, 600, (p) => fishDraw(p, { peg: !unp, wink, sniff: sn, flick: fk, smile: wink ? 1 : 0.4 }), [7.2, fy, 4.0], 1.9, 1.9);
      if (F >= EV.UNPEG11 && F < EV.UNPEG11 + 24) { const u = (F - EV.UNPEG11) / 24; item(out, "peg19", pegDraw, [6.9 - 0.6 * u, 0.55 + 1.6 * Math.sin(u * 2.8), 4.2], 0.3, 7 * u, 256); }
      if (F >= EV.WINK11 - 1 && F < EV.WINK11 + 16) sparkle(out, [7.9, 1.0, 4.2], F, EV.WINK11 - 1, 0.9, 1.6);
      for (let k = 0; k < 10; k++) { const ph = q((((F / 22) + k * 0.17) % 1), 10); fxc(out, `gl19${k % 3}|${ph}`, 200, 200, (p) => glintDraw(p, ph), [4.5 + 0.7 * k, 0.12, 5 - 3 * hh(k, 3) - 3], 0.5, 0.5, { glow: 1.7 }); }
      break;
    }
    default: break;
  }
  return out;
};
