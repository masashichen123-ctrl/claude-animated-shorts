import { W, H, YEL, RED, INK, clamp, ramp, easeOut, easeInOut, makeDesk, makePaper, makeGrain, agePhoto, card, slide, highlighter, highlightArea, route, arrow, placeDot, kinetic } from './collage.js';

const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H; document.body.appendChild(canvas);
const g = canvas.getContext('2d');
const NAMES = ['fire1969', 'pa_map', 'dump_burn', 'dump_city', 'landfill', 'firemen', 'mine_report2', 'mine_report1', 'coal', 'miner_tunnel', 'miners_homes', 'sinkhole', 'sinkhole2', 'capitol', 'abandoned'];
const IMG = {};
async function load(n) { for (const ext of ['jpg', 'png']) { try { const im = new Image(); im.src = `./assets/${n}.${ext}`; await im.decode(); IMG[n] = agePhoto(im, n === 'pa_map' || n.startsWith('mine_report') ? 0.1 : 0.3); return; } catch (e) {} } console.error('missing', n); }
await Promise.all(NAMES.map(load));
await document.fonts.load('700 120px Oswald'); await document.fonts.load('italic 700 90px "Playfair Display"');
const DESK = makeDesk(), PAPER = makePaper(1700, 1000), GRAIN = makeGrain(6);
const NOTE = makePaper(1100, 260, 9);

// ---------------- word frames (from the voiceover transcription, 30 fps) ----------------
const K = { forty: 0, feet: 10, beneath: 19, forest: 43, penn: 75, fire1: 112, burning: 135, sixty: 184, In: 238, may: 242, y1962: 251, centralia: 310, simple: 339, memorial: 387, landfill: 432, overflowing: 453,
  clean: 501, officials: 533, hired: 543, five: 555, firefighters: 583, set: 611, trash: 621, routine: 676, burned: 718, doused: 747, walked: 781, didnt: 820, pit: 851, above: 883, unsealed: 900, opening: 919,
  abandoned: 941, mine: 966, flames: 1009, tunnels: 1065, igniting: 1084, vein: 1114, anthracite: 1132, next: 1190, twenty: 1196, toxic: 1230, carbon: 1237, basements: 1287, sinkholes: 1319, backyards: 1344,
  by: 1384, y1984: 1386, federal: 1426, million: 1455, relocate: 1507, thousand: 1539, today: 1588, gone: 1635, experts: 1659, another: 1721, two50: 1730, so: 1803, END: 1890 };
export const DURATION = 1890;

// paper note with kinetic text on it (keeps black text legible over photos and maps)
function note(f, f0, x, y, w, h, rot = -0.015) { const s = slide(f, f0 - 4, [0, 120], 14, 0.03); if (s.a <= 0) return;
  g.save(); g.globalAlpha = s.a; g.translate(x + s.dx, y + s.dy); g.rotate(rot + s.rot); g.shadowColor = 'rgba(0,0,0,0.45)'; g.shadowBlur = 30; g.shadowOffsetX = 8; g.shadowOffsetY = 12;
  g.drawImage(NOTE, -w / 2, -h / 2, w, h); g.restore(); }
function textWidth(words, o) { const size = o.size || 120; g.save(); g.font = `700 ${size}px Oswald`; let w = words.reduce((a, s) => a + g.measureText(s).width, 0) + size * 0.22 * (words.length - 1);
  if (o.year) { g.font = `italic 700 ${size * 0.78}px "Playfair Display"`; w += size * 0.22 + g.measureText(`(${o.year})`).width; } g.restore(); return w; }
function kin(f, f0, x, y, words, o = {}) { const tw = textWidth(words, o); if (o.note !== false) note(f, f0, x, y - (o.size || 120) * 0.33, Math.max(tw + (o.size || 120) * 0.9, 0), o.nh || (o.size || 120) * 1.55, o.rot ?? -0.015); g.save(); g.translate(x, y); g.rotate(o.rot ?? -0.015); kinetic(g, 0, 0, words, f, f0, o); g.restore(); }
// a photo card that slides in at f0 and slides out after `out`
function photo(f, name, f0, x, y, w, rot = 0, from = [0, 300], o = {}) { const im = IMG[name]; if (!im) return; const s = slide(f, f0, from, 16, rot * 0.5 + 0.06);
  if (s.a <= 0) return; g.save(); g.globalAlpha = s.a; card(g, im, x + s.dx, y + s.dy, w, rot + s.rot, o); g.restore(); }

