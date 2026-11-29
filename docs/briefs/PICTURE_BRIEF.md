# Picture agent brief (template)

Give this to the agent that builds the picture. Replace every `{{PLACEHOLDER}}`. This is the brief used for every finished short (emu, bat, whale, marathon, chicago, vault), lightly edited per story.

---

You are building the PICTURE of a new vertical cartoon short, "{{TITLE}}" ({{ONE-LINE SETTING, e.g. Florence, Oregon, 1970}}). It must reach the same premium look as our finished {{LAST 2-3 SHORTS}} shorts. Same engine and look stack: three.js inside Remotion, 2D cartoon character cards in a painted, ink-outlined 3D world, lens blur, a colour grade.

## Project
- `{{ABS PATH}}/projects/{{name}}-short`. It's a copy of `projects/{{template}}-short` (node_modules through a symlink).
- Composition `{{Name}}Short` (1080x1920, 30 fps), source `src/videos/{{name}}/`:
  - `{{Name}}.tsx`: the composer. Keep the post chain: ink -> lens blur -> bloom -> tone map -> grade.
  - `story.ts`: shots, cameras, kicks, DOF table, foreground props.
  - `build.ts` + `paint.ts`: sets, props, painted textures.
  - `toon.ts`: the Canvas2D character drawing `Pen` API. `cast.ts`: billboards and staging per shot. `cardshade.ts`: card lighting.
  - `world.ts`: sky, fog, sun, water, glue. `lights.ts`, `shade.ts`, `grade.ts`: light presets, shading, colour grade.
  - `ink.ts` (outline pass), `lensblur.ts` (depth of field).
- These files still contain the {{TEMPLATE}} story. Rewrite the story-specific parts for the {{NEW}} story and delete the template-specific code. KEEP the look machinery and its tuned values (ink widths/colours, lens blur, grade, bloom, light presets, card shading, character style: egg-shaped bean heads h/w ~.94, plum ink, stick limbs, ~3.5 head-heights, near-white skin #fbf7f2 lit by the scene).
- Quality bar: look at `projects/{{template}}-short/out/{{template}}/.../contact_*.jpg` and the finished video `{{ABS PATH}}/{{video}}.mp4`. Read the repo-root `SKILL.md` ("Final look values", "Gotchas", "Readability traps") and `projects/missile-short/look_reports/` (BUILDERS.md, verify_r2.md, topic reports) for measured targets.

## Lessons from earlier reviews: apply from the start
- Real colour separation, not monochrome: deep blue day sky (#3e7fd2 top -> pale horizon) with white clouds; one hero colour per shot; golden/dusk shots amber/peach with blue shadows (never pink); night = navy sky + warm moon + warm lamp/candle glow as the hero accent + cool rim light on characters.
- Subjects BIG in frame (hook subject ~40 % of frame height). The hero prop must be huge and readable in its close-ups.
- The MONEY SHOTS ({{LIST FRAMES, e.g. hook @99-131, the explosion @960}}) must fill the frame and read in one second.
- No flat monochrome frames, no cut-off foreground blobs, no empty ground areas, no unreadable top-down views (30-45 degrees high at most), no giant out-of-focus faces over 40 % of the frame, no natural objects that look like striped cakes.
- Props must read as their objects (a car must look like a car, money like money).
- Every hold creeps (slow push-in) so QA never flags a frozen span.
- No captions, no readable words or digits anywhere (stencils/pictograms only). Nobody is hurt on screen.

## What to build
`SHOTS.md` holds {{N}} shots, TOTAL = {{FRAMES}} frames. Follow it exactly:
- Frame ranges, XF dissolves (5 f), FLASH_AT = {{FLASH}} and the event frames are LOCKED: a sound designer times SFX and music to them in parallel.
- Narration: `voice/voice.wav`, word frames in `voice/words.json`. Visual reactions land 0-3 f before their word.
- Sets: {{LIST}}. Props: {{LIST}}. Characters and animation poses/expressions: {{LIST}} (our own designs; never trace a reference).

## Working rules
- Stills: `STILLS_ENTRY=src/index.tsx node scripts/stills.mjs out/{{name}}/s1_ <frames|shots> 0.5` (~15-30 s each after a ~40 s bundle on 4 CPU cores).
  - FIRST update `SHOT_RANGES` in `scripts/stills.mjs` and the `R=(...)` arrays in `scripts/render_shots.sh` and `scripts/render_chunks.sh` to the new shot starts plus TOTAL.
  - Other work shares the CPU: render only the stills you need.
  - LOOK at the stills (build contact sheets with PIL) and compare them with the template's stills. Fix what you see.
- `npx tsc --noEmit` must show no new errors (the 6 `Element | null` errors in the composer .tsx are known noise).
- Do NOT edit `voice/`, `public/{{name}}/` or `audio/`. Do NOT git commit or push; the lead does that.
- Where `SHOTS.md` leaves a beat free, align it to the sound designer's frames in `audio/cues.md` once that file exists, and list any mismatch in your report.
- At least 3 render -> look -> fix rounds, until every shot reads in 1 second at phone size. Finish with a motion sanity pass: stills every 6 frames through the moving shots, checking for pops, flicker, objects crossing the lens, smoke/dust blobs covering subjects.
- Final message, <= 200 words: what you built, weak spots, and the paths of the contact sheets (`out/{{name}}/contact_*shots.jpg` = all mid-shot stills, `contact_events.jpg` = the event frames).
