// Vox-style desk collage renderer (Canvas 2D). Everything is a pure function of the frame number.
export const W = 1920, H = 1080;
export const YEL = '#FFD43B', RED = '#E0473B', INK = '#141210';

// ---------- deterministic noise ----------
function rng(seed) { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ramp = (f, a, b) => clamp((f - a) / (b - a));
export const easeOut = t => 1 - Math.pow(1 - clamp(t), 3);
export const easeInOut = t => { t = clamp(t); return t * t * (3 - 2 * t); };
const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };

// ---------- static textures: desk, paper, grain ----------
export function makeDesk() {
  const c = cv(W + 400, H + 300), g = c.getContext('2d'), r = rng(11);
  g.fillStyle = '#3b2416'; g.fillRect(0, 0, c.width, c.height);
  for (let y = 0; y < c.height; y += 150) { // planks
    const base = 0.8 + r() * 0.35; g.fillStyle = `rgb(${70 * base | 0},${43 * base | 0},${26 * base | 0})`; g.fillRect(0, y, c.width, 148);
    for (let i = 0; i < 90; i++) { g.strokeStyle = `rgba(${20 + r() * 40},${10 + r() * 20},5,${0.15 + r() * 0.25})`; g.lineWidth = 1 + r() * 2.5; g.beginPath(); const yy = y + r() * 148;
      g.moveTo(0, yy); for (let x = 0; x <= c.width; x += 80) g.lineTo(x, yy + Math.sin(x * 0.004 + i) * 6 + (r() - 0.5) * 3); g.stroke(); }
    for (let k = 0; k < 2; k++) { const kx = r() * c.width, ky = y + 30 + r() * 90; const gr = g.createRadialGradient(kx, ky, 2, kx, ky, 30 + r() * 20); gr.addColorStop(0, 'rgba(20,10,4,0.55)'); gr.addColorStop(1, 'rgba(20,10,4,0)'); g.fillStyle = gr; g.beginPath(); g.ellipse(kx, ky, 60, 18, 0, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(10,5,2,0.8)'; g.fillRect(0, y + 147, c.width, 3);
  }
  return c;
}
export function makePaper(w, h, seed = 3) {
  const c = cv(w, h), g = c.getContext('2d'), r = rng(seed);
  g.fillStyle = '#e9dcbc'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 26; i++) { const x = r() * w, y = r() * h, rad = 80 + r() * 260; const gr = g.createRadialGradient(x, y, 0, x, y, rad);
    gr.addColorStop(0, `rgba(${150 + r() * 40},${115 + r() * 30},60,${0.05 + r() * 0.08})`); gr.addColorStop(1, 'rgba(150,115,60,0)'); g.fillStyle = gr; g.fillRect(x - rad, y - rad, rad * 2, rad * 2); }
  for (let i = 0; i < 2200; i++) { g.fillStyle = `rgba(90,65,30,${r() * 0.06})`; g.fillRect(r() * w, r() * h, 1 + r() * 3, 1); }
  for (let i = 0; i < 160; i++) { g.strokeStyle = `rgba(120,95,60,${r() * 0.08})`; g.lineWidth = 1; g.beginPath(); const x = r() * w, y = r() * h; g.moveTo(x, y); g.lineTo(x + (r() - 0.5) * 40, y + (r() - 0.5) * 10); g.stroke(); }
  const e = g.createLinearGradient(0, 0, 0, h); e.addColorStop(0, 'rgba(120,85,40,0.25)'); e.addColorStop(0.06, 'rgba(120,85,40,0)'); e.addColorStop(0.94, 'rgba(120,85,40,0)'); e.addColorStop(1, 'rgba(120,85,40,0.28)'); g.fillStyle = e; g.fillRect(0, 0, w, h);
  const e2 = g.createLinearGradient(0, 0, w, 0); e2.addColorStop(0, 'rgba(120,85,40,0.22)'); e2.addColorStop(0.05, 'rgba(120,85,40,0)'); e2.addColorStop(0.95, 'rgba(120,85,40,0)'); e2.addColorStop(1, 'rgba(120,85,40,0.24)'); g.fillStyle = e2; g.fillRect(0, 0, w, h);
  return c;
}
export function makeGrain(n = 6) { return Array.from({ length: n }, (_, k) => { const c = cv(W / 2, H / 2), g = c.getContext('2d'); const id = g.createImageData(c.width, c.height), r = rng(100 + k);
  for (let i = 0; i < id.data.length; i += 4) { const v = 128 + (r() - 0.5) * 120; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; } g.putImageData(id, 0, 0); return c; }); }
// aged photo: desaturate a little toward sepia-neutral, lift blacks, soften
export function agePhoto(img, sepia = 0.25) { const c = cv(img.naturalWidth || img.width, img.naturalHeight || img.height), g = c.getContext('2d');
  g.filter = `sepia(${sepia}) saturate(0.85) contrast(1.04) brightness(0.98)`; g.drawImage(img, 0, 0); g.filter = 'none';
  g.fillStyle = 'rgba(40,28,15,0.06)'; g.fillRect(0, 0, c.width, c.height); return c; }

// ---------- drawing helpers ----------
// photo card: thin black film-frame border + soft shadow, optional tape strip; drawn centred at (x,y), width w
export function card(g, img, x, y, w, rot = 0, o = {}) {
  const h = w * (img.height / img.width); const b = o.border ?? 7;
  g.save(); g.translate(x, y); g.rotate(rot);
  g.shadowColor = 'rgba(0,0,0,0.5)'; g.shadowBlur = 38; g.shadowOffsetX = 10; g.shadowOffsetY = 16;
  g.fillStyle = INK; g.fillRect(-w / 2 - b, -h / 2 - b, w + 2 * b, h + 2 * b);
  g.shadowColor = 'transparent'; g.shadowBlur = 0; g.shadowOffsetX = g.shadowOffsetY = 0;
  if (o.crop) { const [sx, sy, sw, sh] = o.crop; g.drawImage(img, sx * img.width, sy * img.height, sw * img.width, sh * img.height, -w / 2, -h / 2, w, h); }
  else g.drawImage(img, -w / 2, -h / 2, w, h);
  if (o.tape !== false) { g.rotate(-0.06); g.fillStyle = 'rgba(236,226,196,0.78)'; g.fillRect(-55, -h / 2 - b - 18, 110, 34); g.strokeStyle = 'rgba(150,130,90,0.25)'; g.lineWidth = 1; g.strokeRect(-55, -h / 2 - b - 18, 110, 34); }
  g.restore(); return h;
}
// slide-in transform for an element appearing at frame f0 (from a side), returns {x,y,rot,alpha} offsets
export function slide(f, f0, from = [0, 260], dur = 16, rot0 = 0.05) { const k = easeOut(ramp(f, f0, f0 + dur)); return { dx: from[0] * (1 - k), dy: from[1] * (1 - k), rot: rot0 * (1 - k), a: clamp(k * 1.6) }; }
// yellow highlighter swipe (multiply), wiped in from the left
export function highlighter(g, x, y, w, h, k, rot = -0.02) { if (k <= 0) return; g.save(); g.translate(x, y); g.rotate(rot); g.globalCompositeOperation = 'multiply'; g.globalAlpha = 0.85; g.fillStyle = YEL;
  const ww = w * easeOut(k); g.beginPath(); g.moveTo(-w / 2, -h / 2 + 3); g.lineTo(-w / 2 + ww, -h / 2); g.lineTo(-w / 2 + ww, h / 2 - 2); g.lineTo(-w / 2, h / 2); g.closePath(); g.fill(); g.restore(); }
// highlighter blob (elliptical area) for maps
export function highlightArea(g, x, y, rx, ry, k) { if (k <= 0) return; g.save(); g.globalCompositeOperation = 'multiply'; g.globalAlpha = 0.6 * easeOut(k); g.fillStyle = YEL; g.beginPath(); g.ellipse(x, y, rx * (0.7 + 0.3 * easeOut(k)), ry * (0.7 + 0.3 * easeOut(k)), -0.15, 0, 7); g.fill(); g.restore(); }
// red route line drawn along points with progress k
export function route(g, pts, k, width = 7) { if (k <= 0) return; let total = 0; const seg = []; for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(d); total += d; }
  let rem = total * clamp(k); g.save(); g.strokeStyle = RED; g.lineWidth = width; g.lineCap = 'round'; g.lineJoin = 'round'; g.setLineDash([]); g.beginPath(); g.moveTo(...pts[0]);
  for (let i = 1; i < pts.length && rem > 0; i++) { const t = Math.min(1, rem / seg[i - 1]); g.lineTo(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * t, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * t); rem -= seg[i - 1]; }
  g.stroke(); g.restore(); }