// ---------------- scenes ----------------
// each scene: a, b (frames), draw(f, t) in "paper space" (1920x1080), cam(f) -> {s, x, y} push-in centre
const SC = [];
const scene = (a, b, draw, cam, over) => SC.push({ a, b, draw, cam, over });
const push = (a, b, s0 = 1.0, s1 = 1.06, cx = 960, cy = 540) => f => ({ s: s0 + (s1 - s0) * easeInOut(ramp(f, a, b)), x: cx, y: cy });

// 1 opening: the 1969 mine-fire photo, 40 FEET
scene(0, 109, f => { photo(f, 'fire1969', -30, 650, 545, 640, -0.025, [0, 0]);
  kin(f, K.feet, 1290, 470, ['40', 'FEET'], { size: 170, hi: 0, nw: 620, nh: 250 });
  kin(f, K.beneath + 6, 1290, 700, ['BENEATH', 'THE', 'FOREST'], { size: 72, nw: 640, nh: 120, rot: 0.01 }); }, push(0, 109, 1.0, 1.05, 960, 540));
// 2 the 1850 map: zoom to Centralia, highlighter, red dot, 60+ YEARS
const MAPW = 1480, MX = 960, MY = 540; const mapPt = (px, py) => [MX - MAPW / 2 + px / 1920 * MAPW, MY - (MAPW * 1547 / 1920) / 2 + py / 1547 * (MAPW * 1547 / 1920)];
const CEN = mapPt(1330, 847);
scene(109, 238, f => { photo(f, 'pa_map', 109, MX, MY, MAPW, 0.004, [500, 0], { tape: false });
  highlightArea(g, CEN[0] - 6, CEN[1] - 4, 70, 46, ramp(f, 150, 166));
  placeDot(g, CEN[0], CEN[1], 'CENTRALIA', ramp(f, 158, 176), [90, -60], 24); },
  f => { const z = easeInOut(ramp(f, 118, 178)); return { s: 1 + z * 1.9, x: 960 + (CEN[0] - 960) * z, y: 540 + (CEN[1] - 540) * z }; },
  f => kin(f, K.sixty, 960, 930, ['60+', 'YEARS', 'BURNING'], { size: 110, hi: 0, nw: 900, nh: 170 }));
// 3 CENTRALIA, PA (1962)
scene(238, 297, f => { kin(f, K.In + 2, 960, 560, ['CENTRALIA,', 'PA'], { size: 150, year: '1962', hi: 0, nw: 1300, nh: 240 });
  kin(f, K.may, 960, 330, ['MAY'], { size: 80, nw: 300, nh: 120, rot: 0.02 }); }, push(238, 297, 1.0, 1.05));
// 4 the town: miners' homes
scene(297, 387, f => { photo(f, 'miners_homes', 297, 900, 500, 1080, -0.012, [0, 340]);
  kin(f, K.simple - 2, 1250, 960, ['A', 'SIMPLE', 'PROBLEM'], { size: 88, hi: 2, nw: 760, nh: 140 }); }, push(297, 387, 1.0, 1.06, 900, 500));
// 5 Memorial Day, the overflowing landfill
scene(387, 498, f => { photo(f, 'landfill', 387, 880, 560, 1060, 0.015, [-500, 0]);
  kin(f, K.memorial, 1300, 200, ['MEMORIAL', 'DAY'], { size: 96, year: '1962', hi: 0, nw: 820, nh: 150, rot: 0.012 });
  kin(f, K.overflowing - 4, 700, 950, ['OVERFLOWING', 'LANDFILL'], { size: 84, hi: 0, nw: 820, nh: 130 }); }, push(387, 498, 1.0, 1.06, 880, 560));
// 6 five volunteer firefighters
scene(498, 611, f => { photo(f, 'firemen', 499, 860, 500, 780, -0.018, [0, 360]);
  kin(f, K.five, 960, 935, ['5', 'VOLUNTEER', 'FIREFIGHTERS'], { size: 92, hi: 0, nw: 1060, nh: 150 }); }, push(498, 611, 1.0, 1.06, 820, 520));
// 7 set the trash on fire; a routine practice
scene(611, 714, f => { photo(f, 'dump_burn', 611, 780, 520, 1000, -0.02, [600, 0]);
  photo(f, 'dump_city', 650, 1380, 660, 640, 0.04, [400, 300]);
  kin(f, K.routine - 2, 760, 960, ['A', 'ROUTINE', 'PRACTICE'], { size: 90, hi: 1, nw: 820, nh: 140 }); }, push(611, 714, 1.0, 1.05));
