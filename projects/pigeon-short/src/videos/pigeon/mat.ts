// Shared metal / dial materials and the gear builder (owner: sets). Brushed steel, brass, gold, chrome, dials.
import * as THREE from "three";
import * as P from "./paint";
import { cached, mats } from "./build";
import { twoTone } from "./shade";

// ---------------- shared materials ----------------
const phong = (key: string, make: () => THREE.MeshPhongMaterialParameters) => {
  let m = mats.get(key) as THREE.MeshPhongMaterial | undefined;
  if (!m) { m = twoTone(new THREE.MeshPhongMaterial(make())); mats.set(key, m); }
  return m;
};
/** light brushed steel: broad specular highlights (candle reflections) */
export const steelL = () => phong("steelL", () => ({ map: P.steelHD("#9aa6b8"), color: "#ffffff", shininess: 95, specular: new THREE.Color("#d2dcee") }));
/** dark gunmetal steel for frames, ribs and bolts */
export const steelD = () => phong("steelD", () => ({ map: P.steelHD("#6c7688"), color: "#ffffff", shininess: 70, specular: new THREE.Color("#98a6c0") }));
export const brassM = () => phong("brassM", () => ({ color: "#e0b040", shininess: 110, specular: new THREE.Color("#fff0b0") }));
export const goldM = () => phong("goldM", () => ({ color: "#f2c230", shininess: 120, specular: new THREE.Color("#fff4c0") }));
export const chromeM = () => phong("chromeM", () => ({ map: P.steelHD("#dfe6f2"), color: "#ffffff", shininess: 150, specular: new THREE.Color("#ffffff") }));
export const dialM = (mark = false) => { const key = "dialM" + mark; let m = mats.get(key); if (!m) { m = twoTone(new THREE.MeshLambertMaterial({ map: P.dialHD("#f6efdc", mark) })); mats.set(key, m); } return m as THREE.MeshLambertMaterial; };
export const stoneM = () => { const key = "stoneWall"; let m = mats.get(key); if (!m) { m = twoTone(new THREE.MeshLambertMaterial({ map: P.stoneBlockHD("#a8a190") })); mats.set(key, m); } return m as THREE.MeshLambertMaterial; };

export const cogGeo = (r: number, teeth: number, th: number) => cached(`cog${r}_${teeth}_${th}`, () => {
  const s = new THREE.Shape(), ri = r * 0.82;
  for (let k = 0; k < teeth; k++) {
    const a0 = (k / teeth) * Math.PI * 2, da = (Math.PI * 2) / teeth, pts = [[ri, 0], [r, 0.12], [r, 0.4], [ri, 0.52]] as number[][];
    pts.forEach(([rr, f], i) => { const a = a0 + (i === 0 ? 0 : i === 1 ? 0.14 : i === 2 ? 0.4 : 0.54) * da, x = rr * Math.cos(a), y = rr * Math.sin(a); if (k === 0 && i === 0) s.moveTo(x, y); else s.lineTo(x, y); void f; });
  }
  s.closePath();
  const h = new THREE.Path(); h.absarc(0, 0, r * 0.2, 0, Math.PI * 2, true); s.holes.push(h);
  if (r > 0.14) for (let k = 0; k < 4; k++) { const a = (k / 4) * Math.PI * 2 + 0.4, hp = new THREE.Path(); hp.absarc(Math.cos(a) * r * 0.54, Math.sin(a) * r * 0.54, r * 0.15, 0, Math.PI * 2, true); s.holes.push(hp); }
  return new THREE.ExtrudeGeometry(s, { depth: th, bevelEnabled: true, bevelThickness: th * 0.12, bevelSize: th * 0.12, bevelSegments: 1, curveSegments: 6 }).translate(0, 0, -th / 2);
});
export const cog = (r: number, teeth: number, th = 0.05, mat: THREE.Material = brassM()) => {
  const m = new THREE.Mesh(cogGeo(r, teeth, th), mat); m.castShadow = true; m.receiveShadow = true; return m;
};
