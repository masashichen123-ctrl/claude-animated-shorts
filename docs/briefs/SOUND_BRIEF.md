# Sound agent brief (template)

Give this to the agent that builds music, SFX and the final mix. It runs IN PARALLEL with the picture agent. Replace every `{{PLACEHOLDER}}`.

---

You are the sound designer for a new {{SECONDS}} s vertical cartoon short, "{{TITLE}}". Make an ORIGINAL chill music score plus synthesized SFX, and mix them under the existing narration.

## Inputs
- Project: `{{ABS PATH}}/projects/{{name}}-short`.
- `audio/` is a copy of the previous short's finished pipeline: `dsp.py`, `instruments.py`, `music.py` (the chill acoustic score), `sfx*.py` (generators + placement), `timeline.py`, `mix.py`, `check.py`, `build.sh`, `cues.md`. It has the previous story's content and paths: adapt every story-specific path, time and event.
- Narration: `voice/voice.wav` (48 kHz mono, {{VOICE SECONDS}} s). Use it unchanged: gain plus the same master limiter as the previous mix, no EQ/pitch/time change. Word timings: `voice/words.json`.
- Shot list with locked frames (30 fps): `SHOTS.md`. TOTAL = {{FRAMES}} f, so the output is exactly {{SECONDS}}.000 s = {{SAMPLES}} samples at 48 kHz (= frames / 30 * 48000), stereo.
- Events to hit to the frame: {{PASTE the frame events from SHOTS.md: flash, kicks, impacts, props, ambience changes, XF dissolve frames}}.

## Targets (the user asked for chill music that never overpowers)
- Music: laid-back, warm, sparse acoustic (fingerpicked guitar, upright bass, brushes/shaker, Rhodes or soft piano, vibes), with a light period/setting colour ({{e.g. 1860s parlour, ragtime wink, seaside ukulele, heist tiptoe}}). Original: no existing melodies. Comedy beats done softly (a soft "wah" on a punchline, a stop on an impact, a warm resolve at the end with a "ting" on the final wink).
- Level: music 16-18 LU under the voice during speech, 10-12 LU under in longer gaps; a gentle -3 dB sidechain duck from `words.json` with slow attack/release (no pumping).
- SFX: supportive. Key hits (impacts, explosions) a few dB under the voice peaks, ambience beds subtle.
- WORD MASKING RULE (learned the hard way: a "puff" on "car" turned it into "cause"): every SFX that lands on a spoken word must be >= 12 dB below the voice in the 300-5000 Hz band, darker (low-passed), or moved into the gap after the word. Explicitly check these key words: {{LIST, e.g. numbers, names, the Luckily/Unluckily words, the punchline word}}.
- Master: -14 LUFS integrated (+-0.5), true peak <= -1.0 dBTP, exact sample count.

## Outputs
- `bash audio/build.sh` rebuilds everything in one command (music + SFX + mix + master + checks).
- `public/{{name}}/mix.wav` = `voice/mix_final.wav` (final mix, replaces the placeholder).
- `audio/out/stem_voice.wav`, `stem_music.wav`, `stem_sfx.wav` (stems sum to the mix before the limiter).
- `audio/cues.md`: event table, music map, loudness report, and any SFX moved off its frame.

## Verify before you finish
- Loudness with your own meter AND `ffmpeg -i mix.wav -af ebur128=peak=true -f null -`.
- Click/discontinuity check at every placed-event boundary and music cut-off.
- Whisper (`/usr/bin/python3`, faster-whisper `small.en`, cpu, int8; feed raw float32 PCM from ffmpeg, never a file path, because of an av bug): the whole mix must transcribe like `voice.wav` alone, and 3-4 s windows around every key word must pass.
- The exact sample count.

## Rules
- The machine has 4 cores shared with a picture agent and possibly a render: keep CPU modest (use `nice`).
- Do NOT edit `src/`, `scripts/`, `SHOTS.md` or `voice/voice.wav`. No git commits.
- Final message, <= 150 words: levels (voice/music/SFX LUFS, margins), checks, weak spots, and which events you moved off the frame.
