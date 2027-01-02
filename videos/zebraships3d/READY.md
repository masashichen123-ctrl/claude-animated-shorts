# zebraships: ready to render

N = 1305 frames, 30 fps, 1080x1920. Every frame 0..1304 is covered exactly once.

Run: `python scene_x.py <out_dir> <first>-<last>` (Blender as Python module, same as popcorn3d). `FASTINK=1` was on for every full-quality check.

| scene | first | last |
|---|---|---|
| scene_bow | 0 | 142 |
| scene_hunt | 143 | 270 |
| scene_hunt | 271 | 407 |
| scene_studio | 408 | 500 |
| scene_studio | 501 | 597 |
| scene_harbour | 598 | 717 |
| scene_sub | 718 | 751 |
| scene_scope | 752 | 789 |
| scene_sub | 790 | 822 |
| scene_above | 823 | 905 |
| scene_above | 906 | 1017 |
| scene_above | 1018 | 1094 |
| scene_profs | 1095 | 1183 |
| scene_bow | 1184 | 1304 |

Each frame is computed from its number alone, so any range may be cut at any frame.

Sound: `full_mix.wav` (made by `mix_full.py`, needs numpy and scipy): exactly 1305 frames, -14.2 LUFS, true peak -1.1 dB. Voice unchanged, music about 20 LU below it. The scene code and `zkit.py` do not import scipy.

## Checked
- Preview (scale 0.3) of every frame of every scene, seen on contact sheets. The stretches where the camera or the acting was changed later were previewed again. Throws, catches and hand-overs were looked at on consecutive frames.
- Jump measurement over all neighbouring frames. Peaks only at planned places: cuts 905/906, 1017/1018, 1035/1036 and 1183/1184, the cut to the wide sea at 327/328, the covers of round discs around 401, 415, 592, 1090 and 1102, the closing and opening black circle around 712, 720, 754, 786 and 790, and the push into the eyepiece at 749/750.
- Loop 1304 -> 0: same ship, same camera.
- Frames rendered alone and in jumbled order are the same as in sequence.
- Blink test at full quality, 2 x 12 neighbouring frames per scene with mcblink: bow 74-85, 1228-1239; hunt 236-247, 376-387; studio 446-457, 556-567; harbour 644-655, 690-701; sub 738-749, 800-811; scope 758-769, 776-787; above 866-877, 1060-1071; profs 1105-1116, 1170-1181. Hits at 378, 560-566, 746, 785, 1061, 1108-1115, 1179/1180 and 1233: each place looked at on three neighbouring frames; they are lines that are drawn in every frame but pass behind something, turn (propeller) or sit at the picture edge during a fast move. The book edge at 1105-1116 was also measured: same darkness and width in all 12 frames.
- Full-quality stills looked at in every scene, at least three each.
- Clean clone of the branch: one frame of every scene rendered from committed files only, same picture as in the working folder. (Besides the `*3d` folders the scenes need `videos/bubblewrap/common.py` and the font in `videos/barberpole/assets`, both committed.)
- Render cost: on average about 39 s a frame with two renders side by side on 4 cores.

## Decisions
- No ship is hit, burns or sinks, nobody is hurt. No national insignia anywhere. The torpedo misses and meets some fish.
- Whether the stripes really helped stays open: the two professors have as many marks under YES as under NO.
- Norman Wilkinson is a cartoon with beret and moustache, not a likeness.
- Preview pictures may be made with `NOSH=1` (no shadows, quicker); never use it for the real render.

## Unsure
- The sound was measured, not listened to by a person.
- 1224-1254 (slow pan along the ship at sunset) is the quietest stretch.
- The quick pan to the admirals (556-566) is fast on purpose; motion blur is not used.
- The last changes were: shadows in the rooms, sharp covers, and the admirals standing further apart. They were checked on full-quality stills and the blink runs, not on every frame at full quality.
