# slinky3d is ready to render

N = 1096 frames (0-1095), 1080x1920, 30 fps. Sound: `full_mix.wav` (made by `python mix_full.py`; exactly 1096 frames, -14.2 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_stairs.py | 0 | 77 |
| scene_yard.py | 78 | 240 |
| scene_yard.py | 241 | 397 |
| scene_home.py | 398 | 500 |
| scene_home.py | 501 | 594 |
| scene_home.py | 595 | 668 |
| scene_toyshop.py | 669 | 762 |
| scene_store.py | 763 | 864 |
| scene_store.py | 865 | 984 |
| scene_stairs.py | 985 | 1095 |

Real frames: `FASTINK=1 python scene_x.py <out_dir> <a-b> 1.0` (`SKIP=1` resumes).

## Checked
- All 1096 frames were rendered as quick previews (workbench shading, 0.35) without an error and every one looked at in order on contact sheets.
- Neighbour differences (`barber3d/jump.py`): no unplanned peak in any scene. The fast stretches are the camera moves through doors and to the shelf (939-950).
- Blink test (`five3d/mcblink.py`, 12 neighbouring full-quality frames each): stairs 26-37, 1055-1066; yard 120-131, 318-329, 336-347, 354-365; home 500-511, 572-583, 606-617; toy shop 690-701, 740-751; store 780-791, 922-933. No hits, except two at 508 and 509: looked at, it is the door edge sweeping over the background in the fast pan, no line blinks.
- After the last fixes (house walls without seams, Richard's walk at 316-364) the walk was previewed again frame by frame; the house was checked on stills and the blink runs.
- Full-quality stills put side by side with popcorn3d.
- The pushed branch was cloned fresh and one frame per scene script rendered there: the same picture (single-pixel renderer noise in two of five, which also shows between two runs of the same script).
- Sound measured: length, loudness, peak as above; in every word the voice is at least 7.5 dB over the effects and 9 dB over the music.

## Unsure
- Nobody has watched it as a moving film with sound, or listened to the mix. The voice's highest peaks are rounded by up to 5 dB for a moment (2.4 % of the time) to reach -14 LUFS.
- Outline flicker was only tested on the runs listed above, not over whole ranges.
- The quick previews do not show glows and stars properly; these were seen only in the stills.
- At 900-902 the first loop passes in front of the edge of a shopper's face in the crowd.
- At 860-862 the lifted spring passes in front of the lower part of Richard's face; at 524-534 he pushes behind a tall spring, so his chin is close to it.

## Decisions
- The spring is one real helix (class `Spring` in `kit.py`) with the same number of coils in every frame; it goes end over end with both ends resting on their steps, also on the tilted ramp.
- No number sold, no brand, store or box design is shown. The ships in the yard are plain, without weapons.
- "Dictionary" shows a book without readable words.
- The film ends on the camera and pose of frame 0, so it loops.
