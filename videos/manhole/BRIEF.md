# "Why are manhole covers round?" - brief for everyone building a piece of it
Vertical Short, 1080x1920, 30 fps, 1282 frames (42.74 s). Voice: voice/voice.wav, word times: voice/captions.json (frame = seconds x 30).
Each scene is one file, scene_<name>.py, built on common.py (read its header and helpers first).
Best worked example of the quality wanted: ../barber3d/story.py with ../barber3d/sets.py. Set/prop library: ../barber3d/kit.py, sets.py, cast3d.py.

## Scenes (frame numbers are the whole video's; every visual beat lands 0-3 frames before its word)
| file | frames | what is said (start frame) | what we see |
|---|---|---|---|
| scene_street.py | 0-63 | Why are manhole covers round? (0) | Busy city street, day. Hero stands over a big round cover in the road, hand on chin, yellow "?" pops out above the head. The cover is the star: large in frame, first frame already striking. |
| scene_cut.py | 56-499 | Imagine a worker down in a deep hole, under a heavy iron lid (61-150). Now make that lid square (160-200). A square is longer from corner to corner (225-272) than along its side (283-310). So turn it, tip it up (320-355), slips right through its own hole (365-415). That lid can weigh over a hundred pounds (424-490) | CUTAWAY: street on top, brick shaft sliced open below, ladder, pipes, puddle. Hero works at the bottom, lid above. The lid pops from round to square (hole too). A measuring strip shows the diagonal longer than the side. Helper on the street turns and tips the square lid; it drops through; the hero dives aside, it slams down (camera hit, dust), hero shocked. |
| scene_yard.py | 492-685 | A circle is different (497). Same width every way you turn it (535-600). No matter how you twist it (602-645), it can't fall in (649-675) | City works yard, golden light: helper and hero at a wooden test frame with a round hole. Measuring strip across the round lid stays the same as the lid spins. They twist, tilt and push it: it always rests on the ring. Hero jumps on it to prove it. |
| scene_street.py | 678-811 | There's a bonus, too (683). One worker can tip it on its edge and just roll it away (720-805) | Same street: hero tips the round lid onto its edge and rolls it along the pavement like a wheel, walking behind with hands on it; rolling speed matches distance travelled. |
| scene_nashua.py | 804-1157 | But one city broke the rule (808-860). In Nashua, New Hampshire, some covers are triangles (866-955), and they point the way the sewer flows (959-1015). But they're too small for today's crews (1022-1085), so the city swaps them for round ones (1088-1150) | New England red-brick mill town by a river, day. Triangle cover with raised arrow in the street; then a cut-open road shows water running the way the arrow points; big worker in a hard hat stuck at the waist in the small triangular hole; then triangle out, round one in, happy. |
| scene_cut.py | 1150-1281 | So that lid isn't round to look nice (1155-1210). It's round so it never lands on your head (1218-1281) | Cutaway again, round lid. Helper kicks/tilts it, it spins and settles safely on its ring; hero below looks up, relieved, thumbs up; small comic button at the end (a pebble bonks the helmet), hold a clean last frame. |

Neighbouring scenes overlap by ~8 frames (they are crossfaded or cut), so render the whole range given.

## Look (non-negotiable)
- 3D cartoon stickmen in detailed 3D sets, black drawn outlines, saturated colours, warm sun with crisp soft-edged shadows, background slightly out of focus, many props. Never flat, empty or dull.
- Mostly medium and wide shots. Never crop heads (hat included). Keep faces in the middle 80 % of the width and out of the band 62-78 % down the frame, where the captions go (feet, floor and props may be there).
- Few cuts, no fancy transitions; the camera is always gently moving (cams() eases it). A shot should last 2 s or more unless it is a punchline.
- Nothing floats, intersects, clips through, slides or pops. Hands really hold what they carry. Feet stay planted (use Walk). Things that are lifted have a cause. Objects never change state in view without a visible cause or a cut.
- Expressions change with the story; blinks are automatic. Acting is broad and funny, never gory.
- Hero = worker(), second worker = helper(), covers = lid(). Do not restyle them. No text except real signs. No brand names.
- Everything is original. Do not imitate any existing channel's characters or shots.

## How to work
1. bash videos/manhole/setup.sh   (once, ~2 min), then PY=/tmp/farm/env/bin/python
2. Preview: PREVIEW=1 $PY scene_x.py /tmp/out/pv 0,20,40 0.4   (~8 s a frame after ~30 s start; a frame list or a-b). Run up to 3 processes at once, not more (4 cores).
3. Contact sheet: python3 ../barber3d/sheet.py out.jpg <thumb width> <columns> files...   LOOK at it, be harsh, fix, repeat.
4. Before finishing: preview EVERY 3rd frame of your range at 0.3 and look at all of them, plus 6+ stills with ink (no PREVIEW) at 0.6 for line problems (hidden lines showing through, noisy hatching). Fix what you find.
5. If the texture painters run in parallel at first start, one process may log "couldn't get mapping"; run one frame alone first.
6. Only edit your own file(s). Need something shared? Put it in your own file. Do not edit common.py or ../barber3d.
7. Do not render the full-size final; that is done on a render farm. A frame must take < 90 s at full size with 3 processes running (keep the scene under ~600k polygons).
8. Commit and push to your own branch only. No pull request. No model names in commits or files.
