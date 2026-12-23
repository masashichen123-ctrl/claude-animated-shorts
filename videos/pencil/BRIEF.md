# "Why are pencils yellow?" - brief for everyone building a piece of it
Vertical Short, 1080x1920, 30 fps, about 43 s. Words: voice/script.txt. Facts: FACTS.md.
**Exact frame ranges are in TIMING.md on branch claude/dreamy-johnson-4eur7b** (it appears there about 40 minutes after this brief; until then build the set, cast and props with your own frame numbers kept in named constants at the top of the file, so you can retime in one place).
Each scene is one file, scene_<name>.py, built on common.py (read its header and helpers first).
Best worked examples of the quality wanted: ../manhole/scene_yard.py, ../manhole/scene_nashua.py, ../barber3d/story.py. Set/prop library: ../barber3d/kit.py, sets.py, cast3d.py.

## Scenes (every visual beat lands 0-3 frames before its word)
| file | words | what we see |
|---|---|---|
| scene_class.py part A | Why are pencils yellow? | Bright modern classroom, day, desks, chalkboard drawings, shelves, globe, window. The kid at a desk holds one yellow pencil right up in front of them, crossing eyes at it, big yellow "?" pops above the head; jar of yellow pencils in the foreground. First frame already bold, saturated and striking: yellow is the star. |
| scene_shop.py part A | Back in the 1800s, the best pencils weren't painted at all. Paint meant the maker was hiding cheap wood. | Warm 1800s pencil workshop (lathe or bench, wood planks, shavings, glue pots, racks of bare-wood pencils, window light). Maker proudly shows a bare-wood pencil to a customer, who is delighted. Then a shady rival at the same bench slaps red paint over a knotty, cracked pencil and grins; the customer scrapes the paint, sees the ugly wood, disgusted. |
| scene_paris.py | Then, in 1889, one company showed off a fancy new pencil in Paris. They dipped the end in real gold, named it after a famous diamond, and painted it bright yellow. | Paris world's fair, sunny: the Eiffel Tower behind, flags, pavilions, lamps, a crowd in period clothes. Maker on a small stage whips a cloth off a stand with one big (about 1 m) bare pencil. Then three clear beats: its end is lowered into a pot of molten gold and comes out gold; a huge sparkling diamond on a cushion is presented beside it; a brush sweeps and it turns bright yellow along the stroke. Crowd gasps, cheers. |
| scene_china.py | Why yellow? In China, yellow was the emperor's color. And the best graphite was said to come from near China. So yellow meant one thing. The good stuff. | "Why yellow?": maker shrugs to camera in front of the palace. Then an imperial palace hall or courtyard (red columns, yellow roof tiles, lanterns, incense burner, stone steps), emperor on the throne in a yellow robe, attendants in other colours bow. Then a mountain graphite mine beside a snowy ridge: miner heaves out a shiny black lump, a cart is full of it. Last beat: maker holds up a yellow pencil, golden rays, "the good stuff" smug face. |
| scene_shop.py part B | It was a hit. Soon, other companies were painting their pencils yellow, too. | Same workshop, now a row of three rival makers (different shirts and hats) at benches, all frantically painting pencils yellow, paint splashing, yellow pencils piling up in crates; the maker looks in through the window, annoyed. |
| scene_office.py | One story says a company handed out a thousand pencils, half yellow and half green. People sent the green ones back, and said they were junk. But they were the exact same pencil. | 1950s office, rows of desks, typewriters, filing cabinets, ceiling fan, water cooler. Clerk hands out pencils from two big boxes, yellow and green. Workers write happily with yellow; the green ones get glared at and thrown back into the box, which piles up. Then "exact same": a yellow and a green pencil side by side, a knife-sharp slice shows the same wood and lead inside both; the clerk's jaw drops. |
| scene_class.py part B | So your pencil isn't yellow because it's better. It's yellow so you'll think it is. | Classroom again. Kid admires the yellow pencil lovingly, then the realisation: slow turn to camera, deadpan stare. Small comic button at the end (the pencil's tip snaps, or a green pencil in the jar gets a side-eye); hold a clean last frame. |

Neighbouring scenes overlap by 8 frames, so render the whole range given.

## Look (non-negotiable)
- 3D cartoon stickmen in detailed 3D sets, black drawn outlines, saturated colours, warm sun with crisp soft-edged shadows, background slightly out of focus, many props. Never flat, empty or dull.
- Mostly medium and wide shots. Never crop heads (hat included). Keep faces in the middle 80 % of the width and out of the band 62-78 % down the frame, where the captions go (feet, floor and props may be there).
- Few cuts, no fancy transitions; the camera is always gently moving (cams() eases it). A shot should last 2 s or more unless it is a punchline.
- Nothing floats, intersects, clips through, slides or pops. Hands really hold what they carry. Feet stay planted (use Walk). Things that are lifted have a cause. Objects never change state in view without a visible cause or a cut.
- Expressions change with the story; blinks are automatic. Acting is broad and funny, never gory.
- Hero of the 1800s = maker(), today's pupil = kid(), every pencil = pencil(). Do not restyle them; the hero is the same person in the workshop, Paris and China scenes. Other people: Char(...) from char3d with their own hair, hats and shirts. Period clothes, no caricatures; the emperor is dignified (gold-yellow robe, black hat), drawn with the same face as everyone else. No text except real signs. No brand names.
- Everything is original. Do not imitate any existing channel's characters or shots.

## How to work
1. bash videos/pencil/setup.sh   (once, ~2 min), then PY=/tmp/farm/env/bin/python
2. Preview: PREVIEW=1 $PY scene_<name>.py /tmp/out/pv 0,20,40 0.4   (~8 s a frame after ~30 s start; a frame list or a-b). Run up to 3 processes at once, not more (4 cores).
3. Contact sheet: python3 ../barber3d/sheet.py out.jpg <thumb width> <columns> files...   LOOK at it, be harsh, fix, repeat.
4. Before finishing: preview EVERY 3rd frame of your range at 0.3 and look at all of them, plus 6+ stills with ink (no PREVIEW) at 0.6 for line problems (hidden lines showing through, noisy hatching). Fix what you find.
5. If the texture painters run in parallel at first start, one process may log "couldn't get mapping"; run one frame alone first.
6. Only edit your own file(s). Need something shared? Put it in your own file. Do not edit common.py or ../barber3d.
7. Do not render the full-size final; that is done on a render farm. A frame must take < 90 s at full size with 3 processes running (keep the scene under ~600k polygons).
8. Commit and push to your own branch only. No pull request. No model names in commits or files.
