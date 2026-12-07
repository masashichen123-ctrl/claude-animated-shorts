// node render.mjs <outDir> <frames: "0-149" or "10,60,120"> [height=1920] [port=8731]
import { createRequire } from 'module'; import fs from 'fs'; import { spawn } from 'child_process';
const require = createRequire(import.meta.url);
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const [out, spec, h = '1920', port = '8731', extra = ''] = process.argv.slice(2);
const frames = spec.includes('-') ? (() => { const [a, b] = spec.split('-').map(Number); return Array.from({ length: b - a + 1 }, (_, i) => a + i); })() : spec.split(',').map(Number);
fs.mkdirSync(out, { recursive: true });
const srv = spawn('python3', ['-m', 'http.server', port, '--bind', '127.0.0.1'], { cwd: new URL('.', import.meta.url).pathname, stdio: 'ignore' });
await new Promise(r => setTimeout(r, 700));
const W = Math.round(+h * 9 / 16);
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage({ viewport: { width: W, height: +h } });
p.on('console', m => { if (m.type() === 'error') console.error('[page]', m.text()); });
p.on('pageerror', e => console.error('[pageerror]', e.message));
await p.goto(`http://127.0.0.1:${port}/index.html?h=${h}${extra}`);
await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
const t0 = Date.now();
for (const f of frames) {
  const data = await p.evaluate(f => { window.renderFrame(f); return document.getElementById('out').toDataURL('image/png'); }, f);
  fs.writeFileSync(`${out}/f${String(f).padStart(5, '0')}.png`, Buffer.from(data.split(',')[1], 'base64'));
}
console.log(`${frames.length} frames in ${((Date.now() - t0) / 1000).toFixed(1)} s`);
await b.close(); srv.kill();
