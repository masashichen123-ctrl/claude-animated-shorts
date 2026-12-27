# bandage3d is ready to render

N = 1493 frames (0-1492), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1493 frames, -14.0 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_kitchen.py | 0 | 167 |
| scene_kitchen.py | 168 | 336 |
| scene_kitchen.py | 337 | 447 |
| scene_kitchen.py | 448 | 557 |
| scene_night.py | 558 | 650 |
| scene_night.py | 651 | 747 |
| scene_office.py | 748 | 836 |
| scene_shop.py | 837 | 955 |
| scene_shop.py | 956 | 1074 |
| scene_factory.py | 1075 | 1113 |
| scene_camp.py | 1114 | 1203 |
| scene_every.py | 1204 | 1246 |
| scene_office.py | 1247 | 1320 |
| scene_office.py | 1321 | 1396 |
| scene_kitchen.py | 1397 | 1492 |

Use `FASTINK=1` for real frames. 23-31 s a frame with one process on a 4-core machine without a graphics card.
Every scene paints its own textures at the start; no picture files are needed in this folder, and no scene imports scipy (only `mix_full.py` does).

## Checked
- Every one of the 1493 frames rendered with `PREVIEW=1` without an error and without a hand missing its target; looked at on contact sheets (every 2nd or 3rd frame, every frame around the hand-overs, throws, catches and wipes).
- Places repaired after that were previewed again on their own (kitchen 194-201, 298-334, 476-492; night 615-636; camp 1157-1180 and 1188-1203). The whole film was not previewed a second time.
- Jumps between neighbouring frames (`barber3d/jump.py`), all 1493: only planned ones. Plaster, lid and cloud wipes at 828-845, 1066-1078, 1237-1256, 1391-1403; moon to balloon at 1204; changes of face at 4, 1473 and 1488. The last frame runs into the first.
- Full quality (`FASTINK=1`, full size): 2 runs of 12 neighbouring frames in each of the seven scenes, put through `five3d/mcblink.py`. No hits in shop 868-879, camp 1190-1201, night 604-615 and 684-695, office 756-767; a few in the others.
- Shop, playroom and factory were repaired after that (stouter ink on the windows and the shop door, balloon string without a kink, round rugs and clock) and run again (shop 988-993, playroom 1207-1218, factory 1084-1095). Hits remain: 1, 4 and 8 frames. The playroom, factory and kitchen 400-411 hits were looked at in close-up: flying plasters, the moving press, and thin lines that are there in every neighbouring frame. The single hits in kitchen 84-95, camp 1136-1147, office 1325-1336 and shop were not enlarged.
- The branch was cloned fresh and one or two frames per scene script rendered there without an error. Only the place of a few stars in the camp (1190-1202) changed after that.
- Sound: voice file unchanged, music about 20 LU under the voice, no clipping.
- Content: no brand name, no logo, no known box design; no blood, no wound, no knife touching skin.

## Unsure
- Nobody has watched it as a moving film with sound yet; movement was judged from frame sheets and measurements only.
- The factory windows have thin lines (about 2 pixels) during a fast camera move; if anything shimmers, it is there (1084-1107).
- In the playroom (1204-1246) a flying plaster passes in front of the bust's eye for a few frames on its way to its place.
- The quietest word against the effects is "them" at about frame 1091 (the voice is still about 5 dB louder).

## Decisions
- Swollen fingers are drawn as little characters; hurt is only stars and steam, and the joke is on the kitchen, not on Josephine.
- The only word or number in the picture is the year 1920 on the kitchen calendar.
- The boxes are an invented design (heart, plaster, yellow stripe).
