# Project Pigeon - soundtrack cue sheet

All sound is original and synthesized in numpy/scipy: instruments in `instruments.py` (guitar pluck, Rhodes, upright bass, brushes, shaker, soft kick, vibes, celesta, pizzicato, horn from the shared kit + a clarinet added in `music.py`), SFX in `sfx_pigeon.py` (coos, wing flaps, hatch creak, chalk, pecks + pellet pings, CRT hums, servos, ballot slips, cash + register, stamps, radar, calendar flips, tubes, the teasing 'ooh', the wink 'ting'...) with helpers from `sfx_gen.py` / `sfx_emu.py` / `sfx_bat.py` / `sfx_whale.py`; placed by `music.py` / `sfx.py` from `timeline.py` (frames from SHOTS.md), mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch, no time change). Rebuild everything + verify: `bash audio/build.sh` (about 5 min with the whisper check; mix only, 35 s: `python3 audio/mix.py --fresh`).

## Files
| file | content |
|---|---|
| `public/pigeon/mix.wav` = `voice/mix_final.wav` | final mix, 48 kHz, stereo, 24-bit, 2,832,000 samples = 59.000 s |
| `audio/out/stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain, after the master limiter's gain curve: voice + music + sfx = mix.wav |
| `audio/check.py` | verification: whisper transcription of voice.wav vs the mix (faster-whisper small.en), sample count |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.01 LUFS**, true peak **-1.30 dBTP**, LRA 1.9 LU, max momentary -9.3 LUFS, max short-term -13.1 LUFS; 0 samples at full scale
- Stems at mix gain: voice -14.0 LUFS (peak -1.0 dBFS, max momentary -9.3 LUFS), music -30.6 LUFS, sfx -38.9 LUFS (master gain +7.74 dB and the limiter gain curve, the same on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.3 dBTP): max gain reduction 7.29 dB, active (>0.1 dB) on 27.24 % of samples; inside speech: max 7.29 dB, 90th / 99th percentile 0.91 / 3.68 dB, active on 32.2 % of speech samples. This peak limiting is the only processing besides gain that reaches the narration (same approach as the emu and bat mixes): the TTS voice's true-peak-to-loudness ratio is too high to reach -14 LUFS at <= -1 dBTP with gain alone.
- Discontinuity check: 188 boundaries (start + end of every placed SFX event, every music cut / re-entry) checked on the SFX and music stems, 0 suspicious.

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.4 LUFS
  Loudness range:
    LRA:         1.9 LU
    Threshold: -34.4 LUFS
    LRA low:   -15.3 LUFS
    LRA high:  -13.5 LUFS
  True peak:
    Peak:       -1.3 dBFS
```

## Voice on top: per-section loudness
Key: words.json spans, widened by the voice's own measured activity. Music: -3 dB gentle duck under speech (attack 250 ms, release 600 ms) + +6 dB bloom in gaps >= 0.55 s; section gain set so the music sits -18.0 LU (+ per-section offset) under the voice over the spoken parts. SFX: -3 dB duck under speech (attack 30 ms, release 250 ms).
Columns: integrated LUFS per stem at mix gain; then over 400 ms windows centred on speech: median voice-music, median and 10th percentile voice-bed (bed = music + sfx); bloom = median music level in the gaps minus in speech (LU).

| section | time s | voice | music | sfx | voice-music (speech, med) | voice-bed med | voice-bed p10 | bloom |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-5.53 | -14.2 | -31.7 | -39.6 | 16.9 | 16.7 | 13.8 | 1.0 |
| board | 5.53-9.50 | -14.4 | -30.9 | -39.3 | 16.2 | 16.1 | 13.3 | 0.1 |
| box | 9.50-12.07 | -13.4 | -31.1 | -41.8 | 17.4 | 17.1 | 15.6 | -2.7 |
| nose | 12.07-16.77 | -14.0 | -31.0 | -37.3 | 16.8 | 16.3 | 12.9 | 0.0 |
| screens | 16.77-21.83 | -13.2 | -30.6 | -44.4 | 17.9 | 17.7 | 13.8 | 0.1 |
| rule | 21.83-26.77 | -13.6 | -30.4 | -38.2 | 17.3 | 16.9 | 11.5 | 1.9 |
| vote | 26.77-28.53 | -12.5 | -32.6 | -41.1 | 20.0 | 19.6 | 17.6 | -1.2 |
| cash | 28.53-31.43 | -14.4 | -32.1 | -43.3 | 17.7 | 17.6 | 15.5 | 0.5 |
| loft | 31.43-33.35 | -14.9 | -30.8 | -42.6 | 16.1 | 16.0 | 12.7 | -2.1 |
| stop | 33.35-35.50 | -15.1 | -39.0 | -38.4 | 54.0 | 26.9 | 18.2 | 35.4 |
| radar | 35.50-39.47 | -14.0 | -31.4 | -42.7 | 18.3 | 18.0 | 13.9 | 1.0 |
| navy | 39.47-45.20 | -14.0 | -31.1 | -38.7 | 17.6 | 17.1 | 13.4 | 2.7 |
| orcon | 45.20-49.37 | -14.5 | -30.4 | -42.3 | 15.4 | 15.4 | 10.8 | 2.7 |
| elec | 49.37-52.33 | -14.7 | -30.9 | -43.5 | 16.9 | 16.8 | 12.7 | 5.3 |
| office | 52.33-54.97 | -13.4 | -31.3 | -51.6 | 18.7 | 18.6 | 15.8 | 5.6 |
| ledge | 54.97-59.00 | -14.1 | -27.8 | -32.1 | 17.0 | 17.0 | 13.9 | 5.7 |

Music under the voice: median over the sections' speech windows **17.3 LU**; in the longer gaps (>= 0.55 s) the music's median momentary level is **9.8 LU** under the voice's integrated loudness.

Applied section gains (dB): hook -18.6, board -19.2, box -19.6, nose -19.4, screens -19.6, rule -18.3, vote -21.5, cash -21.3, loft -19.9, stop -19.9, radar -18.6, navy -18.8, orcon -16.7, elec -18.0, office -20.4, ledge -18.8. Music rides: 27.96-28.16 s -5.0 dB, 38.84-39.06 s -5.0 dB SFX rides: 27.96-28.16 s -5.0 dB, 38.84-39.06 s -5.0 dB (60 ms ramps).

