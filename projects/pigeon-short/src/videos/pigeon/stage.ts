// Per-shot staging of "Project Pigeon": every character card and effect card of shot `id` at time t (a pure function of id + t).
// Cast: B. F. Skinner (round glasses, bow tie, white lab coat), the pigeons (plump grey-blue, green-purple neck sheen, orange eyes,
// harness + tiny aviator goggles in the missile), army officers, a suited funding official, a Navy officer in whites, a 1950s engineer,
// a modern office worker and a smug coworker. Pigeons are NEVER harmed or in danger; flight shots show only the toy missile.
// No words, no digits. CONTRACT with world.ts: stage(id, t, cam) -> { places, fx, lights }.
import * as THREE from "three";
import { Outfit, FrontOpts, fxSparkle, fxPoof } from "./toon";
import { pigeonDraw, PigOpts, PIG_FEET, fxCash, fxCheque, fxSlip, fxPicture, fxSpeechPig, fxPigeonBox, fxGogglesHang, fxHarnessHang, fxDing, fxPellet, fxStamp, fxFolderCard } from "./pigeon";
import {
  Stage, CamInfo, blob, actor, lidAt, q, W_, Who, puff, sparkle, poof, fxc, item, setLight, findSun, SUNV, person, fkey, stars, trail,
  EV, FPS, clamp01, SHOTS,
} from "./cast";
import { V3, SPOT, smooth, glide, lerp, easeOut, lightAt, setOf, pelletAt, slide8, stampY, flightPos, flightAt } from "./story";

// ---------------- outfits ----------------
const SKINNER: Outfit = { jacket: "#f7f4ec", pants: "#4a4a58", boots: "#2a2220", hat: "hair", hairStyle: "side", hair: "#6a5a48", collar: "shirt", bowtie: "#c8372e", glasses: true,
  headType: "standard", build: "slim", buttons: "#c8c0b0", shortSleeve: false };
const army = (v: number): Outfit => ({ jacket: ["#6e7440", "#646a3a"][v], pants: ["#5a5e3a", "#50552f"][v], boots: "#2a2018", hat: "peaked", cap: ["#6e7440", "#646a3a"][v], band: "#3a3a20", peak: "#2a2418",
  collar: "tunic", samBrowne: "#6a3a22", buttons: "#e2b340", hair: "#3a2a20", moustache: v ? "#3a2a22" : undefined, headType: (["standard", "bean"] as const)[v], build: (["slim", "stout"] as const)[v] });
const FUNDER: Outfit = { jacket: "#34364a", pants: "#34364a", boots: "#1a1618", hat: "fedora", cap: "#5a4a3a", collar: "shirt", tie: "#8a2a2e", hair: "#3a2a20", headType: "standard", build: "stout", buttons: "none", moustache: "#3a2a20" };
const NAVY: Outfit = { jacket: "#f6f4ee", pants: "#f6f4ee", boots: "#1a1a1a", hat: "peaked", cap: "#f8f6f0", band: "#1a1a2a", peak: "#1a1a22", collar: "tunic", buttons: "#e2b340", hair: "#3a3a3e", headType: "standard", build: "adult", samBrowne: "#e2b340" };
const ENGINEER: Outfit = { jacket: "#f2f2f4", pants: "#3a3a44", boots: "#2a2a2e", hat: "hair", hairStyle: "crop", hair: "#3a2a20", collar: "shirt", tie: "#2a2a30", glasses: true, shortSleeve: true, headType: "standard", build: "slim", buttons: "none" };
const WORKER: Outfit = { jacket: "#f08a28", pants: "#3a4a6a", boots: "#e8e8e8", hat: "hair", hairStyle: "wild", hair: "#4a3a30", collar: "open", headType: "bean", build: "adult", buttons: "none", shortSleeve: false };
const COWORKER: Outfit = { jacket: "#2aa8a0", pants: "#2a2e3a", boots: "#2a2a2a", hat: "hair", hairStyle: "side", hair: "#2a2020", collar: "shirt", tie: "#f4f0e0", headType: "standard", build: "adult", buttons: "none", moustache: undefined };
const SKW = W_(1, SKINNER, "skin");

// ---------------- helpers ----------------
const tri = (F: number, a: number, b: number) => (F <= a || F >= b ? 0 : 1 - Math.abs(((F - a) / (b - a)) * 2 - 1));
const qq = (v: number, n = 10) => Math.round(v * n) / n;
/** a person with idle life + explicit per-frame options */
const A = (out: Stage, cam: CamInfo, i: number, o: Outfit, okey: string, p: V3, t: number, facing: -1 | 1, fo: FrontOpts = {}, scale = 1) =>
  actor(out, cam, i, o, okey, p, [], t, facing, (x) => ({ ...x, ...fo }), scale);
