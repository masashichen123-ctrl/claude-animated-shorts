// YouTube thumbnail (1920x1080, exported at 1280x720): same desk/paper collage language as the video
import { W, H, YEL, RED, INK, makeDesk, makePaper, makeGrain, agePhoto, card, highlighter, placeDot, arrow } from './collage.js';
const c = document.createElement('canvas'); c.width = W; c.height = H; document.body.appendChild(c); const g = c.getContext('2d');
const IMG = {}; for (const n of ['fire1969', 'pa_map']) { const im = new Image(); im.src = `./assets/${n}.jpg`; await im.decode(); IMG[n] = agePhoto(im, n === 'pa_map' ? 0.1 : 0.25); }
await document.fonts.load('700 120px Oswald'); await document.fonts.load('italic 700 90px "Playfair Display"');
const DESK = makeDesk(), PAPER = makePaper(1700, 1000), NOTE = makePaper(1100, 260, 9), GRAIN = makeGrain(1);
g.drawImage(DESK, 0, 0, W, H);
g.save(); g.shadowColor = 'rgba(0,0,0,0.55)'; g.shadowBlur = 50; g.shadowOffsetY = 18; g.translate(960, 540); g.rotate(-0.008); g.drawImage(PAPER, -900, -505, 1800, 1010); g.restore();
// hero photo: the 1969 smoking ground, contrast pushed for small sizes
g.save(); g.filter = 'contrast(1.25) brightness(1.05)'; card(g, IMG.fire1969, 560, 545, 800, -0.03, { tape: true }); g.restore();
g.save(); g.globalCompositeOperation = 'screen'; const gl = g.createRadialGradient(400, 560, 10, 400, 560, 230); gl.addColorStop(0, 'rgba(255,140,40,0.75)'); gl.addColorStop(1, 'rgba(255,90,20,0)'); g.fillStyle = gl; g.fillRect(150, 330, 500, 460); g.restore();
// red ring + arrow on the smoke
g.save(); g.strokeStyle = RED; g.lineWidth = 12; g.beginPath(); g.ellipse(470, 520, 170, 120, -0.2, 0, 7); g.stroke(); g.restore();
arrow(g, 900, 250, 650, 430, 1, 14);
// headline on a paper note
function noteAt(x, y, w, h, rot) { g.save(); g.translate(x, y); g.rotate(rot); g.shadowColor = 'rgba(0,0,0,0.45)'; g.shadowBlur = 30; g.shadowOffsetX = 8; g.shadowOffsetY = 12; g.drawImage(NOTE, -w / 2, -h / 2, w, h); g.restore(); }
function line(text, x, y, size, rot, hi) { g.save(); g.translate(x, y); g.rotate(rot); g.font = `700 ${size}px Oswald`; const w = g.measureText(text).width;
  if (hi) highlighter(g, 0, -size * 0.36, w + 40, size * 0.66, 1, 0); g.fillStyle = INK; g.textAlign = 'center'; g.fillText(text, 0, 0); g.restore(); return w; }
noteAt(1425, 430, 960, 600, 0.02);
line('STILL', 1425, 330, 190, 0.02, false);
line('BURNING', 1430, 550, 215, 0.02, true);
g.save(); g.translate(1430, 680); g.rotate(0.02); g.font = 'italic 700 84px "Playfair Display"'; g.fillStyle = INK; g.textAlign = 'center'; g.fillText('(since 1962)', 0, 0); g.restore();
// map inset with the Centralia dot
g.save(); card(g, IMG.pa_map, 1690, 880, 330, 0.035, { tape: false, crop: [1030 / 1920, 600 / 1547, 600 / 1920, 494 / 1547] }); g.restore();
placeDot(g, 1690, 875, 'CENTRALIA, PA', 1, [-170, 30], 42);
// finish: vignette + grain
const v = g.createRadialGradient(960, 540, 380, 960, 540, 1150); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.5)'); g.fillStyle = v; g.fillRect(0, 0, W, H);
g.save(); g.globalAlpha = 0.1; g.globalCompositeOperation = 'overlay'; g.drawImage(GRAIN[0], 0, 0, W, H); g.restore();
window.ready = true;
