# basketball3d is ready to render

N = 1361 frames (0-1360), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1361 frames, -14.3 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_flip.py | 0 | 100 |
| scene_snow.py | 101 | 205 |
| scene_bored.py | 206 | 375 |
| scene_store.py | 376 | 543 |
| scene_nail.py | 544 | 679 |
| scene_game.py | 680 | 765 |
| scene_game.py | 766 | 850 |
| scene_bottom.py | 851 | 967 |
| scene_bottom.py | 968 | 1078 |
| scene_bottom.py | 1079 | 1168 |
| scene_flip.py | 1169 | 1264 |
| scene_flip.py | 1265 | 1360 |

Use `FASTINK=1` for real frames. About 50-110 s a frame with three running at once on a 4-core machine without a graphics card.
Every scene paints its own textures at the start; no picture files are needed in this folder. No scene imports scipy.

## Checked
- Every one of the 1361 frames rendered with `PREVIEW=1` without an error and looked at on contact sheets; no hand misses its target (`REACH=1`).
- Blinking lines: 2 runs of 12 neighbouring full-quality frames per scene through `five3d/mcblink.py`. 11 of the 14 runs have no hit. The hits left (snow 178, bored 342, store 487-490) were looked at in close-up: a window bar sliding by, a steady rail line and the opening cupboard doors.
- Full-quality stills looked at in every scene.
- Jumps between neighbouring frames measured in snow, store and nail: every peak is planned (camera push-in, cupboard, baskets tipped, hammer blows).
- Last frame runs into the first.
- The branch was cloned fresh and one preview frame per scene script rendered there.

## Changed after the full-quality runs (seen again only as small previews of selected frames)
- Feet on the ladder rungs (nail, bottom), moustaches (bored), brighter snow (snow), backboard moved forward clear of the balcony rail (flip).

## Unsure
- Neighbouring-frame jumps were not measured in flip, bored, game and bottom; there movement was judged from the sheets only.
- Frames can take longer than the 60 s aimed for (see above).
- Nobody has watched it as a moving film with sound yet.
- The word "to" at 1049 is the least clear of the voice over the effects (4.9 dB above them).
