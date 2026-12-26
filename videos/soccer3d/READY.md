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

## Checked
- Previews (scale .34) of all 1207 frames, seen on contact sheets (every third frame). After the last camera changes 240-446, 447-631 and 945-1062 were rendered again in full and spot-checked.
- Neighbouring-frame scan over all frames: the only peaks are the cuts and dives (62/63, 67-69, 121/122, 233/234, 446/447, 631/632, 746/747, 820/821, 1138/1139), the ball flying to the camera (52/53) and the colour switched on (926/927).
- Line blinking: 15 runs of 12 neighbouring full-quality frames through `mcblink.py` (stadium 5, 1085; room 104, 372, 700, 870, 985; field 140, 205; dress 470, 617; show 750, 803; kid 1139, 1184). 12 runs without a hit. One single-frame hit each at 619 (fast twirl), 877 (edge of the carried television passing a wall joint) and 809 (2-pixel strip at the picture border). 619 and 877 were looked at: movement, not blinking. 809 was judged from its place only.
- Fresh clone of this branch: ten full-quality frames from all six scenes. Same computer and same Python/Blender setup, so a really new machine is not tested.
- Ball: 12 black pentagons and 20 white hexagons from one fixed list of panels, so it keeps its panels; its turning is computed from the distance it rolls.
- The picture in the old television is grey on the screen: its files undo the warm colour grade of the room.
- Frame 1206 leads into frame 0.
- Mix: exactly 1207 frames, -14.05 LUFS, true peak -1.1 dB, own tune in G.
- Time per frame 22-67 s with three renders at once on 4 cores.

## Decided on the way
- The television pictures are rendered without the extra line pass: characters keep their outline, and lines cannot blink on the small screen.
- The 1970 calendar only dates the World Cup of the script; nothing says the pattern was invented then.

## Not sure about
- The whole film has not been rendered at full quality.
- The voice was raised 6.5 dB to reach -14 LUFS; its highest peaks are rounded by up to 5.4 dB (2 % of the time). Not listened to by ear.
- The voice is least clear over the effects at "ones" (frame 616), about 3 dB above them.
- While the camera glides back from the television (264-275, 654-675) the family enters over the picture edges for some frames.
