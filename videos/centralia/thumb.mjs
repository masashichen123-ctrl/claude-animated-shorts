import { createRequire } from 'module'; import fs from 'fs'; import { spawn } from 'child_process';
const require = createRequire(import.meta.url); const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const srv = spawn('python3', ['-m', 'http.server', '8921', '--bind', '127.0.0.1'], { cwd: new URL('.', import.meta.url).pathname, stdio: 'ignore' }); await new Promise(r => setTimeout(r, 700));
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); p.on('pageerror', e => console.error(e.message));
await p.goto('http://127.0.0.1:8921/thumb.html'); await p.waitForFunction(() => window.ready === true, null, { timeout: 60000 });
const d = await p.evaluate(() => document.querySelector('canvas').toDataURL('image/png')); fs.mkdirSync('out', { recursive: true }); fs.writeFileSync('out/thumb_full.png', Buffer.from(d.split(',')[1], 'base64'));
await b.close(); srv.kill();
