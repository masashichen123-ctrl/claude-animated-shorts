// The sets of "The War of the Bucket" (owner: sets): valley + castle (valley.ts), the two town squares (square.ts), the study / page / opera (rooms.ts).
// buildSets() assembles them; SET_META is read by world.ts.
// CONTRACTS: buildSets(), SET_META, fgUpdate(), CLOCK (read by world.ts).
import * as THREE from "three";
import { Batch, SetRig } from "./build";
import { FOREGROUND, SetName } from "./story";
import { buildValley, buildCastle } from "./valley";
import { buildSquare, buildTower } from "./square";
import { buildStudy, buildPage, buildOpera } from "./rooms";

export { CLOCK } from "./build";
/** hazeK stretches the haze length per set; noClouds hides the painted clouds; water = sea height (none here) */
export const SET_META: Record<SetName, { hazeK: number; indoor?: boolean; ceil?: number; water: number | null; noClouds?: boolean }> = {
  valley: { hazeK: 2.2, water: null }, square: { hazeK: 2.4, water: null }, tower: { hazeK: 2.4, water: null }, castle: { hazeK: 2.2, water: null },
  study: { hazeK: 1, indoor: true, ceil: 4.6, water: null }, page: { hazeK: 1, indoor: true, water: null }, opera: { hazeK: 1, indoor: true, ceil: 8.2, water: null },
};
export const buildSets = (): Record<SetName, SetRig> => ({
  valley: buildValley(), square: buildSquare(), tower: buildTower(), castle: buildCastle(), study: buildStudy(), page: buildPage(), opera: buildOpera(),
});

// foreground framing props (story.ts FOREGROUND): none
const _fv = new THREE.Vector3(), _fr = new THREE.Vector3(), _fu = new THREE.Vector3();
export const fgUpdate = (group: THREE.Group, _id: number, f: number, cam: THREE.PerspectiveCamera) => {
  void _fv; void _fr; void _fu; void cam; void Batch;
  for (const c of group.children) c.visible = false;
  for (const e of FOREGROUND) void (f >= e.a && f < e.b);
};
