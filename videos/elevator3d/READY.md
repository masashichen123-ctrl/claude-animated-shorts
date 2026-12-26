# "Why are there mirrors in elevators?" in 3D: ready to render

N = 1038 frames (0-1037), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly N frames).

| scene | first | last |
|---|---|---|
| car | 0 | 85 |
| book | 86 | 204 |
| lobby | 205 | 246 |
| machine | 247 | 317 |
| lobby | 318 | 552 |
| book | 553 | 624 |
| night | 625 | 946 |
| car | 947 | 1037 |

Run: `FASTINK=1 python scene_<name>.py <out_dir> <a-b|list> 1.0` with `/tmp/farm/env/bin/python`. A full-quality frame takes about 30-70 s, with three processes running.

## Decisions
- The kit is called `ekit.py`, not `kit.py`: `barber3d/kit.py` is imported under the name `kit` by the shared chain.
- Mirrors are real mirrored geometry: an instance of the whole room, scaled -1 across the glass, seen through a hole in the wall. Position, hands, faces and text therefore match from every angle.
- There is one sun, so reflected faces are lit from the front. This is physically not exact, but it keeps them readable. Deliberate.
- The story stays a legend: a pop-up book, no year, no name, no real building. Its mirrors hang beside the lobby doors. Nobody helps, pushes or pities the driver.
- 667-758: the car is shown with its roof lifted off and all walls cut at one height. The mirror shows the footrest stopping at the wall.
- 806-814: the man with the quiff walks out of the frame on the left on purpose. He comes back in the mirror as one of the things she steers around, with the banana and the cat.
- 177-204: the camera pushes into the paper tower. The two readers leave the frame at the sides on purpose.

## Checked
- PREVIEW of every frame (scale 0.30, all 1038), looked at as contact sheets: every 2nd frame in car, book and night, every 3rd in lobby, all frames of machine. Problems found were fixed and the affected frames rendered again (exception: see "Unsure").
- Neighbour differences over the whole film. The only peaks are the cuts (86, 205, 247, 318, 553, 625, 667, 759, 947) and planned hits: quiff flops 74, tower rises 130, stars 147, hammer 344, mirror becomes rear-view mirror 912. No frozen frames. The loop 1037 to 0 is as smooth as normal motion.
- Full-quality stills (FASTINK=1, scale 1.0), at least 3 per scene (18 in total), next to popcorn3d frames: same lines, colour and detail.
- Clean clone of this branch: one preview frame of each scene renders, and `mix_full.py` gives a byte-identical `full_mix.wav`. No new face images were needed.
- Sound: -14.07 LUFS, true peak -1.10 dB, no clipping, voice gain constant. The voice's highest peaks are rounded by at most 1.06 dB.

## Unsure
- The whole film was not rendered at full quality. Line flicker was only checked on short runs of neighbouring frames in the night mirror (868-870, 873-876, 885-887).
- After the last small change to the night door frame (lintel 3 cm further out) only 625-666 and 759-848 were previewed again, plus 11 frames from 868-898 with ink. The other night frames were seen before that change.
- During fast pans in the lobby (about 426-435 and 471-482) people enter and leave at the frame edge, so heads are cut for a few frames.
- "just" (335) is the word closest to an effect (hammer): 8.3 dB above it.
- I have not listened to the mix; it was judged by measurements only.
