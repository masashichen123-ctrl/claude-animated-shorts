# frisbee3d is ready to render

N = 1245 frames (0-1244), 1080x1920, 30 fps. Sound: `full_mix.wav` (made by `python mix_full.py`; exactly 1245 frames, -14.1 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_park.py | 0 | 86 |
| scene_bakery.py | 87 | 200 |
| scene_bakery.py | 201 | 318 |
| scene_lawn.py | 319 | 413 |
| scene_lawn.py | 414 | 508 |
| scene_beach.py | 509 | 650 |
| scene_beach.py | 651 | 789 |
| scene_toy.py | 790 | 890 |
| scene_toy.py | 891 | 992 |
| scene_dusk.py | 993 | 1117 |
| scene_park.py | 1118 | 1244 |

Real frames: `FASTINK=1 python scene_x.py <out_dir> <a-b> 1.0` (`SKIP=1` resumes). Every scene can be sliced at any frame: each frame is worked out from its number alone. One process alone took about 20-50 s a frame on 4 cores; with three at once single frames took up to 108 s.

## Checked
- All 1245 frames were rendered as quick previews (0.33) without an error and looked at in order on contact sheets (every second frame, every frame at the fast actions I changed). Changed ranges were previewed again; the later small changes (thicker window and college lines, rolling pin 2 cm higher) were seen on stills and blink runs only.
- Neighbour differences (`barber3d/jump.py`): peaks only at the planned cuts and covers (82-87, 319, 506-509, 790, 993, 1118) and where the bakery light goes out (1038).
- Blink test (`five3d/mcblink.py`, 12 neighbouring full-quality frames unless noted): park 26-37, 1150-1161; bakery 120-131, 232-243, 262-273; lawn 330-341, 462-473 (462-469 after the fix); beach 545-556, 700-711; toy company 840-851, 968-979; dusk 1048-1059, 1090-1101. The remaining hits were looked at: the bird's flapping wings (334-337), a counter edge (546) and a window edge (847) that stay steady.
- Three or more full-quality stills per scene put beside popcorn3d.
- The pushed branch was cloned fresh and one preview frame per scene script rendered there: identical pixels. Repeated for bakery and dusk after the last changes.
- Sound measured: length, loudness, peak as above; in every word the voice is at least 6.9 dB over the effects.

## Unsure
- Nobody has watched it as a moving film with sound, or listened to the mix. The voice's highest peaks are rounded by up to 4.2 dB for a moment (2.6 % of the time) to reach -14 LUFS.
- Flicker was only tested on the runs listed above, not over whole ranges. After the last changes to the tin (232-243) that run was not repeated at full quality, only one still and previews.
- On the lawn (381-460) the students are fairly small, because six of them play at once.
- Flying discs pass in front of background students' faces for a frame or two in the crowd on the lawn.

## Decisions
- The bakery, college and toy company carry no name; the only text is the blocks F R I S B I E, then F R I S B E E.
- "Hits you in the head": the disc only bounces off his hair, he is happy at once and nobody is hurt. At the start the pie in the face is a cream joke.
- The empty pie tin leaves the closed bakery through the window (1103-1117), turns over in the sky and comes round as the red disc (about 1125).
- The film ends on the camera, disc and pose of frame 0, so it loops.
- Its own tune: B flat, plucked strings, vibes and a soft reed.
