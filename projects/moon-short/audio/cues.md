# The Great Moon Hoax - soundtrack cue sheet

All sound is original and synthesized in numpy/scipy: instruments in `instruments.py` (guitar pluck, Rhodes, upright bass, brushes, shaker, soft kick, vibes, celesta, pizzicato, fife, snare, timpani, brass from the shared kit; a muted trumpet and ukulele in `music.py`), SFX in `sfx_moon.py` (press roll, paper flaps / stacks, bell, telescope hoist ratchet + creaks, crowd gasp, laughs, coin clinks, phone scroll blips, eyepiece swell, unicorn munch, man-bat flocks and wheee) with helpers from `sfx_pig.py` / `sfx_gen.py` / `sfx_emu.py` / `sfx_bat.py` / `sfx_whale.py`; placed by `music.py` / `sfx.py` from `timeline.py` (frames from SHOTS.md), mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch, no time change). Rebuild everything + verify: `bash audio/build.sh` (mix only: `python3 audio/mix.py --fresh`).

## Files
| file | content |
|---|---|
| `public/moon/mix.wav` = `voice/mix_final.wav` | final mix, 48 kHz, stereo, 24-bit, 2,448,000 samples = 51.000 s |
| `audio/out/stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain, after the master limiter's gain curve: voice + music + sfx = mix.wav |
| `audio/check.py` | verification: whisper transcription of voice.wav vs the mix (faster-whisper small.en), sample count |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.01 LUFS**, true peak **-1.30 dBTP**, LRA 1.6 LU, max momentary -9.3 LUFS, max short-term -13.4 LUFS; 0 samples at full scale
- Stems at mix gain: voice -14.0 LUFS (peak -0.8 dBFS, max momentary -9.3 LUFS), music -31.0 LUFS, sfx -36.8 LUFS (master gain +7.70 dB and the limiter gain curve, the same on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.3 dBTP): max gain reduction 6.34 dB, active (>0.1 dB) on 26.55 % of samples; inside speech: max 6.34 dB, 90th / 99th percentile 0.86 / 3.51 dB, active on 30.8 % of speech samples. This peak limiting is the only processing besides gain that reaches the narration (same approach as the emu and bat mixes): the TTS voice's true-peak-to-loudness ratio is too high to reach -14 LUFS at <= -1 dBTP with gain alone.
- Discontinuity check: 185 boundaries (start + end of every placed SFX event, every music cut / re-entry) checked on the SFX and music stems, 0 suspicious.

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.5 LUFS
  Loudness range:
    LRA:         1.7 LU
    Threshold: -34.5 LUFS
    LRA low:   -15.4 LUFS
    LRA high:  -13.7 LUFS
  True peak:
    Peak:       -1.3 dBFS
```

## Voice on top: per-section loudness
Key: words.json spans, widened by the voice's own measured activity. Music: -3 dB gentle duck under speech (attack 250 ms, release 600 ms) + +8 dB bloom in gaps >= 0.55 s; section gain set so the music sits -18.0 LU (+ per-section offset) under the voice over the spoken parts. SFX: -3 dB duck under speech (attack 30 ms, release 250 ms).
Columns: integrated LUFS per stem at mix gain; then over 400 ms windows centred on speech: median voice-music, median and 10th percentile voice-bed (bed = music + sfx); bloom = median music level in the gaps minus in speech (LU).

| section | time s | voice | music | sfx | voice-music (speech, med) | voice-bed med | voice-bed p10 | bloom |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-7.47 | -14.1 | -31.9 | -37.9 | 18.0 | 17.8 | 13.9 | 1.2 |
| press | 7.47-12.17 | -13.4 | -30.7 | -36.9 | 18.6 | 17.5 | 10.3 | -0.5 |
| cape | 12.17-17.70 | -14.0 | -31.1 | -39.5 | 17.8 | 17.6 | 14.5 | -1.4 |
| eyepiece | 17.70-22.00 | -13.8 | -31.0 | -41.0 | 18.0 | 18.0 | 13.6 | 6.1 |
| desk | 22.00-25.87 | -14.0 | -34.4 | -43.1 | 20.8 | 20.5 | 16.1 | -1.6 |
| stand | 25.87-29.10 | -13.4 | -30.9 | -47.7 | 17.6 | 17.6 | 11.3 | -0.9 |
| sales | 29.10-33.90 | -13.5 | -30.8 | -39.2 | 17.3 | 17.2 | 14.6 | -2.4 |
| study | 33.90-36.13 | -14.0 | -31.5 | -42.1 | 17.6 | 17.5 | 14.7 | -1.1 |
| confess | 36.13-39.93 | -14.5 | -32.9 | -32.9 | 17.9 | 16.8 | 13.2 | -4.6 |
| phone | 39.93-43.30 | -14.1 | -32.4 | -40.0 | 18.8 | 18.7 | 16.5 | -1.3 |
| street | 43.30-47.10 | -14.5 | -31.3 | -52.8 | 16.8 | 16.8 | 12.3 | 0.2 |
| moon | 47.10-51.00 | -14.4 | -27.2 | -28.9 | 17.8 | 17.6 | 14.5 | 7.6 |

Music under the voice: median over the sections' speech windows **17.9 LU**; in the longer gaps (>= 0.55 s) the music's median momentary level is **12.1 LU** under the voice's integrated loudness.

