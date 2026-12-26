# cottoncandy3d is ready to render

N = 1273 frames (0-1272), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1273 frames, -14.4 LUFS, true peak -1.1 dB; made by `mix_full.py`).

| scene | first | last |
|---|---|---|
| scene_room.py | 0 | 139 |
| scene_workshop.py | 140 | 285 |
| scene_macro.py | 286 | 393 |
| scene_workshop.py | 394 | 546 |
| scene_fair.py | 547 | 701 |
| scene_fair.py | 702 | 857 |
| scene_lab.py | 858 | 973 |
| scene_lab.py | 974 | 1089 |
| scene_biz.py | 1090 | 1182 |
| scene_room.py | 1183 | 1272 |

Use `FASTINK=1` for real frames. TIMES
All outlines are hull ink (`tkit.run2` switches the slow line pass off). Every script builds everything it needs for all its frames, so a range may be cut anywhere.
New face pictures: `../barber3d/faces/cc_*.png` (committed).

## Checked
CHECKED

## Decisions
- Place changes: dive into the dentist's head mirror (139/140), the bowl from above (285/286), pink floss filling the lens (393/394, 546/547, 857/858, 1182/1183), a big white tooth (1089/1090). The last frame runs into frame 0.
- The first inventor has a brown beard and a cream jacket, the candy maker a paper hat, apron and moustache, the second inventor a blue jacket and black hair, today's dentist a mint jacket. No name is written anywhere.
- "Half the price": one quarter beside the box, two quarters beside the entrance ticket (25 cents against 50).
- "Best business plan": the queue rides on a belt from the candy side to the brushing side; only a toothbrush touches teeth. No drill, no blood, no pain.
- The only sign is "Fairy Floss 25c"; flags are plain colours and the palace is invented.
- At the end the dentist ducks behind his counter, so that he can be behind the candy again when the film starts over.
- The tune is an own little rag in G, 129 bpm.

## Unsure
UNSURE