Narration gaps (measured on voice.wav), where the louder hits and the music blooms go: 1.49-1.86, 5.41-6.04, 7.82-8.08, 9.17-9.47, 11.66-12.06, 13.03-13.30, 16.41-16.76, 18.28-18.56, 19.87-20.14, 21.38-21.82, 24.56-24.88, 26.41-26.76, 28.10-28.50, 31.00-31.40, 32.46-32.79, 35.27-35.54, 36.60-36.93, 39.21-39.48, 40.97-41.14, 42.11-42.44, 45.12-45.47, 46.34-46.84, 48.88-49.14, 51.95-52.32, 55.24-55.52.

## Music map (chill 1940s-lab score: laid-back acoustic bed, 88 bpm, swung eighths, F major / D minor)
Fingerpicked nylon guitar, warm Rhodes, round upright bass, brushes + shaker + soft kick (no snare, no crashes, no rolls), vibes + celesta sparkles; lab / espionage-comedy colour: muted tiptoe pizzicato, a soft clarinet 'coo' motif (A4 A4 C5 . A4 F4 G4, only inside narration gaps) and a gentle 'very serious' low horn on the Orcon / Navy beats. Loops: lab Fmaj7 Dm9 Bbmaj7 C9sus, spy Dm9 Gm7 Am7 D7, bright Bbmaj7 C9sus Am7 Dm9; resolve on Fmaj9 at the wink. All composed here (no existing melodies).

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | HOOK: fingerpicked guitar + Rhodes + soft bass + muted tiptoe pizzicato chops (Dm9 - Gm7), no drums |
| 4.17 | 125 | PIGEONS PEEK @125 / 139 / 154: three tiny celesta notes (D F A), one per pigeon, left to right |
| 5.53 | 166 | FLASH @166: a soft reversed-vibes shimmer swells into the frame; the band stops on it |
| 5.88 | 176 | BOARD: the groove creeps in after the flash - guitar, bass, Rhodes, brushes, shaker, tiptoe pizz (Fmaj7 - Dm9) |
| 9.16 | 275 | clarinet 'coo-coo-COO' (A A C) in the gap after 'simple.' (9.14-9.54) |
| 9.50 | 285 | TRAINING BOX: full groove with kick (Bbmaj7 - C9sus); three tiny vibes plinks follow the pellets @309 / 324 / 336 (C E G) |
| 13.53 | 406 | SCREENS GLOW @406 / 416 / 426: three vibes notes rising G C E, left to right |
| 14.60 | 438 | PIGEONS HOP IN @438 / 454 / 470: three little pizz steps (F A C) |
| 16.77 | 503 | SCREENS: the groove brightens (Bbmaj7 C9sus Am7 Dm9) |
| 20.00 | 600 | CUT TO THE SKY @600: a little vibes lift (A C E G A) |
| 20.23 | 607 | MISSILE STEERS @607-632: a celesta arpeggio banks upward (D F A C) |
| 21.83 | 655 | MISTAKES: the cooler spy loop (Dm9 Gm7 Am7 D7), tiptoe pizz, no kick |
| 23.00 | 690 | FACE-PALM @690: a soft clarinet 'wah-wah' (G E) + a low pizz plunk in the gap after 'mistakes,' |
| 24.93 | 748 | AYE @748 / 756 / 782: three tiny celesta notes (C E A), the third joins after the head tilt |
| 27.27 | 818 | VOTE @818 / 826 / 836: three pizz notes swerving left-right-left (F A C; the third waits for the end of 'vote.' @843), a celesta blip on the green light @844 |
| 28.53 | 856 | FUNDING: sunny full groove (Fmaj7 - Bbmaj7) |
| 31.13 | 934 | CHA-CHING @934: a happy vibes run (A C E A) in the gap after 'start.' |
| 31.43 | 943 | LOFT: warm golden groove (Bbmaj7 - C9sus), the pigeons flutter @959-984 |
| 33.35 | 1000 | CANCEL STAMP @1002: the band stops dead (50 ms fade), silent through 'canceled in 1944.' |
| 34.88 | 1046 | a falling clarinet 'wah-wah-wah' (C A F) + a low pizz in the gap after '1944.' (34.82-35.54) |
| 35.50 | 1065 | RADAR ROOM: sparse and cool - guitar, bass, Rhodes, shaker, tiptoe pizz (Dm9 - Gm7), no drums |
| 39.07 | 1172 | SALUTE @1172: a stiff little pizz run (F A C F) in the gap after 'birds.' |
| 39.47 | 1184 | NAVY (XF @1184): sober, warm groove (Dm9 Gm7 Bbmaj7 Am7), brushes, no kick |
| 42.87 | 1286 | NEW NAME @1286: a gentle, very serious low horn (A3) |
| 44.57 | 1337 | EMBLEM STAMP @1337: the low horn settles on D3 (with the low stamp thud and a held bass D) |
| 45.28 | 1358 | PROJECT ORCON: one short 'very serious' horn note (D3) in the gap before 'Orcon.' |
| 46.30 | 1389 | ORCON: the groove returns light (Dm9 - Gm7); the calendar flips @1408-1429 with a vibes run climbing F-pentatonic |
| 49.12 | 1474 | ELECTRONICS @1481: steady vibes pulse (tubes warming) over Rhodes + bass (Bbmaj7 - Gm7) |
| 51.84 | 1555 | GOODBYE @1557: a three-note clarinet 'bye-bye' (C A F) in the gap after 'reliable.' |
| 52.33 | 1570 | MODERN OFFICE (XF @1570): bright, full groove with kick (Bbmaj7 C9sus Am7 Dm9) as the teasing starts |
| 54.97 | 1649 | THE LEDGE: warm, brushes + shaker, no kick (Dm9 Bbmaj7 Gm7 C9sus) |
| 56.27 | 1688 | PUFF @1688-1730: pizz steps climbing F A C F A as the pigeon swells |
| 57.95 | 1738 | clarinet 'coo-coo-COO' (A A C) in the gap after 'missile.' (57.82-58.3) |
| 58.33 | 1750 | WINK @1750: warm resolve on Fmaj9 (rolled guitar, Rhodes, low F) with a celesta 'ting' (G - C), under the SFX bell |

