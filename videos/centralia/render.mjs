// node render.mjs <outDir> <frames "a-b" or "x,y,z"> [port]
import { createRequire } from 'module'; import fs from 'fs'; import { spawn } from 'child_process';
const require = createRequire(import.meta.url); const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const [out, spec, port = '8901'] = process.argv.slice(2);
const frames = spec.includes('-') ? (() => { const [a, b] = spec.split('-').map(Number); return Array.from({ length: b - a + 1 }, (_, i) => a + i); })() : spec.split(',').map(Number);
fs.mkdirSync(out, { recursive: true });
const srv = spawn('python3', ['-m', 'http.server', port, '--bind', '127.0.0.1'], { cwd: new URL('.', import.meta.url).pathname, stdio: 'ignore' }); await new Promise(r => setTimeout(r, 700));
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
p.on('pageerror', e => console.error('[pageerror]', e.message)); p.on('console', m => { if (m.type() === 'error') console.error('[page]', m.text()); });
await p.goto(`http://127.0.0.1:${port}/index.html`); await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
const t0 = Date.now();
for (const f of frames) { const data = await p.evaluate(f => { window.renderFrame(f); return document.querySelector('canvas').toDataURL('image/jpeg', 0.95); }, f);
  fs.writeFileSync(`${out}/f${String(f).padStart(5, '0')}.jpg`, Buffer.from(data.split(',')[1], 'base64')); }
console.log(`${frames.length} frames in ${((Date.now() - t0) / 1000).toFixed(1)} s`); await b.close(); srv.kill();