Applied section gains (dB): hook -16.8, press -19.1, cape -19.6, eyepiece -18.4, desk -19.8, stand -20.7, sales -16.9, study -17.3, confess -18.5, phone -16.3, street -19.0, moon -20.1. Music rides: 4.00-4.75 s -5.0 dB, 17.60-17.95 s -4.0 dB, 18.60-19.50 s -6.0 dB, 22.00-22.50 s -4.0 dB, 23.20-23.85 s -5.0 dB, 24.10-24.45 s -3.0 dB, 24.80-25.55 s -6.0 dB, 26.70-26.95 s -4.0 dB, 28.20-28.60 s -4.0 dB, 33.20-33.62 s -6.0 dB, 35.00-35.40 s -4.0 dB, 38.40-38.70 s -4.0 dB, 39.05-39.45 s -4.0 dB, 42.20-42.50 s -4.0 dB, 47.20-47.70 s -3.0 dB

Narration gaps (measured on voice.wav), where the louder hits and the music blooms go: 1.99-2.44, 5.52-5.88, 6.96-7.58, 8.65-8.92, 14.52-14.90, 17.30-17.68, 21.43-22.00, 25.44-25.86, 28.62-28.88, 30.58-30.94, 32.03-32.32, 33.58-33.90, 35.71-36.13, 39.48-39.94, 43.05-43.29, 43.69-44.04, 45.89-46.21.

