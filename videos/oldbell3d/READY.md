# oldbell3d is ready to render

N = 1531 frames (0-1530), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1531 frames, -13.8 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_lab.py | 0 | 141 |
| scene_lab.py | 142 | 283 |
| scene_lab.py | 284 | 424 |
| scene_dinner.py | 425 | 555 |
| scene_eras.py | 556 | 699 |
| scene_archive.py | 700 | 862 |
| scene_archive.py | 863 | 1026 |
| scene_row.py | 1027 | 1161 |
| scene_row.py | 1162 | 1296 |
| scene_lab.py | 1297 | 1413 |
| scene_lab.py | 1414 | 1530 |

Every frame can be rendered alone. `FASTINK=1` takes about 35 s a frame with two processes at once on 4 cores, about 2.5 GB each; do not run more than two at once on 15 GB. The scenes and the kit do not import scipy (only `mix_full.py` does, and the sound is already made).

## Checked

- Every frame 0-1530 previewed at 0.35 and looked at on sheets (every 2nd-4th frame, every frame around the fast actions). 1530 leads back into 0.
- Neighbour-frame scan over all 1531 previews: only the three planned cuts (424/425, 1026/1027, 1296/1297), the phone turning red (443-446) and the phone dying (462/463).
- Line blinking (`mcblink.py`, full quality, 12 neighbouring frames a run): lab 28-39, 206-217, 1342-1353; dinner 476-487, 540-551; eras 584-595, 646-657; archive 792-803, 926-937; row 1060-1071, 1152-1163. Two faults came out of it and are fixed: thin lines at the archive drawers (hit at 802) and slivers of line on the yellow piles of the bell (seen by eye).
- After those fixes, runs again: lab 366-377, 1344-1355; archive 716-727, 836-847; dinner 545-551: no hits.
- At least three full-quality stills looked at in every scene.
- A clean checkout of the pushed branch, one full-quality frame per scene (520, 612, 960, 1212, 1440): all fine.
- Sound: length, loudness and peak measured; voice against effects measured word by word.

## Unsure

- Nobody has watched it as a moving film with sound.
- The small word "It" (frame 193) measures only level with the effects; the next weakest word ("that", 732) is 4.6 dB above them.
- Eras 584-595 gives 2 blink hits, judged to be the lamp cord and book edges passing the background, not blinking.
- The previews and the first 11 blink runs are from before the two line fixes. Eras and row had no new blink run after them, only one still each; archive 792-803 itself was not run again, only frame 802.
- The light bulb's rays (604-616) were turned a little after the preview; only 612 was looked at since.

## Decisions

- The plate says only SINCE 1840, never "built"; no crest, no university name, no claim that it runs for ever or breaks physics.
- The row of people has year plates from 1840 to 2020; all characters are invented.
- Own clockwork tune in A and own effects; the music drops out at "can't HEAR".
- The front wax drip on each pile has no outline, because the line broke into dots there.
