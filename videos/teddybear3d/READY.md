# teddybear3d is ready to render

N = 1201 frames (0-1200), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1201 frames, -14.3 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_bedroom.py | 0 | 120 |
| scene_forest.py | 121 | 275 |
| scene_forest.py | 276 | 430 |
| scene_forest.py | 431 | 585 |
| scene_press.py | 586 | 744 |
| scene_shop.py | 745 | 900 |
| scene_shop.py | 901 | 1056 |
| scene_office.py | 1057 | 1158 |
| scene_bedroom.py | 1159 | 1200 |

Use `FASTINK=1` for real frames. About 25-40 s a frame alone on a 4-core machine without a graphics card, about 60 s with two or three running at once.
All outlines are hull ink, so `tkit.run2` switches the slow line pass off (`OLDINK=1` switches it on again; three stills compared, no line differs).
`assets/sk1-7.png` are the artist's drawings, made by `make_sheets.py`; they are committed and need no new run.

## Checked
- Every one of the 1201 frames rendered with `PREVIEW=1` without an error and looked at on contact sheets in order (forest, bedroom, study and artist's room every frame, shop every frame, then every 3rd after the last changes).
- Jumps between neighbouring frames measured inside every scene (`barber3d/jump.py`): no unplanned one. Place changes are hidden by leaves (121), matching drawings (586, 745) and matching bear faces (873, 1057, 1159); the last frame runs into the first.
- Full-quality stills (`FASTINK=1`, full size): at least 3 per scene script.
- Blinking lines: 2 runs of 12 neighbouring full-quality frames per scene through `five3d/mcblink.py`. Two real faults found and repaired (wardrobe foot at the floor, shop window reveal) and tested again. The hits that remain (bedroom 52-63, press 640-651 and 690-701, shop 948-959) were looked at as samples in close-up: thin steady lines that are there in every frame while the camera moves fast.
- A frame rendered alone equals the same frame rendered after others (26 frames, pixel for pixel).
- The branch was cloned fresh and one frame per scene script rendered there: pixel for pixel the same; the sound file too.
- Content: no gun anywhere, nobody hurt, no real paper's name, no flags; the film never says or shows that the real bear went free. The only sign is "Teddy's Bear".

## Unsure
- Nobody has watched it as a moving film with sound yet; movement was judged from frame sheets and measurements only.
- The voice is raised by one constant gain to reach the loudness; its highest peaks (2 % of the time) are rounded by up to 4.6 dB to keep the true peak under -1 dB.
- After the last small changes (boxes sunk into the floor, magnifier, window frame) only the ranges concerned were previewed again; the artist's room got four sample frames.