/** a seated person: p = the seat point (y = seat height) */
const sit = (out: Stage, cam: CamInfo, i: number, o: Outfit, okey: string, p: V3, fo: FrontOpts, t: number, scale = 1) => {
  out.places.push(person(cam, W_(i, o, okey), p[0], p[1] + 0.23 * scale, p[2], { side: false, mirror: false }, { mode: "sit", blink: lidAt(t, i), facing: 0, ...fo }, {}, scale));
  blob(out, p[0], p[1] - 0.05 * scale, p[2], scale * 1.1);
};
/** a pigeon card: base = the point under its feet, size = card size (m), poses are quantised so the canvas pool stays small */
const pig = (out: Stage, cam: CamInfo, t: number, i: number, o: PigOpts, base: V3, size: number, mirror = false, shadow = true) => {
  const lid = lidAt(t, 40 + i);
  const oo: PigOpts = { ...o, eye: o.eye ?? (lid > 0.5 ? "shut" : "open"), head: qq(o.head ?? 0), lunge: qq(o.lunge ?? 0), wing: qq(o.wing ?? 0), tilt: qq(o.tilt ?? 0, 20), puff: qq(o.puff ?? 0, 6), sigh: qq(o.sigh ?? 0, 6), feet: qq(o.feet ?? 0, 4), beak: qq(o.beak ?? 0, 4), look: qq(o.look ?? 0.3, 4) };
  const c = new THREE.Vector3(base[0], base[1] + size * 0.4, base[2]), d = cam.pos.distanceTo(c), cw = d < 3.6 ? 1024 : d < 8 ? 768 : 512;
  out.places.push({ key: `PG|${cw}|${fkey(oo)}`, draw: (p) => pigeonDraw(p, oo), x: base[0], y: base[1] + size * (PIG_FEET - 0.5), z: base[2], scale: size, sq: true, billboard: true, mirror, size: [cw, cw, cw / 600] });
  if (shadow) blob(out, base[0], base[1], base[2], size * 0.95);
};
const pic = (out: Stage, key: string, draw: (p: any) => void, p: V3, size: number, roll = 0, cw = 512) => item(out, key, draw, p, size, roll, cw);
const flameless = 0; void flameless;

