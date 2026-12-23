# "Why do donuts have holes?" - brief for everyone building a piece of it
Vertical Short, 1080x1920, 30 fps, about 43 s. Words: voice/script.txt. Facts: FACTS.md. Frame ranges: TIMING.md.
Each scene is one file, scene_<name>.py, built on common.py (read its header and helpers first).
Best worked examples of the quality wanted: ../pencil/scene_class.py, ../pencil/scene_paris.py, ../pencil/scene_office.py. Set/prop library: ../barber3d/kit.py, sets.py, cast3d.py.
Framing that worked: characters large (a pair fills ~80 % of the width), hats fully in frame, no big empty floor, hand props oversized so they read on a phone.

## Scenes (every visual beat lands 0-3 frames before its word)
| file | words | what we see |
|---|---|---|
| scene_shop.py part A | Why do donuts have holes? | Bright modern donut shop, glass counter full of colourful donuts, pink and teal walls, big donut sign. The kid holds one huge pink sprinkled donut up and looks at camera through its hole with one wide eye, big yellow "?" above. First frame already bold and striking. |
| scene_galley.py part A | Back in the 1800s, they didn't. A donut was just a solid ball of dough, fried in hot fat. The outside got crispy. But the middle stayed raw and greasy. Sailors ate them anyway, and it felt like swallowing a rock. | Cosy ship's galley: iron stove, big pot of bubbling fat, barrels, hanging pans, lantern swaying, porthole with sea. Cook lifts fat golden dough balls out with a ladle; one is cut in half and turned to camera: cooked rim, wet raw middle. A sailor bites, gulps, a lump slides down, he clanks like he swallowed a rock and sags. |
| scene_galley.py part B | Then, in 1847, a teenage sailor named Hanson Gregory had enough. He grabbed the lid of a tin pepper box, and punched the middle right out. No middle, nothing left to stay raw. | Same galley: Hanson glares at a dough ball, slams the table, spots the tin pepper box, pulls off its lid, punches it down through the middle; lifts the lid with the plug in it, then looks proudly through the first hole. |
| scene_fry.py | And with a hole, hot fat touches the inside, too. So the whole thing cooks fast and even. | Big, clear, close shot of the frying pot in a clean cutaway (front of the pot open like a glass tank): a ring donut in golden fat, bubbles and small glowing arrows of heat streaming around the outside AND through the hole; the ring turns from pale to even golden all over; a solid ball beside it still shows a pale core. Hanson and the cook watch over the rim, delighted. |
| scene_storm.py | There's a wilder story. That he hit a storm, and jammed his donut onto the ship's wheel, so he could steer with both hands. But Gregory himself said it was the pepper box. | Night deck in a storm, dramatic but readable and colourful: rolling deck, big waves, rain, one soft lightning flash, sails. Hanson steers with a donut in one hand, skids, jams the donut onto a spoke of the wheel and grabs the wheel with both hands, triumphant. Then the storm set is pulled apart as a joke: old Gregory (white beard, same cap, armchair by a fire) shakes his head, holds up the pepper box lid. |
| scene_shop.py part B | So the best part of a donut is the part that isn't there. | Donut shop again. Kid looks at the hole lovingly, pokes a finger through it, realises, deadpan look to camera; small comic button at the end (the kid tries to pick up the hole and bites thin air); hold a clean last frame. |

Neighbouring scenes overlap by 8 frames, so render the whole range given.

## Look (non-negotiable)
- 3D cartoon stickmen in detailed 3D sets, black drawn outlines, saturated colours, warm sun with crisp soft-edged shadows, background slightly out of focus, many props. Never flat, empty or dull.
- Mostly medium and wide shots. Never crop heads (hat included). Keep faces in the middle 80 % of the width and out of the band 62-78 % down the frame, where the captions go (feet, floor and props may be there).
- Few cuts, no fancy transitions; the camera is always gently moving (cams() eases it). A shot should last 2 s or more unless it is a punchline.
- Nothing floats, intersects, clips through, slides or pops. Hands really hold what they carry. Feet stay planted (use Walk). Things that are lifted have a cause. Objects never change state in view without a visible cause or a cut.
- Expressions change with the story; blinks are automatic. Acting is broad and funny, never gory.
- Hero = hanson() (teenage sailor, 1847), other sailors = sailor(), today's kid = kid(); donuts = donut() and dough_ball(), the tool = pepper_box(). Do not restyle them. Period-correct ship and clothes. No text except real signs. No brand names.
- Everything is original. Do not imitate any existing channel's characters or shots.

## How to work
1. bash videos/donut/setup.sh   (once, ~2 min), then PY=/tmp/farm/env/bin/python
2. Preview: PREVIEW=1 $PY scene_<name>.py /tmp/out/pv 0,20,40 0.4   (~8 s a frame after ~30 s start; a frame list or a-b). Run up to 3 processes at once, not more (4 cores).
3. Contact sheet: python3 ../barber3d/sheet.py out.jpg <thumb width> <columns> files...   LOOK at it, be harsh, fix, repeat.
4. Before finishing: preview EVERY 3rd frame of your range at 0.3 and look at all of them, plus 6+ stills with ink (no PREVIEW) at 0.6 for line problems (hidden lines showing through, noisy hatching). Fix what you find.
5. If the texture painters run in parallel at first start, one process may log "couldn't get mapping"; run one frame alone first.
6. Only edit your own file(s). Need something shared? Put it in your own file. Do not edit common.py or ../barber3d.
7. Do not render the full-size final; that is done on a render farm. A frame must take < 90 s at full size with 3 processes running (keep the scene under ~600k polygons).
8. Commit and push to your own branch only. No pull request. No model names in commits or files.
