# soccer3d: ready

N = 1207 frames, 30 fps, 1080x1920. Sound: `full_mix.wav`.

| scene | first | last |
|---|---|---|
| scene_stadium.py | 0 | 66 |
| scene_room.py | 67 | 121 |
| scene_field.py | 122 | 233 |
| scene_room.py | 234 | 340 |
| scene_room.py | 341 | 446 |
| scene_dress.py | 447 | 540 |
| scene_dress.py | 541 | 631 |
| scene_room.py | 632 | 746 |
| scene_show.py | 747 | 820 |
| scene_room.py | 821 | 948 |
| scene_room.py | 949 | 1062 |
| scene_stadium.py | 1063 | 1138 |
| scene_kid.py | 1139 | 1206 |

`scene_x.py <out_dir> <a-b|list> [scale]`, `FASTINK=1` for real frames, `PREVIEW=1` without line pass, `SKIP=1` to resume.
`scene_room.py` builds the part its first frame belongs to: never let one call cross the rows of the room (234-446 may be cut anywhere, 821-1062 too).

The pictures inside the televisions are files in `tv/` (`ag`, `bg`, `cg` grey, `cc` colour) and `tv/start.jpg` (frame 0, for the kid's drawing). They are committed. To make them again: `PREVIEW=1 TVPIC=720 python scene_field.py <dir> 234-446`, and `scene_stadium.py` for 67-121 and 632-751.
