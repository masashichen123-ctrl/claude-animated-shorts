# ghostbus3d - ready to render

N = 1338 frames (0-1337), 1080x1920, 30 fps. Sound: `full_mix.wav` (1338 frames).
Run: `FASTINK=1 python scene_x.py <out_dir> <first-last | list> 1.0` (a range or a comma list, not both mixed).

| scene | first | last |
|---|---|---|
| scene_stop | 0 | 161 |
| scene_stop | 162 | 323 |
| scene_stop | 324 | 484 |
| scene_corridor | 485 | 609 |
| scene_corridor | 610 | 734 |
| scene_nurses | 735 | 871 |
| scene_pole | 872 | 960 |
| scene_wait | 961 | 1086 |
| scene_wait | 1087 | 1212 |
| scene_wait | 1213 | 1337 |

Every scene script builds its whole set whatever its first frame is, so the ranges can be cut anywhere. No scipy in the scene code (only `mix_full.py` needs it, through the shared mixer; the finished wav is committed).
Cuts: 485, 735, 872, 961 (place or time changes), and the loop 1337 -> 0, where the last camera is the first one again.

## Checked
- Preview of every frame (scale 0.33), looked at as contact sheets: every 3rd frame or closer over the whole film, and every frame around the coat (497-530), the bag and the door (551-582), the leaves in the doorway (584-640), the telephone and the sketch (850-866), setting down the pole (905-925), sitting down (1074-1090), the nurse sitting down (1186-1212), standing up and the old man taking his place (1296-1328). Frames changed after that were rendered and looked at again.
- Difference of neighbouring frames over all 1338: the only peaks are the four cuts and the thump of the pole (920). The loop 1337 -> 0 is no bigger than a fast move.
- Full quality stills in every scene, compared with popcorn3d.
- Blinking lines: two runs of 12 neighbouring full quality frames per scene (180, 340, 560, 660, 745, 838, 890, 919, 1006, 1306) through `five3d/mcblink.py`. Six runs have no hit. The others were looked at enlarged: 180 (1 hit), 340 (3), 1006 (1), 1306 (1) are fast passing edges, a flying page and a walking leg; the lines themselves are there in every neighbouring frame.
- Every scene script was run for one frame from a clean copy of the committed files (not from a full clone: source files of `videos/` only).
- Sound: -14.1 LUFS, true peak -1.1 dB, exactly 1338 frames; the voice is at least 6.6 dB over the music and 7.2 dB over the effects in every word.
- Time per full quality frame: 23-45 s with two processes on 4 cores, up to 126 s while more were running; about 27-36 s for scene_pole alone.

## Good to know
- A full quality scene takes 4 to 5 GB of memory. Three at once plus a preview was too much for 15 GB (one was killed): run two at a time on such a machine.

## Unsure
- The sound was only measured, not heard by a person. The tune is slow, in D.
- Frames between the stills and the blink runs were only seen as previews.
- On screen some leaves cross close to her hand in the doorway (599-617); they fly behind it, never nearer than 25 cm.
