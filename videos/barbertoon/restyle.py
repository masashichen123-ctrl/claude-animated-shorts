# restyle.py <dir>: brings the character of the tennis / bubble wrap Shorts (3D hair, big round head, small body, finer outline) into src/<dir>
import re, sys
for d in sys.argv[1:]:
    P = f'src/{d}/'; t = open(P + 'toon.ts').read()
    if 'common/mop' in t: print(d, 'already done'); continue
    miss = []
    def R(s, a, b, n=0, name=''):
        c = s.count(a)
        if not c: miss.append(name or a[:70]); return s
        return s.replace(a, b)
    t = R(t, 'export const INK = "#241726";', 'import { drawTop } from "../common/mop";\nexport const INK = "#241726";')
    # head: the measured superellipse of the 3D head, hardly any variation
    i = t.index('export const headBlob ='); j = t.index('});', i) + 3
    t = t[:i] + '''export const headBlob = (seed: number, a = 134, facing = 0): Blob => ({
  a, b: a * 0.93, nTop: 1.7, nBot: 2.26, egg: -0.125, asym: 0.024 * (facing || (rnd(seed, 6) < 0.5 ? -1 : 1)), rot: rad(5 * (rnd(seed, 7) - 0.5)), noise: 0, seed,
});''' + t[j:]
    t = re.sub(r'export const INK_U = [\d.]+;', 'export const INK_U = 3.3;', t)
    t = R(t, 'let IW = INK_U;', 'let IW = INK_U;\n/** limb stroke width and hand radius, % of the head width: never thinner than in the 3D original, thicker on small far cards */\nconst LW = () => Math.max(5.2, 1.12 * IW), HD = () => Math.max(5.4, 1.2 * IW);')
    t = re.sub(r'0\.(?:88|94) \* IW \* u(?=[,;)])(?!, thick)', 'LW() * u', t); t = t.replace('ow = LW() * u', 'ow = 0.95 * IW * u'); t = t.replace('1.05 * IW * u', 'HD() * u')
    t = re.sub(r'1\.45 \* IW \* u', 'Math.max(9.6, 2 * IW) * u', t)
    t = R(t, 'const footStroke = (p: Pen, a: P2, b: P2, w: number, col: string) => {', 'const footStroke = (p: Pen, a: P2, b0: P2, w: number, col: string) => {\n  const b: P2 = [a[0] + (b0[0] - a[0]) * 0.62, a[1] + (b0[1] - a[1]) * 0.62 - 0.28 * w]; a = [a[0], a[1] - 0.28 * w];')
    t = re.sub(r'lw = Math\.max\([\d.]+, [\d.]+ \* IW\)', 'lw = Math.max(4.4, 0.95 * IW)', t); t = re.sub(r'mw = Math\.max\([\d.]+, [\d.]+ \* IW\)', 'mw = Math.max(4.4, 0.95 * IW)', t)
    t = re.sub(r'const SH_CLOTH: C3 = \[[^\]]*\]', 'const SH_CLOTH: C3 = [0.8, 0.76, 0.86]', t)
    t = re.sub(r'  adult: \{ a: 118.*?\},', '  adult: { a: 134, torso: 0.92, legs: 1.25, tw: 0.62 },', t); t = re.sub(r'  stout: \{ a: 118.*?\},', '  stout: { a: 134, torso: 0.95, legs: 1.2, tw: 0.74 },', t); t = re.sub(r'  kid: \{ a: 112.*?\},', '  kid: { a: 124, torso: 0.72, legs: 0.85, tw: 0.58 },', t)
    t = R(t, 'a: (o.build === "stout" ? 0.36 : 0.31) * W', 'a: (o.build === "stout" ? 0.33 : 0.28) * W')
    # brows: soft arched strokes as in faces.py, never up inside the fringe
    t = R(t, '// ---------------- contours ----------------', """/** arched brow: full in the middle, thinner at the outer end */
const browStroke = (p: Pen, a: P2, b: P2, u: number) => {
  const lv = Math.abs(a[1] - b[1]) > 4.5 * u ? 0 : 1; a = [a[0], a[1] - 1.7 * u * lv]; b = [b[0], b[1] + 1.9 * u * lv];                 // friendly level brows; only the stern V keeps its slant
  const pts: P2[] = [], w: number[] = [], n = 18, m: P2 = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 3.2 * u];
  for (let i = 0; i <= n; i++) { const t = i / n, s = 1 - t; pts.push([s * s * a[0] + 2 * s * t * m[0] + t * t * b[0], s * s * a[1] + 2 * s * t * m[1] + t * t * b[1]]); w.push(5.4 * u * (1 - 0.45 * t ** 1.4) * (0.55 + 0.45 * Math.sin(Math.PI * Math.min(1, 0.25 + t * 0.9)) ** 0.5)); }
  for (let i = 0; i < n; i++) { p.stroke([pts[i], pts[i + 1]], (w[i] + w[i + 1]) / 2); }
};

// ---------------- contours ----------------""")
    t = re.sub(r'taper\(p, (\[x - side \* 8\.5.*?\]), (\[x \+ side \* 9\.5.*?\]), 5\.6 \* u, 3 \* u\)', r'browStroke(p, \1, \2, u)', t)
    t = re.sub(r'taper\(p, (\[ex - side \* w.*?\]), (\[ex \+ side \* w.*?\]), 5\.6 \* u, 3 \* u\)', r'browStroke(p, \1, \2, u)', t)
    if t.count('browStroke(p') != 2: miss.append('brows %d' % t.count('browStroke(p'))
    t = re.sub(r'p\.arc\((e?x), by - 6 \* u, (.*?), 3 \* u, 200, 340, 4 \* u\)', r'p.arc(\1, by - (brim ? 0 : 0.5) * u, \2, 3 * u, 200, 340, 4 * u)', t)
    t = t.replace('brow: [-4, -4]', 'brow: [-2, -2]').replace('brow: [-3, -3]', 'brow: [-1.5, -1.5]')
    t = t.replace('  if (back) { // the back of the head', '  if (back && o.hat !== "hair") { // the back of the head')
    # under a peaked cap the brows sit lower, clear of the peak
    n0 = t.count('(brim ? 17 : 20) * u'); t = t.replace('(brim ? 17 : 20) * u', '(CAP ? 15 : brim ? 17 : 20) * u')
    t = R(t, 'export const bodySide = (p: Pen, o: Outfit, opts: SideOpts) => {', 'export const bodySide = (p: Pen, o: Outfit, opts: SideOpts) => {\n  CAP = o.hat === "cap";')
    if n0 != 2: miss.append('capbrow %d' % n0)
    # hair and cap: the 3D ones
    i = t.index('  if (o.hat === "shako" || o.hat === "shako_tall") {')
    t = t[:i] + '''  if (o.hat === "hair" || o.hat === "cap") {
    const [X, Y] = p.P(cx, hc), yaw = back ? 180 : side ? 48 : 20 * facing + (facing ? 0 : 9 * LOOK);
    drawTop(p.g, o.hat === "cap" ? "cap" : "mop", o.hat === "cap" ? o.cap! : o.hair!, X, Y, H.a, (p.rot ? p.rot[0] : 0) + H.rot, yaw, rnd(seed, 23) < 0.5, light, ow);
    return;
  }
''' + t[i:]
    t = R(t, 'let IW = INK_U;', '/** set by the body drawings: where the head looks (-1..1) */\nlet LOOK = 0, CAP = false;\nlet IW = INK_U;')
    if 'side: boolean, back = false)' not in t: t = t.replace('yaw = back ? 180 : side', 'yaw = side')
    t = R(t, 'export const bodyFront = (p: Pen, o: Outfit, opts: FrontOpts) => {', 'export const bodyFront = (p: Pen, o: Outfit, opts: FrontOpts) => {\n  LOOK = opts.look ?? 0; CAP = o.hat === "cap";')
    t = t.replace('  cy += 7 * u;\n', '  cy += 4 * u;\n').replace('ey = hy + 7 * u;', 'ey = hy + 4 * u;')
    open(P + 'toon.ts', 'w').write(t)
    c = open(P + 'cast.ts').read()
    c = re.sub(r'const MIN_INK = [\d.]+;', 'const MIN_INK = 4.5;', c); c = c.replace('/ d) * 2.36)', '/ d) * 2.68)')
    c = c.replace('222 * SU', '249 * SU').replace('a = 118 units -> 222 units', 'a = 134 units -> 249 units').replace('(112 / 118)', '(124 / 134)').replace('(236 / 222)', '(268 / 249)')
    c = re.sub(r'legs = kid \? 1\.0 : stout \? 1\.32 : 1\.4', 'legs = kid ? 0.85 : stout ? 1.2 : 1.25', c); c = re.sub(r'torso = kid \? 0\.85 : stout \? 1\.15 : 1\.1', 'torso = kid ? 0.72 : stout ? 0.95 : 0.92', c); c = re.sub(r'tw = kid \? 0\.72 : stout \? 0\.92 : 0\.8', 'tw = kid ? 0.58 : stout ? 0.74 : 0.62', c)
    c = c.replace('th = 0.032 *', 'th = 0.0305 *')
    a = 'pushFx(out, "handDot", 128, 128'; i = c.index(a, c.index('const armOver'))
    c = c[:i] + 'pushFx(out, "handDot", 128, 128, (p) => p.dot(64, 64, 56, INK), a[0], a[1], a[2], th * 1.143, th * 1.143); // round shoulder end\n  ' + c[i:].replace('th * 2.45, th * 2.45', 'th * 2.2, th * 2.2', 1)
    left = re.findall(r'[^\n]{0,50}(?:\b222\b|\b1\.32\b|/ 118\b|\b236\b)[^\n]{0,60}', c)
    open(P + 'cast.ts', 'w').write(c)
    y = open(P + 'story.ts').read()
    if 'ROOM' not in y: y = y.replace('export const camAt = ', '/** a little more air around the bigger heads */\nconst ROOM = 1.05;\nexport const camAt = ', 1); y, k = re.subn(r'const c = run\(CAMS\[id\], f\)', 'const c0 = run(CAMS[id], f), c = { ...c0, fov: c0.fov * ROOM }', y, 1); k or miss.append('fov'); open(P + 'story.ts', 'w').write(y)
    s = open(P + 'cardshade.ts').read(); s = s.replace('GRAD_KB = 1.6', 'GRAD_KB = 0.9').replace('mix( 0.15, 0.2, head )', 'mix( 0.14, 0.223, head )'); open(P + 'cardshade.ts', 'w').write(s)
    print(d, 'missing:', miss, 'left:', left[:8])
