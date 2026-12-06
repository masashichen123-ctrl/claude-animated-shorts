import fs from 'fs'; import * as T from './src/timeline.js';
const speed = [], beta = [], vel = []; for (let f = 0; f <= T.NF; f++) { const sp = T.speedAt(f); const m = T.mech(T.simAt(f)); speed.push(sp); beta.push(m.beta); vel.push(m.betaDot * sp); }
const beats = T.beatsBetween(0, T.NF).map(b => ({ f: b.f, h: b.h, sp: T.speedAt(b.f), un: T.frameOfSim(T.S0 + (b.h * Math.PI - Math.asin(T.BW / T.AMP)) / T.OMEGA) }));
fs.writeFileSync('out/timeline.json', JSON.stringify({ NF: T.NF, speed, vel, beats, SK: T.SK, caps: T.CAPS.map(c => c.a), steps: T.STEPS.map(s => s.a), title: T.TITLE.a, end: T.END.a }));
console.log('beats', beats.length);
