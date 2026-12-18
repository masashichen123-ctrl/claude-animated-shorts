// node collide.mjs : reports overlapping vehicles (and people inside vehicles they don't drive) per frame
import { createRequire } from 'module'; import { spawn } from 'child_process';
const require = createRequire(import.meta.url);
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const port = '8742';
const srv = spawn('python3', ['-m', 'http.server', port, '--bind', '127.0.0.1'], { cwd: new URL('.', import.meta.url).pathname, stdio: 'ignore' });
await new Promise(r => setTimeout(r, 700));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await b.newPage({ viewport: { width: 90, height: 160 } });
p.on('pageerror', e => console.error('[pageerror]', e.message));
await p.goto(`http://127.0.0.1:${port}/index.html?h=160`);
await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
const res = await p.evaluate(() => {
  const c = window.__c, T = c.THREE, out = [];
  const shown = o => { for (let x = o; x; x = x.parent) if (!x.visible) return false; return true; };
  const V = [...c.old.map((o, i) => ['old' + i, o]), ...c.used.map((o, i) => ['used' + i, o]), ...c.yc.map((o, i) => ['yc' + i, o]), ['rivalCab', c.rivalCab], ...c.taxis.map((o, i) => ['taxi' + i, o]), ['fake', c.fake], ...c.cars.map((o, i) => ['car' + i, o])];
  for (let f = 0; f < window.DURATION; f++) {
    window.__x.prep(f); window.__x.scene.updateMatrixWorld(true);
    const bx = V.filter(([, o]) => shown(o)).map(([n, o]) => { const bb = new T.Box3().setFromObject(o); bb.expandByScalar(-0.1); return [n, bb]; });
    for (let i = 0; i < bx.length; i++) for (let j = i + 1; j < bx.length; j++) if (bx[i][1].intersectsBox(bx[j][1])) out.push(f + ' ' + bx[i][0] + ' x ' + bx[j][0]);
  }
  return out;
});
const runs = {}; for (const s of res) { const [f, ...k] = s.split(' '); const key = k.join(' '); (runs[key] ??= []).push(+f); }
for (const [k, fs] of Object.entries(runs)) console.log(k, fs[0] + '-' + fs[fs.length - 1], '(' + fs.length + ' frames)');
console.log('done', res.length); await b.close(); srv.kill();
