# keyboard3d: ready

N = 1187 frames, 30 fps, 1080x1920. Sound: `full_mix.wav`.

| scene | first | last |
|---|---|---|
| scene_desk.py | 0 | 88 |
| scene_workshop.py | 89 | 451 |
| scene_office.py | 452 | 776 |
| scene_street.py | 777 | 946 |
| scene_desk.py | 947 | 1186 |

`scene_x.py <out_dir> <a-b|list> [scale]`, `FASTINK=1` for real frames, `PREVIEW=1` without line pass, `SKIP=1` to resume.

## Checked
- Previews (scale .34) of every frame, looked at on contact sheets (every frame or every 2nd/3rd frame shown). Desk, office and street were rendered again in full after the last changes; the workshop only at 185-330 and part of 331-451, because nothing else changed there. After that only the kerb in the street was corrected (looked at in frames 800, 820, 840, 860, 942).
- Letters: `beats.py` stops if a layout does not have all 26 letters once, or if TYPEWRITER needs a key outside the top row. Looked at by eye: QWERTY, ABC, the early layout, the phone keyboard and TYPEWRITER, which is spelled right and stands free at the end (1153-1170).
- Full-quality stills beside popcorn3d: desk 20, 74, 984, 1121, 1160; workshop 120, 208, 304, 440; office 515, 615, 722; street 790, 840, 942. Judged equal or better by eye.
- Jumps between neighbouring frames: cuts 88/89, 776/777, 946/947; paper wipes 354-361 and 448-456; key press 98/99; carriage return 622/623; phone leaving 1068/1069. The peaks at 290/291, 330/331 and 404/405 come from preview slices made with an older edge-darkening value, not from the scenes.
- Frame order: 32 frames rendered in mixed order were the same as in sequence (before the last changes).
- Fresh clone of this branch: two frames of every scene gave the same picture as here. Same computer and same Python/Blender setup, so a really new machine is not tested.
- Mix: exactly 1187 frames, -14.0 LUFS, true peak -1.1 dB.
- Both origin stories are staged as stories. Nothing says the layout was made to slow people down, no company names.

## Decided on the way
- Office: the camera pushes in to the first beeps, goes round to the second operator, dives to the keys while the letters move and pulls back when it works.
- Desk: jumps have push-off, tuck, reach and a see-through shadow on the keys. The metal arms are shown crossed out on the monitor.
- Workshop: he types C, B, A and C (198, 208, 218, 241) while the arms are shown; the clicks are in the mix.

## Not sure about
- When the camera glides from one group to the next, people cross the picture edge for some frames (office 504-510, 532-538, 594-600, 632-638, 704-708, 742-750; street 810-820, 868-880).
- The hero's feet and shadow cover part of the letter he stands on.
- He covers part of the word for a few frames while he hops (about 1129-1139), and the crossed-out arms at 1003-1009.
- The voice is only about 1.5 dB above the effects at "them." (frame 767, measured before the last four clicks were added).
- The whole film has not been rendered at full quality, so flicker of the ink lines in motion is not checked.
