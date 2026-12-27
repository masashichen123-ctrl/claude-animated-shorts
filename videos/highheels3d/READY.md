# highheels3d is ready to render

N = 1299 frames (0-1298), 1080x1920, 30 fps. Sound: `full_mix.wav` (made by `python3 mix_full.py`, needs numpy and scipy; exactly 1299 frames, -14.1 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_shoe.py | 0 | 129 |
| scene_persia.py | 130 | 225 |
| scene_persia.py | 226 | 321 |
| scene_city.py | 322 | 440 |
| scene_city.py | 441 | 558 |
| scene_city.py | 559 | 721 |
| scene_garden.py | 722 | 834 |
| scene_palace.py | 835 | 953 |
| scene_palace.py | 954 | 1074 |
| scene_palace.py | 1075 | 1194 |
| scene_wedding.py | 1195 | 1280 |
| scene_shoe.py | 1281 | 1298 |

Real frames: `FASTINK=1 python scene_x.py <out_dir> <a-b> 1.0` (`SKIP=1` resumes). Every script builds everything it needs for any of its frames, so any range may be cut anywhere. Cost: 50 to 90 s a frame with three renders side by side on 4 cores, so roughly 20 to 30 s of the whole machine per frame.

## Checked
- All 1299 frames were rendered as quick previews (workbench shading, 0.3) without an error and looked at in order on contact sheets (every 2nd to 4th frame shown, not each single one).
- Neighbour differences (`barber3d/jump.py`) over all frames: only the seven cuts (130, 322, 559, 722, 835, 1195, 1281) and two planned hits (34-35 "MEN", 100-101 the horse).
- Blink test (`five3d/mcblink.py`, 12 neighbouring full-quality frames each): shoe 64-75, 104-115; persia 160-171, 218-229; city 386-397, 530-541, 640-651, 698-709; garden 726-737, 776-787; palace 896-907, 944-955, 1050-1061, 1183-1194; wedding 1204-1215, 1256-1267. No hits in 11 of the 16 runs. The other five: palace 1050-1061 had real hairlines beside windows and pillars, repaired and run again (one single hit left, not looked into); wedding 1204-1215 has hits on a chair at the horse's outline: looked at enlarged, its lines are steady; single-frame hits remain at 699, 954 and 1193, not looked into closely.
- Full-quality stills of every scene looked at (three or more each) and put side by side with popcorn3d.
- The pushed branch was cloned fresh and every scene script rendered there. Frames 74, 225, 394, 784, 1055 and 1210 came out pixel for pixel the same as here. This check also found that the tiles of the disco ball changed colour from run to run; that is fixed (74 is the proof).
- Sound measured: length, loudness and peak as above; in every word the voice is at least 5.9 dB over the effects.

## Unsure
- Nobody has watched it as a moving film with sound, or listened to the mix. The voice's highest peaks are rounded by up to 3.9 dB for a moment (1.7 % of the time) to reach -14 LUFS.
- Outline flicker was only tested on the runs listed above.
- After the preview of all frames the house, chair, window and pillar outlines in city, palace and wedding were made firmer and the pillars moved 4 to 7 cm off the wall; that was checked on stills and blink runs, not again on every frame.
- In the fast dive to the stirrup and back (about 225-232 and 279-284) the rider's head leaves the frame for a moment, on purpose; at 425-558 the nose of the first horse is outside the frame.
- At 941-954 the camera glides through the hall with nobody in it, about half a second, between the king's shoes and the guest.

## Decisions
- The king is a cartoon figure with a huge wig, crown and white shoes with red heels, not a portrait. The Persian riders are skilled and friendly; no weapon is shown; nobody is laughed at for wearing heels.
- "1600" on the house is the only written word.
- The second gentleman stands on a crate, so that all three faces can be seen.
- The film ends on the camera and pose of frame 0, so it loops.
- The tune is new (a light trot in F, D minor in Persia); horse, heel and shoe sounds are made in `mix_full.py`.
- `make_faces.py` made the only new face (`barber3d/faces/hh_star_*.png`, committed although the folder is ignored).
