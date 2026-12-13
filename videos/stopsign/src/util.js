// deterministic helpers
export function rng(seed) { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = t => { t = clamp(t); return t * t * (3 - 2 * t); };
export const smoother = t => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
export const easeOut = (t, p = 3) => 1 - Math.pow(1 - clamp(t), p);
export const easeIn = (t, p = 2) => Math.pow(clamp(t), p);
// a 0..1 ramp between frames a and b
export const ramp = (f, a, b) => clamp((f - a) / (b - a));
// spring "pop": 0 before f0, overshoots to ~1.15 then settles at 1
export function pop(f, f0, dur = 9) {
  if (f < f0) return 0; const t = (f - f0) / dur; if (t >= 2.2) return 1;
  return 1 - Math.exp(-3.2 * t) * Math.cos(5.2 * t);
}
// impulse that rises fast and decays: for squash, kicks
export function kick(f, f0, dur = 8) { if (f < f0) return 0; const t = (f - f0) / dur; return t > 4 ? 0 : Math.exp(-t * 1.6) * Math.sin(Math.min(t, 1) * Math.PI * 0.5 + 0.0001); }
