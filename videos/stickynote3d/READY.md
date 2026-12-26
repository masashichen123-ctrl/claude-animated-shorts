# stickynote3d is ready to render

N = 1189 frames (0-1188), 1080x1920, 30 fps. Sound: `full_mix.wav` (made by `python mix_full.py`; exactly 1189 frames, -14.2 LUFS, true peak -1.1 dB).

| scene | first | last |
|---|---|---|
| scene_office.py | 0 | 143 |
| scene_lab.py | 144 | 280 |
| scene_lab.py | 281 | 412 |
| scene_corridor.py | 413 | 563 |
| scene_choir.py | 564 | 680 |
| scene_choir.py | 681 | 804 |
| scene_next.py | 805 | 917 |
| scene_next.py | 918 | 1048 |
| scene_office.py | 1049 | 1188 |

Real frames: `FASTINK=1 python scene_x.py <out_dir> <a-b> 1.0` (`SKIP=1` resumes). About 35 s a frame when one process runs alone on 4 cores.

## Checked
- All 1189 frames were rendered as quick previews (workbench shading, 0.35) without an error, and rendered again after the last change. The film was looked at on contact sheets: every 2nd to 7th frame, every frame in the fast parts (772-799, 844-868). The changed ranges were looked at again after each fix; after the last change (thicker lines only) every 16th frame and the frames around the jumps.
- Neighbour differences over the final previews: every peak is a planned hit, wipe, page turn or puff (363, 408, 419, 538, 549, 559, 716, 734, 753, 788, 799, 844, 883, 982). Last frame to first frame: a normal step, so the loop does not jump.
- Full-quality stills of every scene (at least three each), put side by side with popcorn3d.
- Blink test (`five3d/mcblink.py`) on neighbouring full-quality frames: office 124-135, 1066-1077; lab 226-237, 268-279; corridor 440-451, 486-497; choir 590-601, 768-779; next 926-937, 1020-1031.
  - No hits in office 1066, corridor 440 and both choir runs.
  - Corridor 486 and lab 226 showed thin lines that could shimmer. The lines of the window, door and rail were made thicker and tested again: corridor 486-497 fell from 7 frames with hits to 2, lab 226-233 has 3, office 126-133 has 1, next 926-933 has none. The places hit in corridor, lab and office were looked at enlarged, frame by frame: the line is there in every frame and moves with the camera; nothing goes on and off.
- The pushed branch was cloned fresh and one frame per scene script rendered there, without an error. Lab, choir and next were identical to the frames rendered here; office and corridor were only compared with stills from before the thicker lines, and look the same.
- Sound measured: length, loudness and peak as above. The voice is at least 6.4 dB over the effects (closest at "what?", 542) and about 7 dB over the music.

## Unsure
- Nobody has watched it as a moving film with sound, or listened to the mix. The voice's highest peaks are rounded by up to 5 dB for a moment (3.6 % of the time) to reach -14 LUFS.
- The blink tool still reports thin moving lines on the runs above, and flicker was only tested there, not over whole ranges.
- The quick previews do not show glows and stars properly; these were seen only in stills.
- At about 505-558 the two colleagues at the back are partly hidden behind Spencer.
- At 768-778 the thrown book covers part of a back singer's face for a moment.
- At about 1000-1040 the stack of pads is close under Art's mouth.

## Decisions
- The only word on a note is OOPS; the only other text is "1968" on the calendar. All other notes have scribbles or small pictures. No brand or company is shown.
- The weak glue is shown with a toy car hanging from a board: dreamed of in the thought bubble, then falling off.
- The years of asking around are shown by the seasons in the corridor windows.
- The film ends on the camera and pose of frame 0, so it loops.
