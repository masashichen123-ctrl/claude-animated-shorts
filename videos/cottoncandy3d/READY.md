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

Use `FASTINK=1` for real frames. About 50-62 s per frame when three run at once on 4 cores; the fair is the slowest: 53 s alone, 75-83 s with three at once.
All outlines are hull ink (`tkit.run2` switches the slow line pass off). Every script builds everything it needs for all its frames, so a range may be cut anywhere.
New face pictures: `../barber3d/faces/cc_*.png` (committed).

## Checked
- Preview (scale 0.3) of every frame 0-1272 without errors, looked at as contact sheets of every 2nd-3rd frame, every frame around the fast actions and range borders. Two small edits came after that full pass: hair under the head bands (looked at again on every 4th-6th frame of its scenes) and less falling sugar at 286-316 (every 4th frame, plus single frames 308-321).
- 27 or more full-quality stills (`FASTINK=1`, 1.0), at least three per script.
- Neighbour-frame jumps: the peaks (139/140 through the mirror, 542/543 and 1189/1190 floss across the lens, 865/866 clock swing) are planned.
- Lines: 12 neighbouring full-quality frames, two runs per script, with `mcblink.py`: room 98-109 and 1250-1261, workshop 206-217 and 474-485, macro 318-329 and 356-367, fair 594-605 and 782-793, lab 890-901 and 1040-1051, biz 1099-1110 and 1142-1153. Room and lab: no hits. In the others hits remain; looked at enlarged, they are moving things (sugar, threads, legs) or straight parallel edges under a fast camera, not blinking lines.
- Fresh clone: one frame of every script and the whole sound come out the same; a frame alone is the same as after another one.
- Sound: -14.4 LUFS, true peak -1.1 dB, exactly N frames, voice file unchanged.

## Decisions
- Place changes: dive into the dentist's head mirror (139/140), the bowl from above (285/286), pink floss filling the lens (393/394, 546/547, 857/858, 1182/1183), a big white tooth (1089/1090). The last frame runs into frame 0.
- The first inventor has a brown beard and a cream jacket, the candy maker a paper hat, apron and moustache, the second inventor a blue jacket and black hair, today's dentist a mint jacket. No name is written anywhere.
- "Half the price": one quarter beside the box, two quarters beside the entrance ticket (25 cents against 50).
- "Best business plan": the queue rides on a belt from the candy side to the brushing side; only a toothbrush touches teeth. No drill, no blood, no pain.
- The only sign is "Fairy Floss 25c"; flags are plain colours and the palace is invented.
- At the end the dentist ducks behind his counter, so that he can be behind the candy again when the film starts over.
- The tune is an own little rag in G, 129 bpm.

## Unsure
- 594-605 (fast dive to the booth): the tool still reports 7 of 12 frames there; I see whole lines in each, but it is the place to look first in the real render.
- The least clear word against the effects is "65" (frame 803, crowd), about 4 dB above them.
- 955-1013: the second inventor stands with the back to us for about two seconds, on purpose, to keep "also a dentist" a surprise at 1057.
- 316-340: inside the machine only the head turns and the two faces react; no sugar falls there, because it would cross the faces.
