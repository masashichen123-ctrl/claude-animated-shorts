# potatochip3d is ready to render

N = 1363 frames (0-1362), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1363 frames, -14.1 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_stage.py | 0 | 139 |
| scene_stage.py | 140 | 279 |
| scene_stage.py | 280 | 419 |
| scene_stage.py | 420 | 559 |
| scene_lake.py | 560 | 690 |
| scene_england.py | 691 | 852 |
| scene_gossip.py | 853 | 970 |
| scene_porch.py | 971 | 1120 |
| scene_couch.py | 1121 | 1233 |
| scene_couch.py | 1234 | 1345 |
| scene_stage.py | 1346 | 1362 |

Use `FASTINK=1` for real frames. Cost: about 45-72 s a frame for each process with three side by side on 4 cores (about 22 s of machine time a frame). The scenes can be cut at any frame. No scene imports scipy (only `mix_full.py` does).

## Checked
- Every frame of the film rendered at 0.3 in preview and looked at on sheets; the hand-overs, throws and catches at every frame. No errors.
- Neighbour differences (`jump.py`) over all scenes: no outliers left.
- Blink test at full quality, 12 frames in a row: stage 14, 92, 228, 440, 536; lake 596, 664; england 706, 806; gossip 900, 950; porch 985, 1076; couch 1160, 1246, 1322 (first frame of each run). Twelve runs without a hit. The four with hits (stage 92, porch 985 and 1076, couch 1322: moving props or 2-pixel lines while the camera moves) were looked at as crops; the porch floor edge was raised because of it and its hits are gone, three single hits on the balcony railing lines remain (1079, 1083, 1086).
- Lake 596 and 664 and porch 1076 were run again after the last changes; the other runs are from before George's cap was made round (that changes only lake and gossip).
- Full-quality stills of all six scenes (three or more each for stage, lake, england, gossip, porch and couch, from the runs above).
- Fresh clone: 14 frames, at least two from every scene, started alone and out of order. 13 are pixel for pixel the same as the frames rendered in order; for 950 the only picture to compare with is older than the new cap, so it differs there by 0.1 % of the pixels.
- Sound measured: length, loudness, true peak; the music lies about 20 LU under the voice.

## Unsure
- Nobody has listened to the sound; it was only measured. At 534 ("it.") and 294 ("gets") the voice is only 4 to 5 dB above the effects.
- The thin balcony lines on the hotel (971-1120) are about 2 pixels wide and may shimmer a little while the camera moves.
- The two short pans (1246-1257 and 647-690) are fast on purpose.

## Decisions
- The legend is a stage show: red curtain, spotlight, painted scenery, a red cartoon chef. The real George Crum is another, calm person: he wears green, has his own restaurant on a real lake, and waves "no" when the voice says he never claimed it. No portrait, same white bean head as everybody.
- The angry chef and the fussy guest have no names.
- The book page carries only "1817" and a drawing of the pan. The stork that comes too early is the joke on "before George was even born".
- "After he was gone": his picture turns into an old brown photograph with a fresh flower next to it; nothing sadder is shown.
- Three people whisper the tale on; the same bubble grows a hat, steam and a crown, and the party guest at the end tells exactly that bubble. The kid's crunch bursts it.
- The hotel banner says "SARATOGA CHIPS" because that was a common name for the food; the bag has no words and no brand.
- "Just one": one hand, then ten (four of the friends on the couch, six from people outside the picture).
- The last chip flies to the lens and becomes the chip of frame 0, so the film loops.
