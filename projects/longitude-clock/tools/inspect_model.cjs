// Turntable contact sheet of the Meshy GLB: node tools/inspect_model.cjs out.png
const { chromium } = require('playwright'); const serve = require('./serve.cjs'); const fs = require('fs');
(async () => {
  const srv = await serve(); const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage(); p.on('console', m => console.log('page:', m.text())); p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto(`http://localhost:${port}/scenes/inspect.html`); await p.waitForFunction(() => window.ready, null, { timeout: 120000 });
  console.log(JSON.stringify(await p.evaluate(() => window.info)));
  const views = [[0, .25], [Math.PI / 2, .25], [Math.PI, .25], [-Math.PI / 2, .25], [0.6, 1.2], [0.6, -0.4]];
  const imgs = []; for (const [a, e] of views) imgs.push(await p.evaluate(([a, e]) => window.view(a, e), [a, e]));
  imgs.forEach((d, i) => fs.writeFileSync(`${process.argv[2]}_${i}.png`, Buffer.from(d.split(',')[1], 'base64')));
  await b.close(); srv.close();
})();
