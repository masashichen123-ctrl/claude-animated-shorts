# ropebed3d is ready to render

N = 1366 frames (0-1365), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1366 frames, -14.1 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_night.py | 0 | 123 |
| scene_street.py | 124 | 268 |
| scene_rooms.py | 269 | 402 |
| scene_rooms.py | 403 | 536 |
| scene_night.py | 537 | 667 |
| scene_night.py | 668 | 799 |
| scene_night.py | 800 | 930 |
| scene_morning.py | 931 | 1053 |
| scene_writer.py | 1054 | 1131 |
| scene_morning.py | 1132 | 1248 |
| scene_morning.py | 1249 | 1365 |

Run: `FASTINK=1 python scene_x.py <out_dir> <a-b> 1.0`. Every script builds its whole set and works out each frame from its number alone, so it may be cut into slices at any frame. The scene code needs no scipy; only `mix_full.py` does. `EGL_BAD_MATCH` messages are harmless.

## Checked
- Every frame in preview (scale 0.3, real colours) twice: a first pass looked at on sheets (mostly every 3rd frame, every frame around the hand-overs, catches, pennies, scissors and scene changes), and a last pass of all 1366 frames with the finished code, looked at on sheets of every 5th to 7th frame.
- `jump.py` on the last pass: 268-269 (match cut from the bench drawing to the bench) and 536-537 (cut from the dark doorway to the hall) are the two planned cuts; 616-617 is the warden's first heave on the rope.
- At least two runs of 12 neighbouring frames per scene at full size through `mcblink.py`: night 105-116, 716-727; street 140-151, 234-245; rooms 380-391, 464-475; writer 1064-1075, 1110-1121; morning 950-961, 1236-1247. No hits in nine of the ten runs; two tiny ones in street 234-245 are the thin dividing lines on the price board moving with the camera (looked at enlarged: they are there in every frame). The street and rooms runs were made again after the last changes there.
- Single stills at full size in every scene. 29-42 s per frame with other renders running on 4 cores.
- Fresh clone: every scene script ran there with scipy blocked, at its first and last frame.
- Sound: the voice was compared with the effects and the music word by word.

## Unsure
- "it's" at frame 155 (0.4 dB over the effects) and "you" at 899 (1.9 dB) are the words least clear over the effects. The music stays at least 2.7 dB under every word.
- In the street small snowflakes pass in front of the hero. On the pale snow a flake over a thin leg can look like a gap in the leg for a frame or two.
- The snow on the street is soft and nearly white, so his footsteps leave no prints.

## Decided alone
- Five scene files; the hall is split into `scene_night.py` (night) and `scene_morning.py` (morning light), sharing one set in `rbkit.py`.
- Two planned cuts instead of a moving change: drawing to real bench, and dark doorway to hall. The other changes go through the window snow, the dark, the keyhole and ink pot, and the painted clock that becomes the wall clock.
- The rope runs under the arms at chest height all the time, never near a neck, and everybody lands on soft bundles.
- The valet cuts the rope with big shears; the two pennies slide out of the hero's coat at the end.
- The music is an own swing tune in G minor. No new face images were needed.
