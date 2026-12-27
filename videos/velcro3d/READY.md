# velcro3d is ready to render

N = 1325 frames (0-1324), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1325 frames, -14.1 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_shop.py | 0 | 120 |
| scene_alps.py | 121 | 258 |
| scene_home.py | 259 | 380 |
| scene_home.py | 381 | 502 |
| scene_macro.py | 503 | 596 |
| scene_macro.py | 597 | 690 |
| scene_shop.py | 691 | 820 |
| scene_shop.py | 821 | 952 |
| scene_cafe.py | 953 | 1038 |
| scene_cafe.py | 1039 | 1123 |
| scene_moon.py | 1124 | 1162 |
| scene_square.py | 1163 | 1291 |
| scene_shop.py | 1292 | 1324 |

Use `FASTINK=1` for real frames. About 30-60 s a frame with three running at once on a 4-core machine without a graphics card.
Every scene paints its own textures at the start; no picture files are needed in this folder.

## Checked
- Every one of the 1325 frames rendered with `PREVIEW=1` without an error and looked at on contact sheets (every 2nd to 4th frame, every frame at the fast camera moves out of the cafe).
- After the last changes (outlines on table and stool legs, door frame, moon, stars) shop, home and cafe were previewed again at every 2nd frame; alps, macro and square were not run in full again; the moon was, from 1144 on, and the cafe again from 1069 to 1120.
- Jumps between neighbouring frames measured (`barber3d/jump.py`): only the planned ones (whip to the bench 1071, whip up to the moon 1113-1120, flash 1121-1129, whip into the stars 1155-1157, star sky to star sky 1163). Other place changes are hidden by the window picture (121), leaves (259), a flash (503), trousers (691), velvet (953) and the lab coat (1292); the last frame runs into the first.
- `REACH=1`: no hand misses its target.
- Full-quality stills (`FASTINK=1`, full size) in every scene, among 12-frame runs and single frames.
- Blinking lines: 2 runs of 12 neighbouring full-quality frames per scene through `five3d/mcblink.py` (cafe 3). No hit in most runs; the hits that remain (alps 206-217, home 284-295 and 446-457, shop 836-847, moon 1148-1159, square 1183-1194) are few. All were looked at in close-up: thin steady lines that are there in every neighbouring frame, and once a glove moving past (moon).
- Order does not matter: 101 frames over all seven scenes rendered forwards and backwards give the same pictures. This check found one real fault (the boy's hands followed his jacket one frame late), which is repaired.
- The branch was cloned fresh and one frame per scene script rendered there: the same pictures as in this folder; the sound file too.
- Content: no brand name, no flag, no agency mark, only a walk (no hunt). The only words in the picture are VELOURS and CROCHET.

## Unsure
- Nobody has watched it as a moving film with sound yet; movement was judged from frame sheets and measurements only.
- The voice is raised by one constant gain to reach the loudness; its highest peaks (4 % of the time) are rounded by up to 6.5 dB to keep the true peak under -1 dB.
- From 218 to 228 George and the dog are both hidden in the bush; only leaves and his feather move.
