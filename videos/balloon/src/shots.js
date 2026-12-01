// Shot list. Each shot: frames [a, b) and run(ctx, f, local) -> look {focus, aperture, flash, shadowAt}
// Frame numbers are 30 fps; word frames come from voice/hook_words.json (+3 frame voice offset).
const V0 = 3; const fr = s => Math.round(V0 + s * 30);
const WORD = { fly: fr(1.26), sheep: fr(1.98), duck: fr(2.76), rooster: fr(3.40), end: fr(3.9) };

export const SHOTS = [
  { a: 0, b: 150, run(c, f) {
    const { THREE, cam, balloon, sheep, duck, rooster, sweat, smoke, crowd, util: U } = c;
    // balloon: tethered bob, then released on "fly" and climbing faster and faster
    const rel = WORD.fly - 3;
    const t = U.ramp(f, rel, 150);
    const y = 1.2 + 30 * Math.pow(t, 1.4) + (f < rel ? Math.sin(f * 0.25) * 0.08 : 0);
    balloon.position.set(0, y, 0); balloon.rotation.set(Math.sin(f * 0.05) * 0.02, 0, Math.sin(f * 0.07) * 0.025);
    const env = balloon.userData.envelope; const breathe = 1 + Math.sin(f * 0.18) * 0.008 + U.kick(f, rel, 10) * 0.05;
    env.scale.set(breathe, 2 - breathe, breathe);

    // camera: low among the crowd, then a crane that rises with the cage and pushes in
    const w = U.smoother(U.ramp(f, rel - 6, rel + 34));
    const cage = new THREE.Vector3(0, y, 0);
    const pA = new THREE.Vector3(-3.2, 1.95, 19), lA = new THREE.Vector3(0, 9.5, 0);
    const push = U.smooth(U.ramp(f, rel + 34, 150));
    const pB = cage.clone().add(new THREE.Vector3(1.3, 2.5 + push * 0.6, 5.0 - push * 0.8));
    const lB = cage.clone().add(new THREE.Vector3(0, 0.75, 0));
    cam.position.lerpVectors(pA, pB, w);
    const look = new THREE.Vector3().lerpVectors(lA, lB, w);
    cam.up.set(0, 1, 0); cam.lookAt(look);
    cam.rotateZ(-0.035 * w);
    cam.fov = U.lerp(52, 36, w) - push * 2;

    // crowd faces the balloon, cheers after release
    crowd.userData.pose(f, { x: 0, z: 0 }, U.smooth(U.ramp(f, rel, rel + 15)));

    // smoke puffs rising from the braziers
    smoke.children.forEach((b, i) => { const d = b.userData; const age = ((f / 70) + d.ph) % 1; const sx = i % 2 ? 3 : -3;
      b.position.set(sx + d.x * age * 1.5, 2 + age * 6, 0.9 + d.z * age * 1.2); b.scale.setScalar(d.s * 0.45 * (0.3 + age) * (1 - age * age)); b.visible = age < 0.97 && f < 75; });

    // animals
    const kickAll = U.kick(f, rel, 7) * 0.12;
    const scared = U.smooth(U.ramp(f, WORD.end - 4, WORD.end + 6));
    const lookDown = [0, -1];
    c.poseAnimal(sheep, f, { s: 1, pop: U.kick(f, WORD.sheep - 2, 6) * 1.2, squash: kickAll - U.kick(f, WORD.sheep - 2, 5) * 0.12,
      blink: c.blinkAt(f, [30, WORD.sheep + 6, 132]), mouth: f >= WORD.sheep - 2 && f < WORD.sheep + 10 ? 'oh' : (scared > 0.5 ? 'oh' : 'flat'),
      look: f < WORD.sheep - 2 ? [0.6, -0.8] : (scared > 0.5 ? lookDown : [0.2, 0]), eyeScale: 1 + scared * 0.3, yaw: f < WORD.sheep - 2 ? 0.4 : 0.15, tilt: scared * 0.35 });
    c.poseAnimal(duck, f, { s: 1, ph: 1.3, pop: U.kick(f, WORD.duck - 2, 6) * 1.2, squash: kickAll - U.kick(f, WORD.duck - 2, 5) * 0.12,
      blink: c.blinkAt(f, [52, WORD.duck + 7]), open: f >= WORD.duck - 1 && f < WORD.duck + 8 ? 1 : 0,
      look: scared > 0.5 ? lookDown : (f < WORD.duck - 2 ? [-0.5, -0.6] : [0.3, 0]), eyeScale: 1 + scared * 0.3, yaw: f < WORD.duck - 2 ? -0.5 : 0, tilt: scared * 0.35 });
    const crow = f >= WORD.rooster - 1 && f < WORD.rooster + 18;
    c.poseAnimal(rooster, f, { s: 1, ph: 2.1, pop: U.kick(f, WORD.rooster - 2, 6) * 1.3, squash: kickAll - U.kick(f, WORD.rooster - 2, 5) * 0.14,
      blink: c.blinkAt(f, [18, 75]), open: crow ? 1 : 0, tilt: crow ? -0.45 : scared * 0.35,
      look: scared > 0.5 ? lookDown : [-0.3, 0], eyeScale: crow ? 0.6 : 1 + scared * 0.3, yaw: crow ? 0 : -0.2 });
    // sweat drop pops in on the sheep, slides down
    const sw = U.pop(f, 24, 8); sweat.visible = f >= 24; sweat.scale.set(0.05 * sw, 0.08 * sw, 0.05 * sw); sweat.position.y = 0.22 - U.ramp(f, 32, 150) * 0.12;

    const focus = cam.position.distanceTo(look);
    return { focus, aperture: U.lerp(0.35, 1.1, w), shadowAt: new THREE.Vector3(0, Math.min(y, 20), 0) };
  } },
];
export const DURATION = 150;