## Music map (chill 1830s parlour waltz meets moonlight, 90 bpm in 3/4, G major with a lydian shimmer)
Fingerpicked nylon guitar, warm Rhodes, round upright bass, brushes + a soft kick, a music box and celesta for the lunar sparkle, vibes glints, pizzicato for the cheeky bits and one muted-trumpet 'wah' on the punchline. Themes: the MOON theme (B D G-- F# E D) on the music box in the eyepiece view and the 1835 street, a rising-shimmer figure for each Moon reveal, a sly pizz walk for the scribbling writer, a sheepish minor turn for the confession, and a warm Gmaj9 resolve with a celesta 'ting' on the final wink. All composed here (no existing melodies).

| time s | frame | music |
|---|---|---|
| 0.30 | 9 | HOOK: fingerpicked nylon guitar + Rhodes + a music-box tine, no drums (Gmaj7 Em7 Cmaj9), the newsboy runs down the street |
| 4.07 | 122 | THE MOON RISES @122: four rising vibes notes (G B D F#) and a held Gmaj7 with a Rhodes tremolo, a lunar shimmer |
| 5.90 | 177 | THE MAN-BAT POPS UP @177: two tiny music-box tines (G6 B6) like a hop and a wave |
| 7.47 | 224 | FLASH @224: a soft reversed-vibes shimmer swells into the frame; the band stops on it |
| 7.58 | 227 | THE PRESS ROOM @230: the waltz starts - guitar, upright bass, Rhodes, brushes, a soft kick (Am7 D7 Gmaj7 Em7) |
| 8.17 | 245 | THE SUN STAMP @245: a tiny celesta 'ba-ding' (G6 D7) |
| 9.03 | 271 | SIX PAPERS @271-286: six little rising pizz notes (G B D G B D) under the six flaps |
| 12.19 | 366 | THE OBSERVATORY @365 (XF): a stately waltz (Cmaj9 Am7 D7sus Gmaj7) with a music-box tine, brushes and a soft kick |
| 15.03 | 451 | THE HOIST @451-473: the band thins to guitar, bass, Rhodes (D7sus Gmaj7); a rising pizz 'heave' (G B D G B) |
| 16.60 | 498 | THE PAN TO THE MOON @496: three high vibes notes (D G B) glint |
| 17.72 | 532 | THE EYEPIECE @534: the groove melts to a floating chord bed (Gmaj9 Bm7 Cmaj9 Em9), no drums |
| 18.25 | 548 | THE LUNAR LANDSCAPE @547: the MOON theme (B D G-- F# E D) on the music box |
| 18.73 | 562 | THE UNICORN @562: a rainbow of celesta notes (G B D E G B) glides up |
| 19.80 | 594 | THE MAN-BAT FLOCK @594-622: a flapping little pizz flutter (D E G E D B), left to right |
| 22.00 | 660 | THE DESK @660: a sly little waltz (Am7 D7 Gmaj7 Em7) with a pizzicato bass walk (A B D) under the scribbling |
| 22.77 | 683 | THE THOUGHT BUBBLE @683: four vibes notes (D G B D) rise |
| 25.88 | 776 | THE NEWSPAPER STAND @776: the warm full waltz (Gmaj7 Em7 Cmaj9 D7sus) |
| 26.43 | 793 | HEARTS FLOAT UP @793: three celesta notes (D G B) |
| 29.13 | 874 | LUCKILY @874: the groove brightens; a vibes arpeggio climbs with the growing stack (G B D G B D G) and a celesta 'ting' (B6) on the coin-bag crown @896 |
| 30.98 | 929 | UNLUCKILY @929: the groove turns a little wistful and thins (Em7 Am7) |
| 32.42 | 973 | THE EMPTY MOON @975: the music thins to a held Am; a lone pizz note under the cricket (the band stops at 32.42) |
| 33.64 | 1009 | THE PUNCHLINE: a soft muted-trumpet 'wah-wah-waaah' (D C A, the last falling) in the gap after 'any of it.' |
| 34.30 | 1029 | THE CHUCKLE @1031: a light bouncy waltz (Gmaj7 D7) with a giggling celesta figure (G G B G D D G) |
| 36.20 | 1086 | THE CONFESSION @1085: a sheepish, slower minor-ish waltz (Em7 Am7), guitar bass and Rhodes only |
| 38.10 | 1143 | THE STAMP @1144: the music stops dead for the THUD |
| 38.50 | 1155 | after the stamp: the guitar, bass and Rhodes slip back in (Cmaj9 Gmaj7) with a shrug |
| 38.80 | 1164 | THE BUBBLE POPS @1163: three falling vibes notes (D B G), a cheeky shrug |
| 39.52 | 1186 | a rising vibes pair (A B) left hanging before the phone; the band stops at 39.80 |
| 40.00 | 1200 | THE PHONE @1198 (XF): a quiet bass + Rhodes + brush bed; staccato music-box pings (G B D B G D B E B G) like a scrolling feed @1213 |
| 42.64 | 1279 | THE QUESTION MARK @1280: the music stops dead; a single held Rhodes note (D) hangs in the gap after 'true,' |
| 43.32 | 1300 | THE 1835 STREET @1299: the warm waltz returns (Gmaj7 Em7 Cmaj9 D7sus) |
| 44.15 | 1324 | HATS TO THE MOON @1324: the MOON theme (B D G-- F# E D) on the music box |
| 47.12 | 1414 | THE BIG MOON @1413: a lunar shimmer - groove (Cmaj9 Em9 Am7 D7sus) with vibes notes rising (G B D E G) |
| 50.00 | 1500 | THE WINK @1500: warm resolve on Gmaj9 (rolled guitar, Rhodes, low G) with a celesta 'ting' (G6 - D7) |

## SFX events
naive = the event's level vs the voice stem (max momentary, LU); applied = naive - 8 dB + offsets; beds are integrated loudness. 'mix LUFS' = the event's max momentary at mix gain, before the -3 dB speech duck (compare: voice max momentary -9.3 LUFS, integrated -14.0 LUFS). Events SHOTS.md pins to a frame are placed on it unless the description says 'moved'; events SHOTS.md does not pin (ghost ting, taps, extra flag snaps, bells) are chosen inside measured narration gaps.

## Speech-band masking check (key words)
For every word of words.json (window = word start .. end + 0.10 s): voice level minus SFX / music / bed (music + sfx) level, both band-passed 300-5000 Hz (the consonant / formant band), at mix gain after duck and limiter. 'worst 50 ms' = the smallest voice-minus-SFX margin over 50 ms frames inside the word. Rule from the bat short: SFX >= 12 dB under the voice in this band on every word (low sub content below 300 Hz is allowed, it does not mask consonants).

| word | time s | voice-SFX dB | worst 50 ms | voice-music dB | voice-bed dB |
|---|---|---|---|---|---|
| 1835 | 0.22-1.92 | 36.6 | 27.5 | 17.0 | 16.9 |
| newspaper | 2.90-3.34 | 33.1 | 22.5 | 16.2 | 16.3 |
| moon | 5.28-5.52 | 16.5 | 35.1 | 14.9 | 12.6 |
| bat | 6.22-6.48 | 41.7 | 30.5 | 26.3 | 26.2 |
| Sun | 8.36-8.56 | 35.1 | 29.5 | 21.2 | 21.0 |
| six | 9.24-9.52 | 30.5 | 19.7 | 20.1 | 19.7 |
| August | 10.86-11.04 | 32.3 | 25.2 | 21.1 | 20.8 |
| 25th | 11.04-12.12 | 25.6 | 14.4 | 14.6 | 14.2 |
| Herschel | 14.10-14.50 | 30.0 | 36.7 | 15.5 | 15.3 |
| unicorns | 18.72-19.38 | 26.3 | 14.0 | 16.7 | 16.5 |
| man | 20.72-21.02 | 51.5 | 46.5 | 18.3 | 18.3 |
| -bats | 21.02-21.26 | 55.5 | 47.8 | 14.9 | 14.9 |
| Sun | 23.34-23.48 | 31.0 | 23.1 | 19.0 | 18.7 |
| Richard | 24.32-24.76 | 34.4 | 29.4 | 20.9 | 20.7 |
| Locke | 25.16-25.42 | 49.6 | 41.7 | 26.5 | 26.5 |
| believed | 27.90-28.26 | 30.6 | 19.0 | 17.1 | 17.0 |
| Luckily | 29.12-29.12 | 30.9 | 29.9 | 15.5 | 15.4 |
| newspaper's | 29.34-29.88 | 39.7 | 26.4 | 13.8 | 13.8 |
| sails | 29.88-30.06 | 42.7 | 35.3 | 14.0 | 14.0 |
| Unluckily | 30.98-31.38 | 34.4 | 21.5 | 19.0 | 18.9 |
| Herschel | 31.62-31.98 | 27.8 | 28.6 | 22.1 | 21.1 |
| funny | 35.30-35.62 | 33.2 | 33.2 | 15.4 | 15.4 |
| invented | 38.14-38.52 | 28.6 | 17.6 | 24.5 | 23.1 |
| online | 40.98-41.38 | 34.5 | 19.3 | 18.6 | 18.5 |
| 1835 | 44.12-45.72 | 38.8 | 25.5 | 18.7 | 18.7 |
| believed | 46.46-46.90 | 41.5 | 30.5 | 17.6 | 17.6 |
| bat | 47.10-47.30 | 42.6 | 31.9 | 23.2 | 23.1 |
| moon | 48.00-48.26 | 26.4 | 20.9 | 14.9 | 14.5 |
| newspaper | 48.94-49.28 | 34.1 | 20.5 | 20.9 | 20.8 |
| so | 49.60-49.90 | 29.8 | 23.1 | 18.9 | 18.5 |

All 146 words: minimum voice-SFX margin 16.5 dB ('moon' @ 5.28 s); minimum voice-bed margin 9.7 dB ('it' @ 26.80 s). No word has the SFX within 12 dB.

| # | time s | frame | cue | what | naive | applied | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0 | amb_street_dawn (bed) | a New York street at dawn: sparrows, a soft breeze, far chatter (shot 1) | -38 | -38.0 | -52.0 | +0.00 |
| 2 | 0.050 | 0 | newsboy_run | @0 the newsboy sprints down the cobbles (dark, soft, under '1835,') | -22 | -30.0 | -44.0 | +0.00 |
| 3 | 2.000 | 60 | newsboy_shout | @~62 the newsboy's 'Extra!' shout (moved into the gap after '1835,'; picture shouting @87-100) | -9 | -17.0 | -31.0 | -0.30 |
| 4 | 2.900 | 87 | newsboy_shout_far | @87 a second, far and dark shout under 'newspaper announced' | -27 | -35.0 | -49.0 | +0.30 |
| 5 | 3.333 | 100 | crowd_spill | @~100 townsfolk spill out of the doors: a far murmur of voices (dark, under 'announced that life') | -30 | -38.0 | -52.0 | +0.00 |
| 6 | 4.067 | 122 | moon_rise_swell | @122 the huge Moon rises over the roofs: a soft airy swell (dark, under 'life had been') | -22 | -30.0 | -44.0 | +0.00 |
| 7 | 4.100 | 123 | amb_moon_rise (bed) | the Moon rises over the rooftops: a hushed breeze, a few far crickets (shot 1) | -44 | -44.0 | -58.0 | +0.00 |
| 8 | 5.580 | 167 | man_bat_pop | the little man-bat pops over the Moon's rim and waves (moved 10 f early into the gap after 'moon,'; picture @177) | -7 | -15.0 | -29.0 | +0.20 |
| 9 | 6.000 | 180 | man_bat_flaps | @180 a couple of dark wing flaps as it waves (under 'bat') | -26 | -34.0 | -48.0 | +0.20 |
| 10 | 7.450 | 224 | amb_press_room (bed) | the printing-press room: warm room tone (shot 2) | -42 | -42.0 | -56.0 | +0.00 |
| 11 | 7.467 | 224 | flash_swell | reverse air swell into the white FLASH @224 (peaks on the frame, in the gap) | -9 | -17.0 | -31.0 | +0.00 |
| 12 | 7.487 | 224 | flash_pff | on the flash: a soft muffled 'pfoomf' (sub + dark air), not a bang | -7 | -15.0 | -29.0 | +0.00 |
| 13 | 7.667 | 230 | press_roll | @230-286 the press rolls: heavy chug + dark clack, speeding up, a rolling whirr (low-passed, under 'The paper was The Sun. It ran six') | -15 | -23.0 | -37.0 | +0.00 |
| 14 | 8.167 | 245 | sun_stamp | @245-251 the sun-face masthead is stamped on: a dark round thud (nothing above ~420 Hz, under 'The Sun') | -9 | -17.0 | -31.0 | +0.00 |
| 15 | 9.033 | 271 | paper_flap | @271 sheet 1 of 6 flaps off the press (dark and low, under 'ran six articles') | -26 | -34.0 | -48.0 | -0.40 |
| 16 | 9.133 | 274 | paper_flap | @274 sheet 2 of 6 flaps off the press (dark and low, under 'ran six articles') | -26 | -34.0 | -48.0 | +0.30 |
| 17 | 9.233 | 277 | paper_flap | @277 sheet 3 of 6 flaps off the press (dark and low, under 'ran six articles') | -26 | -34.0 | -48.0 | -0.20 |
| 18 | 9.333 | 280 | paper_flap | @280 sheet 4 of 6 flaps off the press (dark and low, under 'ran six articles') | -26 | -34.0 | -48.0 | +0.40 |
| 19 | 9.433 | 283 | paper_flap | @283 sheet 5 of 6 flaps off the press (dark and low, under 'ran six articles') | -26 | -34.0 | -48.0 | -0.10 |
| 20 | 9.533 | 286 | paper_flap | @286 sheet 6 of 6 flaps off the press (dark and low, under 'ran six articles') | -26 | -34.0 | -48.0 | +0.20 |
| 21 | 9.620 | 289 | paper_stack | @286 the stack settles (dark flump) | -21 | -29.0 | -43.0 | +0.00 |
| 22 | 10.033 | 301 | calendar_leaf | @301 a calendar leaf flips (dark and low, under 'starting') | -26 | -34.0 | -48.0 | +0.20 |
| 23 | 10.867 | 326 | bell_ding | @326-331 the bell dings (very dark and soft, on the frame, over 'August'; no gap exists around it) | -22 | -30.0 | -44.0 | +0.10 |
| 24 | 12.050 | 362 | amb_cape_dusk (bed) | the Cape observatory at dusk: breeze, palms, savanna crickets (shot 3) | -41 | -41.0 | -55.0 | +0.00 |
| 25 | 12.167 | 365 | xf_air | soft air swell through the dissolve @365 | -18 | -26.0 | -40.0 | +0.00 |
| 26 | 13.733 | 412 | coat_swish | @412-423 Herschel strides out proudly: a coat swish and a cane tap (dark, under 'Sir John') | -27 | -35.0 | -49.0 | -0.20 |
| 27 | 14.560 | 437 | hoist_ratchet | @437-451 the winch ratchets as the hoist begins (moved 14 f early into the gap before 'had built') | -10 | -18.0 | -32.0 | -0.30 |
| 28 | 15.033 | 451 | telescope_hoist | @451-473 workers hoist the giant telescope: rope + pulley creaks and timber thumps (dark, under 'built a giant') | -17 | -25.0 | -39.0 | +0.00 |
| 29 | 16.533 | 496 | scope_pan | @496-503 the camera pans along the telescope to the Moon: a long soft whoosh (dark, under 'South Africa') | -23 | -31.0 | -45.0 | +0.00 |
| 30 | 17.360 | 521 | eye_pop | @534 Herschel's eye goes wide: a tiny round pop (moved 13 f early into the gap before 'And through it') | -11 | -19.0 | -33.0 | +0.00 |
| 31 | 17.550 | 526 | amb_eyepiece (bed) | the eyepiece view and the lunar landscape: a hushed airy hum (shot 4) | -47 | -47.0 | -60.9 | +0.00 |
| 32 | 18.233 | 547 | eyepiece_swell | @547 CUT to the round eyepiece view: a hushed airy swell with soft glass glints (dark, under 'it he had seen') | -24 | -32.0 | -46.0 | +0.00 |
| 33 | 18.733 | 562 | unicorn_munch | @562-585 the unicorn grazes on the crater: soft crunchy chews (dark, under 'unicorns') | -23 | -31.0 | -45.0 | +0.20 |
| 34 | 19.800 | 594 | man_bat_flock | @594-622 a flock of man-bats flaps across the sky (dark leathery flaps, under 'winged humans called man') | -21 | -29.0 | -43.0 | +0.00 |
| 35 | 20.400 | 612 | loop_whoosh | @612 one man-bat does a loop-de-loop: a dark soft whoosh (the 'wheee' itself is moved) | -25 | -33.0 | -47.0 | +0.30 |
| 36 | 21.460 | 644 | loop_whee | the man-bat's 'wheee' loop-de-loop (moved +34 f into the gap after 'man-bats.') | -10 | -18.0 | -32.0 | +0.35 |
| 37 | 21.900 | 657 | amb_desk (bed) | the editor's desk: room tone, a slow clock (shot 5) | -42 | -42.0 | -56.0 | +0.00 |
| 38 | 22.200 | 666 | quill_scribble | @666-683 Locke scribbles furiously: a steel-nib scratch in strokes (dark, under 'word was made up') | -22 | -30.0 | -44.0 | -0.20 |
| 39 | 22.767 | 683 | thought_bubble | @683 the wild thought bubble of unicorns and man-bats pops up: a round 'bloop' (dark, under 'up by a') | -22 | -30.0 | -44.0 | +0.25 |
| 40 | 23.333 | 700 | quill_flourish | @700-704 the quill dips with a flourish (dark, under 'Sun writer') | -22 | -30.0 | -44.0 | +0.00 |
| 41 | 24.333 | 730 | ink_splat | @730 ink splatters across the page: a dark wet 'splut' (under 'Richard') | -17 | -25.0 | -39.0 | -0.10 |
| 42 | 24.600 | 738 | page_pile | @740 pages pile up around him: a dark paper flump (under 'Richard Adams') | -22 | -30.0 | -44.0 | -0.30 |
| 43 | 24.900 | 747 | ink_splat2 | @747 a second ink splash (dark, under 'Adams') | -21 | -29.0 | -43.0 | +0.30 |
| 44 | 25.600 | 768 | page_flick | @765 the last pages flutter down (moved 13 f late into the gap before 'But') | -10 | -18.0 | -32.0 | +0.00 |
| 45 | 25.750 | 772 | amb_street_stand (bed) | the newspaper stand: a bright crowd murmur, sparrows (shot 6) | -38 | -38.0 | -52.0 | +0.00 |
| 46 | 26.167 | 785 | crowd_gasp | @785-793 the crowd gasps (a wide breathy intake, dark, under 'readers') | -20 | -28.0 | -42.0 | +0.00 |
| 47 | 26.433 | 793 | heart_pip | @793 floating heart 1/3 pops up (dark round pip, under 'loved') | -27 | -35.0 | -49.0 | -0.50 |
| 48 | 26.563 | 797 | heart_pip | @793 floating heart 2/3 pops up (dark round pip, under 'loved') | -27 | -35.0 | -49.0 | +0.00 |
| 49 | 26.703 | 801 | heart_pip | @793 floating heart 3/3 pops up (dark round pip, under 'loved') | -27 | -35.0 | -49.0 | +0.50 |
| 50 | 27.367 | 821 | fan_flutter | @821-837 a woman fans herself (dark paper-fan flutters, under 'many of them') | -26 | -34.0 | -48.0 | -0.40 |
| 51 | 27.900 | 837 | hat_tip | @837 a man tips his top hat to the Moon (a dark felt brush, under 'believed') | -27 | -35.0 | -49.0 | +0.40 |
| 52 | 29.050 | 872 | amb_press_room2 (bed) | the press room again (shot 7) | -43 | -43.0 | -57.0 | +0.00 |
| 53 | 29.133 | 874 | stack_rise | @874-896 the stack climbs past the ceiling: a soft rising whoosh (dark, under 'Luckily, the newspaper's sails') | -24 | -32.0 | -46.0 | +0.00 |
| 54 | 29.180 | 875 | stack_grow | @875 the stack of papers grows (1/4; dark rising flumps, under 'Luckily, the newspaper's') | -25 | -33.0 | -47.0 | -0.20 |
| 55 | 29.360 | 881 | stack_grow | @881 the stack of papers grows (2/4; dark rising flumps, under 'Luckily, the newspaper's') | -24 | -32.0 | -46.0 | +0.20 |
| 56 | 29.540 | 886 | stack_grow | @886 the stack of papers grows (3/4; dark rising flumps, under 'Luckily, the newspaper's') | -23 | -31.0 | -45.0 | -0.10 |
| 57 | 29.720 | 892 | stack_grow | @892 the stack of papers grows (4/4; dark rising flumps, under 'Luckily, the newspaper's') | -22 | -30.0 | -44.0 | +0.10 |
| 58 | 29.867 | 896 | coin_bag_thud | @896-902 the coin-bag crown lands on top: a dark soft thud (under 'sails') | -19 | -27.0 | -41.0 | +0.00 |
| 59 | 30.600 | 918 | coin_clink | @896-902 the coin bag's clinks and ring (moved 22 f into the gap after 'climbed.') | -9 | -17.0 | -31.0 | +0.15 |
| 60 | 30.900 | 927 | amb_herschel_tea (bed) | Herschel at his desk with his tea: room tone, a clock (shot 7) | -43 | -43.0 | -57.0 | +0.00 |
| 61 | 31.633 | 949 | paper_rustle_h | @949 Herschel's paper rustles as his eyebrows shoot up (dark, under 'Herschel') | -26 | -34.0 | -48.0 | -0.20 |
| 62 | 32.060 | 962 | teacup_clink | @~940 Herschel sets down his teacup (moved into the gap after 'Herschel,') | -13 | -21.0 | -35.0 | -0.30 |
| 63 | 32.450 | 974 | amb_obs_night (bed) | the mountain observatory at night: a still breeze (shot 7) | -43 | -43.0 | -57.0 | +0.00 |
| 64 | 32.550 | 976 | cricket | @975-990 a lone cricket chirps at the empty Moon (soft, high; under 'never seen') | -22 | -30.0 | -44.0 | +0.00 |
| 65 | 33.000 | 990 | shrug_cloth | @990 Herschel shrugs: a soft coat swish (dark, under 'any of it') | -27 | -35.0 | -49.0 | +0.00 |
| 66 | 33.850 | 1016 | amb_study (bed) | Herschel's study: room tone, a clock (shot 8) | -42 | -42.0 | -56.0 | +0.00 |
| 67 | 34.367 | 1031 | chuckle | @1031 Herschel starts to chuckle: soft 'heh heh' (dark, low, under 'found the') | -22 | -30.0 | -44.0 | -0.10 |
| 68 | 34.933 | 1048 | belly_laugh | @1048-1059 he laughs out loud, holding his belly (dark, low, under 'whole thing funny') | -24 | -32.0 | -46.0 | +0.00 |
| 69 | 35.720 | 1072 | big_laugh | @1048-1059 the big laugh's last peals (moved 20 f into the gap after 'funny.') | -12 | -20.0 | -34.0 | +0.00 |
| 70 | 36.050 | 1082 | amb_office (bed) | the newspaper office: room tone, a clock (shot 9) | -42 | -42.0 | -56.0 | +0.00 |
| 71 | 36.167 | 1085 | calendar_leaf2 | @1085 a calendar leaf flips (dark and low, under 'Years') | -26 | -34.0 | -48.0 | +0.10 |
| 72 | 38.133 | 1144 | invent_stamp | @1144 the big rubber stamp of the invention pictogram: a dark round THUD (nothing above ~420 Hz, under 'invented') | -6 | -14.0 | -28.0 | +0.00 |
| 73 | 38.767 | 1163 | bubble_pop2 | @1163 the thought bubble of unicorns and man-bats pops (dark, under 'entire') | -26 | -34.0 | -48.0 | +0.20 |
| 74 | 39.550 | 1186 | bridge_pip | @1186 a tiny 'bwip' in the gap before 'So the next time' (transition to the phone) | -12 | -20.0 | -34.0 | +0.00 |
| 75 | 39.900 | 1197 | amb_phone (bed) | the modern phone: a hushed room (shot 10) | -46 | -46.0 | -60.0 | +0.00 |
| 76 | 39.933 | 1198 | xf_air | soft air swell through the dissolve @1198 | -18 | -26.0 | -40.0 | +0.00 |
| 77 | 40.433 | 1213 | phone_scroll | @1213-1261 a thumb scrolls a feed of pictograms: soft blips and swipes (dark, low, under 'something online sounds too wild') | -26 | -34.0 | -48.0 | +0.00 |
| 78 | 43.060 | 1292 | question_pop | @1280 the giant question mark: a rising 'huh?' + bubble (moved 12 f into the gap after 'true,') | -6 | -14.0 | -28.0 | +0.00 |
| 79 | 43.200 | 1296 | amb_street_1835 (bed) | the 1835 street: a nodding crowd murmur, a breeze, sparrows (shot 10) | -39 | -39.0 | -53.0 | +0.00 |
| 80 | 44.133 | 1324 | hat_raise | @1324 hats are raised to the Moon (1/3; dark felt brush, under '1835, people believed') | -27 | -35.0 | -49.0 | -0.40 |
| 81 | 44.967 | 1349 | hat_raise | @1349 hats are raised to the Moon (2/3; dark felt brush, under '1835, people believed') | -27 | -35.0 | -49.0 | +0.30 |
| 82 | 45.800 | 1374 | hat_raise | @1374 hats are raised to the Moon (3/3; dark felt brush, under '1835, people believed') | -27 | -35.0 | -49.0 | +0.00 |
| 83 | 46.900 | 1407 | amb_moon_sky (bed) | the big Moon in a starry sky: a soft breeze, far crickets (shot 10) | -42 | -42.0 | -56.0 | +0.00 |
| 84 | 47.000 | 1413 | moon_fills_swell | @1413-1440 the big Moon fills the sky: a soft airy swell with glints (dark, under 'bat people on the moon') | -24 | -32.0 | -46.0 | +0.00 |
| 85 | 47.900 | 1437 | man_bat_rim | @1437 a lone man-bat pops over the rim waving (dark, soft, under 'moon') | -25 | -33.0 | -47.0 | +0.20 |
| 86 | 48.933 | 1468 | paper_float | @1468-1488 the newspaper floats up toward the Moon (dark soft flutters, under 'newspaper said so') | -26 | -34.0 | -48.0 | +0.10 |
| 87 | 49.667 | 1490 | catch_flip | @1490 the man-bat catches the paper and flips it open (a dark leaf flip) | -26 | -34.0 | -48.0 | +0.20 |
| 88 | 50.000 | 1500 | wink_ting | @1500 the man-bat gives a thumbs-up and winks at the camera: a small, very high 'ting' (E8 over a soft E7) | -3 | -11.0 | -25.0 | +0.30 |
| 89 | 50.100 | 1503 | wink_sparkle | a tiny trail of moon-bells after the wink (gap after 'so.') | -14 | -22.0 | -36.0 | -0.20 |

## Events moved off their frame
Everything not listed here sits on its SHOTS.md frame (within 1-2 f), dark and low where it falls on a spoken word. Moved (picture frame -> placed time; negative = early):

| event | picture frames | placed | shift (f) | why |
|---|---|---|---|---|
| newsboy shout (clear) | 87-100 | 2.05 s (f62), the gap after '1835,' | -30 | voiced kid shout on 'newspaper announced'; a dark far shout stays on 87 |
| man-bat pop + squeaks | 177-194 | 5.58 s (f167), the gap after 'moon,' | -10 | tonal squeaks on 'including bat'; dark wing flaps stay on the frame |
| bell ding | 326-331 | 10.87 s (f326) on the frame, very dark and soft (no gap exists: 'August twenty-fifth' runs 10.86-12.12) | +0 | kept on the frame, 700 Hz-ish, low-passed |
| telescope hoist ratchet (clear) | 451-473 | 14.56 s (f437), the gap after 'South Africa'... before 'had built' | -14 | wooden ratchet clicks on 'built a giant'; the dark creak stays on 451 |
| eye-wide pop | 534 | 17.36 s (f521), the gap before 'And through it' | -13 | tonal bubble on 'through it' |
| man-bat loop-de-loop 'wheee' | 610-622 | 21.46 s (f644), the gap after 'man-bats.' | +34 | slide-whistle tone on 'winged humans called man-bats'; a dark whoosh stays on the frame |
| page-pile flick | 755 | 25.60 s (f768), the gap before 'But' | +13 | bright paper flick on 'Locke' -> after it |
| coin-bag clink | 896-902 | 30.60 s (f918), the gap after 'climbed.' | +22 | metal clinks on 'sales climbed'; the dark bag thump stays on 896 |
| teacup clink | 929-949 | 32.06 s (f962), the gap after 'Herschel,' | +17 | china ring on 'Unluckily for Herschel' |
| big laugh | 1048-1059 | 35.72 s (f1072), the gap after 'funny.' | +20 | voiced laughter on 'whole thing funny'; a dark chuckle bed stays on the frames |
| question-mark 'huh?' pop | 1280 | 43.06 s (f1292), the gap after 'true,' | +12 | tonal pop on 'to be true' |
| wink ting after-sparkle | 1500 | 50.10 s (f1503), after 'so.' | +3 | extra, in the end gap |

## Verification
- Mix stream: `stream|sample_rate=48000|channels=2|bits_per_sample=24|duration_ts=2448000`
- exact length 2,448,000 samples, stereo: OK; voice/mix_final.wav identical to public/moon/mix.wav: OK
- whisper small.en (int8, cpu) on voice.wav: "In 1835, a New York newspaper announced that life had been found on the moon, including bat people. The paper was the sun. It ran six articles, starting on August 25. They said the famous astronomer, Sir John Herschel, had built a giant telescope in South Africa. And through it, he had seen unicorns and winged humans called man -bats. Every word was made up by a Sun writer named Richard Adams Locke. But the readers loved it, and many of them believed it. Luckily, the newspaper sales climbed. Unluckily for Herschel, he had never seen any of it. He reportedly found the whole thing funny. Years later, the writer admitted that he had invented the entire thing. So the next time something online sounds too wild to be true, remember, in 1835, people believed in bat people on the moon because the newspaper said so."
- whisper small.en on the mix: "In 1835, a New York newspaper announced that life had been found on the moon, including bat people. The paper was the sun. It ran six articles starting on August 25. They said the famous astronomer Sir John Herschel had built a giant telescope in South Africa, and through it he had seen unicorns and winged humans called man bats. Every word was made up by a sun writer named Richard Adams Locke. But the readers loved it, and many of them believed it. Luckily, the newspaper sales climbed. Unluckily for Herschel, he had never seen any of it. He reportedly found the whole thing funny. Years later, the writer admitted that he had invented the entire thing. So the next time something online sounds too wild to be true, remember, in 1835, people believed in Bat People on the Moon because the newspaper said so."
- word-level diff voice.wav -> mix: IDENTICAL
- word-level diff voice.wav -> voice stem alone (same voice, +master gain and limiter, no music / SFX): - 25 + 25th
- word-level diff voice stem alone -> mix (what the music + SFX change): - 25th + 25
- SCRIPT.md words not literally in the voice-only transcript (whisper writes numbers as digits): ['twenty', 'fifth', "newspaper's"]
- SCRIPT.md words not literally in the mix transcript: ['twenty', 'fifth', "newspaper's"]
- '1835': voice-only probs [0.93, 0.82], mix probs [0.93, 0.86]
- 'sun': voice-only probs [0.75, 0.49], mix probs [0.69, 0.5]
- 'six': voice-only probs [0.94], mix probs [0.9]
- 'august': voice-only probs [0.98], mix probs [0.98]
- 'herschel': voice-only probs [0.94, 0.92], mix probs [0.93, 0.92]
- 'unicorns': voice-only probs [1.0], mix probs [0.99]
- 'man': voice-only probs [0.9], mix probs [0.89]
- 'bats': voice-only probs [0.61], mix probs [0.42]
- 'locke': voice-only probs [0.86], mix probs [0.9]
- 'luckily': voice-only probs [0.99], mix probs [0.98]
- 'unluckily': voice-only probs [0.99], mix probs [0.99]
- 'sales': voice-only probs [0.48], mix probs [0.55]
- 'sails': voice-only probs [], mix probs []
- 'bat': voice-only probs [0.71, 0.4], mix probs [0.7, 0.47]
- 'moon': voice-only probs [0.8, 0.94], mix probs [0.81, 0.64]
- 'newspaper': voice-only probs [0.99, 0.96, 0.99], mix probs [0.99, 0.93, 0.99]

Key-word windows (~3.5 s around each word, voice.wav vs the voice stem alone vs the mix, same cut; edges snapped to the quietest 10 ms of the voice within +-0.8 s, whisper on voice.wav vs on the mix, same cut):

| word | window s | voice.wav | voice stem (mix gain + limiter) | mix | mix vs voice stem | key-word prob voice / stem / mix |
|---|---|---|---|---|---|---|
| 1835 | 0.00-2.12 | in 1 ,835. | in 1 ,835. | in 1 ,835. | IDENTICAL | [] / [] / [] |
| newspaper | 2.12-5.65 | A New York newspaper announced that life had been found on the moon. | A New York newspaper announced that life had been found on the moon. | A New York newspaper announced that life had been found on the moon. | IDENTICAL | [0.99] / [0.98] / [0.99] |
| moon | 2.88-7.04 | newspaper announced that life had been found on the moon, including bat people. | newspaper announced that life had been found on the moon, including bat people. | newspaper announced that life had been found on the moon, including bat people. | IDENTICAL | [0.8] / [0.8] / [0.85] |
| bat | 3.91-7.30 | that life had been found on the moon, including bat people. | that life had been found on the moon, including bat people. | that life had been found on the moon, including bat people. | IDENTICAL | [0.51] / [0.47] / [0.58] |
| sun | 7.04-10.31 | The paper was the sun. It ran six articles. | The paper was the sun. It ran six articles. | The paper was the sun. It ran six articles. | IDENTICAL | [0.71] / [0.68] / [0.67] |
| six | 7.04-11.83 | The paper was the sun. It ran six articles, starting on August 25th. | The paper was The Sun. It ran six articles, starting on August 25th. | The paper was The Sun. It ran six articles, starting on August 25th. | IDENTICAL | [0.86] / [0.79] / [0.79] |
| august | 8.73-11.89 | It ran six articles, starting on August 25th. | It ran six articles, starting on August 25th. | It ran six articles, starting on August 25th. | IDENTICAL | [0.93] / [0.94] / [0.94] |
| herschel | 11.83-15.27 | They said the famous astronomer, Sir John Herschel, had built | They said the famous astronomer, Sir John Herschel, had built | They said the famous astronomer, Sir John Herschel, had built | IDENTICAL | [0.93] / [0.93] / [0.92] |
| unicorns | 17.40-21.50 | And through it, he had seen unicorns and winged humans called man bats. | And through it, he had seen unicorns and winged humans called man -bats. | And through it, he had seen unicorns and winged humans called man bats. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| man | 19.45-21.81 | and winged humans called man bats. | and winged humans called man bats. | and winged humans called man bats. | IDENTICAL | [0.73] / [0.75] / [0.74] |
| bats | 19.45-23.00 | winged humans called man bats. Every word was made up | and winged humans called man -bats. Every word was made up | and winged humans called man bats. Every word was made up | IDENTICAL | [0.71] / [0.58] / [0.54] |
| sun | 21.50-25.64 | Every word was made up by a son writer named Richard Adams Locke. | Every word was made up by a Sunrider named Richard Adams Locke. | Every word was made up by a Sunrider named Richard Adams Locke. | IDENTICAL | [] / [] / [] |
| locke | 23.00-27.05 | by a son writer named Richard Adams Locke, but the readers loved it. | by a son writer named Richard Adams Locke, but the readers loved it. | by a son writer named Richard Adams Locke, but the readers loved it. | IDENTICAL | [0.75] / [0.76] / [0.81] |
| luckily | 27.05-30.71 | and many of them believed it. Luckily, the newspaper sales climbed. | and many of them believed it. Luckily, the newspaper sales climbed. | and many of them believed it. Luckily, the newspaper sales climbed. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| sails | 28.55-30.92 | Luckily, the newspaper's sails climbed. | Luckily, the newspaper sales climbed. | Luckily, the newspaper sales climbed. | IDENTICAL | [0.5] / [] / [] |
| unluckily | 28.63-33.59 | Luckily, the newspaper sales climbed. Unluckily for Herschel, he had never seen any of it. | Luckily, the newspaper sales climbed. Unluckily for Herschel, he had never seen any of it. | Luckily, the newspaper sales climbed. Unluckily for Herschel, he had never seen any of it. | IDENTICAL | [0.98] / [0.98] / [0.98] |
| herschel | 30.71-33.59 | Unluckily for Herschel, he had never seen any of it. | Unluckily for Herschel, he had never seen any of it. | Unluckily for Herschel, he had never seen any of it. | IDENTICAL | [0.94] / [0.94] / [0.93] |
| 1835 | 43.81-47.38 | In 1 ,835, people believed in bat - | In 1 ,835, people believed in bat - | In 1835, people believed in bat - | word OK, context differs | [] / [] / [0.92] |
| bat | 46.19-48.37 | people believed in bat people on the moon. | people believed in bat people on the moon. | people believed in bat people on the moon. | IDENTICAL | [0.39] / [0.29] / [0.3] |
| moon | 46.39-50.02 | People believed in bat people on the moon because the newspaper said so. | People believed in bat people on the moon because the newspaper said so. | People believed in bat people on the moon because the newspaper said so. | IDENTICAL | [0.91] / [0.9] / [0.95] |
| newspaper | 47.38-50.06 | people on the moon, because the newspaper said so. | people on the moon, because the newspaper said so. | people on the moon, because the newspaper said so. | IDENTICAL | [0.98] / [0.98] / [0.95] |
