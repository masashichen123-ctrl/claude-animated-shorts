# Build one Short in the Blender 3D cartoon look
You build ALL scenes of one Short (your message names it), check them, make its sound and push. Rendering at full quality is done afterwards by other machines, so do not render the whole film yourself.

| Short | source folder | your folder | branch |
|---|---|---|---|
| elevator | videos/elevator | videos/elevator3d | claude/five-build-elevator |
| piggybank | videos/piggybank | videos/piggybank3d | claude/five-build-piggybank |
| pencap | videos/pencap | videos/pencap3d | claude/five-build-pencap |
| coins | videos/coins | videos/coins3d | claude/five-build-coins |
| keyboard | videos/keyboard | videos/keyboard3d | claude/five-build-keyboard |

## Start
1. `bash videos/five3d/setup.sh` (Blender as a Python module). Python is `/tmp/farm/env/bin/python`.
2. Read `videos/popcorn3d/` completely: pc.py, pc2.py (helpers) and the five scene_*.py. That Short was approved: **match its look, quality, camera style and code pattern**. Look at `videos/popcorn3d/out/popcorn3d.mp4` as contact sheets (`python3 videos/barber3d/sheet.py out.jpg <width> <cols> files...`).
3. Read the source folder: voice/script.txt, voice/words.json (word times in seconds; frame = round(s*30)), BRIEF.md (beats), FACTS.md (what must NOT be shown or claimed), audio/mix.py, and its finished old-style video in out/ for the story beats. The voice is final: never change it. The new pictures are a fresh, better staging, not a copy of the old ones.
4. Older Blender Shorts hold reusable parts (the common.py chain that pc.py imports; manhole, clock, tennis, pizzatable, jeans, donut). Search there before modelling something.

## Files to make in your folder
- `kit.py`: imports popcorn3d's pc2 (add ../popcorn3d to sys.path) and adds the props and the cast of this Short. Same character has the same clothes in every scene.
- `scene_<name>.py`, 4 to 6 places. Each owns whole ranges of film frames, listed in its first comment. Together they cover 0 .. N-1 exactly once; N = round(voice.wav seconds * 30) rounded up. Run: `python scene_x.py <out_dir> <a-b|list> [scale]`; `PREVIEW=1` = fast and without line pass, `SKIP=1` = resume, always set `FASTINK=1` for real frames.
- `mix_full.py`: like popcorn3d/mix_full.py; reuse the source audio/mix.py (voice, tune, effect names) with a new CUES list timed to YOUR pictures, also adapt MUSIC_DIPS and anything that depends on the old cue file. Output full_mix.wav, exactly N frames long, -14 LUFS, true peak at most -1 dB.
- `READY.md` (last): a table `scene | first | last` with every range, N, and what you checked and what you are unsure of.

## Look and staging rules (the user's, strict)
- 1080x1920, 30 fps, no captions, no logos or brand names. Text in the picture only as short signs that are really needed.
- The world is real 3D: painted textures, depth, furniture, things on the walls, foreground and background. No empty or unfinished background, no bare set edge or gap in ANY frame, also when the camera moves. Rich saturated colour, a different light mood per place, correct soft violet shadows on the ground under everything.
- White bean-head characters, big expressive faces that change with the story, two lively eyes, stick limbs. Outlines clearly visible, not too thick, crisp, never flickering.
- First frame is striking and says the subject at once; the last frame leads back into the first (loop).
- Few cuts. Instead long gliding camera moves (dolly, truck, crane, orbit) that never stop dead; small kicks on hits. A jump cut only when the place changes, best hidden by a move, a wipe object or a match.
- Something acts in every second; every joke lands on its word (0-3 frames before it).
- Never crop a head or hat of an acting character; keep faces out of the lowest quarter.
- Walking means walking: legs step, feet stay planted (use walk()). No sliding, no floating props, no popping in or out of view, no jitter, no jumps between neighbouring frames.
- Nothing passes through anything: hands, props, chairs, walls, other people. Hands really touch and hold what they carry, during the whole move.
- Sound: voice at full volume, quiet upbeat music, short effects. No long noise beds, sirens, buzzers, beeps or bell loops.
- Nothing copied from any other channel's characters, stories or shots. Do not open or use the folder `references/`.

## Check before you say READY (do all of it)
1. PREVIEW render of EVERY frame of every scene at scale 0.3 to 0.4 (3 processes at a time, not more), look at contact sheets of all frames in order, at least every 3rd frame at a readable size and every frame around fast actions and range borders. Fix what you find, look again.
2. Full quality stills (`FASTINK=1`, scale 1.0) of at least 3 frames per scene; compare them side by side with popcorn3d frames: equal or better.
3. Measure neighbouring frames for jumps (mean absolute difference); every peak must be a planned cut or hit.
4. Every scene script must run on a fresh machine: commit every file it needs. `videos/barber3d/faces/` is git-ignored, so `git add -f` any face image you create there.

## Working rules
- Work alone, with files and Bash only. Do not message other sessions, do not schedule anything, start no sessions or agents, do not open a pull request, ask no questions: decide yourself and note it in READY.md.
- Change only files in your folder (and new face images). If a shared file truly has a bug, work around it in kit.py.
- Commit and push after every finished scene to your branch only (`git push -u origin HEAD:<branch>`). Do not commit preview pictures. Commit messages must not name an AI model.
- Be quick: aim to push the first finished scene within an hour and everything within about three. Long commands go in the background; never let a check be skipped to save time.
- The last commit's message is exactly `READY <short>`. Then stop.

## Voice: Liam (ElevenLabs, user's choice)
`voice_liam/<x>.mp3` is the paid take (one per script, do not generate again), `<x>.wav` is that take fitted to the film by `fit.py`, `<x>_mix.wav` is the finished sound of a Short that is still rendering: copy it over `<x>3d/full_mix.wav` before assemble.py.
