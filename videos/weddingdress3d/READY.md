# weddingdress3d is ready to render

N = 1462 frames (0-1461), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1462 frames, -14.1 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_hall.py | 0 | 89 |
| scene_hall.py | 90 | 178 |
| scene_village.py | 179 | 268 |
| scene_village.py | 269 | 358 |
| scene_shop.py | 359 | 446 |
| scene_shop.py | 447 | 534 |
| scene_palace.py | 535 | 680 |
| scene_palace.py | 681 | 826 |
| scene_press.py | 827 | 919 |
| scene_press.py | 920 | 1012 |
| scene_gallery.py | 1013 | 1174 |
| scene_gallery.py | 1175 | 1336 |
| scene_hall.py | 1337 | 1461 |

Use `FASTINK=1` for real frames: 26-64 s a frame on 4 cores with two at a time. **Not more than two at once on a machine with 15 GB**: with three at once the system killed a render for lack of memory. Every scene builds its whole set whatever the first frame is, so any range may be cut at any frame.

## Checked
- Every one of the 1462 frames rendered in preview at 0.4 (workbench: `PREVIEW=1 FAST=1`). Ranges changed after the full-quality stills were previewed again, except where named under Unsure.
- Contact sheets: at least every 3rd-7th frame everywhere, and consecutive or every 2nd frame around the main actions (soup and curtain 1416-1443, monocle 758-784, the ladies' catches 898-940, flashes 1156-1222, dress changes 1254-1318).
- Jump scan between neighbouring frames, whole film: the only peaks are planned hits (74 BROWN, 507 plop, 547-549 fanfare, 1057 nope, 1202-1204 flash, 1442 curtain).
- 18 full-quality stills (`FASTINK=1`), at least 3 per scene script, compared with popcorn3d stills; 8 more after the fixes.
- Line blink: at least two runs of 12 neighbouring real frames per scene (hall 24, 1404; village 270, 318; shop 384, 440; palace 562, 776; press 864, 950, 988; gallery 1062, 1262), measured with `mcblink.py`. Repaired: window bars of the hall and the palace doors.
- One frame of every scene script rendered from a clean checkout of the branch. No scene imports scipy.
- Sound measured: length, loudness, peak; the voice is at least 8 dB over the effects.

## Unsure
- Nobody has watched it as a moving film with sound; movement was judged from sheets and measurements.
- `mcblink.py` still reports a few places: hairline edges on the palace doors (4 of 12 frames), the window sill in the hall (2), one frame each in shop 440, press 864 and press 988. Looked at enlarged: steady thin edges or things passing by, no line seen going on and off.
- After the last blink run a dark strip was put between the palace doors, because light showed through the gap; checked on one real frame (564) and previews 712-724 only. The thicker window bars of the hall were seen in the real frames 1404-1415 and in 16 previews across both hall ranges only.
- Some sheets were spaced wider than every 3rd frame, so a short fault between two looked-at frames is possible (the jump scan did cover every frame).
- Small stars pass in front of the open door at about 765, near but not over a face.

## Decisions
- Only the years 1840 and 1558 are written. The price tag shows a crown sign, no number.
- Dress changes are full spins with a whirl of cloth climbing round the gown; the last one is the curtain falling over her.
- The film ends on the camera and the brown dress of frame 0, so it loops. The stain on the brown curtain goes round to the back with the cloth and fades into it.
- The palace walls and ceiling throw no shadow, so that daylight reaches the hall.
- Victoria and Mary are invented bean-head figures; no portrait or photo was copied. The pictures from the press show the film's own cartoon bride.
- The tune is a new waltz in E flat (six notes to a chord), with small wedding sounds of its own in `mix_full.py`.
- The first commit of this folder (806790d) has a trailer line that names an AI model, against BUILD.md. It was already pushed and only a force-push could remove it, so it stays; later commits do not have it.