## SFX events
naive = the event's level vs the voice stem (max momentary, LU); applied = naive - 8 dB + offsets; beds are integrated loudness. 'mix LUFS' = the event's max momentary at mix gain, before the -3 dB speech duck (compare: voice max momentary -9.3 LUFS, integrated -14.0 LUFS). Frames not pinned in SHOTS.md, chosen here (mostly inside measured gaps): cha-ching 934, face-palm slap 690, salute 1172, plus the gap taps, flips and coos listed below.

## Events moved off their SHOTS.md frame (or added in a gap)
Everything else sits on its frame. Moves are made only where an event would sit under a word (rule: >= 12 dB under the voice in 300-5000 Hz, or dark, or in the gap).

| event | SHOTS.md frame | placed | why |
|---|---|---|---|
| cash-register 'cha-ching' | @866-890 (under 'twenty-five thousand') | @934 (31.13 s) | the bright bell would sit on '$25,000'; it lands in the gap after 'start.' (31.00-31.44) as Skinner clutches the cash; the cash slide stays @866 and a very high coin sparkle stays @890 |
| chalk tap on the name | @222 ('Skinner') | dropped; a tap @236 (7.87 s) | the tap is in the gap after 'Skinner,' (7.66-8.12); chalk strokes @184 and @250 stay on their frames, very quiet and dark |
| chalk writing the rule | @728 ('rule.') | @735 + a tap @745 | the strokes move into the gap after 'rule.' (24.48-24.92) |
| green-light blip | @818-836 (ballot slips) | @844 (28.13 s) | just after 'vote.' ends (28.10); the three slips stay on @818 / 826 / 836 (the last one's wooden 'tk' leads in early so it does not mask the final 't' of 'vote') |
| ooh from the smug coworker | @1604-1627 (under 'calls you a bird-brain') | a faint far one @1604, the full 'ooooh' @1639 (54.63 s) | a vocal vowel would mask 'bird-brain'; the full one lands in the gap after 'bird-brain,' (54.56-54.98) |
| salute | after the radar pings | @1172 (39.07 s) | gap after 'birds.' (38.98-39.48) |
| Skinner's face-palm slap | (not pinned) | @690 (23.0 s) | gap after 'mistakes,' (22.98-23.26) |
| emblem stamp thud | @1286-1337 | ink-pad squish @1286, the thud @1337 (44.57 s) | the stamp lands as the low horn settles; a dark thud under the start of 'acronym.' |
| music rides | - | -5 dB on the music and the SFX at 27.96-28.16 and 38.84-39.06 | keeps the soft final 't' of 'vote.' and 's' of 'birds.' clear of the bed |

## Speech-band masking check (key words)
For every word of words.json (window = word start .. end + 0.10 s): voice level minus SFX / music / bed (music + sfx) level, both band-passed 300-5000 Hz (the consonant / formant band), at mix gain after duck and limiter. 'worst 50 ms' = the smallest voice-minus-SFX margin over 50 ms frames inside the word. Rule from the bat short: SFX >= 12 dB under the voice in this band on every word (low sub content below 300 Hz is allowed, it does not mask consonants).

| word | time s | voice-SFX dB | worst 50 ms | voice-music dB | voice-bed dB |
|---|---|---|---|---|---|
| psychologist | 3.10-3.72 | 51.2 | 41.6 | 20.8 | 20.8 |
| pigeons | 4.18-4.58 | 19.6 | 11.4 | 16.1 | 14.6 |
| missile | 5.14-5.34 | 21.8 | 19.5 | 10.6 | 10.3 |
| psychologist | 6.12-6.62 | 36.7 | 25.0 | 22.6 | 22.4 |
| Skinner | 7.40-7.66 | 47.9 | 40.4 | 19.8 | 19.8 |
| pigeons | 9.60-10.10 | 51.0 | 43.6 | 18.6 | 18.6 |
| target | 11.30-11.64 | 29.3 | 23.8 | 20.2 | 19.7 |
| missile | 12.70-12.96 | 47.2 | 36.2 | 15.1 | 15.1 |
| three | 13.54-13.86 | 28.2 | 15.6 | 16.8 | 16.6 |
| target | 19.50-19.82 | 45.7 | 37.5 | 19.9 | 19.9 |
| missile | 20.24-20.48 | 27.1 | 22.1 | 20.5 | 19.6 |
| pigeons | 21.96-22.30 | 51.0 | 43.4 | 18.5 | 18.4 |
| Skinner | 23.48-23.72 | 54.1 | 47.3 | 26.3 | 26.3 |
| three | 25.16-25.42 | 20.1 | 8.0 | 13.1 | 12.3 |
| birds | 25.42-25.68 | 33.1 | 16.5 | 21.5 | 21.2 |
| agree | 26.06-26.34 | 21.8 | 9.8 | 14.6 | 13.9 |
| missile | 26.88-27.12 | 52.1 | 43.8 | 21.5 | 21.5 |
| vote | 27.88-28.10 | 25.1 | 27.0 | 23.1 | 21.1 |
| $25 | 29.14-29.68 | 28.2 | 14.1 | 16.7 | 16.4 |
| Luckily | 31.44-31.62 | 32.9 | 26.5 | 18.3 | 18.1 |
| pigeons | 31.98-32.40 | 27.7 | 15.2 | 17.1 | 16.8 |
| canceled | 33.40-33.78 | 29.1 | 14.4 | 46.6 | 29.0 |
| Unluckily | 35.54-35.98 | 41.8 | 36.1 | 15.8 | 15.8 |
| Skinner | 36.20-36.44 | 48.4 | 41.1 | 20.2 | 20.2 |
| trusted | 37.38-37.84 | 23.7 | 15.5 | 20.8 | 19.0 |
| radar | 37.84-38.26 | 24.4 | 14.0 | 19.9 | 18.6 |
| birds | 38.76-38.98 | 32.8 | 43.2 | 24.5 | 23.9 |
| Orcon | 45.82-46.24 | 33.7 | 21.1 | 27.5 | 26.7 |
| electronic | 49.36-49.84 | 32.7 | 25.3 | 19.9 | 19.7 |
| reliable | 51.30-51.76 | 43.8 | 36.9 | 19.3 | 19.3 |
| bird | 54.06-54.22 | 43.7 | 42.5 | 23.7 | 23.7 |
| -brain | 54.22-54.56 | 49.4 | 41.9 | 20.4 | 20.4 |
| trusted | 56.68-57.10 | 33.3 | 21.7 | 19.2 | 19.1 |
| missile | 57.66-57.82 | 40.8 | 33.3 | 14.1 | 14.1 |

All 169 words: minimum voice-SFX margin 13.0 dB ('simple' @ 8.82 s); minimum voice-bed margin 9.7 dB ('simple' @ 8.82 s). No word has the SFX within 12 dB.

| # | time s | frame | cue | what | naive | applied | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0 | amb_lab_hook (bed) | 1940s lab, warm room tone + mains hum + a faint wall clock (shot 1) | -41 | -41.0 | -55.0 | +0.00 |
| 2 | 4.033 | 121 | hatch_creak | @121 the nose-cone hatch swings open: a metallic hinge creak + latch (dark, quiet under 'put pigeons') | -15 | -23.0 | -37.0 | -0.10 |
| 3 | 4.127 | 125 | pigeon_flap | @125 ...and a tiny wing flap | -20 | -28.0 | -42.0 | -0.35 |
| 4 | 4.167 | 125 | pigeon_coo | @125 pigeon 1 peeks out of the hatch: a soft coo (quiet, dark) | -17 | -25.0 | -39.0 | -0.35 |
| 5 | 4.593 | 139 | pigeon_flap | @139 ...and a tiny wing flap | -20 | -28.0 | -42.0 | +0.00 |
| 6 | 4.633 | 139 | pigeon_coo | @139 pigeon 2 peeks out of the hatch: a soft coo (quiet, dark) | -17 | -25.0 | -39.0 | +0.00 |
| 7 | 5.093 | 154 | pigeon_flap | @154 ...and a tiny wing flap | -20 | -28.0 | -42.0 | +0.35 |
| 8 | 5.133 | 154 | pigeon_coo | @154 pigeon 3 peeks out of the hatch: a soft coo (quiet, dark) | -21 | -29.0 | -43.0 | +0.35 |
| 9 | 5.520 | 166 | amb_lab_board (bed) | the lab at the chalkboard (shot 2) | -41 | -41.0 | -55.0 | +0.00 |
| 10 | 5.533 | 166 | flash_plink | @166 on the flash: a glassy 'plink' of the idea light + a soft poof | -9 | -17.0 | -31.0 | +0.10 |
| 11 | 5.533 | 166 | flash_swell | reverse air swell into the white FLASH @166 (peaks on the frame, in the gap) | -10 | -18.0 | -32.0 | +0.00 |
| 12 | 6.133 | 184 | chalk_scribble | @184 Skinner chalks the plan on the board: soft gritty strokes (dark, under 'psychologist was B') | -21 | -29.0 | -43.0 | -0.20 |
| 13 | 6.933 | 208 | chalk_tap | @208 chalk taps the board (1/3) | -23 | -31.0 | -45.0 | -0.10 |
| 14 | 7.867 | 236 | chalk_tap | @236 chalk taps the board (2/3) | -12 | -20.0 | -34.0 | -0.10 |
| 15 | 8.333 | 250 | chalk_pictogram | @250-265 the pictogram plan (pigeon, arrow, missile, bullseye): strokes | -22 | -30.0 | -44.0 | -0.15 |
| 16 | 8.833 | 265 | chalk_tap | @265 the last chalk taps (bullseye / the beam, the 2nd in the gap after 'simple.') | -22 | -30.0 | -44.0 | -0.10 |
| 17 | 9.200 | 276 | chalk_tap | @276 the last chalk taps (bullseye / the beam, the 2nd in the gap after 'simple.') | -11 | -19.0 | -33.0 | -0.10 |
| 18 | 9.520 | 286 | amb_lab_box (bed) | the lab bench, the training box (shot 3) | -41 | -41.0 | -55.0 | +0.00 |
| 19 | 10.300 | 309 | peck_tap | @309 the pigeon pecks the lit screen: a tiny glassy 'tk' | -22 | -30.0 | -44.0 | -0.30 |
| 20 | 10.420 | 312 | pellet_ping | @312 a food pellet drops into the steel tray: 'ping' | -20 | -28.0 | -42.0 | +0.25 |
| 21 | 10.520 | 316 | gobble | the pigeon gobbles pellet 1 | -26 | -34.0 | -48.0 | -0.20 |
| 22 | 10.800 | 324 | peck_tap | @324 the pigeon pecks the lit screen: a tiny glassy 'tk' | -22 | -30.0 | -44.0 | -0.30 |
| 23 | 10.820 | 324 | pellet_ping | @324 a food pellet drops into the steel tray: 'ping' | -20 | -28.0 | -42.0 | +0.25 |
| 24 | 11.020 | 331 | gobble | the pigeon gobbles pellet 2 | -26 | -34.0 | -48.0 | -0.20 |
| 25 | 11.200 | 336 | peck_tap | @336 the pigeon pecks the lit screen: a tiny glassy 'tk' | -22 | -30.0 | -44.0 | -0.30 |
| 26 | 11.220 | 336 | pellet_ping | @336 a food pellet drops into the steel tray: 'ping' | -20 | -28.0 | -42.0 | +0.25 |
| 27 | 11.700 | 351 | gobble | the last pellet gobbled (gap after 'target.') | -15 | -23.0 | -37.0 | -0.20 |
| 28 | 12.020 | 361 | amb_nose (bed) | inside the nose cone: close room tone (shot 4) | -41 | -41.0 | -55.0 | +0.00 |
| 29 | 13.400 | 402 | amb_crt_hum (bed) | three CRT screens glowing: a soft mains hum that swells in from @406 (shots 4-5) | -43 | -43.0 | -57.0 | +0.00 |
| 30 | 13.533 | 406 | crt_on | @406 CRT screen 1 glows on: a soft low thunk + a rising hum | -13 | -21.0 | -35.0 | -0.40 |
| 31 | 13.867 | 416 | crt_on | @416 CRT screen 2 glows on: a soft low thunk + a rising hum | -13 | -21.0 | -35.0 | +0.00 |
| 32 | 14.200 | 426 | crt_on | @426 CRT screen 3 glows on: a soft low thunk + a rising hum | -13 | -21.0 | -35.0 | +0.40 |
| 33 | 14.600 | 438 | hop_in | @438 pigeon 1 hops into its seat: feathery flutter + little harness clicks (dark) | -17 | -25.0 | -39.0 | -0.45 |
| 34 | 15.133 | 454 | hop_in | @454 pigeon 2 hops into its seat: feathery flutter + little harness clicks (dark) | -17 | -25.0 | -39.0 | +0.00 |
| 35 | 15.667 | 470 | hop_in | @470 pigeon 3 hops into its seat: feathery flutter + little harness clicks (dark) | -17 | -25.0 | -39.0 | +0.45 |
| 36 | 16.720 | 502 | amb_screen_pov (bed) | close on a screen: a quiet room, the scrolling landscape (shot 5) | -45 | -45.0 | -59.0 | +0.00 |
| 37 | 19.033 | 571 | peck_ding | @571 a pigeon pecks the target: a small 'ding' (G6) | -19 | -27.0 | -41.0 | +0.10 |
| 38 | 19.900 | 600 | sky_whoosh | @600 the cut to the bright sky: a gentle whoosh of air | -16 | -24.0 | -38.0 | +0.10 |
| 39 | 19.950 | 598 | amb_sky (bed) | a bright sky: a gentle high-altitude breeze (shot 5 sky, @600) | -40 | -40.0 | -54.0 | +0.00 |
| 40 | 20.233 | 607 | servo_steer | @607-632 a soft servo whirr as the missile banks toward the target (pitch rises, then eases) | -22 | -30.0 | -44.0 | +0.15 |
| 41 | 21.720 | 652 | amb_lab_rule (bed) | the lab: mistakes and the rule (shot 6) | -41 | -41.0 | -55.0 | +0.00 |
| 42 | 22.533 | 676 | cloud_peck | @676 a pigeon pecks a cloud: a silly little 'pff-tk' | -18 | -26.0 | -40.0 | -0.30 |
| 43 | 22.800 | 684 | worm_peck | @684 another pecks a worm: 'tk-tk' + a squeaky slurp | -18 | -26.0 | -40.0 | +0.30 |
| 44 | 23.000 | 690 | face_palm | @690 Skinner face-palms: a soft dark slap (gap after 'mistakes,') | -9 | -17.0 | -31.0 | +0.00 |
| 45 | 24.500 | 735 | chalk_scribble | @735 (moved from @728, which is under 'rule.') Skinner writes the rule on the board (2 of 3 checkmarks): chalk strokes in the gap after 'rule.' | -17 | -25.0 | -39.0 | -0.20 |
| 46 | 24.833 | 745 | chalk_tap | the chalk taps the last checkmark (gap after 'rule.') | -12 | -20.0 | -34.0 | -0.10 |
| 47 | 24.933 | 748 | wing_aye | @748 pigeon 1 raises a wing 'aye': a quick flap (dark) | -17 | -25.0 | -39.0 | -0.45 |
| 48 | 25.200 | 756 | wing_aye | @756 pigeon 2 raises a wing 'aye': a quick flap (dark) | -17 | -25.0 | -39.0 | +0.00 |
| 49 | 25.667 | 770 | head_tilt | @770 the third pigeon tilts its head: a tiny feather rustle | -20 | -28.0 | -42.0 | +0.45 |
| 50 | 26.067 | 782 | wing_aye | @782 the third shrugs and joins: a wing flap 'aye' | -20 | -28.0 | -42.0 | +0.45 |
| 51 | 26.720 | 802 | amb_lab_vote (bed) | the lab bench, the ballot box (shot 7) | -41 | -41.0 | -55.0 | +0.00 |
| 52 | 27.267 | 818 | ballot_slip | @818 a pigeon drops a ballot slip into the box: paper flutter + a wooden 'tk' (1/3) | -21 | -29.0 | -43.0 | -0.40 |
| 53 | 27.317 | 818 | servo_swerve | @818-850 the toy missile swerves left and right in time with the votes: servo whirr | -21 | -29.0 | -43.0 | +0.20 |
| 54 | 27.533 | 826 | ballot_slip | @826 a pigeon drops a ballot slip into the box: paper flutter + a wooden 'tk' (2/3) | -21 | -29.0 | -43.0 | +0.00 |
| 55 | 27.867 | 836 | ballot_slip | @836 a pigeon drops a ballot slip into the box: paper flutter + a wooden 'tk' (3/3) | -21 | -29.0 | -43.0 | +0.40 |
| 56 | 28.133 | 844 | green_blip | @844 the green light blips (gap after 'vote.') | -14 | -22.0 | -36.0 | +0.30 |
| 57 | 28.500 | 855 | amb_office (bed) | a funding office: still room tone, a desk clock (shot 8) | -41 | -41.0 | -55.0 | +0.00 |
| 58 | 28.867 | 866 | cash_slide | @866 a thick wad of cash and a cheque slid across the desk (soft, dark) | -17 | -25.0 | -39.0 | -0.20 |
| 59 | 29.667 | 890 | coin_sparkle | @890 gold coin sparkle (very high, above the speech band) | -20 | -28.0 | -42.0 | +0.30 |
| 60 | 31.133 | 934 | cha_ching | @934 the cash-register 'cha-ching' (moved from @890, under 'twenty-five thousand', into the gap after 'start.', 31.13 s) | -11 | -19.0 | -33.0 | +0.10 |
| 61 | 31.400 | 942 | amb_loft (bed) | a cosy pigeon loft at golden hour: warm tone, a breeze, far soft coos (shot 9) | -39 | -39.0 | -53.0 | +0.00 |
| 62 | 31.967 | 959 | loft_flutter | @959-984 the three pigeons flutter in happy circles: soft wingbeats panning + a coo (dark) | -17 | -25.0 | -39.0 | +0.00 |
| 63 | 33.120 | 994 | amb_blueprint (bed) | the lab after the stamp: a hush (shot 9b) | -43 | -43.0 | -57.0 | +0.00 |
| 64 | 33.400 | 1002 | cancel_stamp | @1002 the red CANCEL stamp slams down on the blueprint: a dark low thud | -8 | -16.0 | -30.0 | +0.00 |
| 65 | 34.033 | 1021 | page_flip | @1021 a calendar page flips (dark, under '1944') | -17 | -25.0 | -39.0 | +0.20 |
| 66 | 34.933 | 1048 | page_flip2 | @1048 the page settles: a second flip (gap after '1944.') | -14 | -22.0 | -36.0 | +0.20 |
| 67 | 35.500 | 1065 | amb_radar_room (bed) | a dim army radar room: a low motor hum + the slow rotating sweep (shot 10) | -39 | -39.0 | -53.0 | +0.00 |
| 68 | 37.033 | 1111 | radar_ping | @1111 the radar sweep pings (1/3, soft, under 'military trusted radar') | -20 | -28.0 | -42.0 | +0.10 |
| 69 | 37.433 | 1123 | radar_ping | @1123 the radar sweep pings (2/3, soft, under 'military trusted radar') | -20 | -28.0 | -42.0 | +0.10 |
| 70 | 37.833 | 1135 | radar_ping | @1135 the radar sweep pings (3/3, soft, under 'military trusted radar') | -20 | -28.0 | -42.0 | +0.10 |
| 71 | 39.067 | 1172 | salute | @1172 the officer salutes the radar like a hero: heel clicks + a hand swish (gap after 'birds.') | -17 | -25.0 | -39.0 | -0.20 |
| 72 | 39.267 | 1184 | xf_air | soft air swell through the dissolve @1184 | -19 | -27.0 | -41.0 | +0.00 |
| 73 | 39.450 | 1184 | amb_navy (bed) | 1948 Navy office: quiet room tone, a wall clock (shot 11) | -41 | -41.0 | -55.0 | +0.00 |
| 74 | 41.233 | 1237 | folder_open | @1237 the Navy officer opens a thick folder with an eagle crest (dark) | -15 | -23.0 | -37.0 | +0.00 |
| 75 | 42.867 | 1286 | ink_pad | @1286 the stamp meets the ink pad: a soft squish | -22 | -30.0 | -44.0 | +0.10 |
| 76 | 44.567 | 1337 | emblem_stamp | @1337 the solemn eagle emblem stamped: a firm, low thud (with the low horn in the score) | -9 | -17.0 | -31.0 | +0.00 |
| 77 | 45.800 | 1374 | amb_orcon (bed) | the project drawer and the calendar (shot 12a) | -43 | -43.0 | -57.0 | +0.00 |
| 78 | 45.833 | 1375 | drawer_close | @1375 the project folder goes in the drawer and it is pushed shut (the thump lands on the frame, the roll leads in) | -12 | -20.0 | -34.0 | +0.00 |
| 79 | 46.933 | 1408 | year_ticks | @1408-1429 the calendar flips through the years: a run of clacks (dark) | -20 | -28.0 | -42.0 | +0.15 |
| 80 | 49.000 | 1470 | amb_tubes (bed) | 1950s electronics lab: transformer hum, tubes warming up (shot 12b) | -37 | -37.0 | -50.9 | +0.00 |
| 81 | 49.367 | 1495 | beep | @1495 the little box beeps | -20 | -28.0 | -42.0 | +0.30 |
| 82 | 49.900 | 1497 | servo_toy | @1495-1539 the toy missile steers perfectly by itself: a smooth servo whirr | -22 | -30.0 | -44.0 | +0.00 |
| 83 | 50.633 | 1519 | pigeon_sigh | @1519 the pigeon sighs (soft, dark) | -19 | -27.0 | -41.0 | -0.30 |
| 84 | 50.833 | 1525 | hook_clink | @1525 the tiny harness goes onto its hook: a soft 'tink' + a little swing | -20 | -28.0 | -42.0 | -0.30 |
| 85 | 51.900 | 1557 | pigeon_wave | @1557 the pigeon waves goodbye: a small flap and a coo (gap after 'reliable.') | -14 | -22.0 | -36.0 | -0.30 |
| 86 | 52.133 | 1570 | xf_air | soft air swell through the dissolve @1570 | -19 | -27.0 | -41.0 | +0.00 |
| 87 | 52.300 | 1569 | amb_modern_office (bed) | a modern office: air handling + a faint fluorescent hum + far keyboards (shot 13a) | -39 | -39.0 | -53.0 | +0.00 |
| 88 | 53.467 | 1604 | ooh_faint | @1604 the smug coworker teases: a faint far 'ooh' (very quiet under 'calls you a bird') | -28 | -36.0 | -50.0 | +0.30 |
| 89 | 54.633 | 1639 | ooh_main | @1639 ...and the full teasing 'ooooh' in the gap after 'bird-brain,' | -15 | -23.0 | -37.0 | +0.30 |
| 90 | 54.900 | 1647 | amb_ledge (bed) | the window ledge, high above the street: a breeze, far traffic, a tiny bird (shot 13b) | -39 | -39.0 | -53.0 | +0.00 |
| 91 | 56.267 | 1688 | chest_puff | @1688-1730 the proud pigeon puffs out its chest: air + feathers (dark, quiet) | -23 | -31.0 | -45.0 | +0.20 |
| 92 | 58.333 | 1750 | wink_ting | @1750 the pigeon WINKS: a small, very high 'ting' (E8 over a soft E7: above the speech band; the 7th of the final Fmaj9) | -6 | -14.0 | -28.0 | +0.30 |
| 93 | 58.460 | 1754 | pigeon_happy | a happy little coo after the wink | -17 | -25.0 | -39.0 | +0.30 |

## Verification
- Mix stream: `stream|sample_rate=48000|channels=2|bits_per_sample=24|duration_ts=2832000`
- exact length 2,832,000 samples, stereo: OK; voice/mix_final.wav identical to public/pigeon/mix.wav: OK
- whisper small.en (int8, cpu) on voice.wav: "In 1943, the United States paid a psychologist to put pigeons inside a missile. The psychologist was B. F. Skinner, and his plan was simple, teach pigeons to peck at a picture of the target. In the nose of the missile, he put three tiny screens and one pigeon in front of each. Each screen showed the ground ahead. When a pigeon pecked the target, the missile steered toward it. But pigeons make mistakes, so Skinner added a rule. Two of three birds had to agree. The missile was steered by a vote. The project got $25 ,000 to start. Luckily for the pigeons, the project was cancelled in 1944. Unluckily for Skinner, the military trusted radar more than birds. But in 1948, the Navy tried again, with a new name and a very serious -sounding acronym. Project Orkin. It lasted until 1953, when electronic guidance finally proved reliable. So the next time someone calls you a bird -brain, remember, The United States almost trusted one with a missile."
- whisper small.en on the mix: "In 1943, the United States paid a psychologist to put pigeons inside a missile. The psychologist was B. F. Skinner, and his plan was simple. Teach pigeons to peck at a picture of the target. In the nose of the missile, he put three tiny screens and one pigeon in front of each. Each screen showed the ground ahead. When a pigeon pecked the target, the missile steered toward it. But pigeons make mistakes, so Skinner added a rule. Two of three birds had to agree. The missile was steered by a vote. The project got $25 ,000 to start. Luckily for the pigeons, the project was cancelled in 1944. Unluckily for Skinner, the military trusted radar more than birds. But in 1948, the Navy tried again, with a new name and a very serious sounding acronym. Project Orkin. It lasted until 1953, when electronic guidance finally proved reliable. So the next time someone calls you a bird brain, remember, The United States almost trusted one with a missile."
- word-level diff voice.wav -> mix: IDENTICAL
- word-level diff voice.wav -> voice stem alone (same voice, +master gain and limiter, no music / SFX): IDENTICAL
- word-level diff voice stem alone -> mix (what the music + SFX change): IDENTICAL
- SCRIPT.md words not literally in the voice-only transcript (whisper writes numbers as digits): ['out', 'twenty', 'five', 'thousand', 'dollars', 'orcon']
- SCRIPT.md words not literally in the mix transcript: ['out', 'twenty', 'five', 'thousand', 'dollars', 'orcon']
- 'pigeons': voice-only probs [1.0, 1.0, 1.0, 0.98], mix probs [1.0, 1.0, 1.0, 0.98]
- 'psychologist': voice-only probs [0.99, 0.99], mix probs [0.98, 0.99]
- 'skinner': voice-only probs [1.0, 1.0, 0.99], mix probs [1.0, 1.0, 0.99]
- 'target': voice-only probs [1.0, 1.0], mix probs [1.0, 1.0]
- 'three': voice-only probs [0.97, 0.98], mix probs [0.94, 0.98]
- 'agree': voice-only probs [0.54], mix probs [1.0]
- 'vote': voice-only probs [0.99], mix probs [0.63]
- 'luckily': voice-only probs [0.97], mix probs [0.94]
- 'canceled': voice-only probs [], mix probs []
- 'unluckily': voice-only probs [0.96], mix probs [0.94]
- 'radar': voice-only probs [0.79], mix probs [0.83]
- 'birds': voice-only probs [1.0, 0.85], mix probs [1.0, 0.85]
- 'orcon': voice-only probs [], mix probs []
- 'electronic': voice-only probs [0.99], mix probs [0.98]
- 'reliable': voice-only probs [1.0], mix probs [1.0]
- 'brain': voice-only probs [0.77], mix probs [0.65]
- 'trusted': voice-only probs [1.0, 1.0], mix probs [1.0, 1.0]
- 'missile': voice-only probs [0.99, 0.99, 0.94, 0.99, 0.99], mix probs [0.99, 0.99, 0.92, 0.8, 0.99]
- 'peck': voice-only probs [0.99], mix probs [0.99]
- 'pecked': voice-only probs [0.97], mix probs [0.97]
- 'mistakes': voice-only probs [1.0], mix probs [1.0]
- 'navy': voice-only probs [0.86], mix probs [0.87]

Key-word windows (~3.5 s around each word, voice.wav vs the voice stem alone vs the mix, same cut; edges snapped to the quietest 10 ms of the voice within +-0.8 s, whisper on voice.wav vs on the mix, same cut):

| word | window s | voice.wav | voice stem (mix gain + limiter) | mix | mix vs voice stem | key-word prob voice / stem / mix |
|---|---|---|---|---|---|---|
| psychologist | 1.52-5.48 | The United States paid a psychologist to put pigeons inside a missile. | The United States paid a psychologist to put pigeons inside a missile. | The United States paid a psychologist to put pigeons inside a missile. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| pigeons | 2.46-5.48 | States paid a psychologist to put pigeons inside a missile. | States paid a psychologist to put pigeons inside a missile. | States paid a psychologist to put pigeons inside a missile. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| missile | 3.89-7.53 | to put pigeons inside a missile. Psychologist was B .F. | to put pigeons inside a missile. Psychologist was B .F. | to put pigeons inside a missile. Psychologist was B .F. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| psychologist | 3.89-7.53 | to put pigeons inside a missile. Psychologist was B .F. | to put pigeons inside a missile. Psychologist was B .F. | to put pigeons inside a missile. Psychologist was B .F. | IDENTICAL | [0.61] / [0.61] / [0.74] |
| skinner | 5.48-9.23 | A psychologist was B .F. Skinner, and his plan was simple. | The psychologist was B .F. Skinner, and his plan was simple. | Psychologist was B .F. Skinner, and his plan was simple. | word OK, context differs | [0.99] / [0.99] / [0.99] |
| pigeons | 7.53-11.76 | and his plan was simple. Teach pigeons to peck at a picture of the target. | and his plan was simple. Teach pigeons to peck at a picture of the target. | and his plan was simple, teach pigeons to peck at a picture of the target. | IDENTICAL | [0.98] / [0.97] / [0.98] |
| peck | 9.23-11.76 | Teach pigeons to peck at a picture of the target. | Teach pigeons to peck at a picture of the target. | Teach pigeons to peck at a picture of the target. | IDENTICAL | [0.97] / [0.98] / [0.96] |
| target | 9.23-13.29 | Teach pigeons to peck at a picture of the target in the nose of the missile. | Teach pigeons to peck at a picture of the target in the nose of the missile. | Teach pigeons to peck at a picture of the target, in the nose of the missile. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| missile | 11.76-14.98 | In the nose of the missile, he put three tiny screens. | In the nose of the missile, he put three tiny screens. | In the nose of the missile, he put three tiny screens. | IDENTICAL | [0.99] / [0.98] / [0.98] |
| three | 11.76-14.98 | In the nose of the missile, he put three tiny screens. | In the nose of the missile, he put three tiny screens. | In the nose of the missile, he put three tiny screens. | IDENTICAL | [0.92] / [0.89] / [0.89] |
| pecked | 16.66-21.35 | Each screen showed the ground ahead. When a pigeon pecked the target, the missile steered toward it. | Each screen showed the ground ahead. When a pigeon pecked the target, the missile steered toward it. | Each screen showed the ground ahead. When a pigeon pecked the target, the missile steered toward it. | IDENTICAL | [0.96] / [0.96] / [0.96] |
| target | 18.35-21.35 | When a pigeon pecked the target, the missile steered toward it. | When a pigeon pecked the target, the missile steered toward it. | When a pigeon pecked the target, the missile steered toward it. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| missile | 18.35-21.35 | When a pigeon pecked the target, the missile steered toward it. | When a pigeon pecked the target, the missile steered toward it. | When a pigeon pecked the target, the missile steered toward it. | IDENTICAL | [0.97] / [0.97] / [0.95] |
| pigeons | 20.62-24.65 | steered toward it. But pigeons make mistakes, so Skinner added a rule. | steered toward it. But pigeons make mistakes, so Skinner added a rule. | or toward it, but pigeons make mistakes, so Skinner added a rule. | word OK, context differs | [1.0] / [0.99] / [0.99] |
| mistakes | 21.35-24.65 | But pigeons make mistakes, so Skinner added a rule. | But pigeons make mistakes, so Skinner added a rule. | But pigeons make mistakes, so Skinner added a rule. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| skinner | 21.35-24.65 | But pigeons make mistakes, so Skinner added a rule. | But pigeons make mistakes, so Skinner added a rule. | But pigeons make mistakes, so Skinner added a rule. | IDENTICAL | [0.83] / [0.85] / [0.96] |
| three | 22.79-26.49 | So Skinner added a rule two off three birds had to agree | stakes, so Skinner added a rule. Two of three birds had to agree. | So Skinner added a rule two off three birds had to agree | word OK, context differs | [0.89] / [0.94] / [0.96] |
| birds | 23.60-26.50 | Skinner added a rule. Two out of three birds had to agree. | Skinner added a rule, too, while three birds had to agree. | Skinner added a rule, too, while three birds had to agree. | IDENTICAL | [0.98] / [0.99] / [0.99] |
| agree | 24.65-28.16 | Two of three birds had to agree. The missile was steered by a vote. | Two of three birds had to agree. The missile was steered by a vote. | Two of three birds had to agree. The missile was steered by a vote. | IDENTICAL | [1.0] / [1.0] / [0.99] |
| missile | 24.65-28.16 | Two of three birds had to agree. The missile was steered by a vote. | Two of three birds had to agree. The missile was steered by a vote. | Two of three birds had to agree. The missile was steered by a vote. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| vote | 26.49-29.20 | The missile was steered by a vote. The project got | The missile was steered by a vote. The project got | The missile was steered by a vote. | word OK, context differs | [0.97] / [0.95] / [0.66] |
| luckily | 30.56-32.76 | to start. Luckily for the pigeons. | to start, luckily for the pigeons. | to star, luckily for the pigeons. | word OK, context differs | [0.98] / [0.91] / [0.97] |
| pigeons | 31.07-33.28 | Luckily for the pigeons, the project | Luckily for the pigeons, the project | Luckily for the pigeons, the project | IDENTICAL | [0.96] / [0.94] / [0.97] |
| canceled | 31.07-35.33 | Luckily for the pigeons, the project was canceled in 1944. | Luckily for the pigeons, the project was canceled in 1944. | Luckily for the pigeons, the project was canceled in 1944. | IDENTICAL | [0.5] / [0.48] / [0.43] |
| unluckily | 33.28-36.92 | was canceled in 1944, unluckily for Skinner. | was cancelled in 1944. Unluckily for Skinner. | was cancelled in 1944, unluckily for Skinner. | IDENTICAL | [0.94] / [0.92] / [0.93] |
| skinner | 35.33-37.77 | Unluckily for Skinner, the military trusted | Unluckily for Skinner, the military trust | Unluckily for Skinner, the military trusted | word OK, context differs | [0.99] / [0.99] / [0.98] |
| trusted | 35.33-39.28 | Unluckily for Skinner, the military trusted radar more than birds. | Unluckily for Skinner, the military trusted radar more than birds. | Unluckily for Skinner, the military trusted radar more than birds. | IDENTICAL | [0.97] / [0.98] / [0.96] |
| radar | 35.50-39.28 | Unluckily for Skinner, the military trusted radar more than birds. | Unluckily for Skinner, the military trusted radar more than birds. | Unluckily for Skinner, the military trusted radar more than birds. | IDENTICAL | [0.69] / [0.67] / [0.77] |
| birds | 36.64-41.07 | The military trusted radar more than birds, but in 1948... | The military trusted radar more than birds, but in 1948, | The military trusted radar more than birds, but in 1948, | IDENTICAL | [0.95] / [0.95] / [0.38] |
| navy | 39.28-43.38 | But in 1948, the Navy tried again, with a new name. | But in 1948, the Navy tried again, with a new name. | But in 1948, the Navy tried again, with a new name. | IDENTICAL | [0.94] / [0.91] / [0.91] |
| orcon | 44.89-48.44 | Project Orkin. It lasted until 1950 | Project Orkin. It lasted until 1950 | Project Orkin. It lasted until 1950 | IDENTICAL | [] / [] / [] |
| electronic | 48.44-52.02 | when electronic guidance finally proved reliable. | when electronic guidance finally proved reliable. | when electronic guidance finally proved reliable. | IDENTICAL | [0.97] / [0.97] / [0.96] |
| reliable | 49.61-52.48 | Tronic guidance finally proved reliable. | Tronic guidance finally proved reliable. | Tronic guidance finally proved reliable. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| brain | 52.02-55.34 | So, the next time someone calls you a bird -brain, remember. | So, the next time someone calls you a bird -brain, remember. | So the next time someone calls you a bird -brain, remember. | IDENTICAL | [0.74] / [0.77] / [0.66] |
| trusted | 55.33-58.04 | The United States almost trusted one with a missile. | The United States almost trusted one with a missile. | The United States almost trusted one with a missile. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| missile | 55.33-58.69 | The United States almost trusted one with a missile. | The United States almost trusted one with a missile. | The United States almost trusted one with a missile. | IDENTICAL | [0.99] / [0.99] / [0.99] |
