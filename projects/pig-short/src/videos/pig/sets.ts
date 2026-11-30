// The sets of "The Pig War" (owner: sets): bay (s_bay.ts), map + study (s_inside.ts), farm + valley + island (s_land.ts). buildSets()
// assembles them; SET_META is read by world.ts.
// CONTRACTS: buildSets(), SET_META, fgUpdate(), CLOCK (read by world.ts).
import * as THREE from "three";
import { Batch, SetRig } from "./build";
import { FOREGROUND, SetName } from "./story";
import { buildBay } from "./s_bay";
import { buildMap, buildStudy } from "./s_inside";
import { buildFarm, buildValley, buildIsland } from "./s_land";

export { CLOCK } from "./build";
export const SET_META: Record<SetName, { hazeK: number; indoor?: boolean; ceil?: number; water: number | null }> = {
  bay: { hazeK: 2.8, water: 0 }, map: { hazeK: 1, water: null }, farm: { hazeK: 1.5, water: -0.4 }, valley: { hazeK: 1.5, water: null },
  island: { hazeK: 1.6, water: -0.3 }, study: { hazeK: 1, indoor: true, ceil: 6.4, water: null },
};
export const buildSets = (): Record<SetName, SetRig> => ({
  bay: buildBay(), map: buildMap(), farm: buildFarm(), valley: buildValley(), island: buildIsland(), study: buildStudy(),
});

// foreground framing props (story.ts FOREGROUND): none
const _fv = new THREE.Vector3(), _fr = new THREE.Vector3(), _fu = new THREE.Vector3();
export const fgUpdate = (group: THREE.Group, _id: number, f: number, cam: THREE.PerspectiveCamera) => {
  void _fv; void _fr; void _fu; void cam; void Batch;
  for (const c of group.children) c.visible = false;
  for (const e of FOREGROUND) void (f >= e.a && f < e.b);
};
