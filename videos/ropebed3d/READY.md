# ropebed3d is ready to render

N = 1366 frames (0-1365), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1366 frames, -14.1 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_night.py | 0 | 123 |
| scene_street.py | 124 | 268 |
| scene_rooms.py | 269 | 402 |
| scene_rooms.py | 403 | 536 |
| scene_night.py | 537 | 667 |
| scene_night.py | 668 | 799 |
| scene_night.py | 800 | 930 |
| scene_morning.py | 931 | 1053 |
| scene_writer.py | 1054 | 1131 |
| scene_morning.py | 1132 | 1248 |
| scene_morning.py | 1249 | 1365 |

Run: `FASTINK=1 python scene_x.py <out_dir> <a-b> 1.0`. Every script builds its whole set and works out each frame from its number alone, so it may be cut into slices at any frame. The scene code needs no scipy; only `mix_full.py` does. `EGL_BAD_MATCH` messages are harmless.
