# treadmill3d is ready to render

N = 1365 frames (0-1364), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1365 frames, -14.4 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_gym.py | 0 | 80 |
| scene_yard.py | 81 | 236 |
| scene_wheel.py | 237 | 377 |
| scene_wheel.py | 378 | 517 |
| scene_axle.py | 518 | 682 |
| scene_stop.py | 683 | 776 |
| scene_stop.py | 777 | 870 |
| scene_patent.py | 871 | 964 |
| scene_home.py | 965 | 1044 |
| scene_gym.py | 1045 | 1204 |
| scene_gym.py | 1205 | 1364 |

Use `FASTINK=1` for real frames. With three processes at once on 4 cores a frame took 40-132 s per process, typically 94 s, so about 34 s of machine time each. The scenes can be cut at any frame. The scenes do not need scipy; only `mix_full.py` does, and its result is committed.

## Checked
- Every frame rendered with `PREVIEW=1` at 0.32 without an error. After small camera changes 656-671 and 1012-1031 were not all repeated (the camera moves slightly differently there now).
- Contact sheets of the whole film, mostly every 3rd or 4th frame. Consecutive frames: hop off the machine 1178-1200, coins 1072-1099, hammer 742-769, first step on the wheel 284-311, paper picked up 911-940, dog's jump 1006-1029, joins 672-695 and 1033-1056.
- Neighbouring frames measured over the whole film: the only peak that stands out is the planned dive into the stripes, 80-81. The end runs into frame 0 without a peak.
- Blinking lines: 16 full-quality runs of 12 frames (20-31, 104-115, 205-216, 262-273, 318-329, 446-457, 530-541, 618-629, 712-723, 820-831, 884-895, 938-949, 976-987, 1022-1033, 1100-1111, 1290-1301) through `mcblink.py`: 14 without a hit. 618-629 has four hits; two were looked at: a back post hidden behind a front post, and the turning fan. 1100-1111 has one tiny hit that was not looked at.
- Full-quality stills from every scene looked at. No side by side comparison with popcorn3d was made.
- Fresh clone: 9 frames of all seven scenes rendered from one. 7 are pixel for pixel the same as before; 660 and 1015 differ by the camera changes named above.
- Sound: the voice is above the effects on every word, lowest 6.1 dB ("years", 860).

## Unsure
- Nobody has watched it as a moving film or listened to the sound; movement was judged from sheets and measurements.
- Blinking lines were tested on 192 of the 1365 frames.
- 919-924: the inventor's arms are hidden behind his body while he reaches for the paper; the hand shows from 925.
- 1193-1213: the runner looks at the open door, so we see the back of his head.
- 1038: the camera flies close past the dog, whose head is cut by the frame for about two frames.
- The voice peaks are rounded by up to 5.5 dB (2.9 % of the time) to reach the loudness.

## Decisions
- The engineer, the judge and the inventor have no names. Nobody is hurt, there are no chains; the guard is only bored. No brand on any machine.
