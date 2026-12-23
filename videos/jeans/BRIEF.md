# "Why do jeans have that tiny pocket?" - brief for everyone building a piece of it
Vertical Short, 1080x1920, 30 fps, about 43 s. Words: voice/script.txt. Facts: FACTS.md. Frame ranges: TIMING.md.
Each scene is one file, scene_<name>.py, built on common.py (read its header and helpers first).
Best worked examples of the quality wanted: ../donut/scene_storm.py, ../donut/scene_fry.py, ../pencil/scene_paris.py. Set/prop library: ../barber3d/kit.py, sets.py, cast3d.py.
Framing that worked: characters large (a pair fills ~80 % of the width), hats fully in frame, no big empty floor, hand props oversized so they read on a phone.

## Scenes (every visual beat lands 0-3 frames before its word)
| file | words | what we see |
|---|---|---|
| scene_room.py part A | Why do jeans have that tiny pocket? It's not for coins. | Colourful teenager's bedroom. The teen stands beside a big pair of jeans hanging on a clothes rail (jeans() at a large scale, tiny pocket in the clear middle of the picture), one finger pointing at the tiny pocket, puzzled face to camera, big yellow "?" above. First frame already bold and striking. On "coins" they drop a fat coin in; it pops straight back out and bonks them on the head. |
| scene_mine.py | Back in the 1800s, men didn't wear a watch on their wrist. They carried one on a chain. But swing a pickaxe with a watch in your big pocket, and crunch. So jeans got a little pocket, just for the watch. Snug, high up, and safe. | Sunny gold-rush mine entrance: timber frame, rails and ore cart, lanterns, crates, tents, red rocks, desert behind. Two miners compare gold watches on chains, one checks his bare wrist and shrugs. One drops his watch in the big pocket, swings the pickaxe, doubles over: crunch, pulls out the broken watch with the spring dangling. Then a close look at the tiny pocket on the giant or worn jeans: the watch slides in, fits snugly, chain hooked to the belt; he swings again, happy, watch safe. |
| scene_tailor.py | And to stop pockets from ripping off, a tailor named Jacob Davis grabbed the copper rivets he used on horse blankets, and hammered them onto the pants. In 1873, he and Levi Strauss patented the idea. | Cosy frontier tailor's shop: cloth rolls, dress form, treadle sewing machine, a horse looking in at the open window wearing a riveted blanket. A customer holds up trousers with a pocket flapping loose. Davis sees the bowl of copper rivets by the blanket, gets the idea, hammers rivets on (sparkle on each hit). Then Levi walks in, they shake hands over a patent paper with a ribbon and seal (drawn squiggles, only "1873" readable). |
| scene_camp.py | They even put one rivet right at the crotch. The story goes, cowboys crouched by the campfire, and learned that copper gets hot. Today that rivet is gone. | Evening desert camp, deep blue sky, stars, big warm campfire light, cacti, wagon, bedrolls, horses. First beat: jeans on a line with the odd rivet at the crossing of the seams, a cowboy looks at it, doubtful. Cowboys crouch round the fire with tin plates; the rivet starts to glow orange, eyes go wide, they jump up and hop about fanning themselves, one sits in a water bucket: big hiss of steam. Family friendly slapstick: funny, never crude, camera at face height. Then the rivet is plucked off the jeans on the line. |
| scene_room.py part B | The pocket watch is gone, too. But the tiny pocket stayed. So the pocket you never use was once the one that mattered most. | Bedroom again. A gold watch fades out of the teen's hand to a phone (swap behind a clear hand move, not a pop). They look at the tiny pocket with new respect, slide a gold pocket watch from an old box into it: perfect fit. Proud pat, deadpan look to camera; hold a clean last frame. |

Neighbouring scenes overlap by 8 frames, so render the whole range given.

## Look (non-negotiable)
- 3D cartoon stickmen in detailed 3D sets, black drawn outlines, saturated colours, warm sun with crisp soft-edged shadows, background slightly out of focus, many props. Never flat, empty or dull.
- Mostly medium and wide shots. Never crop heads (hat included). Keep faces in the middle 80 % of the width and out of the band 62-78 % down the frame, where the captions go (feet, floor and props may be there).
- Few cuts, no fancy transitions; the camera is always gently moving (cams() eases it). A shot should last 2 s or more unless it is a punchline.
- Nothing floats, intersects, clips through, slides or pops. Hands really hold what they carry. Feet stay planted (use Walk). Things that are lifted have a cause. Objects never change state in view without a visible cause or a cut.
- Expressions change with the story; blinks are automatic. Acting is broad and funny, never gory.
- Cast and props come from common.py: teen() (today), miner(), davis() (the tailor), levi() (the businessman), cowboy(); jeans(), wear(), watch(), Chain, pickaxe(), hammer(), rivet(). Do not restyle them. Period-correct sets (American West, 1870s). No text except real signs. No brand names or logos anywhere, also not on patches or labels.
- Everything is original. Do not imitate any existing channel's characters or shots.

## How to work
1. bash videos/jeans/setup.sh   (once, ~2 min), then PY=/tmp/farm/env/bin/python
2. Preview: PREVIEW=1 $PY scene_<name>.py /tmp/out/pv 0,20,40 0.4   (~8 s a frame after ~30 s start; a frame list or a-b). Run up to 3 processes at once, not more (4 cores).
3. Contact sheet: python3 ../barber3d/sheet.py out.jpg <thumb width> <columns> files...   LOOK at it, be harsh, fix, repeat.
4. Before finishing: preview EVERY 3rd frame of your range at 0.3 and look at all of them, plus 6+ stills with ink (no PREVIEW) at 0.6 for line problems (hidden lines showing through, noisy hatching). Fix what you find.
5. If the texture painters run in parallel at first start, one process may log "couldn't get mapping"; run one frame alone first.
6. Only edit your own file(s). Need something shared? Put it in your own file. Do not edit common.py or ../barber3d.
7. Do not render the full-size final; that is done on a render farm. A frame must take < 90 s at full size with 3 processes running (keep the scene under ~600k polygons).
8. Commit and push to your own branch only. No pull request. No model names in commits or files.
