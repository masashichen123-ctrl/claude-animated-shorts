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
(last checks still running, not final)

## Unsure
(not final)

## Decisions
- Only the years 1840 and 1558 are written. The price tag shows a crown sign, no number.
- Dress changes are full spins with a whirl of cloth climbing round the gown; the last one is the curtain falling over her.
- The film ends on the camera and the brown dress of frame 0, so it loops. The stain on the brown curtain goes round to the back with the cloth and fades into it.
- The palace walls and ceiling throw no shadow, so that daylight reaches the hall.
- Victoria and Mary are invented bean-head figures; no portrait or photo was copied. The pictures from the press show the film's own cartoon bride.
- The tune is a new waltz in E flat (six notes to a chord), with small wedding sounds of its own in `mix_full.py`.
- The first commit of this folder (806790d) has a trailer line that names an AI model, against BUILD.md. It was already pushed and only a force-push could remove it, so it stays; later commits do not have it.
