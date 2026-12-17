// Export the three.js scene to GLB + a per-frame state log for the Blender renderer.
// node blender/export.mjs [port]
// Writes blender/build/scene.glb, meta.json, states.jsonl (one JSON line per frame) and ecg/e%05d.png.
import { createRequire } from 'module'; import fs from 'fs'; import { spawn } from 'child_process'; import path from 'path';
const require = createRequire(import.meta.url);
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const port = process.argv[2] || '8890';
const root = new URL('..', import.meta.url).pathname, out = path.join(root, 'blender/build');
fs.mkdirSync(path.join(out, 'ecg'), { recursive: true });
const srv = spawn('python3', ['-m', 'http.server', port, '--bind', '127.0.0.1'], { cwd: root, stdio: 'ignore' });
await new Promise(r => setTimeout(r, 700));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage({ viewport: { width: 270, height: 480 } });
p.on('pageerror', e => console.error('[pageerror]', e.message));
p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') console.error('[page]', m.text().slice(0, 200)); });
await p.goto(`http://127.0.0.1:${port}/index.html?h=480`);
await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });

// 0) bake static set geometry: meshes in a set that never move, hide or change material are merged per material look
//    (keeps the GLB small so Blender's importer stays fast). Tags are computed here too, after the merge.
const mstat = await p.evaluate(async () => {
  const X = window.__x, THREE = window.__c.THREE; const { scene, SETS } = X; const DUR = window.DURATION;
  const BGU = await import('three/addons/utils/BufferGeometryUtils.js');
  const roots = Object.values(SETS); const under = []; roots.forEach(S => S.traverse(o => { if (o !== S) under.push(o); }));
  const mats = new Set(); under.forEach(o => { if (o.isMesh) mats.add(o.material); });
  const sN = o => { o.updateMatrix(); return o.visible ? o.matrix.elements.join(',') : '0'; };
  const sM = m => [m.color && m.color.getHexString(), m.emissive && m.emissive.getHexString(), m.emissiveIntensity, m.opacity, m.visible, m.map && m.map.uuid].join(',');
  X.prep(0); const n0 = new Map(under.map(o => [o, sN(o)])), m0 = new Map([...mats].map(m => [m, sM(m)]));
  const dN = new Set(), dM = new Set();
  for (let f = 1; f < DUR; f++) { X.prep(f); for (const o of under) if (!dN.has(o) && sN(o) !== n0.get(o)) dN.add(o); for (const m of mats) if (!dM.has(m) && sM(m) !== m0.get(m)) dM.add(m); }
  X.prep(0);
  let before = 0, merged = 0, made = 0;
  for (const S of roots) {
    S.updateMatrixWorld(true); const inv = S.matrixWorld.clone().invert(); const groups = new Map();
    S.traverse(o => { if (o === S || !o.isMesh) return; before++;
      if (o.children.length || dN.has(o) || dM.has(o.material) || o.isInstancedMesh || o.isSkinnedMesh || !o.visible) return;
      if (o.material.blending === THREE.AdditiveBlending || !o.geometry.attributes.position) return;
      for (let a = o.parent; a && a !== S; a = a.parent) if (dN.has(a)) return;
      const m = o.material;
      const key = [m.type, sM(m), m.transparent, m.side, m.depthWrite, m.gradientMap && m.gradientMap.uuid, m.vertexColors, o.userData.noInk ? 1 : 0, o.castShadow, o.receiveShadow].join('|');
      if (!groups.has(key)) groups.set(key, []); groups.get(key).push(o); });
    for (const lst of groups.values()) { if (lst.length < 2) continue;
      const geos = lst.map(o => { let g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone();
        for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv'].includes(k)) g.deleteAttribute(k);
        if (!g.attributes.normal) g.computeVertexNormals();
        if (!g.attributes.uv) g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2));
        g.morphAttributes = {}; g.clearGroups();
        const M = inv.clone().multiply(o.matrixWorld); g.applyMatrix4(M);
        if (M.determinant() < 0) { for (const k of ['position', 'normal', 'uv']) { const at = g.attributes[k], n = at.itemSize, arr = at.array; for (let t = 0; t < at.count; t += 3) for (let c = 0; c < n; c++) { const i1 = (t + 1) * n + c, i2 = (t + 2) * n + c; const tmp = arr[i1]; arr[i1] = arr[i2]; arr[i2] = tmp; } } }
        return g; });
      const mg = BGU.mergeGeometries(geos, false); if (!mg) continue;
      const mm = new THREE.Mesh(mg, lst[0].material); mm.castShadow = lst[0].castShadow; mm.receiveShadow = lst[0].receiveShadow; mm.userData.noInk = lst[0].userData.noInk; mm.frustumCulled = false;
      S.add(mm); lst.forEach(o => o.parent.remove(o)); merged += lst.length; made++; }
    // prune empty static groups
    let again = true; while (again) { again = false; const empt = []; S.traverse(o => { if (o !== S && !o.isMesh && !o.isLight && !o.isCamera && o.children.length === 0 && !dN.has(o)) empt.push(o); }); empt.forEach(o => { o.parent.remove(o); again = true; }); }
  }
  // tags (same traversal order as the export below)
  const { sky, sun, hemi } = X; scene.remove(sky, sun, sun.target, hemi);
  const setOf = new Map(Object.entries(SETS).map(([k, s]) => [s, k])); const tags = [];
  scene.traverse(o => { if (o === scene) return; let c = 0, set = '', a = o;
    while (a) { if (a.userData && a.userData.head && (a.userData.arms || a.userData.animal)) c = 1; if (setOf.has(a)) set = setOf.get(a); a = a.parent; }
    tags.push([c, o.userData.noInk ? 1 : 0, set]); });
  scene.add(sky, sun, sun.target, hemi);
  return { before, merged, made, dynN: dN.size, dynM: dM.size, tags };
});
console.log('set meshes', mstat.before, 'merged', mstat.merged, 'into', mstat.made, '| dynamic nodes', mstat.dynN, 'mats', mstat.dynM);
fs.writeFileSync(path.join(out, 'tags.json'), JSON.stringify(mstat.tags));

