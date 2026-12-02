// The sets of "The Pastry War" (owner: sets): the harbour (s_harbour.ts), the Mexico City street with Remontel's shop (s_street.ts) and the court (s_court.ts).
// buildSets() assembles them; SET_META is read by world.ts.
// CONTRACTS: buildSets(), SET_META, fgUpdate(), CLOCK (read by world.ts).
import * as THREE from "three";
import { Batch, SetRig } from "./build";
import { FOREGROUND, SetName } from "./story";
import { buildHarbour } from "./s_harbour";
import { buildStreet } from "./s_street";
import { buildCourt } from "./s_court";

export { CLOCK } from "./build";
/** hazeK stretches the haze length per set; water = sea height (none ashore) */
export const SET_META: Record<SetName, { hazeK: number; indoor?: boolean; ceil?: number; water: number | null; noClouds?: boolean }> = {
  harbour: { hazeK: 2.8, water: 0 }, street: { hazeK: 2.4, water: null }, court: { hazeK: 1, indoor: true, ceil: 12, water: null },
};
export const buildSets = (): Record<SetName, SetRig> => ({ harbour: buildHarbour(), street: buildStreet(), court: buildCourt() });

// foreground framing props (story.ts FOREGROUND): none
const _fv = new THREE.Vector3(), _fr = new THREE.Vector3(), _fu = new THREE.Vector3();
export const fgUpdate = (group: THREE.Group, _id: number, f: number, cam: THREE.PerspectiveCamera) => {
  void _fv; void _fr; void _fu; void cam; void Batch;
  for (const c of group.children) c.visible = false;
  for (const e of FOREGROUND) void (f >= e.a && f < e.b);
};
