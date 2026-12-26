# READY piggybank

N = 1069 frames (0-1068), 30 fps, 1080x1920. Sound: `full_mix.wav` (made by `python mix_full.py`).

| scene | first | last |
|---|---|---|
| scene_room.py | 0 | 100 |
| scene_village.py | 101 | 340 |
| scene_hall.py | 341 | 491 |
| scene_java.py | 492 | 746 |
| scene_museum.py | 747 | 1002 |
| scene_room.py | 1003 | 1068 |

Real frames: `FASTINK=1 python scene_x.py <out_dir> <a-b> 1.0` (`SKIP=1` resumes).

## Checked
- Every frame of every scene was rendered as a small preview. Room, village, hall: all frames looked at. Java: dense from 635 on, about every 4th frame before that. Museum: every 3rd frame, plus every frame 874-894.
- At least three full-quality stills per scene.
- Neighbour differences measured for each scene: the only peaks are planned hits and the cuts at 936 and 962 (into the pig and out again).
- Joins: 100-101 is a match on orange clay, 340-341 a match on the storybook, 491-492, 746-747 and 1002-1003 are plain changes of place. 1068 back to 0 is seamless.
- All scripts were started from a clean checkout on this machine (first and last frame of every range); the mix came out byte-identical. The hall was tested there again after its storybook cards were redrawn.
- Sound: exactly 1069 frames, -14.0 LUFS, true peak -1.1 dB, voice not shifted. Measured only, nobody has listened to it.
- Text in the picture: PYGG (tiles, sign, drawer) and UNCLEAR. The clay-jar story is told only as a pop-up storybook.

## Unsure
- No full-quality render of whole ranges was made, so outline flicker can only be judged in the real frames; first place to look: small ink ticks at the left shelf ends in the hall.
- 340-341: the book matches, but the room behind it, the strings and small props change in one frame.
- Room: the push-in at 93-97 is very fast; night faces are lavender.
- Village: neighbours are cut by the frame edge while the camera trucks; the potter's hands are mostly hidden at 262-285.
- Hall: only the upper part of the empty drawer shows.
- Java: 604-650 is fairly calm; at 712 the hand is slightly off the mallet for one fast frame.
- Museum: between the cases (753, 762, 777) no whole pig is in the picture for a few frames; the outer experts' hair comes close to the frame edge at 984-1002.
- Sound: words closest to an effect are at 710, 916 and 951.