// ---------------- the stage ----------------
export const stage = (id: number, t: number, cam: CamInfo): Stage => {
  const out: Stage = { places: [], fx: [], lights: [] };
  const f = t * FPS, F = Math.round(f);
  setLight(lightAt(id, F)); findSun(cam, SUNV);
  const set = setOf(id, F);
  void set; void SHOTS; void smooth; void glide; void trail; void poof; void fxSparkle; void fxPoof; void fxc; void puff;
  switch (id) {
    // ------------------------------------------------------------------------------------------------------------
    case 1: { // HOOK: Skinner pats the nose cone, the hatch pops, three pigeons in harnesses and goggles peek out one by one
      const HT = SPOT.HATCH, pop = F >= EV.HATCH1 - 2;
      const patting = F >= EV.PAT1 - 1 && F < EV.HATCH1 - 3, ph = Math.floor((F - EV.PAT1) / 5) % 2;
      A(out, cam, 1, SKINNER, "skin", [0.2, 0, -2.4], t, -1, {
        expr: F < EV.PAT1 - 3 ? "smile" : pop ? "grin" : "proud", armL: patting ? (ph ? "lift" : "out") : pop ? "up" : undefined, armR: pop ? "up" : undefined, lean: pop ? -4 : patting ? -3 : 0, gaze: 0,
      });
      if (pop && F < EV.HATCH1 + 14) puff(out, [HT[0] + 0.5, HT[1] + 0.5, HT[2] + 0.5], (F - EV.HATCH1 + 1) / FPS, 0.7, 0.45, 5, "#f4f0ea");
      for (let k = 0; k < 3; k++) {
        const t0 = EV.PEEK1[k] - 4, u = easeOut((F - t0) / 9);
        if (F < t0) continue;
        const bob = u >= 1 ? 0.025 * Math.sin((F - t0) * 0.33 + k * 2.1) : 0;
        pig(out, cam, t, k, { view: "front", goggles: "down", harness: true, eye: F >= EV.PEEK1[k] + 5 && F < EV.PEEK1[k] + 9 ? "wide" : undefined, look: (k - 1) * 0.8, tilt: k === 0 ? -0.14 * u : k === 2 ? 0.16 * u : 0.05 * Math.sin(F * 0.2) },
          [HT[0] + (k - 1) * 0.33, lerp(0.98, 1.29 + (k === 1 ? 0.07 : 0), u) + bob, HT[2] + 0.08 + (k === 1 ? 0.03 : -0.02 * k)], 0.95, false, false);
      }
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 2: { // Skinner at the chalkboard: the plan; he taps it and beams at the camera on his name
      const nm = F >= EV.NAME2 - 4 && F < EV.NAME2 + 18, talk = Math.floor(F / 4) % 3 !== 2;
      const writing = !nm && F < EV.PLAN2[4] + 6;
      const sway = Math.sin(F * 0.5);
      A(out, cam, 1, SKINNER, "skin", [-0.3, 0, -6.05], t, nm ? 1 : 1, {
        expr: nm ? "grin" : F < EV.PLAN2[0] - 6 ? (talk ? "speak" : "smile") : "smile", prop: "pen", facing: nm ? 0 : 1,
        armR: nm ? "point" : writing ? (sway > 0 ? "lift" : "point") : "hang", lean: nm ? -2 : writing ? 3 : 0, gaze: nm ? 0 : 0.2,
      });
      for (const f0 of [184, 208, 236, 250, 265, 276]) if (F >= f0 && F < f0 + 12) puff(out, [0.3, 1.7, -6.7], (F - f0) / FPS, 0.5, 0.4, f0, "#f4f4ee");
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 3: { // the training box: the pigeon pecks the lit bullseye key; three pellets drop with a ping; it gobbles each
      const BX = SPOT.BOX, K = SPOT.KEY, base: V3 = [-1.4, 0.99, -0.3];
      let lunge = 0, head = 0, beak = 0, eye: PigOpts["eye"];
      for (const P of EV.PECK3) { lunge = Math.max(lunge, tri(F, P - 3, P + 1)); const g = tri(F, P + 6, P + 11); head = Math.max(head, g); if (F >= P + 7 && F < P + 14) { eye = "shut"; beak = 0.5 + 0.5 * Math.sin(F * 1.7); } }
      const idle = F < EV.TARGET3 ? 0.06 * Math.sin(F * 0.3) : 0;
      pig(out, cam, t, 0, { view: "side", lunge: Math.min(1, lunge + (idle > 0 ? idle : 0)), head, beak, eye, harness: false, look: 0.6, puff: F > 340 ? 0.4 : 0 }, base, 0.7);
      for (let k = 0; k < 3; k++) {
        const u = pelletAt(k, F);
        if (u === 0 || u < 0) continue;
        const uu = Math.min(1, u), x = -1.14, y = u > 1 ? 1.09 : lerp(1.42, 1.09, uu * uu), z = lerp(-0.62, -0.3, uu);
        item(out, "pellet", fxPellet, [x, y, z], 0.12, 0, 256);
      }
      for (const P of EV.PECK3) { const u = (F - P) / 10; if (u >= 0 && u < 1) fxc(out, "ding" + qq(u, 10), 400, 400, (p) => fxDing(p, qq(u, 10)), [K[0], K[1], K[2] + 0.2], 0.4, 0.4, { glow: 1.5 }); }
      void BX;
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 4: { // the nose cone cutaway: the screens glow, three pigeons hop onto their stools, goggles down, harnesses clipped, all look up
      const S = SPOT.SEAT, look = F >= EV.LOOK4 - 1;
      if (F >= 367 && F < 390) sparkle(out, [0.1, 3.6, SPOT.CUT_Z + 1.3], F, 367, 1.1, 1.6);
      for (let k = 0; k < 3; k++) {
        const x = SPOT.SCR_X[k] - 0.4, h0 = EV.HOP4[k], u = clamp01((F - h0) / 11);
        if (F < h0) continue;
        const flight = u < 1, y = lerp(3.4, S[1] - 0.03, easeOut(u)) + (flight ? 0.3 * Math.sin(Math.PI * u) : 0);
        const land = F - h0 - 11;
        const goggles = flight ? "up" : land < 6 ? "up" : "down";
        const wing = flight ? 0.8 * Math.sin(F * 1.7 + k) : look ? (k === 1 ? 0.0 : 0) : 0;
        if (look) pig(out, cam, t, k, { view: "front", goggles: "down", harness: true, sit: true, puff: 0.35 * clamp01((F - EV.LOOK4) / 8), eye: "open", look: 0, wing: k === 2 ? 0.9 * tri(F, EV.LOOK4 + 2, EV.LOOK4 + 20) : 0, tilt: k === 0 ? -0.1 : k === 2 ? 0.1 : 0 }, [x + 0.02, y, S[2]], 1.2, false, false);
        else pig(out, cam, t, k, { view: "side", goggles, harness: !flight, sit: !flight, feet: flight ? 1 : 0, wing, look: 0.9, beak: 0 }, [x, y + (flight ? 0 : 0), S[2]], 1.2, false, false);
        if (land >= 5 && land < 25) sparkle(out, [x + 0.12, S[1] + 0.35, S[2] + 0.2], F, h0 + 16, 0.5, 1.4);
      }
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 5: { // the screen POV: a pigeon pecks the red target with a ding; then the bright sky and the toy missile (no birds)
      if (F < EV.CUT5) {
        const S = SPOT.SEAT, x = SPOT.SCR_X[1], lunge = tri(F, EV.PECK5 - 4, EV.PECK5 + 3) * 1.0;
        const hit = F >= EV.PECK5 + 1;
        pig(out, cam, t, 1, { view: "side", goggles: "down", harness: true, sit: true, lunge: F < EV.PECK5 + 3 ? lunge : 0.15 * Math.sin(F * 0.4), look: 0.9, eye: hit ? "shut" : undefined, puff: hit ? 0.3 : 0 }, [x - 0.58, S[1] - 0.03, S[2] - 0.05], 0.9, false, false);
        const u = (F - EV.DING5) / 12;
        if (u >= 0 && u < 1) fxc(out, "ding5" + qq(u, 10), 400, 400, (p) => fxDing(p, qq(u, 10)), [x - 0.04, SPOT.SCR_Y - 0.14, SPOT.CUT_Z + 0.6], 0.9, 0.9, { glow: 1.6 });
      } else {
        const fp = flightPos(F);
        trail(out, (g) => { const a = flightPos(g), b = flightPos(g + 2); const d = new THREE.Vector3(b[0] - a[0], b[1] - a[1], b[2] - a[2]).normalize(); return [a[0] - d.x * 1.9, a[1] - d.y * 1.9, a[2] - d.z * 1.9] as V3; }, F, 9, 1.6, "#ffffff", 2);
        void fp; void flightAt;
      }
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 6: { // mistakes (cloud, worm), the face-palm; the rule on the board; two of three raise a wing, the third joins
      const TB = SPOT.TABLE;
      if (F < EV.CUT6B) {
        const yy = TB[1];
        pic(out, "picCloud", (p) => fxPicture(p, "cloud"), [1.3, yy + 0.22, -3.78], 0.44); pic(out, "picBull", (p) => fxPicture(p, "bullseye"), [1.62, yy + 0.22, -3.78], 0.44); pic(out, "picWorm", (p) => fxPicture(p, "worm"), [1.94, yy + 0.22, -3.78], 0.44);
        const pa = tri(F, EV.CLOUD6 - 3, EV.CLOUD6 + 2), pb = tri(F, EV.WORM6 - 3, EV.WORM6 + 2), conf = F >= EV.PALM6 - 2;
        pig(out, cam, t, 0, { view: "side", lunge: pa, look: 0.5, tilt: conf ? 0.14 : 0, eye: F >= EV.CLOUD6 + 3 && F < EV.CLOUD6 + 20 ? "droop" : undefined }, [1.05, yy, -3.45], 0.62);
        pig(out, cam, t, 1, { view: "side", lunge: pb, look: 0.5, tilt: conf ? 0.14 : 0, eye: F >= EV.WORM6 + 3 && F < EV.WORM6 + 20 ? "droop" : undefined }, [2.3, yy, -3.45], 0.62, true);
        const sk = F >= EV.CLOUD6 - 1;
        A(out, cam, 1, SKINNER, "skin", [0.5, 0, -2.85], t, 1, {
          expr: F < EV.CLOUD6 - 2 ? "grin" : F < EV.PALM6 - 2 ? "shock" : "pained", armR: F >= EV.PALM6 - 2 ? "palm" : sk ? "shrug" : "hang", lean: F >= EV.PALM6 - 2 ? 5 : 0, headTilt: F >= EV.PALM6 ? 8 : 0, gaze: 0.3,
        });
      } else if (F < EV.CUT6C) {
        const w = qq(clamp01((F - EV.RULE6 + 2) / 20), 10);
        A(out, cam, 1, SKINNER, "skin", [-0.35, 0, -6.0], t, 1, { expr: Math.floor(F / 4) % 3 !== 2 ? "speak" : "smile", prop: "pen", armR: w < 1 && F >= EV.RULE6 - 2 ? (Math.sin(F * 0.6) > 0 ? "lift" : "point") : "point", lean: 3 });
        for (const f0 of [EV.RULE6, EV.RULE6 + 10]) if (F >= f0 && F < f0 + 12) puff(out, [0.3, 1.8, -6.7], (F - f0) / FPS, 0.5, 0.4, f0, "#f4f4ee");
      } else {
        // three pigeons in a row: two raise a wing ("aye"), the third tilts its head, shrugs and joins
        const y0 = TB[1];
        for (let k = 0; k < 3; k++) {
          const f0 = k < 2 ? EV.AYE6[k] : EV.JOIN6;
          const up = clamp01((F - f0 + 3) / 6), wingK = up * (F < EV.JOIN6 + 22 ? 1 : 1 - clamp01((F - EV.JOIN6 - 22) / 8));
          const conf = k === 2 ? (F >= EV.TILT6 - 2 && F < EV.JOIN6 - 2 ? 1 : 0) : 0;
          pig(out, cam, t, k, { view: "front", wing: k < 2 ? wingK : F >= EV.JOIN6 - 2 ? wingK : 0, tilt: conf ? 0.34 : 0, brow: conf, eye: k < 2 && up > 0.5 ? "open" : undefined, puff: k < 2 ? 0.3 * up : 0, look: conf ? 1 : 0, sigh: k === 2 && F >= EV.JOIN6 - 8 && F < EV.JOIN6 ? 0.8 : 0 }, [1.1 + (k - 1) * 0.48, y0, TB[2] + 0.05], 0.8);
        }
      }
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 7: { // the vote: three pigeons drop tiny slips into the ballot box slots; a green lamp blinks; the toy missile swerves
      const BL = SPOT.BAL, top = SPOT.BAL_TOP;
      for (let k = 0; k < 3; k++) {
        const v = EV.VOTE7[k], x = SPOT.SLOTS[k], dip = tri(F, v - 3, v + 4);
        pig(out, cam, t, k, { view: "front", head: dip, puff: 0.2, wing: 0, eye: dip > 0.4 ? "shut" : undefined, tilt: 0.05 * Math.sin(F * 0.3 + k) }, [x, top + 0.05, BL[2] - 0.12], 0.62);
        const hold = F < v, fall = clamp01((F - v) / 8);
        if (F < v + 8) { const y = hold ? top + 0.3 : lerp(top + 0.3, top + 0.07, fall * fall), z = hold ? BL[2] - 0.0 : lerp(BL[2] - 0.0, 0.1, fall); item(out, "slip", fxSlip, [x, y, z], 0.2, hold ? 0.1 : -0.3 * fall, 256); }
        if (F >= v + 5 && F < v + 15) sparkle(out, [x, top + 0.2, 0.2], F, v + 5, 0.4, 1.4);
      }
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 8: { // the funding office: the official slides a wad of cash and a cheque to Skinner; sparkle, wide eyes
      const D = SPOT.DESK8, u = slide8(F), grabbed = F >= EV.SLIDE8 + 26;
      A(out, cam, 20, FUNDER, "fund", [0.6, 0, -2.6], t, -1, { expr: F < EV.SLIDE8 - 3 ? "smile_closed" : "smile", armL: F >= EV.SLIDE8 - 3 && F < EV.SLIDE8 + 22 ? "offer" : undefined, lean: -3, gaze: 0.2, facing: -1 });
      const eyes = F >= EV.WIDE8 - 2 ? "jawdrop" : F >= EV.COIN8 - 2 ? "awe" : "smile";
      A(out, cam, 1, SKINNER, "skin", [-0.65, 0, -0.35], t, 1, { expr: eyes as FrontOpts["expr"], armR: F >= EV.SLIDE8 + 10 ? "out" : undefined, prop: grabbed ? "bag" : undefined, lean: F >= EV.SLIDE8 + 8 ? 4 : 0 });
      if (!grabbed) {
        item(out, "cash", fxCash, [lerp(0.55, -0.35, u), D[1] + 0.2, D[2] + 0.15], 0.6, -0.05 * u, 512);
        item(out, "cheque", fxCheque, [lerp(0.3, -0.5, u), D[1] + 0.12, D[2] - 0.05], 0.48, 0.06, 512);
      } else item(out, "cash", fxCash, [-0.5, 1.05, -0.1], 0.5, 0.1, 512);
      if (F >= EV.COIN8 - 2 && F < EV.COIN8 + 20) sparkle(out, [lerp(0.55, -0.35, u), D[1] + 0.5, D[2] + 0.1], F, EV.COIN8 - 1, 1.0, 1.5);
      if (F >= 934 && F < 956) sparkle(out, [-0.5, 1.35, -0.1], F, 934, 1.3, 1.7);
      if (F >= EV.COIN8 + 8 && F < EV.COIN8 + 28) sparkle(out, [-0.4, D[1] + 0.55, D[2] + 0.1], F, EV.COIN8 + 8, 0.8, 1.5);
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 9: { // the pigeon loft at golden hour; then the red cancel X slams onto the blueprint
      if (set === "loft") {
        const PG = SPOT.PEGS, Z = -2.6;
        for (let k = 0; k < 3; k++) {
          const hang = 946 + k * 4, ug = clamp01((F - hang) / 11), off = F >= hang + 3;
          const fl = F >= EV.FLUTTER9[0] - 2 && F < EV.FLUTTER9[1] + 4, a = ((F - EV.FLUTTER9[0]) / 26) * 6.283 + k * 2.09;
          let pos: V3 = [-0.1 + k * 0.7, 1.6, Z], mir = false;
          if (fl) { const e = clamp01((F - EV.FLUTTER9[0] + 2) / 6) * (1 - clamp01((F - EV.FLUTTER9[1]) / 6)); pos = [lerp(-0.1 + k * 0.7, 0.7 + 0.95 * Math.cos(a), e), lerp(1.6, 2.3 + 0.28 * Math.sin(2 * a), e), lerp(Z, -1.5 + 0.55 * Math.sin(a), e)]; mir = -Math.sin(a) * e < 0 && e > 0.2; }
          pig(out, cam, t, k, { view: "side", goggles: off ? null : "up", harness: !off && F < EV.FLUTTER9[0], feet: fl ? 0.9 : 0, wing: fl ? 0.55 * Math.sin(F * 1.9 + k * 2) + 0.15 : 0, puff: fl ? 0.1 : 0, eye: fl ? "shut" : undefined }, pos, 0.9, mir, !fl);
          if (F >= hang && F < hang + 11) { const x0 = -0.1 + k * 0.7 + 0.1, y0 = 1.6 + 0.5; item(out, "gog" + k, fxGogglesHang, [lerp(x0, PG[0] + 0.1 + k * 0.45, easeOut(ug)), lerp(y0, PG[1] - 0.14, easeOut(ug)) + 0.25 * Math.sin(Math.PI * ug), lerp(Z, -4.6, ug)], 0.34, 0.5 * Math.sin(ug * 6), 256); }
          else if (F >= hang + 11) item(out, "gog" + k, fxGogglesHang, [PG[0] + 0.1 + k * 0.45, PG[1] - 0.14, -4.65], 0.34, 0.03 * Math.sin(F * 0.15 + k), 256);
          if (fl && k === 1 && F % 4 === 0) sparkle(out, [0.2, 2.6, -1.6], F, F - 2, 0.5, 1.5);
        }
      } else {
        // the stamp slams onto the blueprint (the arm comes from the top of the frame); dust + stars on impact
        const y = stampY(F), BP = SPOT.BP, S = 0.8;
        if (F < EV.CALCUT9) {
          item(out, "stamp9", (p) => fxStamp(p, "#5a5a6e", "#f4efe6"), [BP[0] + 0.05, BP[1] + 0.4 * S + y, BP[2] + 0.05], S, 0, 512);
          if (F >= EV.STAMP9 && F < EV.STAMP9 + 14) puff(out, [BP[0] - 0.4, BP[1] + 0.12, BP[2] + 0.4], (F - EV.STAMP9) / FPS, 0.7, 0.4, 2, "#ece6da");
          if (F >= EV.STAMP9 && F < EV.STAMP9 + 18) stars(out, [BP[0] + 0.5, BP[1] + 0.5, BP[2] + 0.2], 0.7, F);
        }
      }
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 10: { // the radar room: Skinner slumps with his pigeon box; the officers stare at the sweep, one salutes; the pigeon side-eyes
      const S = SPOT.SKIN10, slump = clamp01((F - EV.SLUMP10 + 2) / 10), sweep = F >= EV.RADAR10[0] - 2;
      A(out, cam, 1, SKINNER, "skin", S, t, 1, { expr: F < EV.SLUMP10 - 2 ? "pained" : "sheepish", lean: -2 - 7 * slump, headTilt: 10 * slump, gaze: 0.8, shrug: 0.3 * slump, armL: "hang" });
      item(out, "pbox" + (F >= EV.SIDEEYE10 - 2 ? 1 : 0), (p) => fxPigeonBox(p, F >= EV.SIDEEYE10 - 2 ? 1 : 0), [S[0] + 0.5 * cam.right.x, 0.9, S[2] + 0.5 * cam.right.z], 0.85, 0, 512);
      const sal = F >= EV.SALUTE10 - 2 && F < 1186;
      A(out, cam, 21, army(0), "army0", [-0.8, 0, -1.7], t, 1, { expr: sweep ? "awe" : "stern", gaze: -0.3, lean: 2, facing: 1 });
      A(out, cam, 22, army(1), "army1", [0.8, 0, -1.7], t, -1, { expr: sal ? "proud" : sweep ? "awe" : "stern", armR: sal ? "salute" : undefined, salute: sal, lean: sal ? -3 : 0, facing: -1 });
      void sweep;
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 11: { // the 1948 Navy office: the officer opens the eagle folder, stamps a solemn emblem, nods; a pigeon raises an eyebrow
      const W = SPOT.NWIN, ND = SPOT.NDESK, FZ = -1.95;
      const stamping = false, nod = F >= EV.NOD11 - 2;
      A(out, cam, 23, NAVY, "navy", [0.4, 0, -2.95], t, -1, { expr: nod ? "proud" : F >= EV.FOLDER11 - 3 ? "stern" : "stern", lean: nod ? 7 : 0, headTilt: nod ? 4 : 0, gaze: F >= EV.FOLDER11 - 3 ? 0.6 : 0, facing: 0 });
      pig(out, cam, t, 5, { view: "front", brow: F >= EV.NOD11 - 4 ? 1 : 0, look: -0.3, tilt: F >= EV.NOD11 - 4 ? -0.1 : 0, puff: 0.15 }, [W[0], 1.22, -5.42], 0.7, false, false);
      {
        const t0 = EV.STAMP11[0], t1 = EV.STAMP11[1];
        if (F >= t0 - 6 && F < t1 + 28) {
          let x = 0.0, hy = 0.0;
          if (F < t0 + 8) { const u = (F - (t0 - 6)) / 14; x = lerp(0.15, 0.42, easeOut(u)); hy = u < 0.5 ? lerp(0.8, 0.0, u * 2) : lerp(0.0, 0.35, (u - 0.5) * 2); }   // dips to the ink pad
          else if (F < t1 - 8) { const u = (F - t0 - 8) / (t1 - 8 - t0 - 8); x = lerp(0.42, 0.0, glide(u)); hy = 0.35 + 0.1 * Math.sin(Math.PI * u); }              // travels over the paper
          else if (F < t1) { x = 0.0; hy = lerp(0.4, 0.0, ((F - (t1 - 8)) / 8) ** 2); }                                                                        // the slam
          else if (F < t1 + 14) { x = 0.0; hy = 0.0; }
          else { x = 0.0; hy = lerp(0.0, 0.9, easeOut((F - t1 - 14) / 14)); }
          item(out, "stamp11", (p) => fxStamp(p, "#f6f4ee", "#e2b340"), [x, ND[1] + 0.07 + 0.4 * 0.55 + hy, FZ + 0.25], 0.55, 0, 512);
          if (F >= t1 && F < t1 + 12) puff(out, [-0.35, ND[1] + 0.1, FZ + 0.45], (F - t1) / FPS, 0.45, 0.35, 3, "#e8e4dc");
        }
      }
      void stamping;
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 12: { // Orcon: the folder goes in the drawer, the calendar flips, then the rack: the box beeps, the toy missile steers, the pigeon waves
      const CAB = SPOT.CAB;
      if (F < EV.CUT12) {
        const put = clamp01((F - EV.DRAWER12 - 3) / 12), shut = F >= EV.DRAWER12 + 18;
        A(out, cam, 24, ENGINEER, "eng", [CAB[0] + 0.6, 0, CAB[2] + 1.3], t, -1, { expr: F < EV.CAL12[0] - 4 ? "neutral" : F < EV.CAL12[1] ? "awe" : "smile", prop: put < 1 && F < EV.DRAWER12 + 16 ? "folder" : undefined, armL: F >= EV.DRAWER12 + 16 && F < EV.CAL12[0] ? "hang" : undefined, lean: -3, gaze: F >= EV.CAL12[0] - 3 ? -0.8 : 0.4, facing: -1 });
        if (!shut && put > 0) item(out, "folder12", fxFolderCard, [lerp(CAB[0] + 0.9, CAB[0] + 0.02, easeOut(put)), lerp(1.2, 0.98, put), CAB[2] + 0.86], 0.5, -0.1 * (1 - put), 512);
      } else {
        const bx = SPOT.TABLE12[0] - 1.35, by = SPOT.TABLE12[1], bz = SPOT.TABLE12[2] - 0.35;
        const sigh = tri(F, EV.HANG12 - 14, EV.HANG12 + 6), off = F >= EV.HANG12 - 1, wave = F >= EV.WAVE12 - 2;
        pig(out, cam, t, 3, { view: "front", harness: !off, sigh, eye: sigh > 0.2 ? "droop" : wave ? "open" : undefined, wing: wave ? 0.75 + 0.35 * Math.sin(F * 0.7) : 0, tilt: wave ? 0.12 : 0, look: 0.4, puff: wave ? 0.1 : 0 }, [3.35, SPOT.TABLE12[1], -2.0], 0.7);
        const hk: V3 = [3.85, 1.55, -2.08];
        if (F >= EV.HANG12 - 1) { const u = clamp01((F - EV.HANG12) / 10); item(out, "hang12", fxHarnessHang, [lerp(3.35, hk[0], easeOut(u)), lerp(1.35, hk[1] - 0.15, easeOut(u)) + 0.2 * Math.sin(Math.PI * u), hk[2]], 0.38, 0.04 * Math.sin(F * 0.3) * (u >= 1 ? 1 : 0), 256); }
        // the box beeps: gold rings from its antenna
        for (let n = 0; n < 6; n++) { const s0 = EV.STEER12[0] - 4 + n * 12, u = (F - s0) / 10; if (u >= 0 && u < 1 && F < EV.STEER12[1] + 12) fxc(out, "beep" + qq(u, 10), 400, 400, (p) => fxDing(p, qq(u, 10)), [bx + 0.2, by + 0.95, bz], 0.55, 0.55, { glow: 1.4 }); }
      }
      break;
    }
    // ------------------------------------------------------------------------------------------------------------
    case 13: { // the modern office tease; then the window ledge: the proud pigeon in the tiny cap, a wink
      if (set === "modern") {
        const M = SPOT.MWORK, bub = F >= EV.TEASE13[0] - 2, hurt = F >= EV.TEASE13[1] - 4;
        A(out, cam, 30, COWORKER, "cow", [-0.7, 0, -1.55], t, 1, { expr: F >= 1637 ? "awe" : bub ? "grin" : "smile_closed", armR: bub ? "point" : "hip", lean: 4, gaze: 0, facing: 1 });
        sit(out, cam, 31, WORKER, "work", [M[0] + 0.0, 0.5, M[2] - 0.75], { expr: hurt ? "pained" : bub ? "blank" : "smile", headTilt: hurt ? 6 : 0, gaze: hurt ? 0.7 : 0, facing: 0 }, t, 1);
        if (bub) { const u = easeOut((F - EV.TEASE13[0] + 2) / 8); if (u > 0) item(out, "bubble", fxSpeechPig, [-0.1 + 0.0, 2.35, -1.55], 1.25 * u, 0, 512); }
        if (hurt && F < EV.TEASE13[1] + 14) puff(out, [M[0] + 0.1, 1.3, M[2] - 0.5], (F - EV.TEASE13[1] + 4) / FPS, 0.4, 0.4, 8, "#d8d8e0");
      } else {
        const L = SPOT.LEDGE, pf = clamp01((F - EV.PUFF13[0]) / 24) * (F < EV.PUFF13[1] + 10 ? 1 : 0.95), wink = F >= EV.WINK13 - 1 && F < EV.WINK13 + 16;
        pig(out, cam, t, 4, { view: "front", cap: true, puff: pf, eye: wink ? "wink" : undefined, tilt: -0.06 + 0.02 * Math.sin(F * 0.12), look: 0, wing: 0, brow: 0 }, [L[0], L[1], L[2] + 0.1], 1.3, false, true);
        if (wink && F < EV.WINK13 + 12) sparkle(out, [L[0] + 0.28, L[1] + 0.85, L[2] + 0.4], F, EV.WINK13, 0.5, 1.6);
        if (F >= EV.PUFF13[0] + 14 && F < EV.PUFF13[0] + 34) sparkle(out, [L[0] - 0.55, L[1] + 0.7, L[2] + 0.4], F, EV.PUFF13[0] + 14, 0.5, 1.5);
      }
      break;
    }
  }
  void lerp; void easeOut; void q; void SUNV;
  return out;
};