// 8 burned, doused, walked away
scene(714, 810, f => { photo(f, 'dump_city', 714, 960, 500, 1180, 0.01, [0, 380]);
  kin(f, K.burned, 520, 930, ['BURNED.'], { size: 80, nw: 360, nh: 120, rot: -0.02 }); kin(f, K.doused, 960, 950, ['DOUSED.'], { size: 80, nw: 360, nh: 120, rot: 0.01 });
  kin(f, K.walked, 1400, 930, ['WALKED', 'AWAY.'], { size: 80, hi: 1, nw: 480, nh: 120, rot: -0.01 }); }, push(714, 810, 1.0, 1.06, 960, 500));
// 9 the pit sat above an unsealed mine opening (geologic section), abandoned coal mine
const MRW = 1600, MRH = MRW * 805 / 1920; const mrPt = (px, py) => [960 - MRW / 2 + px / 1920 * MRW, 470 - MRH / 2 + py / 805 * MRH];
const PIT = mrPt(870, 548);
scene(810, 1009, f => { photo(f, 'mine_report1', 816, 960, 470, MRW, 0.0, [0, -400], { tape: false });
  highlightArea(g, PIT[0], PIT[1], 80, 46, ramp(f, K.pit, K.pit + 16));
  arrow(g, PIT[0] - 230, PIT[1] - 210, PIT[0] - 12, PIT[1] - 12, ramp(f, K.opening - 8, K.opening + 8));
  placeDot(g, PIT[0], PIT[1], 'UNSEALED MINE OPENING', ramp(f, K.opening, K.opening + 18), [-110, 120], 30);
  photo(f, 'miner_tunnel', K.abandoned - 2, 1330, 760, 440, 0.03, [500, 300]);
  },
  f => { const z = easeInOut(ramp(f, 830, 930)); return { s: 1 + z * 0.35, x: 960 + (PIT[0] - 960) * z * 0.8, y: 540 + (PIT[1] - 540) * z * 0.8 }; },
  f => kin(f, K.abandoned, 640, 975, ['ABANDONED', 'COAL', 'MINE'], { size: 84, hi: 0, nh: 130 }));
// 10 flames slip into the maze of tunnels (mine plan), igniting anthracite
const PLW = 1500, PLH = PLW * 1036 / 1920; const planPt = (px, py) => [960 - PLW / 2 + px / 1920 * PLW, 520 - PLH / 2 + py / 1036 * PLH];
const ROUTE = [[150, 470], [380, 520], [620, 560], [840, 600], [1050, 620], [1250, 660], [1450, 600], [1640, 560], [1700, 420]].map(p => planPt(...p));
scene(1009, 1180, f => { photo(f, 'mine_report2', 1009, 960, 520, PLW, -0.006, [0, 400], { tape: false });
  route(g, ROUTE, ramp(f, K.flames + 4, K.igniting + 6), 9);
  if (f >= K.igniting) { const p = ROUTE[ROUTE.length - 1]; placeDot(g, p[0], p[1], 'FIRE', ramp(f, K.igniting, K.igniting + 14), [-120, -80], 30); }
  photo(f, 'coal', K.anthracite - 6, 1500, 820, 360, 0.05, [300, 300]);
  kin(f, K.anthracite, 700, 960, ['ANTHRACITE', 'COAL'], { size: 92, hi: 0, nw: 820, nh: 140 }); }, push(1009, 1180, 1.0, 1.06, 960, 560));
// 11 twenty years of carbon monoxide
scene(1180, 1319, f => { kin(f, 1184, 960, 300, ['20', 'YEARS'], { size: 130, year: '1962–1982', hi: 0, nw: 1150, nh: 200 });
  photo(f, 'abandoned', K.toxic - 6, 1440, 690, 400, 0.025, [400, 300]);
  kin(f, K.carbon, 680, 690, ['TOXIC', 'CARBON', 'MONOXIDE'], { size: 84, hi: 1, nw: 880, nh: 130, rot: 0.01 });
  placeDot(g, 1420, 905, 'BASEMENTS', ramp(f, K.basements - 4, K.basements + 14), [-140, 40], 28); }, push(1180, 1319, 1.0, 1.05));
