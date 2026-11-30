// The sets of "The Dancing Plague" (owner: sets): the Strasbourg square, the street, the council chamber, the country road with the
// hilltop chapel, the library (town.ts, rooms.ts). buildSets() assembles them; SET_META is read by world.ts.
// CONTRACTS: buildSets(), SET_META, fgUpdate(), CLOCK (read by world.ts).
import * as THREE from "three";
import { Batch, M4, rbox, col, rod, V, SetRig } from "./build";
import { FOREGROUND, SetName } from "./story";
import { buildSquare, buildStreet, buildCountry } from "./town";
import { buildChamber, buildLibrary } from "./rooms";

export { CLOCK } from "./build";
export const SET_META: Record<SetName, { hazeK: number; indoor?: boolean; ceil?: number }> = {
  square: { hazeK: 1.0 }, street: { hazeK: 1.0 }, chamber: { hazeK: 1, indoor: true, ceil: 7.5 }, country: { hazeK: 1.5 }, library: { hazeK: 1, indoor: true, ceil: 6.6 },
};
export const buildSets = (): Record<SetName, SetRig> => ({
  square: buildSquare(), street: buildStreet(), chamber: buildChamber(), country: buildCountry(), library: buildLibrary(),
});

// foreground framing props (story.ts FOREGROUND): none yet; the machinery stays for later passes
const fgKit = (kit: string): THREE.Group => {
  const g = new THREE.Group(), b = new Batch();
  if (kit === "post") { b.add(rod(V(0, 0, 0), V(0, 2.4, 0), 0.16, 0.13, 8), col("#4a3626")); b.add(rbox(0.3, 0.3, 0.3, 0.05), col("#2a2f36"), M4(0, 2.5, 0)); }
  b.build(g, false); g.name = "fg_" + kit;
  return g;
};
const _fv = new THREE.Vector3(), _fr = new THREE.Vector3(), _fu = new THREE.Vector3();
export const fgUpdate = (group: THREE.Group, id: number, f: number, cam: THREE.PerspectiveCamera) => {
  void id;
  const live = new Set<string>(), count = new Map<string, number>();
  for (const e of FOREGROUND) {
    if (f < e.a || f >= e.b) continue;
    const n = count.get(e.kit) ?? 0; count.set(e.kit, n + 1);
    const name = "fg_" + e.kit + "_" + n;
    let o = group.getObjectByName(name) as THREE.Group | undefined;
    if (!o) { o = fgKit(e.kit); o.name = name; group.add(o); }
    live.add(name); o.visible = true; o.scale.setScalar(e.s ?? 1);
    if (e.space === "cam") {
      cam.updateMatrixWorld(); cam.getWorldDirection(_fv);
      _fr.setFromMatrixColumn(cam.matrixWorld, 0); _fu.setFromMatrixColumn(cam.matrixWorld, 1);
      o.position.copy(cam.position).addScaledVector(_fr, e.pos[0]).addScaledVector(_fu, e.pos[1]).addScaledVector(_fv, e.pos[2]);
      o.rotation.set(e.tilt ?? 0, Math.atan2(-_fv.x, -_fv.z) + (e.yaw ?? 0), 0, "YXZ");
    } else { o.position.set(...e.pos); o.rotation.set(e.tilt ?? 0, e.yaw ?? 0, 0, "YXZ"); }
    o.updateMatrixWorld(true);
  }
  for (const c of group.children) if (c.name.startsWith("fg_") && !live.has(c.name)) c.visible = false;
};
