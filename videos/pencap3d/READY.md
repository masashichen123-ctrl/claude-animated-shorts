# pencap: ready to render

N = **1026** frames (34.2 s at 30 fps, 1080x1920). Sound: `full_mix.wav` (exactly 1026 frames).

| scene | first | last |
|---|---|---|
| class | 0 | 265 |
| meeting | 266 | 414 |
| tunnel | 415 | 473 |
| workshop | 474 | 544 |
| tunnel | 545 | 642 |
| lab | 643 | 816 |
| class | 817 | 1025 |

Render: `FASTINK=1 /tmp/farm/env/bin/python scene_<name>.py <out_dir> <first-last> 1.0` (`SKIP=1` resumes).

## What was checked
- Every frame rendered as a preview (scale 0.35, fast mode: `PREVIEW=1 QUICK=1`, no ink lines, no depth of field). Contact sheets viewed in order at every 3rd frame or closer, and frame by frame around most of the fast actions and the range borders. Faults found were fixed and the changed frames rendered again.
- Full-quality stills (`FASTINK=1`, scale 1.0) of at least 3 frames per scene, beside frames of popcorn3d.
- Mean absolute difference of neighbouring frames, all 1026 plus the jump from 1025 back to 0 (4.7, below the median of 7.2, so the loop is seamless). Every peak is planned:
  - cuts: 266 (student to boss, same pose), 415 (mouth to tunnel), 474 and 545 (match cuts on the cap), 643 (whip down, tunnel to lab)
  - fast camera moves: 185-191, 218-226, 283-291, 338-344, 406-411, 459-468, 479-492, 527-542, 556-558, 638-653, 751-766, 846-852, 978-987
  - hits and wipes: 83 (ink pops out), 156-158 (red X), 428-432 (cap lands), 515-518 (mallets), 664-666 (small kick on the poster), 715-717 (8 is reached), 812-814 and 820-823 (blue drop wipe)
- Pictures without content stay short: 412-414 dark, 814-819 blue.
- Sound: -14.00 LUFS, true peak -1.25 dB, no clipped samples, voice at least 6.6 dB over the effects in every word.
- Each scene started and rendered a frame from a clean copy of the committed files alone, on this machine.

## Decisions
- The wrong pipe is a cartoon tunnel with puffs of air as passengers; only grown-ups chew caps; the man at the doctor's is cheerful and breathing.
- Signs used: `8 L / min`, FOOD, AIR, the numbers on the scale. No year, no brand.

## Unsure
- The whole film was not rendered at full quality, so flicker of the ink lines in motion was not checked, only stills.
- At 846-849 and 984-986 the teacher leaves and enters at the picture edge while the camera swings past him.
- At 688-694 the lab man's cheek is partly behind the scale while he leans in to the lever.
- At 516-521 the mallets cover the makers' mouths for a few frames as they strike.
