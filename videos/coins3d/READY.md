# coins3d is ready to render

N = 1086 frames (0-1085), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1086 frames, -14.0 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_museum.py | 0 | 129 |
| scene_den.py | 130 | 240 |
| scene_market.py | 241 | 291 |
| scene_den.py | 292 | 373 |
| scene_market.py | 374 | 459 |
| scene_mint.py | 460 | 559 |
| scene_market.py | 560 | 647 |
| scene_london.py | 648 | 780 |
| scene_street.py | 781 | 951 |
| scene_museum.py | 952 | 1085 |

Use `FASTINK=1` for real frames. About 60 s a frame on a 4-core machine without a graphics card (three at a time).


## Checked
- Every one of the 1086 frames rendered with `PREVIEW=1` (true materials, no colour grade, no line pass) without an error. After the last fixes the changed ranges were rendered again: 186-240, 333-373, 426-512, 812-857, 934-951.
- Looked at contact sheets with every 2nd frame in order, and at every single frame of 122-133, 333-347 and 934-953.
- Jumps between neighbouring frames measured over the whole film (`barber3d/jump.py`): the only peaks are the planned cuts at 241, 292, 374, 460, 560, 648, 781 and 858. The cuts at 130 and 952 are match cuts.
- 28 full-quality stills (`FASTINK=1`), at least 3 per scene script, after the last fixes; compared with popcorn3d stills.
- The pushed branch was cloned fresh and one frame per scene script rendered there in preview: pixel for pixel the same.
- Sound measured: length, loudness and peak as above.

## Unsure
- Nobody has watched it as a moving film with sound yet; movement was judged from frame sheets and measurements only.
- The full-quality line pass was only seen on the 28 stills, so flicker of thin lines between neighbouring frames is not checked.
- Small stars from bursts cross a face for a few frames (about 354, 612, 636, 776).
- At 338 the thrown file passes in front of the thief's mouth for one or two frames.
- The number `[scale]` is accepted, but the shared code always writes 1080x1920.

## Decisions
- The coin shows an invented cat face, the penny an invented mouse face. No real currency artwork, no nickels. The only sign with writing is "119".
- The coin model has exactly 119 ridges.
- Newton only chases the crook with a net; no punishment, and nothing says he invented ridges.
- The film goes back into the museum at 952 and ends on the camera of frame 0, so it loops.
- `kit.py` saves textures in one step (written to a side file, then renamed), because two scenes started together could read a half-written picture and show magenta patches.
- New thief faces are in `videos/barber3d/faces/th_*.png` (made by `make_faces.py`).
