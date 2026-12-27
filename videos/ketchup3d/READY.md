# ketchup3d is ready to render

N = 1278 frames (0-1277), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1278 frames, -14.3 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_diner.py | 0 | 70 |
| scene_doctor.py | 71 | 197 |
| scene_doctor.py | 198 | 323 |
| scene_shop.py | 324 | 442 |
| scene_stalls.py | 443 | 596 |
| scene_stalls.py | 597 | 750 |
| scene_stalls.py | 751 | 905 |
| scene_harbour.py | 906 | 1079 |
| scene_wall.py | 1080 | 1180 |
| scene_diner.py | 1181 | 1277 |

Use `FASTINK=1` for real frames. With three processes at once on 4 cores a frame took 45-80 s per process, so about 15-27 s of machine time each. The scenes can be cut at any frame.

`photos/*.png` (used by scene_wall.py) are frames 1079, 686 and 1181 of this film with their colours adjusted, so that a photo on the wall looks like the frame it came from. If those three frames change, the photos must be made again, or the joins 1079-1080 and 1180-1181 will show.

## Checked
- Every frame rendered with `PREVIEW=1` at 0.3 without an error. Changed after its last full preview: the curtain rod in the shop (324-360 and 404-442 not repeated) and the colours of the photos (1080-1180 not repeated).
- Contact sheets of every scene. Most were looked at every 2nd or 3rd frame; 611-800 only every 4th in its final form (683-800 every 3rd before the last small change).
- Jumps between neighbouring frames measured over the whole film. The peaks are the scene changes and planned moments: squirt 39-40, blob at the lens 64-67, stomach picture 202, tomato caught 244, tomato at the lens 321-323, pill at the lens 439-442, stall pops up 479, crowd turns to the lens 719, curtain shuts 898-901, spotlight on 905-906, curtain opens 1024-1026, fish 1053-1055, hop 1159-1161. The end runs back into frame 0 without a peak.
- Any order and fresh clone: 16 frames of all six scenes rendered in mixed order from a fresh clone. 13 were pixel for pixel the same as the ones rendered in order; the other three (430, 1090, 1160) differ only through the rod and photo changes named above.
- Blinking lines: 13 full-quality runs of 12 frames (14-25, 140-151, 296-307, 385-396, 412-423, 500-511, 722-733, 856-867, 928-939, 1034-1045, 1112-1123, 1148-1159, 1205-1216) run through `mcblink.py`. It found a shimmering curtain rod in the shop; that is thicker now and both shop runs were rendered again. What it still names: painted floor boards passing quickly (412-423, three neighbouring frames looked at, the lines stay), and one or two single hits at 510, 1157-1158 and 1213 that were not looked into.
- Full-quality stills of every scene looked at from these runs and from the photo frames.
- Sound: length, loudness and peak as above; the voice is above the effects on every word, lowest 5.2 dB, and at least 7.7 dB above the music.

## Unsure
- Nobody has watched it as a moving film with sound; movement was judged from frame sheets and measurements only.
- Blinking lines were tested on 156 of the 1278 frames.
- 906 is a small hard change: a spotlight goes on and the street floor in front of the red curtain becomes a wooden stage. It has a sound and lands on "And here's".
- While the bottle has its back to us (about 1038-1050) a tiny dark dot shows on its red side.
- 792-808: the horse walks past in front of the crowd that is leaving and covers some of them.
- The voice peaks are rounded by up to 4.7 dB (2.1 % of the time) to reach -14 LUFS. Nobody has listened to it.

## Decisions
- Pills are giant comic pills; people hold, carry and drop them, nobody takes one. The doctor and all sellers are invented and have no names. The bottle has no brand and no words.
- To show that it did not work, the man with the tummy ache still holds his tummy at "they did not cure everything".
- The fish-sauce maker works calmly at a stove in a harbour kitchen of old Southeast Asia; the joke is on the bottle, which faints.
- The "photo wall" shows pictures of this film; the camera leaves the fish picture and dives into the fries picture, so both changes have no visible cut.
- `mix_full.py` needs numpy and scipy (the Blender python environment has them).