// 1) name nodes/materials, export GLB
const meta = await p.evaluate(async () => {
  const X = window.__x, THREE = window.__c.THREE; const { scene, sky, sun, hemi } = X;
  scene.remove(sky, sun, sun.target, hemi);
  const nodes = [], mats = [], fx = [], unlit = []; const mi = new Map();
  scene.traverse(o => { if (o === scene) return; o.name = 'n' + nodes.length; nodes.push(o);
    if (o.isMesh) { const m = o.material; if (!mi.has(m)) { mi.set(m, mats.length); m.name = 'm' + mats.length; mats.push(m); }
      if (m.blending === THREE.AdditiveBlending) fx.push(nodes.length - 1); } });
  window.__nodes = nodes; window.__mats = mats;
  const { GLTFExporter } = await import('three/addons/exporters/GLTFExporter.js');
  const buf = await new GLTFExporter().parseAsync(scene, { binary: true, onlyVisible: false, maxTextureSize: 2048 });
  window.__glb = new Uint8Array(buf);
  scene.add(sky, sun, sun.target, hemi);
  return { nodes: nodes.length, mats: mats.length, fx, size: buf.byteLength,
    kinds: nodes.map(o => o.isMesh ? (o.material.isMeshBasicMaterial ? 'b' : 'm') : 'g') };
});
console.log('nodes', meta.nodes, 'materials', meta.mats, 'glb MB', (meta.size / 1e6).toFixed(1));
const chunks = []; const CH = 4 << 20;
for (let o = 0; o < meta.size; o += CH) chunks.push(Buffer.from(await p.evaluate(([o, n]) => { const a = window.__glb.subarray(o, o + n); let s = ''; for (let i = 0; i < a.length; i += 32768) s += String.fromCharCode.apply(null, a.subarray(i, i + 32768)); return btoa(s); }, [o, CH]), 'base64'));
fs.writeFileSync(path.join(out, 'scene.glb'), Buffer.concat(chunks));

// 2) per-frame state diffs
const DUR = await p.evaluate(() => window.DURATION);
await p.evaluate(() => { window.__prevN = []; window.__prevM = []; });
const ws = fs.createWriteStream(path.join(out, 'states.jsonl'));
const t0 = Date.now();
for (let f0 = 0; f0 < DUR; f0 += 20) {
  const res = await p.evaluate(([f0, f1]) => {
    const X = window.__x, nodes = window.__nodes, mats = window.__mats, rows = [];
    const r5 = x => Math.round(x * 1e5) / 1e5, hex = c => '#' + c.getHexString();
    for (let f = f0; f < f1; f++) {
      const look = X.prep(f); const n = {}, m = {};
      nodes.forEach((o, i) => { o.updateMatrix(); const v = o.visible ? Array.from(o.matrix.elements, r5) : 0; const k = v ? v.join(',') : '0'; if (window.__prevN[i] !== k) { window.__prevN[i] = k; n[i] = v; } });
      mats.forEach((mt, i) => { const v = [hex(mt.color), mt.emissive ? hex(mt.emissive) : null, r5(mt.emissiveIntensity ?? 0), r5(mt.opacity), mt.visible ? 1 : 0]; const k = v.join(','); if (window.__prevM[i] !== k) { window.__prevM[i] = k; m[i] = v; } });
      X.cam.updateMatrixWorld(true); const su = X.sky.material.uniforms;
      const row = { f, n, m, cam: Array.from(X.cam.matrixWorld.elements, r5), fov: X.cam.fov, focus: look.focus ?? null, ap: look.aperture ?? 0, set: look.set,
        sun: [hex(X.sun.color), X.sun.intensity, X.SUN_DIR.x, X.SUN_DIR.y, X.SUN_DIR.z], hemi: [hex(X.hemi.color), hex(X.hemi.groundColor), X.hemi.intensity],
        fog: [hex(X.FOG.color), X.FOG.near, X.FOG.far], sky: [hex(su.top.value), hex(su.mid.value), hex(su.hor.value)], tint: look.tint ?? null, sat: look.sat ?? null };
      if (look.set === 'lab') row.ecg = X.ECG.c.toDataURL('image/png');
      rows.push(row);
    }
    return rows;
  }, [f0, Math.min(DUR, f0 + 20)]);
  for (const r of res) { if (r.ecg) { fs.writeFileSync(path.join(out, 'ecg', `e${String(r.f).padStart(5, '0')}.png`), Buffer.from(r.ecg.split(',')[1], 'base64')); r.ecg = 1; } ws.write(JSON.stringify(r) + '\n'); }
}
ws.end(); await new Promise(r => ws.on('finish', r));
fs.writeFileSync(path.join(out, 'meta.json'), JSON.stringify({ ...meta, dur: DUR }));
console.log('states for', DUR, 'frames in', ((Date.now() - t0) / 1000).toFixed(1), 's');
await b.close(); srv.kill();
