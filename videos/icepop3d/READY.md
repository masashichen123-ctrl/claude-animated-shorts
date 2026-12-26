# icepop3d is ready to render

N = 1091 frames (0-1090), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1091 frames, -14.0 LUFS, true peak -1.1 dB), made by `mix_full.py`.

| scene | first | last |
|---|---|---|
| scene_hero.py | 0 | 120 |
| scene_porch.py | 121 | 290 |
| scene_porch.py | 291 | 460 |
| scene_porch.py | 461 | 639 |
| scene_pier.py | 640 | 798 |
| scene_home.py | 799 | 885 |
| scene_home.py | 886 | 976 |
| scene_kitchen.py | 977 | 1090 |

Use `FASTINK=1` for real frames. With three processes on 4 cores each frame takes about 40-95 s, so a finished frame comes every 15-30 s. Not more than three at a time: about 3 GB of memory each.
`mix_full.py` needs numpy and scipy (`five3d/setup.sh` installs them).

## Checked
- Every one of the 1091 frames rendered in preview, no error. Contact sheets with every 3rd frame looked at in order; the fast actions looked at closer.
- After that run these were changed and only the changed parts rendered again: the shake at 93, Frank hidden at 366-439, the hand on the stick at 466-562, the freezer door at 1050-1076.
- Jumps between neighbouring frames (`barber3d/jump.py`): the only peaks are the four planned cuts at 121, 640, 799 and 977.
- 63 frames in shuffled order compared with the continuous run: two faults found (Frank at night, the kid's arm at the freezer), both corrected and compared again. So ranges can be cut anywhere.
- Blink check, 12 neighbouring full-quality frames each: 10-21, 88-99, 340-351, 540-551, 556-567, 664-675, 762-773, 805-816, 915-926, 1048-1059, 1074-1085. One hit, at 92: that is Frank himself falling past, not a line.
- Full-quality stills of every scene, compared with popcorn3d stills.
- The pushed branch was cloned fresh and one frame per scene script rendered there in preview: pixel for pixel the same.
- Sound measured as above; every word at least 4.8 dB over the effects.

## Unsure
- Nobody has watched it as a moving film with sound yet; movement was judged from frame sheets and measurements only.
- The blink runs of the pier (664-675, 762-773) and of the porch (340-351, 556-567) were made before small last changes there (cap tipped back, where people stand, hands at the hand-over).
- 45-49: only the ice pop is in the picture, Frank is behind it.
- 880-892: the cap the boy carries covers Frank's mouth for a moment.
- To reach the loudness the voice is raised by 6.75 dB; its highest peaks are rounded by up to 3.5 dB (2.5 % of the time).

## Decisions
- The porch, evening to freezing night to morning, is one shot without a cut (121-639).
- The badge and the portrait show Frank's own drawn face; no letters, brand names, packaging or name signs anywhere.
- "Epsicles" is shown as his badge and an icicle kneaded into one lump; "Pop's 'sicle" as Frank's cap and moustache on the ice pop.
- The film ends in the freezer on the camera of frame 0 with the same ice pop, so it loops.
