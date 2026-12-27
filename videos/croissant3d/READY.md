# croissant3d is ready to render

N = 1497 frames (0-1496), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1497 frames, -14.0 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_paris.py | 0 | 117 |
| scene_vienna.py | 118 | 246 |
| scene_road.py | 247 | 337 |
| scene_road.py | 338 | 427 |
| scene_bakery.py | 428 | 532 |
| scene_bakery.py | 533 | 636 |
| scene_copy.py | 637 | 739 |
| scene_copy.py | 740 | 842 |
| scene_dough.py | 843 | 1001 |
| scene_dough.py | 1002 | 1161 |
| scene_rich.py | 1162 | 1293 |
| scene_rich.py | 1294 | 1425 |
| scene_paris.py | 1426 | 1496 |

Run: `FASTINK=1 python scene_x.py <out_dir> <a-b> 1.0`. Every script always builds its whole set and works out each frame from its number alone, so it may be cut into slices at any frame. The scene code needs no scipy (tried with scipy blocked); only `mix_full.py` does. `EGL_BAD_MATCH` messages are harmless.

## Checked
- Every frame once in preview (scale 0.3), looked at on sheets; single frames around the hand-overs, throws, catches and scene changes. Parts changed after that were previewed again where the picture changed.
- Neighbour difference over the whole film: the remaining peaks are the coin that wipes over the lens (1272-1283).
- Two runs of 12 neighbouring frames per scene at full size through `mcblink.py`: 0 to 2 hits per run. Eight of the fourteen runs had none. Five of the six others were looked at closely (not the single hit at frame 76): they are edges covered or uncovered by the camera, not blinking lines.
- About 33 single stills at full size. 28-48 s per frame with two renders side by side on 4 cores.
- Fresh clone: every scene script ran at its first and last frame.

## Unsure
- The full-size tests of road, bakery and copy were made before the last small changes there (sword path, slower window gleam, croissant fetched from behind the counter); those were checked in preview only.
- "is" at frame 1337 is the word least clear over the effects (1.8 dB).
- The painted balcony corners on the house fronts look slightly stepped when the camera is very close.

## Decided alone
- Seven scene files instead of 4-6: bakery and copy are different streets and simpler apart.
- Scene changes are hidden: white snow, golden roll to horse, flour cloud, golden roll to brass spyglass, moon to butter, newspaper sheet, coin, blue pigeon.
- The wall clock races on "later"; the oven blast makes the two bakers hop back so the giant croissant does not hide their faces.
- New face images are `videos/barber3d/faces/cr_peek_*` (made by `make_faces.py`).
