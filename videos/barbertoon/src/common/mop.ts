// The 3D head of our earlier Shorts (tennis ball, bubble wrap): the glossy tufted mop of hair and the peaked cap, rebuilt from the
// original geometry (videos/barber3d/char3d.py) and shaded per pixel on a small canvas, any angle, any colour. Cached.
// Units: 1 = half the head width. x right, y away from the viewer (face at -y), z up.
type V = [number, number, number];
const RY = 0.95, RZ = 0.93, INK: V = [36, 23, 38], PX = 460, X0 = 1.55, YT = 1.5, YB = 1.1;
const cl = (x: number) => Math.max(0, Math.min(1, x)), ss = (a: number, b: number, x: number) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const nrm = (v: V): V => { const l = Math.hypot(...v) || 1; return [v[0] / l, v[1] / l, v[2] / l]; };
const hex = (c: string): V => { const n = parseInt(c.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
/** head surface point for a direction on the unit sphere */
const headP = (x: number, y: number, z: number): V => {
  const h = Math.hypot(x, y), n = z > 0 ? 1.7 : 2.26, Z = Math.sign(z) * Math.abs(z) ** (2 / n), H = h ** (2 / n) * (1 + 0.125 * Z);
  let X = h > 1e-6 ? (x / h) * H : 0; const Y = h > 1e-6 ? (y / h) * H : 0; if (X > 0) X *= 1 + 0.06 * (0.6 + 0.4 * Math.max(0, -Z));
  return [X, Y * RY, Z * RZ];
};
/** hairline height at azimuth th (0 = face front): pointed fringe locks, sideburns, nape */
const hairZ = (th: number) => { const a = Math.abs(th), k = (th + 0.2) / 0.42, tri = 1 - Math.abs(2 * (k - Math.floor(k)) - 1); return (0.59 - 0.54 * ss(0.8, 1.5, a) - 0.3 * ss(1.6, 2.7, a) - 0.11 * tri ** 1.5 * (1 - ss(0.65, 1.05, a))) * RZ; };
/** seen from behind: down to the neck in pointed locks */
const backZ = (th: number) => { const a = Math.abs(th), k = th / 0.36, tri = 1 - Math.abs(2 * (k - Math.floor(k)) - 1); return (0.59 - 0.54 * ss(0.8, 1.5, a) - 0.66 * ss(1.45, 2.1, a) - 0.11 * tri ** 1.5 * ss(1.7, 2.1, a)) * RZ; };
const capZ = (_th: number, y: number) => (0.62 + (0.05 - 0.62) * (Math.max(-1, Math.min(1, y / RY)) + 1) / 2) * RZ;
const BUMPS = ([[[0.34, -0.5, 0.8], 0.085, 48, 1.4], [[0.1, -0.3, 0.95], 0.05, 30, 1.2], [[-0.2, 0.18, 0.96], 0.2, 12, 2], [[0.14, 0.3, 0.94], 0.16, 11, 2], [[-0.46, 0.02, 0.89], 0.12, 11, 2], [[0.05, 0.62, 0.78], 0.1, 11, 2]] as [V, number, number, number][])
  .map(([d, a, w, s]) => ({ d: nrm(d), a, c: Math.cos((w * Math.PI) / 180), s }));

type Vert = { p: V; q: V; n: V };            // p = placed, q = unscaled head point (for the rim test), n = normal
type Layer = { img: HTMLCanvasElement; ink: HTMLCanvasElement };
const NS = 144, NR = 84;
const shell = (kind: "mop" | "cap"): Vert[][] => {
  const k0 = kind === "mop" ? 1.07 : 1.05, g: Vert[][] = [];
  for (let j = 0; j <= NR; j++) { const row: Vert[] = [], t = (j / NR) * Math.PI * 0.78; for (let i = 0; i <= NS; i++) {
    const a = (i / NS) * 2 * Math.PI, d: V = [Math.sin(t) * Math.sin(a), -Math.sin(t) * Math.cos(a), Math.cos(t)], q = headP(...d); let k = k0;
    if (kind === "mop") for (const b of BUMPS) { const c = d[0] * b.d[0] + d[1] * b.d[1] + d[2] * b.d[2]; if (c > b.c) k += b.a * ((c - b.c) / (1 - b.c)) ** b.s; }
    row.push({ p: [q[0] * k, q[1] * k, q[2] * k], q, n: [0, 0, 0] });
  } g.push(row); }
  for (let j = 0; j <= NR; j++) for (let i = 0; i <= NS; i++) {
    const A = g[j][(i + NS - 1) % NS].p, B = g[j][(i + 1) % NS].p, C = g[Math.max(0, j - 1)][i].p, D = g[Math.min(NR, j + 1)][i].p;
    const u: V = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], v: V = [D[0] - C[0], D[1] - C[1], D[2] - C[2]];
    const n = nrm([v[1] * u[2] - v[2] * u[1], v[2] * u[0] - v[0] * u[2], v[0] * u[1] - v[1] * u[0]]), P = g[j][i].p, s = n[0] * P[0] + n[1] * P[1] + n[2] * P[2] < 0 ? -1 : 1;
    g[j][i].n = j === 0 ? [0, 0, 1] : [n[0] * s, n[1] * s, n[2] * s];
  }
  return g;
};
/** curved peak of the cap: top fan, front edge, underside */
const bill = (): Vert[][] => {
  const ns = 40, rows: Vert[][] = [], z0 = capZ(0, -RY * 0.8) * 1.05 + 0.02, th = 0.075;
  const pt = (s: number, t: number, dz: number): V => { const f = (72 * Math.PI) / 180 * s, d: V = [Math.sin(f), -Math.cos(f), 0], r = 0.74, L = 0.5 * Math.max(0, 1 - Math.abs(s) ** 2.2) ** 0.6 + 0.26; return [d[0] * (r + L * t), d[1] * (r + L * t), z0 - L * t * 0.2 - 0.1 * s * s * t + dz]; };
  for (const [t, dz, n] of [[0, 0, [0, -0.25, 1]], [0.5, 0, [0, -0.25, 1]], [0.93, 0, [0, -0.35, 0.95]], [1, -th * 0.35, [0, -0.8, 0.6]], [1, -th * 0.8, [0, -1, 0]], [0.9, -th, [0, -0.6, -0.8]]] as [number, number, V][])
    rows.push(Array.from({ length: ns + 1 }, (_, i) => { const s = -1 + (2 * i) / ns, p = pt(s, t, dz); return { p, q: p, n: nrm([n[0] + s * 0.4 * Math.abs(n[1]), n[1], n[2]]) }; }));
  return rows;
};
const MESH: Record<string, Vert[][]> = {};
const canvas = (w: number, h: number) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; };
const CACHE: Record<string, Layer> = {};
/** yaw in degrees (0 = front, 180 = back); light = canvas angle the light comes from */
const layer = (kind: "mop" | "cap" | "bill", col: string, yaw: number, light: number): Layer => {
  const key = `${kind}|${col}|${yaw}|${light.toFixed(2)}`; if (CACHE[key]) return CACHE[key];
  const w = Math.round(2 * X0 * PX), h = Math.round((YT + YB) * PX), Zb = new Float32Array(w * h).fill(-9), c = canvas(w, h), g = c.getContext("2d")!, im = g.createImageData(w, h), D = im.data;
  const m = (MESH[kind] ??= kind === "bill" ? bill() : shell(kind)), a = (yaw * Math.PI) / 180, ca = Math.cos(a), sa = Math.sin(a), b0 = hex(col), base: V = kind === "mop" ? [b0[0] * 0.86 + 138 * 0.14, b0[1] * 0.86 + 106 * 0.14, b0[2] * 0.86 + 88 * 0.14] : b0;
  const L = nrm([0.62 * Math.cos(light), -0.62, -0.72 * Math.sin(light)]), sh: V = kind === "mop" ? [0.5, 0.5, 0.66] : [0.6, 0.54, 0.72];
  const pr = (v: Vert) => { const [x, y, z] = v.p, [nx, ny, nz] = v.n; return { x: (x * ca - y * sa + X0) * PX, y: (YT - z) * PX, d: -(x * sa + y * ca), n: [nx * ca - ny * sa, nx * sa + ny * ca, nz] as V, q: v.q }; };
  const P = m.map((r) => r.map(pr)); type Q = ReturnType<typeof pr>;
  const tri = (A: Q, B: Q, C: Q) => {
    const ar = (B.x - A.x) * (C.y - A.y) - (C.x - A.x) * (B.y - A.y); if (Math.abs(ar) < 1e-6) return;
    if (kind !== "bill" && A.n[1] > 0.25 && B.n[1] > 0.25 && C.n[1] > 0.25) return;
    const x0 = Math.max(0, Math.ceil(Math.min(A.x, B.x, C.x))), x1 = Math.min(w - 1, Math.floor(Math.max(A.x, B.x, C.x))), y0 = Math.max(0, Math.ceil(Math.min(A.y, B.y, C.y))), y1 = Math.min(h - 1, Math.floor(Math.max(A.y, B.y, C.y)));
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
      const u = ((B.x - x) * (C.y - y) - (C.x - x) * (B.y - y)) / ar, v = ((C.x - x) * (A.y - y) - (A.x - x) * (C.y - y)) / ar, t = 1 - u - v; if (u < -1e-4 || v < -1e-4 || t < -1e-4) continue;
      const d = A.d * u + B.d * v + C.d * t, i = y * w + x; if (d <= Zb[i]) continue;
      let al = 1;
      if (kind !== "bill") { const qx = A.q[0] * u + B.q[0] * v + C.q[0] * t, qy = A.q[1] * u + B.q[1] * v + C.q[1] * t, qz = A.q[2] * u + B.q[2] * v + C.q[2] * t, th = Math.atan2(qx, -qy); al = cl((qz - (kind === "mop" ? (yaw > 120 ? backZ(th) : hairZ(th)) : capZ(th, qy))) * PX * 0.7 + 0.5); if (al <= 0) continue; }
      const n = nrm([A.n[0] * u + B.n[0] * v + C.n[0] * t, A.n[1] * u + B.n[1] * v + C.n[1] * t, A.n[2] * u + B.n[2] * v + C.n[2] * t]);
      const bw = 0.34 + 1.05 * Math.max(0, n[0] * L[0] + n[1] * L[1] + n[2] * L[2]), lit = ss(0, 1.3, bw), gl = (1 - ss(0.25, 0.62, 1 + n[1])) * ss(0.95, 1.36, bw) * 0.26;
      Zb[i] = d; for (let k = 0; k < 3; k++) { const c1 = base[k] * (sh[k] + (1 - sh[k]) * lit); D[i * 4 + k] = c1 + (base[k] * 0.35 + 166 - c1) * gl; } D[i * 4 + 3] = 255 * al;
    }
  };
  for (let j = 0; j < P.length - 1; j++) for (let i = 0; i < P[0].length - 1; i++) { tri(P[j][i], P[j][i + 1], P[j + 1][i]); tri(P[j][i + 1], P[j + 1][i + 1], P[j + 1][i]); }
  g.putImageData(im, 0, 0);
  const ink = canvas(w, h), gi = ink.getContext("2d")!; gi.drawImage(c, 0, 0); gi.globalCompositeOperation = "source-in"; gi.fillStyle = `rgb(${INK.join(",")})`; gi.fillRect(0, 0, w, h);
  return (CACHE[key] = { img: c, ink });
};
/** draws hair or cap on a head centred at canvas point (x, y), half width a, turned by ang; yaw < 0 = toward screen left; ol = outline width in canvas units */
export const drawTop = (g: CanvasRenderingContext2D, kind: "mop" | "cap", col: string, x: number, y: number, a: number, ang: number, yaw: number, flip: boolean, light: number, ol: number) => {
  const m = yaw < 0 || (yaw === 0 && flip), lt = m ? Math.PI - light : light, Y = Math.round(Math.abs(yaw) / 3) * 3, k = a / PX, lq = Math.round((Math.atan2(Math.sin(lt), Math.cos(lt)) * 8) / Math.PI) * Math.PI / 8;
  g.save(); g.translate(x, y); g.rotate(ang); g.scale(m ? -1 : 1, 1); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = "high";
  for (const l of kind === "mop" ? [layer("mop", col, Y, lq)] : [layer("cap", col, Y, lq), ...(Y < 100 ? [layer("bill", col, Y, lq)] : [])]) {
    const W = l.img.width * k, H = l.img.height * k, ox = -X0 * a, oy = -YT * a, r = ol * 0.92;
    for (let i = 0; i < 28; i++) { const t = (i / 28) * 2 * Math.PI; g.drawImage(l.ink, ox + r * Math.cos(t), oy + r * Math.sin(t), W, H); }
    g.drawImage(l.img, ox, oy, W, H);
  }
  g.restore();
};
