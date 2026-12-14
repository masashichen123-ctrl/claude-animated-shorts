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
  return { nodes: nodes.length, mats: mats.length, fx, size: buf.byteLength, rough: mats.map(m => m.userData.rough ?? null),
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
