# rubberduck: ready to render

N = 1278 frames, 30 fps, 1080x1920. Every frame 0..1277 is covered exactly once.

Run: `python scene_x.py <out_dir> <first>-<last>` (Blender as Python module, same as popcorn3d). `FASTINK=1` was on for every full-quality check.

| scene | first | last |
|---|---|---|
| scene_ocean | 0 | 104 |
| scene_ship | 105 | 264 |
| scene_ship | 265 | 434 |
| scene_beach | 435 | 524 |
| scene_beach | 525 | 615 |
| scene_lab | 616 | 701 |
| scene_lab | 702 | 787 |
| scene_shore | 788 | 846 |
| scene_lab | 847 | 864 |
| scene_gyre | 865 | 964 |
| scene_arctic | 965 | 1045 |
| scene_sun | 1046 | 1173 |
| scene_tub | 1174 | 1255 |
| scene_ocean | 1256 | 1277 |

Each frame is computed from its number alone, so a range can be cut anywhere.

Sound: `full_mix.wav` (made by `mix_full.py`, needs numpy and scipy): exactly 1278 frames, -13.9 LUFS, true peak -1.1 dB. Voice unchanged, music about 20 LU below it.

## Checked
- Preview (scale 0.3) of every frame of every scene, seen on contact sheets (every 2nd or 3rd frame readable). The ranges touched by later fixes were previewed again.
- Jump measurement over all neighbouring frames: the only peaks are the planned changes of place 104/105, 787/788, 846/847 and 1045/1046 (864/865 is a planned change too, inside a fast move). The other changes of place are hidden (foam wipe at 434/435, 1173/1174 and 1255/1256; dark sunglasses at 615/616; night sky at 964/965).
- Loop 1277 -> 0: same duck, same camera, no leftover ripple.
- Blink test at full quality, 2 x 12 neighbouring frames per scene with mcblink: ocean 20-31, 84-95; ship 150-161, 326-337; beach 470-481, 575-586; lab 690-701, 735-746; shore 800-811, 832-843; gyre 876-887, 938-949; arctic 990-1001, 1020-1031; sun 1070-1081, 1140-1151; tub 1186-1197, 1224-1235. One hit (frame 803): looked at, it is the sand castle in the fast pan, not a blinking line. The painted foam on the water was made finer after these runs; since then checked at full quality on frame 332 only.
- Full-quality stills looked at in every scene.
- Clean clone of the branch: one frame of every scene rendered from committed files only, same picture as in the working folder.
- Render cost: about 45 s for a single frame with loading, with two other renders running.

## Decisions
- The scientist is an invented figure (brown curls, glasses, no name). No ship name, company or toy brand. Nobody on the ship is hurt.
- The container is yellow so that it stands out in the storm.
- The toy the child is looking for sits on the foam on their own head.

## Unsure
- 105-190 (calm sea) and 447-488 (bay before the toys land) are the quietest stretches: only gulls, the slow camera and drifting toys move.
- The sound was measured, not listened to by a person.
