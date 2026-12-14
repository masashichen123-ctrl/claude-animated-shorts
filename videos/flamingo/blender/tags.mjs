// Per-node tags for the Blender look pass: c = part of a stickman, i = no ink, set name of the top-level set.
// node blender/tags.mjs [port]  -> blender/build/tags.json (same traversal order as export.mjs)
import { createRequire } from 'module'; import fs from 'fs'; import { spawn } from 'child_process'; import path from 'path';
const require = createRequire(import.meta.url);
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const port = process.argv[2] || '8891';
const root = new URL('..', import.meta.url).pathname;
const srv = spawn('python3', ['-m', 'http.server', port, '--bind', '127.0.0.1'], { cwd: root, stdio: 'ignore' });
await new Promise(r => setTimeout(r, 700));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage({ viewport: { width: 270, height: 480 } });
await p.goto(`http://127.0.0.1:${port}/index.html?h=480`);
await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
const tags = await p.evaluate(() => {
  const X = window.__x; const { scene, sky, sun, hemi, SETS } = X;
  scene.remove(sky, sun, sun.target, hemi);
  const setOf = new Map(Object.entries(SETS).map(([k, s]) => [s, k]));
  const out = [];
  scene.traverse(o => { if (o === scene) return;
    let c = 0, set = '', a = o;
    while (a) { if (a.userData && a.userData.head && (a.userData.arms || a.userData.segs || a.userData.eyes)) c = 1; /* stickmen, flamingos, chicks */ if (setOf.has(a)) set = setOf.get(a); a = a.parent; }
    out.push([c, o.userData.noInk ? 1 : 0, set]); });
  return out;
});
fs.writeFileSync(path.join(root, 'blender/build/tags.json'), JSON.stringify(tags));
const meta = JSON.parse(fs.readFileSync(path.join(root, 'blender/build/meta.json')));
console.log('tags', tags.length, 'meta nodes', meta.nodes, 'chars', tags.filter(t => t[0]).length);
await b.close(); srv.kill();
