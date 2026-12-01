// render the outgoing shot for every cross-dissolve frame into out/xf/, then blend.py mixes them into out/full/
import { createRequire } from 'module'; import fs from 'fs'; import { spawn } from 'child_process';
const require = createRequire(import.meta.url);
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const port = process.argv[2] || '8790', h = 1920, W = 1080;
fs.mkdirSync('out/xf', { recursive: true });
const srv = spawn('python3', ['-m', 'http.server', port, '--bind', '127.0.0.1'], { cwd: new URL('.', import.meta.url).pathname, stdio: 'ignore' });
await new Promise(r => setTimeout(r, 700));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage({ viewport: { width: W, height: h } });
p.on('pageerror', e => console.error('[pageerror]', e.message));
await p.goto(`http://127.0.0.1:${port}/index.html?h=${h}`);
await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
const XF = await p.evaluate(() => window.XF);
const plan = [];
for (const [s, len] of XF.filter(([s]) => s >= +(process.env.XF_FROM || 800))) { const prev = await p.evaluate(f => window.shotIndexAt(f), s - 1); const a = s - Math.floor(len / 2);
  for (let k = 0; k < len; k++) plan.push({ f: a + k, prev, alpha: (k + 0.5) / len }); }
for (const q of plan) {
  const data = await p.evaluate(([f, i]) => { window.renderFrame(f, i); return document.querySelector('canvas').toDataURL('image/png'); }, [q.f, q.prev]);
  fs.writeFileSync(`out/xf/f${String(q.f).padStart(5, '0')}.png`, Buffer.from(data.split(',')[1], 'base64'));
}
fs.writeFileSync('out/xf/plan.json', JSON.stringify(plan));
console.log('xf frames', plan.length);
await b.close(); srv.kill();
