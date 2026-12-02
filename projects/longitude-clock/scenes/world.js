// 3D sets: sky, ocean, the ship, distant land, the workshop and the Board room.
import * as THREE from 'three';
import { mats } from './props.js';

// ---------- painted canvas textures ----------
function canvasTex(w, h, paint, repeat = [1, 1]) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; paint(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(...repeat); t.anisotropy = 8; return t;
}
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
export function planks(base = [176, 128, 78], n = 8, seam = 'rgba(40,22,12,0.85)') {
  return canvasTex(512, 512, (g, W, H) => {
    const h = H / n;
    for (let i = 0; i < n; i++) {
      const v = 0.86 + rnd() * 0.22;
      g.fillStyle = `rgb(${base[0] * v | 0},${base[1] * v | 0},${base[2] * v | 0})`; g.fillRect(0, i * h, W, h);
      g.strokeStyle = 'rgba(70,40,20,0.18)'; g.lineWidth = 2;
      for (let k = 0; k < 6; k++) { const y = i * h + rnd() * h; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(W * .3, y + 4, W * .6, y - 4, W, y + rnd() * 3); g.stroke(); }
      g.fillStyle = seam; g.fillRect(0, i * h, W, 3);
      const x = rnd() * W; g.fillRect(x, i * h, 3, h);
    }
  });
}
function plaster() {
  return canvasTex(512, 512, (g, W, H) => {
    g.fillStyle = '#e9dcc0'; g.fillRect(0, 0, W, H);
    for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${150 + rnd() * 60 | 0},${120 + rnd() * 50 | 0},${80 + rnd() * 40 | 0},0.06)`; g.beginPath(); g.arc(rnd() * W, rnd() * H, 4 + rnd() * 26, 0, 7); g.fill(); }
  }, [2, 2]);
}
function sailcloth() {
  return canvasTex(256, 256, (g, W, H) => {
    g.fillStyle = '#f2e9d4'; g.fillRect(0, 0, W, H);
    g.strokeStyle = 'rgba(120,100,70,0.25)'; g.lineWidth = 2;
    for (let x = 0; x < W; x += 32) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); }
  });
}

// ---------- sky ----------
export function makeSky() {
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false, toneMapped: true,
    uniforms: { top: { value: new THREE.Color() }, hor: { value: new THREE.Color() }, sunDir: { value: new THREE.Vector3(0, 1, 0) }, sunCol: { value: new THREE.Color() }, sunSize: { value: 0.9995 } },
    vertexShader: `varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); gl_Position.z = gl_Position.w; }`,
    fragmentShader: `uniform vec3 top, hor, sunCol, sunDir; uniform float sunSize; varying vec3 vD;
      void main(){ float h = clamp(vD.y, -0.2, 1.0); vec3 c = mix(hor, top, pow(max(h,0.0), 0.55));
        float s = dot(normalize(vD), normalize(sunDir));
        c += sunCol * (smoothstep(sunSize, sunSize + 0.0004, s) * 2.5 + pow(max(s,0.0), 24.0) * 0.35);
        // painted cloud bands
        float cl = smoothstep(0.55, 0.9, sin(vD.x * 9.0 + vD.z * 5.0) * 0.5 + 0.5) * smoothstep(0.05, 0.25, h) * (1.0 - smoothstep(0.35, 0.6, h));
        c = mix(c, vec3(1.0, 0.98, 0.95), cl * 0.35);
        gl_FragColor = vec4(c, 1.0); }`,
  });
  const m = new THREE.Mesh(new THREE.SphereGeometry(900, 32, 16), mat); m.frustumCulled = false; m.renderOrder = -10;
  return m;
}

// ---------- ocean (shader-displaced, toon-lit) ----------
export const WAVES = [[0.07, 0.38, [1, 0.3]], [0.04, 0.71, [-0.4, 1]]];   // amp m, k 1/m, dir
export function waveHeight(x, z, t, amp = 1) {
  let y = 0; for (const [a, k, d] of WAVES) { const l = Math.hypot(d[0], d[1]); y += a * amp * 6 * Math.sin(k * (x * d[0] + z * d[1]) / l + t * Math.sqrt(9.8 * k)); }
  return y;
}
export function makeOcean() {
  const geo = new THREE.PlaneGeometry(900, 900, 560, 560); geo.rotateX(-Math.PI / 2);
  const W = WAVES.map(([a, k, d]) => { const l = Math.hypot(d[0], d[1]); return `waveSum(p, ${(a * 6).toFixed(3)}, ${k.toFixed(3)}, vec2(${(d[0] / l).toFixed(3)}, ${(d[1] / l).toFixed(3)}), h, gx, gz);`; }).join('\n');
  const mat = new THREE.ShaderMaterial({
    fog: true,
    uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { t: { value: 0 }, amp: { value: 1 }, drift: { value: 0 }, deep: { value: new THREE.Color('#1d5a86') }, shallow: { value: new THREE.Color('#3f93b8') }, skyC: { value: new THREE.Color('#bcd6ee') }, sunDir: { value: new THREE.Vector3(0, 1, 0) }, sunCol: { value: new THREE.Color(1, 1, 1) } }]),
    vertexShader: `uniform float t, amp, drift; varying vec3 vN; varying vec3 vW; varying float vH;
      #include <fog_pars_vertex>
      void waveSum(vec2 p, float a, float k, vec2 d, inout float h, inout float gx, inout float gz){ float ph = k*dot(p,d) + t*sqrt(9.8*k); h += a*amp*sin(ph); float c = a*amp*k*cos(ph); gx += c*d.x; gz += c*d.y; }
      void main(){ vec3 pos = position; vec4 wp0 = modelMatrix * vec4(pos,1.0); vec2 p = wp0.xz + vec2(0.0, drift); float h=0.0, gx=0.0, gz=0.0;
        ${W}
        pos.y += h; vH = h; vN = normalize(vec3(-gx, 1.0, -gz)); vec4 wp = modelMatrix * vec4(pos,1.0); vW = wp.xyz;
        vec4 mvPosition = viewMatrix * wp; gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }`,
    fragmentShader: `uniform vec3 deep, shallow, skyC, sunDir, sunCol; varying vec3 vN; varying vec3 vW; varying float vH;
      #include <fog_pars_fragment>
      void main(){ vec3 V = normalize(cameraPosition - vW); vec3 N = normalize(vN);
        vec2 q = vW.xz; N = normalize(N + 0.08*vec3(sin(q.x*2.1+q.y*0.7), 0.0, cos(q.y*2.4-q.x*0.5)));
        float fres = pow(1.0 - max(dot(N, V), 0.0), 5.0);
        float lit = dot(N, normalize(sunDir)); float band = smoothstep(0.55, 0.62, lit*0.5+0.5);
        vec3 c = mix(deep, shallow, band * 0.8 + clamp(vH*0.4, 0.0, 0.3));
        c = mix(c, skyC, fres * 0.35);
        float spec = pow(max(dot(reflect(-normalize(sunDir), N), V), 0.0), 120.0);
        c += sunCol * step(0.5, spec) * 0.6;
        float foam = smoothstep(0.62, 0.74, vH + 0.06*sin(q.x*3.0)*cos(q.y*2.0)); c = mix(c, vec3(0.93,0.96,1.0), foam*0.55);
        gl_FragColor = vec4(c, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }`,
  });
  const m = new THREE.Mesh(geo, mat); m.receiveShadow = false; m.frustumCulled = false;
  return m;
}

// ---------- the ship ----------
export function makeShip() {
  const ship = new THREE.Group();
  const hullMat = new THREE.MeshStandardMaterial({ color: 0x4a2e1d, roughness: 0.85 });
  const stripeMat = new THREE.MeshStandardMaterial({ color: 0xd9a838, roughness: 0.6 });
  const deckTex = planks([186, 140, 88], 10); deckTex.repeat.set(3, 1.2);
  const deckMat = new THREE.MeshStandardMaterial({ map: deckTex, roughness: 0.9 });
  // hull: lofted shape (length along z)
  const L = 16, B = 5.2, D = 2.6;
  const shape = new THREE.Shape();
  shape.moveTo(-B / 2, 0); shape.quadraticCurveTo(-B / 2, -D, 0, -D * 1.05); shape.quadraticCurveTo(B / 2, -D, B / 2, 0); shape.lineTo(-B / 2, 0);
  const hullGeo = new THREE.ExtrudeGeometry(shape, { depth: L, bevelEnabled: false, steps: 24 });
  hullGeo.translate(0, 0, -L / 2);
  const p = hullGeo.attributes.position;
  for (let i = 0; i < p.count; i++) {        // taper bow (+z) and stern
    const z = p.getZ(i), u = z / (L / 2);
    const taper = u > 0 ? 1 - Math.pow(u, 2.2) * 0.92 : 1 - Math.pow(-u, 3) * 0.25;
    p.setX(i, p.getX(i) * taper);
    p.setY(i, p.getY(i) + (u > 0 ? u * u * 0.9 : u * u * 0.6));      // sheer
  }
  hullGeo.computeVertexNormals();
  const hull = new THREE.Mesh(hullGeo, hullMat); hull.castShadow = hull.receiveShadow = true; ship.add(hull);
  // deck (flat at y=0)
  const deckShape = new THREE.Shape(); const pts = 24;
  for (let i = 0; i <= pts; i++) { const u = -1 + 2 * i / pts, z = u * L / 2; const taper = u > 0 ? 1 - Math.pow(u, 2.2) * 0.92 : 1 - Math.pow(-u, 3) * 0.25; deckShape[i ? 'lineTo' : 'moveTo'](B / 2 * taper * 0.97, z); }
  for (let i = pts; i >= 0; i--) { const u = -1 + 2 * i / pts, z = u * L / 2; const taper = u > 0 ? 1 - Math.pow(u, 2.2) * 0.92 : 1 - Math.pow(-u, 3) * 0.25; deckShape.lineTo(-B / 2 * taper * 0.97, z); }
  const deckGeo = new THREE.ShapeGeometry(deckShape); deckGeo.rotateX(Math.PI / 2);
  const uv = deckGeo.attributes.uv; const dp = deckGeo.attributes.position;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, dp.getZ(i) / 4, dp.getX(i) / 4);
  const deck = new THREE.Mesh(deckGeo, deckMat); deck.position.y = 0.02; deck.receiveShadow = true; ship.add(deck);
  // gold stripe + rails
  const railMat = new THREE.MeshStandardMaterial({ color: 0x6b4128, roughness: 0.8 });
  for (const s of [-1, 1]) {
    const pathPts = []; for (let i = 0; i <= 30; i++) { const u = -0.95 + 1.85 * i / 30, z = u * L / 2; const taper = u > 0 ? 1 - Math.pow(u, 2.2) * 0.92 : 1 - Math.pow(-u, 3) * 0.25; pathPts.push(new THREE.Vector3(s * B / 2 * taper * 0.97, (u > 0 ? u * u * 0.9 : u * u * 0.6) + 0.95, z)); }
    const curve = new THREE.CatmullRomCurve3(pathPts);
    const rail = new THREE.Mesh(new THREE.TubeGeometry(curve, 60, 0.07, 6), railMat); rail.castShadow = true; ship.add(rail);
    const stripe = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pathPts.map(v => new THREE.Vector3(v.x * 1.01, v.y - 1.3, v.z))), 60, 0.06, 6), stripeMat); ship.add(stripe);
    for (let i = 0; i < 30; i += 2) { const v = pathPts[i]; const post = new THREE.Mesh(new THREE.BoxGeometry(0.09, 0.95, 0.09), railMat); post.position.set(v.x, v.y - 0.47, v.z); post.castShadow = true; ship.add(post); }
  }
  // masts, yards and sails
  const mastMat = new THREE.MeshStandardMaterial({ color: 0x7a4d2c, roughness: 0.8 });
  const sailMat = new THREE.MeshStandardMaterial({ map: sailcloth(), roughness: 0.95, side: THREE.DoubleSide });
  const sails = [];
  for (const [z, h] of [[5.6, 12], [1.4, 15]]) {
    const mast = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.24, h, 12), mastMat); mast.position.set(0, h / 2, z); mast.castShadow = true; ship.add(mast);
    for (const [y, w] of [[h * 0.42, 7.5], [h * 0.75, 5.6]]) {
      const yard = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, w, 8), mastMat); yard.rotation.z = Math.PI / 2; yard.position.set(0, y, z + 0.2); ship.add(yard);
      const sg = new THREE.PlaneGeometry(w * 0.92, h * 0.22, 12, 6); const sp = sg.attributes.position;
      for (let i = 0; i < sp.count; i++) { const x = sp.getX(i) / (w * 0.46), yy = sp.getY(i) / (h * 0.11); sp.setZ(i, (1 - x * x) * (1 - 0.3 * yy * yy) * 0.9); }
      sg.computeVertexNormals();
      const sail = new THREE.Mesh(sg, sailMat); sail.position.set(0, y - h * 0.11, z + 0.25); sail.castShadow = true; ship.add(sail); sails.push(sail);
    }
  }
  // flag at the stern (plain, no national flag)
  const flag = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.7, 8, 2), new THREE.MeshStandardMaterial({ color: 0xb8322c, side: THREE.DoubleSide }));
  flag.position.set(0, 15.6, 1.4); ship.add(flag);
  // navigator's table on deck (time-comparison stage) at stern quarterdeck
  const table = new THREE.Group();
  const top = new THREE.Mesh(new THREE.BoxGeometry(2.4, 0.08, 1.1), new THREE.MeshStandardMaterial({ map: planks([150, 100, 60], 4), roughness: 0.8 }));
  top.position.y = 0.9; top.castShadow = top.receiveShadow = true; table.add(top);
  for (const [x, z] of [[-1.1, -0.45], [1.1, -0.45], [-1.1, 0.45], [1.1, 0.45]]) { const leg = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.9, 0.08), railMat); leg.position.set(x, 0.45, z); leg.castShadow = true; table.add(leg); }
  table.position.set(0, 0, -4.2); ship.add(table);
  // capstan + barrels for scale
  const barrelMat = new THREE.MeshStandardMaterial({ color: 0x8a5a32, roughness: 0.85 });
  for (const [x, z] of [[1.8, 1.6], [1.5, 2.2], [-1.9, -1.2]]) { const b = new THREE.Mesh(new THREE.CylinderGeometry(0.33, 0.33, 0.8, 16), barrelMat); b.position.set(x, 0.42, z); b.castShadow = true; ship.add(b); }
  ship.userData = { table, sails, flag, tableTop: 0.94 };
  return ship;
}

// ---------- distant land (headland / island) ----------
export function makeLand(kind) {
  const g = new THREE.Group();
  const col = kind === 'island' ? 0x6f9b4a : 0x7d8f63;
  const m = new THREE.MeshStandardMaterial({ color: col, roughness: 1, flatShading: true });
  const geo = new THREE.SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2);
  const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const n = 1 + 0.18 * Math.sin(p.getX(i) * 5.1) * Math.cos(p.getZ(i) * 4.3); p.setXYZ(i, p.getX(i) * n, p.getY(i) * n, p.getZ(i) * n); }
  geo.computeVertexNormals();
  const hill = new THREE.Mesh(geo, m);
  if (kind === 'island') { hill.scale.set(60, 14, 40); }
  else { hill.scale.set(140, 32, 60); }
  g.add(hill);
  const cliff = new THREE.Mesh(new THREE.CylinderGeometry(1, 1.06, 1, 24, 1, true), new THREE.MeshStandardMaterial({ color: kind === 'island' ? 0xe3d29a : 0xcfc5a8, roughness: 1 }));
  cliff.scale.set(hill.scale.x * 1.0, 2.5, hill.scale.z * 1.0); cliff.position.y = 0.2; g.add(cliff);
  return g;
}

// ---------- rooms ----------
function room({ w, d, h, wallTex, floorTex, windowSide = true }) {
  const g = new THREE.Group();
  const wallMat = new THREE.MeshStandardMaterial({ map: wallTex, roughness: 0.95, side: THREE.BackSide });
  const floorMat = new THREE.MeshStandardMaterial({ map: floorTex, roughness: 0.9 });
  const box = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), [wallMat, wallMat, new THREE.MeshStandardMaterial({ color: 0x4a2d1c, side: THREE.BackSide }), floorMat.clone(), wallMat, wallMat]);
  box.position.y = h / 2; box.receiveShadow = true; g.add(box);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(w, d), floorMat); floor.rotation.x = -Math.PI / 2; floor.position.y = 0.005; floor.receiveShadow = true; g.add(floor);
  // ceiling beams
  const beamMat = new THREE.MeshStandardMaterial({ color: 0x4f2f1c, roughness: 0.9 });
  for (let x = -w / 2 + 1; x < w / 2; x += 1.6) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.28, d), beamMat); b.position.set(x, h - 0.14, 0); g.add(b); }
  // back-wall window with bright panes (light source motivation)
  if (windowSide) {
    const frame = new THREE.Mesh(new THREE.BoxGeometry(1.6, 1.6, 0.12), beamMat); frame.position.set(-w * 0.22, h * 0.58, -d / 2 + 0.06); g.add(frame);
    const pane = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 1.4), new THREE.MeshBasicMaterial({ color: 0xfff2cf, toneMapped: false })); pane.position.set(-w * 0.22, h * 0.58, -d / 2 + 0.13); g.add(pane);
    const bars = new THREE.Mesh(new THREE.BoxGeometry(0.06, 1.4, 0.05), beamMat); bars.position.set(-w * 0.22, h * 0.58, -d / 2 + 0.15); g.add(bars);
    const bars2 = bars.clone(); bars2.rotation.z = Math.PI / 2; g.add(bars2);
  }
  return g;
}

export function makeWorkshop() {
  const g = room({ w: 9, d: 7, h: 4.2, wallTex: plaster(), floorTex: (() => { const t = planks([150, 108, 70], 8); t.repeat.set(3, 3); return t; })() });
  const benchMat = new THREE.MeshStandardMaterial({ map: planks([170, 118, 70], 3), roughness: 0.85 });
  const bench = new THREE.Group();
  const top = new THREE.Mesh(new THREE.BoxGeometry(3.4, 0.14, 1.1), benchMat); top.position.y = 0.92; top.castShadow = top.receiveShadow = true; bench.add(top);
  for (const [x, z] of [[-1.5, -0.4], [1.5, -0.4], [-1.5, 0.4], [1.5, 0.4]]) { const l = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.92, 0.14), benchMat); l.position.set(x, 0.46, z); l.castShadow = true; bench.add(l); }
  bench.position.set(0, 0, -1.2); g.add(bench);
  // tool rack + tools on back wall
  const rack = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.12, 0.1), mats.darkWood); rack.position.set(1.6, 2.2, -3.42); g.add(rack);
  const toolMat = new THREE.MeshStandardMaterial({ color: 0x8f8f96, metalness: 0.6, roughness: 0.4 });
  for (let i = 0; i < 6; i++) { const t = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.5 + (i % 3) * 0.15, 0.03), i % 2 ? toolMat : mats.darkWood); t.position.set(0.6 + i * 0.4, 1.95, -3.38); g.add(t); }
  // shelf with gears (brass discs)
  const shelf = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.08, 0.4), mats.darkWood); shelf.position.set(-2.6, 1.6, -3.2); g.add(shelf);
  for (let i = 0; i < 5; i++) { const gr = new THREE.Mesh(new THREE.CylinderGeometry(0.1 + 0.05 * (i % 3), 0.1 + 0.05 * (i % 3), 0.03, 12), mats.brass); gr.rotation.x = Math.PI / 2; gr.position.set(-3.4 + i * 0.4, 1.78, -3.1); g.add(gr); }
  // plank on the bench + shavings
  const plank = new THREE.Mesh(new THREE.BoxGeometry(1.4, 0.08, 0.25), new THREE.MeshStandardMaterial({ color: 0xd8b07a, roughness: 0.8 })); plank.position.set(-0.6, 1.03, -1.05); plank.castShadow = true; g.add(plank);
  g.userData = { bench, benchTop: 0.99, plank };
  return g;
}

export function makeBoardroom() {
  const wall = canvasTex(512, 512, (gg, W, H) => { gg.fillStyle = '#5d6f5a'; gg.fillRect(0, 0, W, H); gg.fillStyle = 'rgba(255,255,255,0.05)'; for (let x = 0; x < W; x += 64) gg.fillRect(x, 0, 6, H); gg.fillStyle = '#3e2a1c'; gg.fillRect(0, H * 0.72, W, H * 0.28); }, [3, 1]);
  const g = room({ w: 10, d: 7, h: 4.6, wallTex: wall, floorTex: (() => { const t = planks([120, 80, 52], 8); t.repeat.set(3, 3); return t; })() });
  const cloth = new THREE.MeshStandardMaterial({ color: 0x2f6a45, roughness: 1 });
  const table = new THREE.Mesh(new THREE.BoxGeometry(4.2, 0.9, 1.4), cloth); table.position.set(0, 0.45, -1.4); table.castShadow = table.receiveShadow = true; g.add(table);
  // portrait-less frames on wall, candlesticks
  for (const x of [-2.6, 2.6]) { const f = new THREE.Mesh(new THREE.BoxGeometry(1.1, 1.4, 0.06), mats.brass); f.position.set(x, 2.8, -3.45); g.add(f); const c = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 1.2), new THREE.MeshStandardMaterial({ color: 0x3b5361 })); c.position.set(x, 2.8, -3.41); g.add(c); }
  for (const x of [-1.6, 1.6]) { const cs = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.09, 0.35, 12), mats.brass); cs.position.set(x, 1.08, -1.2); g.add(cs); const fl = new THREE.Mesh(new THREE.SphereGeometry(0.035, 8, 8), new THREE.MeshBasicMaterial({ color: 0xffd27a, toneMapped: false })); fl.position.set(x, 1.3, -1.2); g.add(fl); }
  g.userData = { tableTop: 0.9 };
  return g;
}
