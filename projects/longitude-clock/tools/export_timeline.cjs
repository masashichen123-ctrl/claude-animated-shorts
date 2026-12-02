// Export the picture timeline (shots, transitions, captions) for the sound mix and caption files.
const { chromium } = require('playwright'); const serve = require('./serve.cjs'); const fs = require('fs');
(async () => {
  const srv = await serve(); const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage(); await p.goto(`http://localhost:${port}/scenes/index.html?scale=0.25`);
  (await p.waitForFunction(() => window.ready, null, { timeout: 180000 }), await p.evaluate(() => window.ready));
  const tl = await p.evaluate(async () => { const m = await import('/scenes/timeline.js'); return { fps: m.FPS, vo: m.VO, duration: m.DURATION, shots: m.SHOTS, transitions: m.TRANSITIONS, captions: window.CAPS.map(c => ({ s: c.s, e: c.e, text: c.words.map(w => w.w).join(' ') })) }; });
  fs.writeFileSync('scenes/timeline.json', JSON.stringify(tl, null, 1));
  const ts = (x) => { const h = Math.floor(x / 3600), m = Math.floor(x / 60) % 60, s = Math.floor(x) % 60, ms = Math.round((x % 1) * 1000); return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')},${String(ms).padStart(3, '0')}`; };
  fs.writeFileSync('captions/captions.srt', tl.captions.map((c, i) => `${i + 1}\n${ts(c.s)} --> ${ts(c.e)}\n${c.text}\n`).join('\n'));
  fs.writeFileSync('captions/captions.vtt', 'WEBVTT\n\n' + tl.captions.map(c => `${ts(c.s).replace(',', '.')} --> ${ts(c.e).replace(',', '.')}\n${c.text}\n`).join('\n'));
  console.log('duration', tl.duration, 'shots', tl.shots.length, 'captions', tl.captions.length);
  await b.close(); srv.close();
})();
