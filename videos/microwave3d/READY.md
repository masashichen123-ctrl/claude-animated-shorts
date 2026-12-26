# microwave3d is ready to render

N = 1135 frames (0-1134), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1135 frames, -14.1 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_lab.py | 0 | 150 |
| scene_lab.py | 151 | 301 |
| scene_lab.py | 302 | 452 |
| scene_lab.py | 453 | 604 |
| scene_hall.py | 605 | 739 |
| scene_hall.py | 740 | 873 |
| scene_kitchen.py | 874 | 1003 |
| scene_kitchen.py | 1004 | 1134 |

Use `FASTINK=1` for real frames. With three processes at once on 4 cores a frame took 65-120 s per process, so about 22-40 s of machine time each.

## Checked
- Every one of the 1135 frames rendered with `PREVIEW=1` at 0.34 without an error. After the last fixes the changed ranges (299-308, 330-346, 500-604) were rendered again.
- Contact sheets: every 2nd frame in order (every 3rd in 100-199), and every single frame of 334-346, 536-551, 764-784 and 850-873.
- Jumps between neighbouring frames measured over the whole film: the only peaks are the cuts at 84 and 874, the scream at 57-61, the falling drop at 72, the doors at 621-623, the oven slam at 765-769, the hat at 857 and the breaking counter at 908-911. No two neighbouring frames are the same.
- 9 full-quality stills (`FASTINK=1`, 1.0), three per scene, compared with popcorn3d.
- Blinking lines: two full-quality runs of 12 frames per scene (100-111, 478-489, 640-651, 793-804, 936-947, 1000-1011) seen as strips and run through `mcblink.py`. It named 8 single frames (101, 642, 646, 650, 794, 795, 798, 940). Each was cropped next to its two neighbours: the line is there in all three, so they are false alarms.
- A fresh clone rendered one preview frame per scene pixel for pixel the same (20, 840, 1090).
- Sound: length, loudness and peak as above; the voice is above the effects on all 118 words, lowest 4.6 dB ("the" at 905, just before the counter breaks).

## Unsure
- Nobody has watched it as a moving film with sound; movement was judged from frame sheets and measurements only.
- Blinking lines were tested on 72 of the 1135 frames, not on the whole film.
- The voice peaks are rounded by up to 4.8 dB (2.8 % of the time) to reach -14 LUFS. The numbers are fine, but nobody has listened to it.
- 1078-1088: the ice cube covers part of the eater's mouth on purpose, because of the bite.
- The loop from 1134 to 0 is a cut from the bar in the microwave to the bar in the pocket, not a matching camera.

## Decisions
- The bar has no wrapper, name or logo. The only writing: tape numbers, "$5,000", the calendar years, "2:00".
- The unconfirmed egg story is not shown, and nobody puts a hand into the tube.
- The oven is about 6 ft on the tape and is shown larger than the people for the joke.
- `mix_full.py` needs numpy and scipy (the Blender python environment has them).
