// node audit.mjs [step=2] [from=0] [to=DUR-1]
// Renders every <step>th frame and reports characters and signs that are cut by the frame edge.
import { createRequire } from 'module'; import fs from 'fs'; import { spawn } from 'child_process';
const require = createRequire(import.meta.url);
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const [step = '2', from = '0', to = '-1'] = process.argv.slice(2);
const port = '8741', h = 480;
const srv = spawn('python3', ['-m', 'http.server', port, '--bind', '127.0.0.1'], { cwd: new URL('.', import.meta.url).pathname, stdio: 'ignore' });
await new Promise(r => setTimeout(r, 700));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage({ viewport: { width: 270, height: h } });
p.on('pageerror', e => console.error('[pageerror]', e.message));
await p.goto(`http://127.0.0.1:${port}/index.html?h=${h}`);
await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
const D = await p.evaluate(() => window.DURATION);
const last = +to < 0 ? D - 1 : +to;
const out = [];
for (let f = +from; f <= last; f += +step) {
  const r = await p.evaluate(f => {
    window.renderFrame(f);
    const c = window.__c, T = c.THREE, cam = c.cam; cam.updateMatrixWorld(); cam.updateProjectionMatrix();
    const shown = o => { for (let x = o; x; x = x.parent) if (!x.visible) return false; return true; };
    const proj = (box) => {
      const pts = []; for (const x of [box.min.x, box.max.x]) for (const y of [box.min.y, box.max.y]) for (const z of [box.min.z, box.max.z]) pts.push(new T.Vector3(x, y, z));
      const cs = pts.map(q => q.clone().applyMatrix4(cam.matrixWorldInverse));
      if (cs.every(q => q.z > -cam.near)) return null; // fully behind camera
      const behind = cs.some(q => q.z > -cam.near);
      const s = pts.map(q => q.clone().project(cam));
      const xs = s.map(q => q.x), ys = s.map(q => q.y);
      const dist = -Math.max(...cs.map(q => q.z));
      return { x0: Math.min(...xs), x1: Math.max(...xs), y0: Math.min(...ys), y1: Math.max(...ys), behind, dist };
    };
    const issues = [];
    const check = (name, box, kind) => {
      const q = proj(box); if (!q) return;
      const w = q.x1 - q.x0, hh = q.y1 - q.y0;
      if (q.x1 < -1 || q.x0 > 1 || q.y1 < -1 || q.y0 > 1) return; // fully off-screen: fine
      if (!q.behind && w * hh < 0.0016) return; // tiny background object
      const cut = []; const m = 0.0;
      if (q.x0 < -1 - m) cut.push('L' + Math.round((-1 - q.x0) / w * 100));
      if (q.x1 > 1 + m) cut.push('R' + Math.round((q.x1 - 1) / w * 100));
      if (q.y1 > 1 + m) cut.push('T' + Math.round((q.y1 - 1) / hh * 100));
      if (q.y0 < -1 - m) cut.push('B' + Math.round((-1 - q.y0) / hh * 100));
      if (q.behind) cut.push('behindcam');
      if (cut.length) issues.push(`${kind}:${name}[${cut.join(',')}] d${q.dist.toFixed(1)} sz${(w * hh / 4 * 100).toFixed(0)}%`);
    };
    const names = new Map([[c.maya, 'maya'], [c.cyr, 'cyr'], [c.driver, 'driver'], [c.busDriver, 'busDriver']]);
    c.experts.forEach((e, i) => names.set(e, 'expert' + i)); c.drivers.forEach((e, i) => names.set(e, 'drv' + i)); c.kids.forEach((e, i) => names.set(e, 'kid' + i));
    for (const ch of c.cast) {
      if (!shown(ch)) continue; ch.updateMatrixWorld(true);
      const box = new T.Box3().setFromObject(ch); if (box.isEmpty()) continue;
      const head = box.clone(); head.min.y = box.max.y - (box.max.y - box.min.y) * 0.32;
      check(names.get(ch), head, 'HEAD');
      const body = box.clone(); body.max.y = head.min.y;
      check(names.get(ch), body, 'body');
    }
    const RX = /^(ttxt|sign|stop8|busstop|cal)/;
    c.scene.traverse(o => {
      if (!o.isMesh || !o.material || !o.material.map || !RX.test(o.material.map.name || '')) return;
      if (!shown(o)) return; o.updateMatrixWorld(true);
      check(o.material.map.name.slice(0, 18), new T.Box3().setFromObject(o), 'TEXT');
    });
    return issues;
  }, f);
  if (r.length) out.push(`${f}: ${r.join(' | ')}`);
}
fs.writeFileSync('/tmp/claude-0/audit.txt', out.join('\n') + '\n');
console.log(out.join('\n'));
await b.close(); srv.kill();