// 12 sinkholes swallowed backyards
scene(1319, 1384, f => { photo(f, 'sinkhole', 1319, 820, 520, 1000, -0.02, [0, 380]);
  photo(f, 'sinkhole2', K.backyards - 4, 1420, 700, 560, 0.04, [400, 200]);
  placeDot(g, 760, 520, 'SINKHOLE', ramp(f, 1326, 1342), [-160, -120], 30); }, push(1319, 1384, 1.0, 1.06, 820, 520));
// 13 $42 MILLION (1984), 1,000+ residents
scene(1384, 1588, f => { photo(f, 'capitol', 1384, 720, 450, 760, -0.02, [-500, 0]);
  kin(f, K.million - 6, 1290, 760, ['$42', 'MILLION'], { size: 130, year: '1984', hi: 0, nw: 940, nh: 200, rot: 0.01 });
  kin(f, K.thousand - 4, 1040, 960, ['1,000+', 'RESIDENTS', 'RELOCATED'], { size: 76, hi: 0, nw: 900, nh: 120, rot: -0.01 }); }, push(1384, 1588, 1.0, 1.05));
// 14 today: almost everyone is gone; 250 MORE YEARS
scene(1588, 1803, f => { photo(f, 'abandoned', 1588, 620, 560, 500, -0.03, [-400, 0]);
  photo(f, 'fire1969', K.experts - 6, 1240, 520, 640, 0.02, [400, 300]);
  kin(f, K.gone - 4, 640, 150, ['ALMOST', 'EVERYONE', 'IS', 'GONE'], { size: 70, hi: 3, nh: 110, rot: 0.01 });
  kin(f, K.two50 - 4, 1240, 960, ['250', 'MORE', 'YEARS'], { size: 110, hi: 0, nw: 760, nh: 170, rot: 0.012 }); }, push(1588, 1803, 1.0, 1.06));
// 15 title card
scene(1803, 99999, f => { const k = easeOut(ramp(f, 1803, 1830));
  g.save(); g.globalAlpha = 0.35 * k; card(g, IMG.fire1969, 1500, 560, 520, 0.05, { tape: false }); g.restore();
  kin(f, 1806, 900, 520, ['CENTRALIA'], { size: 230, nw: 1150, nh: 320, rot: -0.01, note: true });
  kin(f, 1826, 900, 760, ['THE', 'FIRE', 'THAT', "WON'T", 'GO', 'OUT'], { size: 76, hi: 1, nw: 1120, nh: 120, note: false, rot: -0.01 }); }, push(1803, 1890, 1.0, 1.04));

// ---------------- frame ----------------
window.renderFrame = (f) => {
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
  const cur = SC.find(s => f >= s.a && f < s.b) || SC[SC.length - 1];
  const c = cur.cam(f);
  // desk (deep parallax), paper (mid), content (camera)
  const pd = (s, depth) => { g.setTransform(1, 0, 0, 1, 0, 0); g.translate(960, 540); g.scale(1 + (s - 1) * depth, 1 + (s - 1) * depth); g.translate(-c.x * depth - 960 * (1 - depth), -c.y * depth - 540 * (1 - depth)); };
  pd(c.s, 0.35); g.drawImage(DESK, -200 + Math.sin(f * 0.004) * 6, -150);
  pd(c.s, 0.7); g.save(); g.translate(960, 540); g.rotate(-0.008); g.shadowColor = 'rgba(0,0,0,0.6)'; g.shadowBlur = 50; g.shadowOffsetY = 18; g.drawImage(PAPER, -850, -500); g.restore();
  // previous scene slides away for 10 frames under the new one
  const prev = SC[SC.indexOf(cur) - 1];
  if (prev && f < cur.a + 10) { const k = easeOut(ramp(f, cur.a, cur.a + 10)); pd(c.s, 1); g.save(); g.translate(-420 * k, -40 * k); g.globalAlpha = 1 - k; prev.draw(f); g.restore(); }
  pd(c.s, 1); g.save(); cur.draw(f); g.restore();
  // screen-space overlays (text over zoomed maps)
  g.setTransform(1, 0, 0, 1, 0, 0); if (cur.over) cur.over(f);
  // vignette + grain
  const vg = g.createRadialGradient(960, 540, 380, 960, 540, 1150); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(10,6,2,0.55)'); g.fillStyle = vg; g.fillRect(0, 0, W, H);
  g.globalCompositeOperation = 'overlay'; g.globalAlpha = 0.16; g.drawImage(GRAIN[f % GRAIN.length], 0, 0, W, H); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1;
  return true;
};
window.DURATION = DURATION; window.ready = true;
