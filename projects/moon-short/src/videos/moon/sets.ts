// The sets of "The Great Moon Hoax" (owner: sets): street + sky + park (s_town.ts), press + office + study (s_rooms.ts), cape + lunar (s_cape.ts).
// buildSets() assembles them; SET_META is read by world.ts.
// CONTRACTS: buildSets(), SET_META, fgUpdate(), CLOCK (read by world.ts).
import * as THREE from "three";
import { Batch, SetRig } from "./build";
import { FOREGROUND, SetName } from "./story";
import { buildStreet, buildSky, buildPark } from "./s_town";
import { buildPress, buildOffice, buildStudy } from "./s_rooms";
import { buildCape, buildLunar } from "./s_cape";

export { CLOCK } from "./build";
/** hazeK stretches the haze length per set; noClouds hides the painted clouds (starry skies); water = sea height (none here) */
export const SET_META: Record<SetName, { hazeK: number; indoor?: boolean; ceil?: number; water: number | null; noClouds?: boolean }> = {
  street: { hazeK: 2.4, water: null }, sky: { hazeK: 4, water: null }, park: { hazeK: 2.4, water: null }, cape: { hazeK: 2.2, water: null },
  lunar: { hazeK: 2.2, water: null, noClouds: true },
  press: { hazeK: 1, indoor: true, ceil: 9, water: null }, office: { hazeK: 1, indoor: true, ceil: 5.6, water: null }, study: { hazeK: 1, indoor: true, ceil: 5.4, water: null },
};
export const buildSets = (): Record<SetName, SetRig> => ({
  street: buildStreet(), sky: buildSky(), park: buildPark(), press: buildPress(), office: buildOffice(), study: buildStudy(), cape: buildCape(), lunar: buildLunar(),
});

// foreground framing props (story.ts FOREGROUND): none
const _fv = new THREE.Vector3(), _fr = new THREE.Vector3(), _fu = new THREE.Vector3();
export const fgUpdate = (group: THREE.Group, _id: number, f: number, cam: THREE.PerspectiveCamera) => {
  void _fv; void _fr; void _fu; void cam; void Batch;
  for (const c of group.children) c.visible = false;
  for (const e of FOREGROUND) void (f >= e.a && f < e.b);
};
