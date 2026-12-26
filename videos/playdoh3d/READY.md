# playdoh3d is ready to render

N = 1083 frames (0-1082), 1080x1920, 30 fps. Sound: `full_mix.wav` (exactly 1083 frames, -14.2 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_home.py | 0 | 117 |
| scene_old.py | 118 | 240 |
| scene_old.py | 241 | 363 |
| scene_old.py | 364 | 487 |
| scene_factory.py | 488 | 544 |
| scene_class.py | 545 | 665 |
| scene_class.py | 666 | 787 |
| scene_factory.py | 788 | 889 |
| scene_home.py | 890 | 985 |
| scene_home.py | 986 | 1082 |

Use `FASTINK=1` for real frames. With three processes at once on 4 cores a frame took 30-62 s per process, so about 10-21 s of machine time each. The scenes can be cut at any frame.

## Checked
- Every frame rendered with `PREVIEW=1` at 0.3 without an error. After the last fixes all of 0-544, 736-1082 were rendered again with the final code; 545-735 differ from it only by the shape of the hats, which are not on screen there.
- Contact sheets of every scene, at least every 3rd frame, and every 2nd or every single frame around fast actions and the borders between scenes.
- Jumps between neighbouring frames measured over the whole film. The peaks are the scene changes and planned moments: push to the wallpaper 107-109, stove bang 208-212, spider 529, idea bulb 599, WILD 699, snakes 732, hats 746, big snake 767, snake at the lens 785, soap 811, colours 833-836, foot in the dough 967, shout 988.
- Any order: 38 frames rendered in a mixed order, jumping between the parts of each scene, compared with the frames rendered in order. No object was missing or left over.
- 14 full-quality stills (`FASTINK=1`, 1.0), at least three per scene. One or more per scene were put side by side with popcorn3d.
- Blinking lines: two full-quality runs of 12 frames per scene (72-83, 146-157, 300-311, 500-511, 606-617, 640-651, 846-857, 1044-1055) run through `mcblink.py`. It found real shimmer on thin window and rail outlines in the school and the factory; these outlines are thicker now and the runs 640-651 and 846-857 were rendered again. What it still names are moving things: a lump passing the table edge (650) and the colour bottles flying up (853-855).
- A fresh clone rendered 7 preview frames (all four scenes) pixel for pixel the same.
- Sound: length, loudness and peak as above; the voice is above the effects on every word, lowest 7.8 dB ("oh" at 534), and at least 10.7 dB above the music.

## Unsure
- Nobody has watched it as a moving film with sound; movement was judged from frame sheets and measurements only.
- Blinking lines were tested on 96 of the 1083 frames. The runs 72-83, 146-157, 300-310, 500-511, 606-617 and 1044-1055 were clean, but were rendered before the last small changes to wallpaper and outlines and not repeated.
- The voice peaks are rounded by up to 6.3 dB (3.3 % of the time) to reach -14 LUFS. The numbers are fine, but nobody has listened to it.
- 786 and 787 are almost the same picture (the snake fills the lens just before the scene change).

## Decisions
- Tins and tubs are our own, with flowers or a star and no words. The new name is shown as a banner with a star. No year appears.
- The dough is pale until the colours are poured in; nobody eats it.
- `mix_full.py` needs numpy and scipy (the Blender python environment has them).
