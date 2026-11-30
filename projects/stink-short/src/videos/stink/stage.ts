// Per-segment staging of "The Great Stink": every character card and effect card of segment `id` at time t (a pure function of
// id + t). Cast: the MPs (top hats, frock coats, whiskers, clothes pegs), Disraeli, Bazalgette, navvies, the doctor, the sick,
// townsfolk, the treasurer, the fish in a top hat. No words, no digits. CONTRACT with world.ts: stage(id, t, cam) -> { places, fx, lights }.
import * as THREE from "three";
import { Outfit, Expr, FrontOpts, fxStink, fxSun, fxBurst, fxSparkle, fxFlame, fxBubble, fxSwirl, fxMud, fxCoin, fxSteam } from "./toon";
import { townsfolk } from "./toon";
import {
  Stage, CamInfo, person, blob, stand, lidAt, q, hh, W_, Who, puff, sparkle, poof, stink, steam, fxc, item, bigCloud, setLight, findSun, SUNV, SHOTS, EV, clamp01,
} from "./cast";
import { V3, SPOT, smooth, glide, lerp, step } from "./story";
import { fxStinkCloud, fishDraw, styxBubble, calendarDraw, sackDraw, chequeDraw, billDraw, stampDraw, topHatDraw, fingerDraw, pourDraw, hearseDraw, breathDraw, glintDraw } from "./props";
import { BAYS } from "./sets";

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
export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [], lights: [] };
  const s = SHOTS[id - 1], f = t * 30, F = Math.round(f);
  setLight(s.light); findSun(cam, SUNV);
  void ([F5, hh, puff, sparkle, poof, steam, item, bigCloud, clamp01, glide, lerp, smooth, step, fxStink, fxSun, fxBurst, fxSparkle, fxFlame, fxBubble, fxSwirl, fxMud, fxCoin, fxSteam, fishDraw, styxBubble, calendarDraw, sackDraw, chequeDraw, billDraw, stampDraw, topHatDraw, fingerDraw, pourDraw, hearseDraw, breathDraw, glintDraw, EV, SPOT, NAVVY, DISRAELI, BAZALGETTE, DOCTOR, sick, bonnetLady, manTown, TREASURER, BAYS] as unknown[]);
  switch (id) {
    case 1: { // HOOK: the palace, the stink cloud rolls in @68-99, MPs at the windows pinch their noses with clothes pegs @99
      const FZ = SPOT.FACADE_Z, wins: [number, number][] = [[0, 0], [1, 1], [2, 2], [3, 3], [4, 4], [5, 5]];
      for (const [bi, k] of wins) {
        const x = BAYS[bi], at = 70 + k * 6, peg = F >= EV.PEG1 - 1 + (k % 3);
        const sick = F >= at ? (F >= EV.PEG1 - 2 ? 2 : 1) : 0;
        const ex: Expr = F < 60 ? (k % 2 ? "smile_closed" : "neutral") : F < EV.PEG1 - 4 + (k % 3) ? (k % 2 ? "nervous" : "sick") : "pained";
        out.places.push(person(cam, W_(40 + k, mpO(k, sick), "mpw" + k + "_" + sick), x + (k % 2 ? -0.2 : 0.25), 7.0, FZ + 0.5, { side: false, mirror: false },
          { mode: "stand", expr: ex, blink: lidAt(t, 40 + k), facing: k % 2 ? 1 : -1, armR: peg ? "pinch" : (F >= at ? "up" : undefined), peg, headTilt: 3 * Math.sin(f * 0.1 + k), sweat: SW(F, k) }, {}, 2.0));
      }
      // the stink cloud: rolls in from the right (68-99), then lingers
      const u = glide((F - 56) / 50);
      cloud(out, [34 - 26 * u, 3.4, FZ + 4], 30, F, 0, "h"); cloud(out, [-18 + 10 * u, 3.6, FZ + 8], 28, F, 1, "h"); cloud(out, [16 - 6 * u, 0.2, FZ + 24], 26, F, 2, "h"); cloud(out, [2 + 2 * u, 1.2, FZ + 12], 22, F, 3, "h");
      if (F >= 56) { wavy(out, [6, 6.5, FZ + 5], 6, F, 0); wavy(out, [14, 7, FZ + 5], 6, F, 1); wavy(out, [-3, 9, FZ + 5], 7, F, 2); wavy(out, [20, 7, FZ + 5], 6, F, 3); }
      break;
    }
    case 2: { // the debating chamber: every MP with a clothes peg on his nose; one rises and bangs the despatch box @118
      const bang = F >= EV.GAVEL1;
      for (const side of [-1, 1]) for (let k = 0; k < 3; k++) for (let j = 0; j < 7; j++) {
        const i = (side > 0 ? 0 : 50) + k * 7 + j, z = -12.6 + 1.55 * j, x = side * (3.2 + 1.25 * k + 0.55), y = 0.57 + 0.5 * k;
        if (z > 2.4 && k === 0) continue;
        const ex: Expr = F > EV.GAVEL1 - 1 ? (j % 2 ? "shock" : "pained") : (j % 2 ? "sick" : "pained");
        sit(out, cam, 60 + i, mpO(i, 1 + (i % 2)), "mps" + i, [x, y, z], { expr: ex, peg: true, facing: -side as -1 | 1, armR: i % 3 === 0 ? "pinch" : undefined, headTilt: 3 * Math.sin(f * 0.15 + i), look: -side * 0.3 }, t, 1.12);
      }
      const hp: V3 = [0.7, 0, -7.4];
      out.places.push(person(cam, W_(140, mpO(7, 2), "mphero"), hp[0], hp[1], hp[2], { side: false, mirror: false }, { mode: "stand", expr: bang ? "yell" : "stern", blink: lidAt(t, 140), facing: 1, peg: true, armR: bang ? "hold" : "raise", prop: "gavel", lean: bang ? 6 : -4 }, {}, 1.15));
      blob(out, hp[0], hp[1], hp[2], 1.15);
      if (bang) { const u = (F - EV.GAVEL1) / 14; if (u < 1.2) cloud(out, [1.55, 1.5 + 1.2 * u, -8.2], 0.8 + 3.2 * Math.min(1, u * 1.4), F, 5, "p"); }
      for (let k = 0; k < 4; k++) wavy(out, [-6 + 4 * k, 3.2, -9 - 2 * (k % 2)], 4.2, F, k);
      out.lights.push({ p: [0, 8, -4], I: 22, col: "#ffe6b0", d: 24 });
      break;
    }
    default: break;
  }
  return out;
};
