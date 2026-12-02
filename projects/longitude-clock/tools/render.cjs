// Render frames [start,end) to an MP4 (video only): node tools/render.cjs <scale> <out.mp4> [start] [end]
const { chromium } = require('playwright'); const serve = require('./serve.cjs'); const { spawn } = require('child_process');
(async () => {
  const [scale = '1', outFile, s0, s1] = process.argv.slice(2);
  const srv = await serve(); const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage(); p.on('pageerror', e => console.log('PAGE ERROR', e.message));
  await p.goto(`http://localhost:${port}/scenes/index.html?scale=${scale}`);
  const info = (await p.waitForFunction(() => window.ready, null, { timeout: 180000 }), await p.evaluate(() => window.ready));
  const start = parseInt(s0 || '0'), end = Math.min(parseInt(s1 || info.frames), info.frames);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30', outFile], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let f = start; f < end; f++) {
    const d = await p.evaluate(f => window.renderFrame(f), f);
    const buf = Buffer.from(d.split(',')[1], 'base64');
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - start) % 150 === 0) console.log(`${outFile}: frame ${f}/${end} ${((Date.now() - t0) / (f - start + 1)).toFixed(0)} ms/f`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  await b.close(); srv.close(); console.log('done', outFile, (Date.now() - t0) / 1000, 's');
})();
