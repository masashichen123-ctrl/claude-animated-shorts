# carrot3d is ready to render

N = 1312 frames (0-1311), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1312 frames, -13.9 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_garden.py | 0 | 111 |
| scene_asia.py | 112 | 258 |
| scene_soup.py | 259 | 388 |
| scene_holland.py | 389 | 520 |
| scene_holland.py | 521 | 681 |
| scene_theatre.py | 682 | 820 |
| scene_theatre.py | 821 | 933 |
| scene_world.py | 934 | 1085 |
| scene_market.py | 1086 | 1211 |
| scene_fridge.py | 1212 | 1311 |

Use `FASTINK=1` for real frames. A frame takes about 20 s of machine time on 4 cores (about 40 s each with two processes at once). The scenes can be cut at any frame. No scene imports scipy (tested with scipy blocked). "EGL_BAD_MATCH" lines in the log are harmless on a machine without a screen.

`photos/frame0.png` (the picture on the fridge that the camera dives into) is frame 0 of this film with its colours adjusted, so that frame 1311 looks like frame 0 after the fridge scene's own light and grading. If frame 0 changes, or the light or grading of the fridge scene, it must be made again, or the loop will show.

## Checked
- Every frame 0-1311 rendered with `PREVIEW=1` at 0.25 from a fresh clone with scipy blocked, without a missing frame. Sheets of every 3rd frame of that pass looked at; earlier versions were looked at on every frame. After that pass one thing changed: the child's arm in the fridge scene (1245-1290; 1242-1257 and 1280-1290 looked at frame by frame).
- Jumps between neighbouring frames measured on the same pass. The sharp single peaks are the scene changes (111, 388, 520, 681, 933, 1085, 1211); the wider rises are fast camera moves, hops and hits. The end runs back into frame 0 without a peak.
- Any order: 10 frames (318, 400, 554, 555, 650, 1098, 1158, 1190, 1222, 1311) of holland, market, soup and fridge rendered from the final code in two or more orders were pixel for pixel the same.
- Blinking lines: 20 full-quality runs of 12 frames (20-31, 96-107, 125-136, 215-226, 264-275, 312-323, 330-341, 430-441, 548-559, 700-711, 840-851, 860-871, 908-919, 984-995, 1040-1051, 1116-1127, 1190-1201, 1222-1233, 1296-1307, 1300-1311) run through `mcblink.py`. 15 were clean; it names frames in 125-136, 548-559, 840-851, 1296-1307 and 1300-1311. In those the neighbouring frames were looked at: the lines stay, things only move fast.
- Full-quality frames of every scene looked at in these runs; five of them put next to frames of popcorn3d: line weight, shading and colour fit.
- Sound: length, loudness and peak as above; no clipped samples; the voice is above the effects everywhere, lowest 4.5 dB; the music is about 20 LU under the voice.

## Unsure
- Nobody has watched it as a moving film with sound; movement was judged from frame sheets and measurements only.
- Blinking lines were tested on 232 of the 1312 frames. Some runs were made before small later changes; the soup splash (312-323) and the end (1300-1311) were run again, the arm at 1245-1250 was only seen in preview.
- 548-556: in the carrot toss the leaves cross the edge of a farmer's hat for a frame or two.
- 909-912: the carrot's tip lies in front of the farmer's body on its way to the mouth.
- The rain starts in front of the cloud, not inside it (about 1044-1085).
- 1311 to 0: the colours are very close but not identical (the drawing's highlight is a little pinker).

## Decisions
- Facts follow FACTS.md: purple, yellow and white carrots first; the Dutch growers of the 1600s select orange ones; the prince story is a play on a stage with a cardboard set, and the detective finds only moths in the drawer. No flags, no portrait, no names on signs.
- "Swamp water" is a frog that sits in the purple soup and comes back in third place on the winners' stand.
- The market price is a paper strip with zeros only, so no money sign and no real price.
- The last picture is the child's purple carrot; it strikes the pose of frame 0 and the camera dives into it, so the loop has no visible cut.
- The helper `wpt` in `ckit.py` does not turn with the body (it reads the angle wrongly). The poses made with it were checked by eye and stay; the child's turning hand uses the right helper.
- `mix_full.py` needs numpy and scipy; the scenes do not.
