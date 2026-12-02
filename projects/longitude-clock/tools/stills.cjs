// Render stills: node tools/stills.cjs <outPrefix> <t1,t2,...seconds> [scale]
const { chromium } = require('playwright'); const serve = require('./serve.cjs'); const fs = require('fs');
(async () => {
  const [prefix, times, scale = '0.5'] = process.argv.slice(2);
  const srv = await serve(); const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage(); p.on('pageerror', e => console.log('PAGE ERROR', e.message)); p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') console.log('page:', m.text().slice(0, 300)); });
  await p.goto(`http://localhost:${port}/scenes/index.html?scale=${scale}`);
  const info = (await p.waitForFunction(() => window.ready, null, { timeout: 180000 }), await p.evaluate(() => window.ready)); console.log('ready', JSON.stringify(info));
  for (const s of times.split(',')) {
    const f = Math.round(parseFloat(s) * 30); const t0 = Date.now();
    const d = await p.evaluate(f => window.renderFrame(f), f);
    fs.writeFileSync(`${prefix}${s}.jpg`, Buffer.from(d.split(',')[1], 'base64')); console.log(s, 'ms', Date.now() - t0);
  }
  await b.close(); srv.close();
})();
