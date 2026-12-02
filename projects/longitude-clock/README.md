# The Clock a Carpenter Built to Find the Sea — editable project

A ~76 s vertical (1080×1920, 30 fps) animated Short: flat 2D stick-figure characters inside a
3D world (three.js, rendered headless in Chromium), narrated by **Arthur** (ElevenLabs v4 via Higgsfield).

## What is where
| Path | Contents |
|---|---|
| `SCRIPT.md` | Approved narration, delivery notes, fact record (Royal Museums Greenwich) |
| `audio/voice/` | `narration_tagged_v2.txt` (text + emotion tags sent to ElevenLabs), `narration_arthur_v2.mp3` (raw take), `voice.wav` (long pauses shortened), `words.json` (hand-checked word timings) |
| `audio/music/`, `audio/sfx/` | Licensed score (ElevenLabs Music via Higgsfield) and Epidemic Sound effects (via Higgsfield) — see `audio/SOURCES.md` |
| `audio/cues.json` | Every ambience bed and sound effect, tied to words/shots. Edit + `python3 audio/mix.py` |
| `audio/mix.wav`, `audio/stems/` | Final mix (−14 LUFS, −1.5 dBTP) and voice/music/ambience/SFX stems |
| `assets/costumes`, `assets/props` | GPT Image 2 (Higgsfield) costumes, hats, wigs, papers keyed to transparent PNG; `assets/gen/` holds the original sheets |
| `assets/models/sea_clock_meshy7.glb` | Meshy 7 image-to-3D clock (from `assets/gen/clock_reference.png`) |
| `scenes/timeline.js` | **The one timeline**: shot starts tied to words, transitions. `scenes/timeline.json` is its export |
| `scenes/main.js` | Shots (one function per shot: staging, camera, labels), lights, post (DOF), captions, transitions |
| `scenes/world.js`, `props.js`, `chars.js` | Sea/ship/rooms, clocks/globe/papers, code-drawn characters (heads, faces, hands, limbs) |
| `captions/captions.srt`, `.vtt` | Captions aligned to the spoken words (also burned into the video) |
| `renders/v1/` | Final render parts and the deliverable MP4 |

## Commands (run from this folder)
```
npm install                                  # three.js 0.170.0 (Playwright + Chromium are preinstalled here)
node tools/stills.cjs renders/stills/x_ 12,30,55 0.5   # check a few frames (seconds) at half size
node tools/export_timeline.cjs               # timeline.json + captions.srt/vtt
python3 audio/mix.py                         # rebuild the sound mix from cues.json
node tools/render.cjs 1 renders/v2/part_a.mp4 0 762    # render frames [0,762) (split into parts to parallelise)
tools/assemble.sh renders/v2 renders/v2/final.mp4      # join parts + mux audio
python3 tools/qa.py renders/v2/final.mp4 renders/v2/qa  # decode-to-end, black/frozen checks, loudness, sheets
```
Python deps: numpy, scipy, Pillow, faster-whisper (word timings only). ffmpeg required.

## Changing a shot
1. Find the shot in `SHOTS` (`scenes/timeline.js`) and its function in `SHOT_FN` (`scenes/main.js`).
2. Edit staging/camera/labels there; check with `tools/stills.cjs`.
3. If you change when a shot starts, re-run `export_timeline.cjs` and `audio/mix.py` (SFX follow shots and words).
4. Re-render only the affected frame range and re-assemble.

If the narration is re-recorded: replace `voice.wav`, run `python3 tools/stt_words.py audio/voice/voice.wav audio/voice/narration_final.txt audio/voice/words.json`,
hand-check the timings, then export timeline → mix → render.