export function arrow(g, x0, y0, x1, y1, k, width = 9) { if (k <= 0) return; const kk = easeOut(k); const x = x0 + (x1 - x0) * kk, y = y0 + (y1 - y0) * kk; g.save(); g.strokeStyle = RED; g.fillStyle = RED; g.lineWidth = width; g.lineCap = 'round';
  g.beginPath(); g.moveTo(x0, y0); g.lineTo(x, y); g.stroke(); const a = Math.atan2(y1 - y0, x1 - x0); g.beginPath(); g.moveTo(x + Math.cos(a) * 18, y + Math.sin(a) * 18); g.lineTo(x + Math.cos(a + 2.5) * 30, y + Math.sin(a + 2.5) * 30); g.lineTo(x + Math.cos(a - 2.5) * 30, y + Math.sin(a - 2.5) * 30); g.closePath(); g.fill(); g.restore(); }
// red dot with a white bold condensed caps label on a black tag, joined by a thin leader line
export function placeDot(g, x, y, label, k, dir = [120, -70], size = 40) { if (k <= 0) return; const kk = easeOut(k);
  g.save(); g.fillStyle = RED; g.strokeStyle = '#fff'; g.lineWidth = 4; g.beginPath(); g.arc(x, y, 14 * Math.min(1, kk * 1.4), 0, 7); g.fill(); g.stroke();
  const lk = clamp((k - 0.25) / 0.5); if (lk > 0) { const lx = x + dir[0] * easeOut(lk), ly = y + dir[1] * easeOut(lk); g.strokeStyle = INK; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x, y); g.lineTo(lx, ly); g.stroke();
    if (lk >= 1 || lk > 0.6) { g.font = `700 ${size}px Oswald`; const tw = g.measureText(label).width; const bx = dir[0] >= 0 ? lx : lx - tw - 28, by = ly - size * 0.75; const a = clamp((lk - 0.6) / 0.4);
      g.globalAlpha = a; g.fillStyle = INK; g.fillRect(bx, by, tw + 28, size * 1.5); g.fillStyle = '#fff'; g.textBaseline = 'middle'; g.fillText(label, bx + 14, by + size * 0.78); } }
  g.restore(); }
