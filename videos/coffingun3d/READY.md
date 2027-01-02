# coffingun3d is ready to render

N = 1420 frames (0-1419), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1420 frames, -14.2 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_open.py | 0 | 162 |
| scene_hall.py | 163 | 321 |
| scene_robbers.py | 322 | 425 |
| scene_robbers.py | 426 | 528 |
| scene_studio.py | 529 | 660 |
| scene_studio.py | 661 | 790 |
| scene_boom.py | 791 | 913 |
| scene_boom.py | 914 | 1035 |
| scene_street.py | 1036 | 1133 |
| scene_street.py | 1134 | 1230 |
| scene_court.py | 1231 | 1320 |
| scene_court.py | 1321 | 1407 |
| scene_open.py | 1408 | 1419 |

Run: `FASTINK=1 python scene_x.py <out_dir> <a-b> 1.0`. Every script always builds its whole set and works out each frame from its number alone, so it may be cut into slices at any frame. Give either one range (`a-b`) or a comma list, not both mixed. The scene code needs no scipy (tried with scipy blocked); only `mix_full.py` does. `EGL_BAD_MATCH` messages are harmless.

## Checked
- Every frame once in preview (scale 0.3), looked at on sheets; close sheets of consecutive frames around the hand-overs, throws and catches (372-401, 484-503, 700-747, 764-785, 974-1025).
- Neighbour difference inside every scene: the remaining peaks are meant (Howell's quick gesture 956-958, lamp on 1233-1235, lights out on "Nope" 1352-1354, full light on the last word 1395-1397).
- Two runs of 12 neighbouring frames per scene at full size through `mcblink.py`. See "Blink test" below.
- At least three single stills per scene at full size.
- About 56-67 s per frame with three renders side by side on 4 cores (single frames up to 86 s).
- Fresh clone: every scene script ran at its first and last frame.

## Blink test
No hits: open 0-11, 60-71; robbers 418-429, 424-435; studio 545-556, 674-685; boom 818-829; street 1176-1187; court 1236-1247, 1366-1377.
Hits, looked at closely:
- robbers 366-377: 1 frame, a flying clod of earth.
- boom 875-886: 4 frames, the outline of the turning smoke ring, unbroken in every frame.
- street 1050-1061: 4 frames, a line on the house front beside the board, unbroken in every frame.
- hall 200-211: 7 frames, hall 300-311: 3 frames, the window bars (see "Unsure").

## Unsure
- The window bars in the hall (200-211, 300-311) still give hits in `mcblink.py` during the fast camera move. They did shimmer, so their ink was made thicker; measured on one column in 200-211 the pane lines are now equally dark in every frame. A very thin grey line where the window wings meet the frame remains.
- The tree trunks were pinched and were repaired after the preview of the whole film. The repaired trees were looked at in full-size frames of open, robbers and boom, not in every frame again. The same goes for the thicker window bars in the hall.
- The fresh clone test was made before these two small repairs (no new files or imports since).
- Voice over the effects is lowest at 1.3 dB (not counting two words without length in the word times); the music is as loud as the voice for a moment at "angel".

## Decided alone
- Seven scene files; the last twelve frames (1408-1419) are the set of the opening again, so that the film loops.
- The only readable texts are the board in the hall (Ohio, 1878) and the page in the street, SLEEP WELL, SWEET ANGEL.
- The court has no scales sign, and the gavel stays out of sight until 1385, so that the answer is not given away before the last word.
- The studio has an oil lamp, no light bulb.
- No new face images were made.
