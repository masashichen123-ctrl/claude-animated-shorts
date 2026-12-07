import * as THREE from 'three';
// Render pipeline: colour (MSAA) -> normals+depth -> ink composite -> 1/4-res blur -> final (DOF mix + grade).
// Every pixel size scales with output height / 1920.
const VS = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`;

const INK_FS = `
precision highp float;
uniform sampler2D tColor, tNormal, tDepth; uniform vec2 px; uniform float cn, cf, radius, depthK, normK; uniform vec3 inkColor;
varying vec2 vUv;
float lin(float d){ float z = d * 2.0 - 1.0; return (2.0 * cn * cf) / (cf + cn - z * (cf - cn)); }
void main(){
  vec4 col = texture2D(tColor, vUv);
  float d0 = lin(texture2D(tDepth, vUv).r);
  vec3 n0 = texture2D(tNormal, vUv).xyz * 2.0 - 1.0;
  float e = 0.0;
  for (int i = 0; i < 8; i++) {
    float a = float(i) * 0.785398;
    vec2 o = vec2(cos(a), sin(a)) * radius * px;
    float d1 = lin(texture2D(tDepth, vUv + o).r);
    vec3 n1 = texture2D(tNormal, vUv + o).xyz * 2.0 - 1.0;
    // only the nearer side of a depth step draws (keeps silhouettes on the object, avoids double lines)
    float de = (d1 - d0) / max(d0, 0.001);
    e = max(e, smoothstep(depthK, depthK * 2.2, de));
    e = max(e, smoothstep(normK, normK + 0.25, 1.0 - dot(n0, n1)) * step(d0, cf * 0.98));
  }
  gl_FragColor = vec4(mix(col.rgb, inkColor, e * 0.94), 1.0);
}`;

const BLUR_FS = `
precision highp float; uniform sampler2D tIn; uniform vec2 dir; varying vec2 vUv;
void main(){
  float w[5]; w[0]=0.227027; w[1]=0.1945946; w[2]=0.1216216; w[3]=0.054054; w[4]=0.016216;
  vec3 c = texture2D(tIn, vUv).rgb * w[0];
  for (int i = 1; i < 5; i++) { c += texture2D(tIn, vUv + dir * float(i)).rgb * w[i]; c += texture2D(tIn, vUv - dir * float(i)).rgb * w[i]; }
  gl_FragColor = vec4(c, 1.0);
}`;

const FINAL_FS = `
precision highp float;
uniform sampler2D tSharp, tBlur, tDepth; uniform float cn, cf, focus, aperture, sat, contrast, vig, flash, fade, warmth, mblur;
uniform vec3 lift, tint; varying vec2 vUv;
float lin(float d){ float z = d * 2.0 - 1.0; return (2.0 * cn * cf) / (cf + cn - z * (cf - cn)); }
void main(){
  float d = lin(texture2D(tDepth, vUv).r);
  float coc = clamp(abs(d - focus) / max(d, 0.001) * aperture, 0.0, 1.0);
  vec3 sharp = texture2D(tSharp, vUv).rgb;
  if (mblur > 0.001) { vec3 acc = vec3(0.0); for (int i = -6; i <= 6; i++) acc += texture2D(tSharp, vUv + vec2(float(i) * mblur * 0.012, 0.0)).rgb; sharp = acc / 13.0; }
  vec3 c = mix(sharp, texture2D(tBlur, vUv).rgb, smoothstep(0.0, 1.0, coc) * (1.0 - min(1.0, mblur * 2.0)));
  c = clamp(c, 0.0, 1.0);
  c = mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, c));
  // grade: saturation, S-contrast around mid-grey, warm-lifted blacks, tint
  float l = dot(c, vec3(0.2126, 0.7152, 0.0722));
  c = mix(vec3(l), c, sat);
  c = clamp((c - 0.5) * contrast + 0.5, 0.0, 1.0);
  c = c * tint;
  c = lift + c * (1.0 - lift);
  c.r += warmth * 0.03; c.b -= warmth * 0.03;
  vec2 q = vUv - 0.5; q.x *= 0.75; float v = 1.0 - vig * smoothstep(0.18, 0.62, length(q));
  c *= v;
  c = mix(c, vec3(1.0), flash);
  c = mix(c, vec3(0.0), fade);
  gl_FragColor = vec4(c, 1.0);
}`;

export class Pipeline {
  constructor(renderer, W, H) {
    this.r = renderer; this.W = W; this.H = H; const s = H / 1920; this.s = s;
    const mk = (w, h, o = {}) => new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, ...o });
    this.rtColor = mk(W, H, { samples: 4 });
    this.rtNormal = mk(W, H, { depthTexture: new THREE.DepthTexture(W, H, THREE.FloatType) });
    this.rtInk = mk(W, H);
    const bw = Math.round(W / 4), bh = Math.round(H / 4);
    this.rtB1 = mk(bw, bh); this.rtB2 = mk(bw, bh);
    this.normalMat = new THREE.MeshNormalMaterial();
    this.quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const geo = new THREE.PlaneGeometry(2, 2);
    this.ink = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: INK_FS, uniforms: {
      tColor: { value: this.rtColor.texture }, tNormal: { value: this.rtNormal.texture }, tDepth: { value: this.rtNormal.depthTexture },
      px: { value: new THREE.Vector2(1 / W, 1 / H) }, cn: { value: 0.1 }, cf: { value: 2000 },
      radius: { value: 2.4 * s }, depthK: { value: 0.035 }, normK: { value: 0.32 }, inkColor: { value: new THREE.Color('#1c1420') } } });
    this.blur = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: BLUR_FS, uniforms: { tIn: { value: null }, dir: { value: new THREE.Vector2() } } });
    this.final = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FINAL_FS, uniforms: {
      tSharp: { value: this.rtInk.texture }, tBlur: { value: this.rtB2.texture }, tDepth: { value: this.rtNormal.depthTexture },
      cn: { value: 0.1 }, cf: { value: 2000 }, focus: { value: 10 }, aperture: { value: 0.0 },
      sat: { value: 1.12 }, contrast: { value: 1.08 }, vig: { value: 0.16 }, flash: { value: 0 }, fade: { value: 0 }, warmth: { value: 0.3 }, mblur: { value: 0 },
      lift: { value: new THREE.Color(35 / 255 * 0.6, 19 / 255 * 0.6, 22 / 255 * 0.6) }, tint: { value: new THREE.Color(1, 1, 1) } } });
    this.quad = new THREE.Mesh(geo, this.ink); this.quadScene = new THREE.Scene(); this.quadScene.add(this.quad);
  }
  pass(mat, target) { this.quad.material = mat; this.r.setRenderTarget(target); this.r.render(this.quadScene, this.quadCam); }
  render(scene, cam, look = {}) {
    const r = this.r; const U = this.final.uniforms;
    for (const u of [this.ink.uniforms, U]) { u.cn.value = cam.near; u.cf.value = cam.far; }
    r.setRenderTarget(this.rtColor); r.setClearColor(0x000000, 1); r.clear(); r.render(scene, cam);
    const bg = scene.background; scene.background = null; scene.overrideMaterial = this.normalMat;
    const hidden = []; scene.traverse(o => { if (o.userData.noInk && o.visible) { o.visible = false; hidden.push(o); } });
    r.setRenderTarget(this.rtNormal); r.setClearColor(0x8080ff, 1); r.clear(); r.render(scene, cam);
    hidden.forEach(o => o.visible = true); scene.overrideMaterial = null; scene.background = bg;
    this.pass(this.ink, this.rtInk);
    const bu = this.blur.uniforms, bw = this.rtB1.width, bh = this.rtB1.height;
    bu.tIn.value = this.rtInk.texture; bu.dir.value.set(1.6 / bw, 0); this.pass(this.blur, this.rtB1);
    bu.tIn.value = this.rtB1.texture; bu.dir.value.set(0, 1.6 / bh); this.pass(this.blur, this.rtB2);
    bu.tIn.value = this.rtB2.texture; bu.dir.value.set(1.6 / bw, 0); this.pass(this.blur, this.rtB1);
    bu.tIn.value = this.rtB1.texture; bu.dir.value.set(0, 1.6 / bh); this.pass(this.blur, this.rtB2);
    U.focus.value = look.focus ?? 10; U.aperture.value = look.aperture ?? 0;
    U.flash.value = look.flash ?? 0; U.fade.value = look.fade ?? 0; U.mblur.value = look.mblur ?? 0;
    if (look.sat !== undefined) U.sat.value = look.sat;
    if (look.tint) U.tint.value.set(look.tint);
    this.pass(this.final, null);
  }
}
