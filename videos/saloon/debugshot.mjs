// node debugshot.mjs out.png frame '{"pos":[..],"look":[..],"fov":40}'
import { createRequire } from 'module'; import fs from 'fs'; import { spawn } from 'child_process';
const require = createRequire(import.meta.url); const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const [out, f, dbg, port = '8770'] = process.argv.slice(2);
const srv = spawn('python3', ['-m', 'http.server', port, '--bind', '127.0.0.1'], { cwd: new URL('.', import.meta.url).pathname, stdio: 'ignore' }); await new Promise(r => setTimeout(r, 700));
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage({ viewport: { width: 540, height: 960 } }); p.on('pageerror', e => console.error(e.message));
await p.goto(`http://127.0.0.1:${port}/index.html?h=960`); await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
const data = await p.evaluate(([f, d]) => { window.DEBUG = JSON.parse(d); window.renderFrame(+f); return document.querySelector('canvas').toDataURL('image/jpeg', 0.85); }, [f, dbg]);
fs.writeFileSync(out, Buffer.from(data.split(',')[1], 'base64')); await b.close(); srv.kill();