// kinetic title: black bold condensed caps + optional italic serif "(year)", yellow strip behind one word; words rise in
export function kinetic(g, x, y, words, f, f0, o = {}) { const size = o.size || 120; const year = o.year; const hi = o.hi ?? -1;
  g.save(); g.textBaseline = 'alphabetic'; g.font = `700 ${size}px Oswald`; const sp = size * 0.22;
  const widths = words.map(w => g.measureText(w).width); g.font = `italic 700 ${size * 0.78}px "Playfair Display"`; const yw = year ? g.measureText(`(${year})`).width : 0;
  const total = widths.reduce((a, b) => a + b, 0) + sp * (words.length - 1) + (year ? sp + yw : 0);
  let cx = o.align === 'left' ? x : x - total / 2;
  words.forEach((w, i) => { const t0 = f0 + i * 4; const k = easeOut(ramp(f, t0, t0 + 12));
    if (i === hi) highlighter(g, cx + widths[i] / 2, y - size * 0.36, widths[i] + 26, size * 0.62, ramp(f, t0 + 6, t0 + 18));
    g.globalAlpha = clamp(k * 1.5); g.fillStyle = INK; g.font = `700 ${size}px Oswald`; g.fillText(w, cx, y + (1 - k) * 40); cx += widths[i] + sp; });
  if (year) { const t0 = f0 + words.length * 4 + 2; const k = easeOut(ramp(f, t0, t0 + 12)); g.globalAlpha = clamp(k * 1.5); g.fillStyle = INK; g.font = `italic 700 ${size * 0.78}px "Playfair Display"`; g.fillText(`(${year})`, cx, y + (1 - k) * 40); }
  g.restore(); }
