# Build one new Short in the Blender 3D cartoon look (second series)
Do what `videos/five3d/BUILD.md` says, with these differences. Your message names the Short.

| Short | source folder | your folder | branch | N frames |
|---|---|---|---|---|
| icepop | videos/icepop | videos/icepop3d | claude/six-build-icepop | 1091 |
| slinky | videos/slinky | videos/slinky3d | claude/six-build-slinky | 1096 |
| microwave | videos/microwave | videos/microwave3d | claude/six-build-microwave | 1135 |
| soccer | videos/soccer | videos/soccer3d | claude/six-build-soccer | 1207 |
| teddybear | videos/teddybear | videos/teddybear3d | claude/six-build-teddybear | 1201 |
| playdoh | videos/playdoh | videos/playdoh3d | claude/six-build-playdoh | 1083 |
| stickynote | videos/stickynote | videos/stickynote3d | claude/six-build-stickynote | 1189 |
| cottoncandy | videos/cottoncandy | videos/cottoncandy3d | claude/six-build-cottoncandy | 1273 |
| frisbee | videos/frisbee | videos/frisbee3d | claude/six-build-frisbee | 1245 |
| velcro | videos/velcro | videos/velcro3d | claude/six-build-velcro | 1325 |
| rubberduck | videos/rubberduck | videos/rubberduck3d | claude/six-build-rubberduck | 1278 |
| highheels | videos/highheels | videos/highheels3d | claude/six-build-highheels | 1299 |
| ketchup | videos/ketchup | videos/ketchup3d | claude/six-build-ketchup | 1278 |
| carrot | videos/carrot | videos/carrot3d | claude/six-build-carrot | 1312 |
| potatochip | videos/potatochip | videos/potatochip3d | claude/six-build-potatochip | 1363 |
| treadmill | videos/treadmill | videos/treadmill3d | claude/six-build-treadmill | 1365 |
| basketball | videos/basketball | videos/basketball3d | claude/six-build-basketball | 1361 |
| bandage | videos/bandage | videos/bandage3d | claude/six-build-bandage | 1493 |
| croissant | videos/croissant | videos/croissant3d | claude/six-build-croissant | 1497 |
| weddingdress | videos/weddingdress | videos/weddingdress3d | claude/six-build-weddingdress | 1462 |
| bubblegum | videos/bubblegum | videos/bubblegum3d | claude/six-build-bubblegum | 1580 |
| teabag | videos/teabag | videos/teabag3d | claude/six-build-teabag | 1575 |
| umbrella | videos/umbrella | videos/umbrella3d | claude/six-build-umbrella | 1506 |
| rollercoaster | videos/rollercoaster | videos/rollercoaster3d | claude/six-build-rollercoaster | 1484 |
| tennislove | videos/tennislove | videos/tennislove3d | claude/six-build-tennislove | 1510 |
| zebraships | videos/zebraships | videos/zebraships3d | claude/six-build-zebraships | 1305 |
| ghostbus | videos/ghostbus | videos/ghostbus3d | claude/six-build-ghostbus | 1338 |
| oldbell | videos/oldbell | videos/oldbell3d | claude/six-build-oldbell | 1531 |
| coffingun | videos/coffingun | videos/coffingun3d | claude/six-build-coffingun | 1420 |
| ropebed | videos/ropebed | videos/ropebed3d | claude/six-build-ropebed | 1366 |

- There is no old video and no old mix of these. The source folder has voice/voice.wav (final voice: never change it), voice/script.txt, voice/words.json (recognised words, times in seconds), BRIEF.md, FACTS.md.
- Newer finished examples than popcorn: coins3d, pencap3d, piggybank3d, keyboard3d, elevator3d (kit.py, scenes, READY.md). Reuse their sets, props, faces and helpers. Do not repeat a set unchanged.
- Sound: take `coins3d/mix_full.py` as pattern (it runs coins/audio/mix.py with new cues), but the voice is `videos/<short>/voice/voice.wav`, and any later step that reads words or cues of the coin film must use yours. Write a different tune (other key, tempo and melody) for this Short. Result `full_mix.wav`: exactly N frames, -14 LUFS (+-0.5), true peak at most -1 dB, voice clearly on top.

## Story Shorts (zebraships, ghostbus, oldbell, coffingun, ropebed)
These follow the channel analysis: people in trouble instead of objects being explained.
- Frame 0 is the odd situation itself, already happening, with a person's face big enough to read on a phone. No title, no slow start.
- Each sentence gets a new picture idea (about every 2.5-3 s), made with camera travel and staging inside a few sets rather than with many cuts.
- The faces carry it: fear, pride, relief, embarrassment, clearly readable, changing on the word.
- The answer comes only in the last line; do not give it away in the picture before.
- One warm light in a cool world where it fits (window, lantern, candle); rich sets with a real foreground, middle and background.
- The last picture leads back into frame 0 so that the Short loops.

## Lines must not blink (this cost us a whole night)
The ink line of an edge appears and disappears from frame to frame when surfaces touch or lie in the same plane. So:
- Nothing is coplanar with or just touching a wall, floor or another prop: overlap it clearly (at least 2 cm deep) or leave a gap of 6 mm or more.
- A frame, lattice or moulding made of several bars is ONE welded solid (see `lattice()` in coins3d/scene_museum.py), not crossing boxes.
- Joints between flat wall panels, tiles, skirting on the wall: collection "noline", or paint them in the texture.
- No long thin slivers, no hundreds of tiny bars far away: paint them.
- Nearly edge-on faces (a box seen exactly from its front) flicker: turn them a few degrees or bevel them.
- TEST it: for every scene render at least two runs of 12 neighbouring frames with `FASTINK=1` at 1.0 during camera movement, then look at them one after the other in a strip and with `python3 videos/five3d/mcblink.py <clip.mkv>` (join the frames losslessly with ffmpeg first; it prints frames with boxes where a dark line blinks; fast real motion also gives hits, so look at each). Fix, then test again.

## Also
- Stars, puffs and flying things never cross a face; hands really close around what they hold.
- Keep render cost low: at most about 60 s a frame on 4 cores; interiors of closed objects and glass inside glass are very slow.
- Split long scenes: ranges in READY.md at most about 170 frames each, one row per range.
- Branch names begin with `claude/six-build-`. The last commit message is exactly `READY <short>`.
- Colours, lights and visible parts never switch back and forth on a threshold of a wobbling value (an oven window that jumped between two yellows every few frames had to be repaired by hand): change them once, or blend smoothly.
- Any frame must come out the same when it is rendered alone, and any scene may be cut into slices at any frame (say so in READY.md if a scene script builds only the part its first frame belongs to).
- Be economical: do not re-read big files, look at contact sheets instead of single stills, and stop polishing once the checks pass.
- Do not schedule reminders; background commands wake you when they end.
- Nobody is there to answer permission prompts: keep each shell command to one simple job, no wildcards over other folders (`*/../`), no commands that schedule, message or start other sessions. If a command is refused, leave it out and go on another way inside the project.
- Hook, order of beats and jokes come from BRIEF.md; every claim and every limit in FACTS.md is binding. Never put a video frame, script line or character of anyone else in the film.
