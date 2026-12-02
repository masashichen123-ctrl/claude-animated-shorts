# The War of the Bucket - soundtrack cue sheet

All sound is original and synthesized in numpy/scipy: instruments in `instruments.py` (guitar pluck, Rhodes, upright bass, brushes, shaker, soft kick, vibes, celesta, pizzicato, pad, glock from the shared kit; a mandolin re-pick and a muted trumpet in `music.py`), SFX in `sfx_bucket.py` (shield clangs, a small-army cheer, rope creaks, wooden thuds, bell tings, stomps, domino clatter, shutter clicks, flag flips, a synthesized soprano 'ahh', applause) with helpers from `sfx_moon.py` / `sfx_pig.py` / `sfx_gen.py` / `sfx_emu.py` / `sfx_bat.py` / `sfx_whale.py`; placed by `music.py` / `sfx.py` from `timeline.py` (frames from SHOTS.md), mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch, no time change). Rebuild everything + verify: `bash audio/build.sh` (mix only: `python3 audio/mix.py --fresh`).

## Files
| file | content |
|---|---|
| `public/bucket/mix.wav` = `voice/mix_final.wav` | final mix, 48 kHz, stereo, 24-bit, 2,304,000 samples = 48.000 s |
| `audio/out/stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain, after the master limiter's gain curve: voice + music + sfx = mix.wav |
| `audio/check.py` | verification: whisper transcription of voice.wav vs the mix (faster-whisper small.en), sample count |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.02 LUFS**, true peak **-1.30 dBTP**, LRA 1.8 LU, max momentary -9.5 LUFS, max short-term -13.0 LUFS; 0 samples at full scale
- Stems at mix gain: voice -14.0 LUFS (peak -0.8 dBFS, max momentary -9.6 LUFS), music -30.7 LUFS, sfx -36.6 LUFS (master gain +7.64 dB and the limiter gain curve, the same on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.3 dBTP): max gain reduction 6.18 dB, active (>0.1 dB) on 28.70 % of samples; inside speech: max 6.18 dB, 90th / 99th percentile 0.99 / 3.94 dB, active on 34.0 % of speech samples. This peak limiting is the only processing besides gain that reaches the narration (same approach as the emu and bat mixes): the TTS voice's true-peak-to-loudness ratio is too high to reach -14 LUFS at <= -1 dBTP with gain alone.
- Discontinuity check: 192 boundaries (start + end of every placed SFX event, every music cut / re-entry) checked on the SFX and music stems, 0 suspicious.

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.5 LUFS
  Loudness range:
    LRA:         1.8 LU
    Threshold: -34.4 LUFS
    LRA low:   -15.3 LUFS
    LRA high:  -13.5 LUFS
  True peak:
    Peak:       -1.3 dBFS
```

## Voice on top: per-section loudness
Key: words.json spans, widened by the voice's own measured activity. Music: -3 dB gentle duck under speech (attack 250 ms, release 600 ms) + +6 dB bloom in gaps >= 0.55 s; section gain set so the music sits -18.8 LU (+ per-section offset) under the voice over the spoken parts. SFX: -3 dB duck under speech (attack 30 ms, release 250 ms).
Columns: integrated LUFS per stem at mix gain; then over 400 ms windows centred on speech: median voice-music, median and 10th percentile voice-bed (bed = music + sfx); bloom = median music level in the gaps minus in speech (LU).

| section | time s | voice | music | sfx | voice-music (speech, med) | voice-bed med | voice-bed p10 | bloom |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-7.93 | -13.8 | -32.2 | -41.5 | 18.0 | 17.9 | 13.7 | 1.4 |
| cities | 7.93-11.83 | -13.9 | -29.3 | -38.7 | 17.9 | 17.8 | 12.7 | 2.4 |
| march | 11.83-16.67 | -13.9 | -32.3 | -45.1 | 18.5 | 18.2 | 13.3 | 0.1 |
| battle | 16.67-21.00 | -13.7 | -31.7 | -41.6 | 17.7 | 17.4 | 14.8 | -0.3 |
| well | 21.00-25.17 | -13.9 | -31.7 | -42.7 | 17.4 | 17.2 | 14.3 | -0.2 |
| tower | 25.17-29.07 | -13.7 | -31.5 | -38.9 | 17.9 | 17.6 | 11.4 | -0.1 |
| castle | 29.07-34.33 | -13.4 | -31.2 | -40.5 | 17.8 | 17.3 | 14.6 | 0.2 |
| page | 34.33-39.00 | -14.0 | -32.1 | -37.8 | 17.6 | 17.4 | 12.8 | -0.0 |
| opera | 39.00-41.17 | -14.0 | -32.1 | -41.9 | 18.5 | 17.8 | 15.4 | -1.0 |
| dusk | 41.17-48.00 | -14.0 | -27.8 | -29.4 | 18.6 | 18.5 | 13.2 | 3.3 |

Music under the voice: median over the sections' speech windows **17.9 LU**; in the longer gaps (>= 0.55 s) the music's median momentary level is **11.1 LU** under the voice's integrated loudness.

Applied section gains (dB): hook -19.1, cities -19.4, march -21.7, battle -20.2, well -19.7, tower -20.2, castle -19.5, page -21.3, opera -18.9, dusk -18.0. Music rides: 20.50-21.15 s -2.0 dB, 5.97-7.50 s -3.0 dB, 38.78-39.30 s -4.0 dB

Narration gaps (measured on voice.wav), where the louder hits and the music blooms go: 2.16-2.34, 4.14-4.40, 5.64-5.96, 7.77-8.40, 10.21-10.50, 11.46-11.89, 16.34-16.81, 19.19-19.55, 20.88-21.18, 22.18-22.48, 24.93-25.34, 27.26-27.50, 31.32-31.68, 32.86-33.13, 34.98-35.34, 38.77-39.19, 40.94-41.28, 42.07-42.34, 43.44-43.66.

## Music map (chill northern-Italian 6/8 lilt, 75 dotted-quarter bpm, A minor with warm major lifts)
Fingerpicked nylon guitar, a playful mandolin figure (a very quiet tarantella wink), warm Rhodes, round upright bass, brushes + a soft kick, pizzicato for the tiptoeing / sly bits, vibes and celesta glints, one muted-trumpet 'wah' on the Unluckily turn, and a warm Amaj9 resolve with a celesta 'ting' on the final wink. Themes: BUCKET (A C E | D C B A) on the mandolin for the captain's stroll; all composed here (no existing melodies).

| time s | frame | music |
|---|---|---|
| 0.30 | 9 | HOOK: a quiet lilt (Am7 Am7 Dm7 E7) - fingerpicked guitar, upright bass, mandolin figure, Rhodes, a shaker; no drums, under the battle clash |
| 4.67 | 140 | THE TIPTOE @140: six staccato pizz notes (A C E C E A) as the blue-green soldiers sneak up on the well |
| 5.40 | 162 | THE BUCKET LIFT @162: a warm Cmaj7 bloom under the money shot |
| 5.97 | 179 | GLOW @179: a vibes shimmer (E G C E G) and a soft pad swell, building to the flash |
| 7.93 | 238 | FLASH @238: a reversed-vibes shimmer swells into the frame; the band stops on it |
| 8.00 | 240 | THE CITIES @252: the lilt starts - guitar, upright bass, Rhodes, brushes, soft kick, mandolin (Am7 Dm7 G7 Cmaj7) |
| 10.57 | 317 | BOLOGNA / MODENA @317 / @334: two answering mandolin notes (A4 left, E5 right) as the banners wave |
| 11.85 | 356 | THE MARCH @358: Dm7 Am7 Dm7 E7 with a soft kick on every beat; pizz offbeat strut @437-482 |
| 16.69 | 501 | LUCKILY @505: the proud lilt (Cmaj7 Fmaj7 G7 Cmaj7), full band |
| 19.52 | 586 | UNLUCKILY @587: the band thins to guitar / bass / Rhodes on Am7 |
| 20.17 | 605 | THE TUMBLE @605: the music stops dead on the dominoes |
| 20.55 | 616 | THE 'WAH' @617: a soft muted-trumpet 'wah-wah-waaah' (D C A, the last falling) after 'anyway,' |
| 21.19 | 636 | THE TROPHY @653: the warm lilt (Am7 Dm7 G7 Cmaj7) with brushes and mandolin |
| 22.57 | 677 | THE STROLL @677: the BUCKET theme (A C E | D C B A) on the mandolin, whistled-style, as the captain strolls off |
| 24.45 | 734 | THE EMPTY WELL @729: three sad falling pizz notes (E C A) |
| 25.19 | 756 | THE TOWER @760: a golden lilt (Fmaj7 Cmaj7 Dm7 G7), upright bass + guitar + mandolin |
| 25.50 | 765 | THE HOIST @765: a rising pizz heave (A C E G C) |
| 26.17 | 785 | THE HOOK @785-802: three celesta notes (E G C) as the bucket settles and glows |
| 29.12 | 874 | THE CASTLE @874 (XF): Am7 E7 Am7 Dm7, a bit more serious |
| 29.83 | 895 | THE FLAG FLIP @895-929: four vibes notes (A C E A) as red turns blue-green |
| 31.77 | 953 | THE CALENDAR WHIRL @953-971: a celesta run climbing (A C E A C E) |
| 33.16 | 995 | THE POET @997: a sly pizz walk (D F A) under the quill; 'a poet' hangs in a half-bar of silence |
| 33.67 | 1010 | THE LIGHTBULB @1010: a celesta 'ba-ding' (E6 A6) |
| 34.40 | 1032 | THE PAGE @1032: the warm lilt (Fmaj7 Cmaj7 Dm7 G7), growing |
| 35.47 | 1064 | PAGE GLOW @1064: a vibes arpeggio rises (C E G C E G) as the tiny bucket pops out |
| 36.10 | 1083 | THE HUGE BUCKET @1083: a celesta 'ting' (C7) |
| 38.32 | 1150 | THE STAMP @1150: the music stops dead for the sticker |
| 38.78 | 1163 | after 'stuck.': a warm Cmaj9 shrug-chord |
| 39.10 | 1173 | THE OPERA @1170: a hushed lilt (Dm7 Am7) with a soft pad under the aria |
| 40.17 | 1205 | THE NOTES FLOAT @1205: two celesta notes (A6 C7) |
| 41.25 | 1238 | THE DUSK @1235 (XF): a wide slow lilt (Fmaj9 Cmaj7 Dm7 E7), guitar / bass / Rhodes / mandolin, no drums |
| 43.70 | 1311 | THE FADE @1310-1344: the band thins to Am9 / Fmaj9 with a pad as the soldiers shrink away |
| 45.67 | 1370 | THE GLINT @1370: three high vibes notes (C7 E7 G7) |
| 46.67 | 1400 | THE WINK @1400: a warm Amaj9 resolve (rolled guitar, Rhodes, low A) with a celesta 'ting' (A6 E7) |

## SFX events
naive = the event's level vs the voice stem (max momentary, LU); applied = naive - 8 dB + offsets; beds are integrated loudness. 'mix LUFS' = the event's max momentary at mix gain, before the -3 dB speech duck (compare: voice max momentary -9.6 LUFS, integrated -14.0 LUFS). Events SHOTS.md pins to a frame are placed on it unless the description says 'moved'; events SHOTS.md does not pin (tings, clicks, extra flag snaps) are chosen inside measured narration gaps.

## Speech-band masking check (key words)
For every word of words.json (window = word start .. end + 0.10 s): voice level minus SFX / music / bed (music + sfx) level, both band-passed 300-5000 Hz (the consonant / formant band), at mix gain after duck and limiter. 'worst 50 ms' = the smallest voice-minus-SFX margin over 50 ms frames inside the word. Rule from the bat short: SFX >= 12 dB under the voice in this band on every word (low sub content below 300 Hz is allowed, it does not mask consonants).

| word | time s | voice-SFX dB | worst 50 ms | voice-music dB | voice-bed dB |
|---|---|---|---|---|---|
| In | 0.00-0.22 | 29.0 | 29.3 | 31.9 | 27.3 |
| army | 3.00-3.36 | 31.6 | 23.1 | 20.9 | 20.5 |
| lost | 3.36-3.64 | 32.5 | 23.2 | 20.1 | 19.9 |
| stole | 4.82-5.18 | 32.0 | 22.1 | 22.6 | 22.0 |
| bucket | 5.40-5.56 | 25.3 | 51.9 | 16.6 | 16.1 |
| bucket | 7.50-7.74 | 25.1 | 38.1 | 18.4 | 17.7 |
| Bologna | 10.58-10.92 | 43.2 | 37.5 | 22.1 | 22.1 |
| Modena | 11.12-11.44 | 34.6 | 27.5 | 16.1 | 16.1 |
| Bologna | 11.94-12.24 | 42.0 | 32.3 | 23.7 | 23.7 |
| army | 12.56-12.82 | 35.2 | 27.9 | 24.4 | 24.1 |
| Modena | 15.50-15.92 | 33.7 | 19.6 | 20.3 | 20.1 |
| Luckily | 16.82-17.06 | 41.7 | 35.2 | 20.4 | 20.4 |
| Bologna | 17.30-17.86 | 39.1 | 26.7 | 19.2 | 19.2 |
| army | 18.78-19.18 | 31.7 | 33.3 | 18.5 | 18.3 |
| lost | 20.18-20.40 | 33.3 | 19.1 | 42.5 | 32.7 |
| bucket | 23.64-24.00 | 34.8 | 22.1 | 23.7 | 23.3 |
| Bologna | 24.30-24.72 | 28.3 | 18.1 | 14.0 | 13.8 |
| Modena | 27.66-27.92 | 32.4 | 22.8 | 25.7 | 24.9 |
| poet | 33.24-33.46 | 58.6 | 51.3 | 29.1 | 29.1 |
| bucket | 34.08-34.26 | 54.0 | 44.7 | 20.4 | 20.3 |
| bucket | 36.10-36.34 | 30.7 | 25.0 | 21.0 | 20.5 |
| opera | 39.54-39.90 | 29.5 | 18.5 | 23.0 | 22.1 |
| bucket | 45.66-45.88 | 23.6 | 20.0 | 19.5 | 18.1 |

All 147 words: minimum voice-SFX margin 16.5 dB ('it' @ 40.64 s); minimum voice-bed margin -2.4 dB ('it' @ 40.64 s). No word has the SFX within 12 dB.

| # | time s | frame | cue | what | naive | applied | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0 | amb_battlefield (bed) | the muddy valley: a breeze, a far crowd, a distant shout (shot 1) | -38 | -38.0 | -52.0 | +0.00 |
| 2 | 0.020 | 1 | battle_clash | @0-115 the two armies clash in a comic cloud: bonking shields and helmets (dark, low, under '1325, an Italian army lost a battle') | -23 | -29.0 | -43.0 | +0.00 |
| 3 | 3.833 | 115 | cheer_dark | @115 the little blue-green army cheers: a dark murmur of hurrahs (under 'a battle') | -27 | -33.0 | -47.0 | +0.00 |
| 4 | 4.100 | 123 | cheer_gap | @115 the cheer's clear voiced hurrahs (moved 8 f into the gap after 'battle,') | -14 | -20.0 | -34.0 | +0.00 |
| 5 | 4.680 | 140 | tiptoe_step | @140 tiptoeing steps toward the well 1/3 (soft dark pats, under 'the winners stole') | -29 | -35.0 | -49.0 | -0.20 |
| 6 | 4.833 | 145 | rope_creak | @145-155 the rope creaks as the bucket is lifted (dark, under 'stole a') | -24 | -30.0 | -44.0 | -0.10 |
| 7 | 4.850 | 146 | amb_well_square (bed) | the red city's square: a hushed breeze, sparrows (shot 1) | -40 | -40.0 | -54.0 | +0.00 |
| 8 | 4.860 | 146 | tiptoe_step | @146 tiptoeing steps toward the well 2/3 (soft dark pats, under 'the winners stole') | -29 | -35.0 | -49.0 | +0.10 |
| 9 | 5.040 | 151 | tiptoe_step | @151 tiptoeing steps toward the well 3/3 (soft dark pats, under 'the winners stole') | -29 | -35.0 | -49.0 | -0.10 |
| 10 | 5.167 | 155 | bucket_thud | @155 the bucket's wooden thud as it is hugged (dark, under 'a') | -25 | -31.0 | -45.0 | +0.00 |
| 11 | 5.620 | 169 | lift_ting | @162 a cute bell 'ting' as the bucket fills the frame (moved 8 f into the gap after 'bucket.') | -12 | -18.0 | -32.0 | +0.25 |
| 12 | 5.660 | 170 | bucket_clank | @162 the iron handle clanks and drips (moved 6 f into the gap after 'bucket.') | -19 | -25.0 | -39.0 | +0.10 |
| 13 | 5.967 | 179 | glow_swell | @179-225 the bucket glows: a hushed airy swell with soft glints (dark, under 'People still call it the war') | -24 | -30.0 | -44.0 | +0.00 |
| 14 | 7.850 | 236 | amb_two_cities (bed) | two hill-top cities across the valley: wind, far birds (shot 2) | -41 | -41.0 | -54.8 | +0.00 |
| 15 | 7.933 | 238 | flash_swell | reverse air swell into the white FLASH @238 (peaks on the frame, in the gap) | -9 | -15.0 | -29.0 | +0.00 |
| 16 | 7.953 | 238 | flash_pff | on the flash: a soft muffled 'pfoomf' (sub + dark air), not a bang | -7 | -13.0 | -27.0 | +0.00 |
| 17 | 9.367 | 281 | steam_puff | @281 the cities puff steam at each other (1/2; dark soft hiss, under 'rival cities') | -26 | -32.0 | -46.0 | -0.50 |
| 18 | 9.600 | 288 | steam_puff | @288 the cities puff steam at each other (2/2; dark soft hiss, under 'rival cities') | -26 | -32.0 | -46.0 | +0.50 |
| 19 | 10.567 | 317 | banner_bologna | @317 the red banner waves over Bologna (dark cloth 'fwap', under 'Bologna') | -26 | -32.0 | -46.0 | -0.50 |
| 20 | 11.133 | 334 | banner_modena | @334 the blue-green banner with a golden bucket over Modena (dark 'fwap', under 'Modena') | -26 | -32.0 | -46.0 | +0.50 |
| 21 | 11.750 | 352 | amb_gate (bed) | Bologna's gate: a big army's murmur and spear rattle (shot 3) | -37 | -37.0 | -51.0 | +0.00 |
| 22 | 12.567 | 377 | spear_forest | @377-410 the camera pulls back on the sea of spears: a soft rattle (dark, under 'army several times bigger') | -26 | -32.0 | -46.0 | +0.00 |
| 23 | 14.567 | 437 | army_stomp | @437 the army stomps out of the gate (1/5; dark boot thumps, under 'marched out to teach') | -22 | -28.0 | -42.0 | -0.10 |
| 24 | 14.937 | 448 | army_stomp | @448 the army stomps out of the gate (2/5; dark boot thumps, under 'marched out to teach') | -21 | -27.3 | -41.3 | +0.10 |
| 25 | 15.267 | 458 | finger_wag | @458-482 the captain wags a gloved finger (a dark cloth swish, under 'teach Modena') | -28 | -34.0 | -48.0 | -0.20 |
| 26 | 15.307 | 459 | army_stomp | @459 the army stomps out of the gate (3/5; dark boot thumps, under 'marched out to teach') | -21 | -26.6 | -40.6 | +0.00 |
| 27 | 15.677 | 470 | army_stomp | @470 the army stomps out of the gate (4/5; dark boot thumps, under 'marched out to teach') | -20 | -25.9 | -39.9 | +0.10 |
| 28 | 16.047 | 481 | army_stomp | @481 the army stomps out of the gate (5/5; dark boot thumps, under 'marched out to teach') | -19 | -25.2 | -39.2 | -0.10 |
| 29 | 16.600 | 498 | amb_charge (bed) | the battlefield: wind, distant banners (shot 4) | -39 | -39.0 | -53.0 | +0.00 |
| 30 | 16.833 | 505 | charge_march | @505-575 the red army charges proudly (dark marching thumps, under 'Luckily for Bologna, they had the bigger army') | -23 | -29.0 | -43.0 | +0.00 |
| 31 | 19.270 | 578 | pop_boing | @587 the little army pops up with a bounce (moved 9 f early into the gap before 'Unluckily'; picture @587) | -13 | -19.0 | -33.0 | +0.20 |
| 32 | 20.167 | 605 | domino_dark | @605-612 the red soldiers tumble like dominoes: a dark comic clatter (under 'lost anyway') | -22 | -28.0 | -42.0 | +0.00 |
| 33 | 20.400 | 612 | feather_droop | @612 the captain's feather droops: a soft airy sigh (dark, under 'anyway') | -28 | -34.0 | -48.0 | +0.30 |
| 34 | 20.860 | 626 | domino_bright | @605-612 the last bongs and the rolling helmets (moved 21 f into the gap after 'anyway,') | -14 | -20.0 | -34.0 | +0.00 |
| 35 | 20.950 | 628 | amb_well (bed) | the well in the square: a hush, birds, a distant crowd (shot 5) | -41 | -41.0 | -54.9 | +0.00 |
| 36 | 21.767 | 653 | cup_pop | @653 the little trophy cup pops up: a dark round 'bloop' (under 'trophy') | -27 | -33.0 | -47.0 | +0.10 |
| 37 | 22.150 | 664 | trophy_ping | @653 the golden trophy ping (moved 11 f into the gap after 'trophy,') | -15 | -21.0 | -35.0 | +0.15 |
| 38 | 22.620 | 679 | captain_step | @679 the captain strolls with the bucket swinging (1/4; a dark soft step, under 'winners took home a wooden') | -28 | -34.0 | -48.0 | -0.20 |
| 39 | 22.800 | 684 | bucket_swing | @684 the bucket swings on its rope: a dark handle clank (under 'took home' / 'wooden') | -27 | -33.0 | -47.0 | +0.15 |
| 40 | 22.970 | 689 | captain_step | @689 the captain strolls with the bucket swinging (2/4; a dark soft step, under 'winners took home a wooden') | -28 | -34.0 | -48.0 | +0.00 |
| 41 | 23.320 | 700 | captain_step | @700 the captain strolls with the bucket swinging (3/4; a dark soft step, under 'winners took home a wooden') | -28 | -34.0 | -48.0 | +0.20 |
| 42 | 23.433 | 703 | bucket_drip | @703-709 close-up of the dripping bucket: soft water drips (dark, under 'wooden bucket') | -29 | -35.0 | -49.0 | +0.00 |
| 43 | 23.450 | 704 | bucket_swing | @704 the bucket swings on its rope: a dark handle clank (under 'took home' / 'wooden') | -27 | -33.0 | -47.0 | +0.15 |
| 44 | 23.670 | 710 | captain_step | @710 the captain strolls with the bucket swinging (4/4; a dark soft step, under 'winners took home a wooden') | -28 | -34.0 | -48.0 | +0.00 |
| 45 | 24.300 | 729 | empty_well | @729-742 the sad empty well: a dangling rope creaks (dark, low, under 'a Bologna well') | -26 | -32.0 | -46.0 | -0.20 |
| 46 | 25.100 | 753 | amb_cathedral (bed) | Modena's cathedral tower: bells far off, a crowd murmur, a breeze (shot 6) | -40 | -40.0 | -54.0 | +0.00 |
| 47 | 25.500 | 765 | tower_hoist | @765-802 workers haul the bucket up the tower: a rope + pulley creak and timber thumps (dark, under 'hung it in the tower of their') | -21 | -27.0 | -41.0 | +0.00 |
| 48 | 26.333 | 790 | hook_thunk | @785-802 the bucket settles on its hook: a dark wooden knock (under 'tower of their') | -18 | -24.0 | -38.0 | +0.00 |
| 49 | 27.170 | 815 | hook_ting | @802 the bucket glows on its hook: a cute 'ting' (moved 13 f into the gap after 'cathedral,') | -15 | -21.0 | -35.0 | -0.20 |
| 50 | 27.220 | 817 | click_bright | @817 a tourist's phone shutter, clear (moved 12-15 f early into the gap before 'Modena') | -14 | -20.0 | -34.0 | -0.40 |
| 51 | 27.360 | 821 | click_bright | @821 a tourist's phone shutter, clear (moved 12-15 f early into the gap before 'Modena') | -14 | -20.0 | -34.0 | +0.40 |
| 52 | 27.667 | 830 | click_dark | @830 tourist shutter clicks (1/6; dark, soft, under 'Modena still shows it off today') | -28 | -34.0 | -48.0 | -0.50 |
| 53 | 27.933 | 838 | click_dark | @838 tourist shutter clicks (2/6; dark, soft, under 'Modena still shows it off today') | -28 | -34.0 | -48.0 | +0.40 |
| 54 | 28.000 | 840 | crowd_filein | @830-864 the crowd files in: soft footsteps and a murmur (dark, under 'Modena still shows') | -31 | -37.0 | -51.0 | +0.00 |
| 55 | 28.200 | 846 | click_dark | @846 tourist shutter clicks (3/6; dark, soft, under 'Modena still shows it off today') | -28 | -34.0 | -48.0 | -0.20 |
| 56 | 28.400 | 852 | click_dark | @852 tourist shutter clicks (4/6; dark, soft, under 'Modena still shows it off today') | -28 | -34.0 | -48.0 | +0.50 |
| 57 | 28.600 | 858 | click_dark | @858 tourist shutter clicks (5/6; dark, soft, under 'Modena still shows it off today') | -28 | -34.0 | -48.0 | +0.00 |
| 58 | 28.767 | 863 | click_dark | @863 tourist shutter clicks (6/6; dark, soft, under 'Modena still shows it off today') | -28 | -34.0 | -48.0 | -0.40 |
| 59 | 28.950 | 868 | amb_castle (bed) | the hill-top castle: wind and flags, sparrows (shot 7) | -41 | -41.0 | -55.0 | +0.00 |
| 60 | 29.067 | 872 | xf_air | soft air swell through the dissolve @872 | -23 | -29.0 | -43.0 | +0.00 |
| 61 | 29.833 | 895 | flag_flip | @895-929 the castle flag flips from red to blue-green: a dark cloth flap (under 'real war was about a') | -28 | -34.0 | -48.0 | +0.10 |
| 62 | 30.200 | 906 | castle_cheer | @906-929 tiny Modena soldiers cheer on the walls (a dark far murmur, under 'about a castle') | -29 | -35.0 | -49.0 | +0.30 |
| 63 | 30.500 | 915 | flag_flip2 | @915 the flag snaps taut: a second dark fwap (under 'about a') | -26 | -32.0 | -46.0 | +0.10 |
| 64 | 31.330 | 940 | flag_fwap_clear | @929 the last flag fwap (moved 11 f into the gap after 'castle,') | -15 | -21.0 | -35.0 | +0.20 |
| 65 | 31.500 | 945 | calendar_flip_clear | @953 the calendar leaf flips, clear (moved 7 f early into the gap after 'castle,') | -13 | -19.0 | -33.0 | +0.20 |
| 66 | 32.000 | 960 | season_whirl | @953-971 seasons and decades whirl: leaves flurry + a soft whoosh (dark, under 'three centuries later') | -27 | -33.0 | -47.0 | +0.00 |
| 67 | 33.100 | 993 | amb_desk (bed) | the poet's desk: room tone, a slow clock (shot 7) | -42 | -42.0 | -56.0 | +0.00 |
| 68 | 33.667 | 1010 | bulb_bwip | @1004-1022 the lightbulb pictogram lights up: a tiny dark 'bwip' (under 'decided the') | -28 | -34.0 | -48.0 | -0.20 |
| 69 | 34.533 | 1036 | quill_dark | @1036 the poet writes with a flourish: a dark steel-nib scratch (under 'funnier') | -22 | -28.0 | -42.0 | -0.20 |
| 70 | 35.000 | 1050 | quill_flourish | @1036 the flourish's clear scratch + full stop (moved 14 f into the gap after 'funnier.') | -12 | -18.0 | -32.0 | +0.00 |
| 71 | 35.300 | 1059 | amb_page (bed) | the glowing page: a hushed airy hum (shot 8) | -45 | -45.0 | -59.0 | +0.00 |
| 72 | 35.467 | 1064 | page_glow | @1064 the poet's page glows: a hushed airy shimmer (dark, under 'poem made the') | -23 | -29.0 | -43.0 | +0.00 |
| 73 | 36.100 | 1083 | bucket_pop | @1083 the tiny bucket pops out of the page (a dark round pop, under 'bucket') | -26 | -32.0 | -46.0 | +0.10 |
| 74 | 36.333 | 1090 | bucket_grow | @1083-1096 the bucket swells into a huge golden one: a dark low 'whoomp' (under 'cause') | -24 | -30.0 | -44.0 | +0.00 |
| 75 | 37.267 | 1118 | dust_puff | @1118 a puff of cartoon dust (dark, under 'war') | -24 | -30.0 | -44.0 | +0.00 |
| 76 | 37.620 | 1129 | page_sparkle | @1118 a tiny sparkle trail after the puff (moved 11 f into the gap after 'war,') | -20 | -26.0 | -40.0 | -0.20 |
| 77 | 38.330 | 1150 | sticker_stamp | @1144-1152 the sticker is stamped onto the page: a dark round THUD (nothing above ~420 Hz, under 'stuck') | -7 | -13.0 | -27.0 | +0.00 |
| 78 | 38.900 | 1167 | amb_opera (bed) | the little opera house: a hall murmur, room tone (shot 9) | -41 | -41.0 | -55.0 | +0.00 |
| 79 | 38.940 | 1168 | curtain_rise | @1170-1177 the curtain rises: a cloth swish + a rope pull (moved 7 f early into the gap before 'Even') | -19 | -25.0 | -39.0 | +0.00 |
| 80 | 39.533 | 1186 | aria | @1186 the singer belts out an aria: a soft synthesized soprano 'ahh' (held under 'opera was made about') | -14 | -20.0 | -34.0 | +0.00 |
| 81 | 40.167 | 1205 | note_pip | @1205 a musical-note pictogram floats up (1/3; dark round pip, under 'made about') | -28 | -34.0 | -48.0 | -0.40 |
| 82 | 40.317 | 1210 | note_pip | @1210 a musical-note pictogram floats up (2/3; dark round pip, under 'made about') | -28 | -34.0 | -48.0 | +0.00 |
| 83 | 40.367 | 1211 | applause_dark | @1211 the tiny balcony crowd applauds: a dark patter of claps (under 'about it') | -34 | -40.0 | -54.0 | +0.00 |
| 84 | 40.467 | 1214 | note_pip | @1214 a musical-note pictogram floats up (3/3; dark round pip, under 'made about') | -28 | -34.0 | -48.0 | +0.40 |
| 85 | 41.030 | 1231 | applause_clear | @1211 the applause opens up (moved 17 f into the gap after 'it.', fading before 'real') | -19 | -25.0 | -39.0 | +0.00 |
| 86 | 41.100 | 1233 | amb_dusk (bed) | the quiet valley at dusk: a soft breeze, far crickets (shot 10) | -41 | -41.0 | -54.9 | +0.00 |
| 87 | 41.167 | 1235 | xf_air | soft air swell through the dissolve @1235 | -23 | -29.0 | -43.0 | +0.00 |
| 88 | 42.400 | 1272 | tents_flap | @1242-1286 the armies' tents and banners flap in the dusk: a soft flutter (dark, under 'thousands of soldiers') | -29 | -35.0 | -49.0 | +0.30 |
| 89 | 43.933 | 1318 | soldiers_fade | @1318-1344 the soldiers shrink away to nothing: a soft falling whoosh (dark, under 'the only thing anyone') | -26 | -32.0 | -46.0 | +0.00 |
| 90 | 45.667 | 1370 | glint_ting | @1370 the bucket's final glint: a tiny very high 'ting' (E8, above the speech band, under 'bucket.') | -12 | -18.0 | -32.0 | -0.20 |
| 91 | 46.167 | 1385 | peek_thud | @1385 the little captain peeks over the rim: a soft wooden knock (after the last word) | -22 | -28.0 | -42.0 | +0.20 |
| 92 | 46.667 | 1400 | wink_ting | @1400 the captain winks at the camera: a small, very high 'ting' (E8) over a cute bell (A6) | -4 | -10.0 | -24.0 | +0.30 |
| 93 | 47.000 | 1410 | wink_sparkle | a tiny trail of bells after the wink (the end gap) | -15 | -21.0 | -35.0 | -0.20 |

## Events moved off their frame
Everything not listed here sits on its SHOTS.md frame (within 1-2 f), dark and low where it falls on a spoken word. Moved (picture frame -> placed time; negative = early):

| event | picture frames | placed | shift (f) | why |
|---|---|---|---|---|
| crowd cheer (clear, voiced) | 115 | 4.10 s (f123), the gap after 'battle,' | +8 | voiced hurrahs on 'a battle'; a dark murmur of cheering stays on 115 |
| bucket handle clank | 162 | 5.60 s (f168), the gap after 'bucket.' | +6 | tonal iron clank on 'a bucket'; the dark thud stays on 155 |
| cute 'ting' on the lift | 162 | 5.68 s (f170), the gap after 'bucket.' | +8 | bell tone on the word 'bucket' |
| steam puffs at the rival cities | 281-292 | dark on the frames | +0 | kept dark and low under 'rival cities' |
| domino clatter (bright half) | 605-612 | 20.86 s (f626), the gap after 'anyway,' | +21 | metal helmet bongs + rolling helmet on 'lost anyway'; a dark clatter stays on 605 |
| boing of the little army | 587 | 19.27 s (f578), the gap before 'Unluckily' | -9 | tonal boing on 'Unluckily' |
| trophy ping | 653 | 22.15 s (f664), the gap after 'trophy,' | +11 | glock ping on 'trophy'; a dark cup pop stays on 653 |
| hook glow ting | 802 | 27.17 s (f815), the gap after 'cathedral,' | +13 | bell tone on 'their cathedral' |
| camera clicks (bright pair) | 830-864 | 27.15-27.32 s (f815-820), the gap before 'Modena' | -12 | bright shutter transients on 'Modena still shows it off'; dark soft clicks stay on 830-862 |
| flag fwap + calendar flip (bright) | 929 / 953 | 31.33 / 31.50 s (f940 / f945), the gap after 'castle,' | +11 | paper / cloth transients on 'castle' and 'three'; dark versions stay on the frames |
| quill flourish (bright) | 1036 | 35.00 s (f1050), the gap after 'funnier.' | +14 | scratch band on 'funnier'; a dark scratch stays on 1036 |
| page sparkle | 1118 | 37.62 s (f1129), the gap after 'war,' | +11 | tonal sparkle on 'the whole war'; a dark dust puff stays on 1118 |
| curtain rise (bright) | 1177 | 39.00 s (f1170), the gap before 'Even' | -7 | cloth swish on 'Even' |
| applause (bright half) | 1211 | 40.95 s (f1228), the gap after 'it.' | +17 | hand claps on 'made about it'; a dark applause stays on 1211 |
| aria 'ahh' hint | 1186 | 39.54 s (f1186) ON the word 'opera', soft and dark | +0 | no gap exists; a synthesized 'ahh' held >= 12 dB under the voice |

## Verification
- Mix stream: `stream|sample_rate=48000|channels=2|bits_per_sample=24|duration_ts=2304000`
- exact length 2,304,000 samples, stereo: OK; voice/mix_final.wav identical to public/bucket/mix.wav: OK
- whisper small.en (int8, cpu) on voice.wav: "In 1325, an Italian army lost a battle, and the winners stole a bucket. People still call it the War of the Bucket. It was fought between two rival cities, Bologna and Modna. Bologna had an army several times bigger, so they marched out to teach Modna a lesson. Luckily for Bologna, they had the bigger army. Unluckily, they lost anyway. And as a trophy, the winners took home a wooden bucket from a Bologna well. They hung it in the tower of their cathedral, And Modena still shows it off today. The real war was about a castle, but three centuries later, a poet decided the bucket was funnier. His poem made the bucket the cause of the whole war, and the story stuck. Even an opera was made about it. A real war, thousands of soldiers, and the only thing anyone remembers is the bucket."
- whisper small.en on the mix: "In 1325, an Italian army lost a battle, and the winners stole a bucket. People still call it the war of the bucket. It was fought between two rival cities, Bologna and Modna. Bologna had an army several times bigger, so they marched out to teach Modna a lesson. Luckily for Bologna, they had the bigger army. Unluckily, they lost anyway, and as a trophy, the winners took home a wooden bucket from a Bologna well. They hung it in the tower of their cathedral, and Modna still shows it off today. The real war was about a castle, but three centuries later, a poet decided the bucket was funnier. His poem made the bucket the cause of the whole war, and the story stuck. Even an opera was made about it. A real war, thousands of soldiers, and the only thing anyone remembers is the bucket."
- word-level diff voice.wav -> mix: IDENTICAL
- word-level diff voice.wav -> voice stem alone (same voice, +master gain and limiter, no music / SFX): IDENTICAL
- word-level diff voice stem alone -> mix (what the music + SFX change): IDENTICAL
- SCRIPT.md words not literally in the voice-only transcript (whisper writes numbers as digits): []
- SCRIPT.md words not literally in the mix transcript: []
- '1325': voice-only probs [0.94], mix probs [0.95]
- 'bucket': voice-only probs [0.99, 0.97, 0.99, 0.96, 0.99, 1.0], mix probs [0.99, 0.99, 1.0, 0.97, 0.99, 1.0]
- 'bologna': voice-only probs [0.98, 1.0, 1.0, 1.0], mix probs [0.98, 1.0, 1.0, 1.0]
- 'modena': voice-only probs [0.81, 0.99, 0.74], mix probs [0.8, 0.99, 0.99]
- 'luckily': voice-only probs [0.99], mix probs [0.99]
- 'unluckily': voice-only probs [0.98], mix probs [0.97]
- 'trophy': voice-only probs [1.0], mix probs [1.0]
- 'cathedral': voice-only probs [0.86], mix probs [0.81]
- 'castle': voice-only probs [1.0], mix probs [1.0]
- 'poet': voice-only probs [1.0], mix probs [1.0]
- 'opera': voice-only probs [0.99], mix probs [0.99]

Key-word windows (~3.5 s around each word, voice.wav vs the voice stem alone vs the mix, same cut; edges snapped to the quietest 10 ms of the voice within +-0.8 s, whisper on voice.wav vs on the mix, same cut):

| word | window s | voice.wav | voice stem (mix gain + limiter) | mix | mix vs voice stem | key-word prob voice / stem / mix |
|---|---|---|---|---|---|---|
| 1325 | 0.00-3.12 | In 1325, an Italian... | In 1325, an Italian | In 1325, an Italian | IDENTICAL | [0.92] / [0.9] / [0.89] |
| bucket | 4.29-7.88 | and the winners stole a bucket. People still call it the war of the bucket. | and the winners stole a bucket. People still call it the war of the bucket. | And the winners stole a bucket. People still call it the war of the bucket. | IDENTICAL | [0.99, 0.99] / [0.99, 0.99] / [0.99, 0.96] |
| bucket | 5.73-8.86 | People still call it the war of the bucket was fought | People still call it the war of the bucket was fought | People still call it the war of the bucket was fought | IDENTICAL | [0.96] / [0.95] / [0.95] |
| bologna | 8.19-11.70 | It was fought between two rival cities, Bologna and Modena. | It was fought between two rival cities, Bologna and Modena. | was fought between two rival cities, Bologna and Modena. | word OK, context differs | [0.97] / [0.97] / [0.98] |
| modena | 8.86-13.35 | between two rival cities, Bologna and Modena. Bologna had an army several - | between two rival cities, Bologna and Modna. Bologna had an army several - | between two rival cities, Bologna and Modena. Bologna had an army several - | IDENTICAL | [0.7] / [0.77] / [0.76] |
| bologna | 10.46-14.11 | Bologna and Modna. Bologna had an army several times bigger. | Bologna and Modna, Bologna had an army several times bigger. | Bologna and Modna Bologna had an army several times bigger | IDENTICAL | [0.98, 1.0] / [0.98, 1.0] / [0.98, 0.8] |
| modena | 14.11-16.66 | So they marched out to teach Modena a lesson. | So they marched out to teach Modna a lesson. | So, they marched out to teach Modna a lesson. | IDENTICAL | [0.6] / [0.58] / [0.59] |
| luckily | 14.87-19.32 | out to teach Modena a lesson. Luckily for Bologna, they had the bigger army. | out to teach Modna a lesson. Luckily for Bologna, they had the bigger army. | out to teach Modena a lesson. Luckily for Bologna, they had the bigger army. | IDENTICAL | [0.99] / [0.98] / [0.98] |
| bologna | 16.48-19.32 | Luckily for Bologna, they had the bigger army. | Luckily for Bologna, they had the bigger army. | Luckily for Bologna, they had the bigger army. | IDENTICAL | [0.98] / [0.97] / [0.98] |
| unluckily | 18.09-20.99 | they had the bigger army. Unluckily, they lost anyway. | they had the bigger army. Unluckily, they lost anyway. | they had the bigger army. Unluckily, they lost anyway. | IDENTICAL | [0.96] / [0.95] / [0.96] |
| trophy | 19.38-23.94 | Unluckily, they lost anyway, and as a trophy, the winners took home a wooden buck - | Unluckily, they lost anyway, and as a trophy, the winners took home a wooden buck. | Unluckily, they lost anyway, and as a trophy, the winners took home a wooden buck | IDENTICAL | [1.0] / [1.0] / [1.0] |
| bucket | 21.27-25.05 | And as a trophy, the winners took home a wooden bucket from a bologna well. | And as a trophy, the winners took home a wooden bucket from a Bologna well. | And as a trophy, the winners took home a wooden bucket from a bologna well. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| bologna | 22.49-25.94 | The winners took home a wooden bucket from a Bologna well. They hung it. | The winners took home a wooden bucket from a Bologna well. They hung it. | The winners took home a wooden bucket from a Bologna well. They hung it. | IDENTICAL | [0.82] / [0.83] / [0.82] |
| cathedral | 25.05-29.26 | They hung it in the tower of their cathedral, and Modena still shows it off today. | They hung it in the tower of their cathedral, and Modena still shows it off today. | They hung it in the tower of their cathedral, and Modena still shows it off today. | IDENTICAL | [0.88] / [0.84] / [0.86] |
| modena | 25.24-29.26 | They hung it in the tower of their cathedral, and Modena still shows it off today. | They hung it in the tower of their cathedral, and Modena still shows it off today. | They hung it in the tower of their cathedral, and Modena still shows it off today. | IDENTICAL | [0.88] / [0.88] / [0.91] |
| castle | 29.26-32.88 | The real war was about a castle, but three centuries later... | The real war was about a castle, but three centuries later... | The real war was about a castle, but three centuries later... | IDENTICAL | [1.0] / [1.0] / [1.0] |
| poet | 31.45-35.03 | But three centuries later, a poet decided the bucket was funnier. | But three centuries later, a poet decided the bucket was funnier. | But three centuries later, a poet decided the bucket was funnier. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| bucket | 31.62-35.12 | But three centuries later, a poet decided the bucket was funnier. | But three centuries later, a poet decided the bucket was funnier. | But three centuries later, a poet decided the bucket was funnier. | IDENTICAL | [0.98] / [0.98] / [0.98] |
| bucket | 35.03-37.71 | His poem made the bucket the cause of the whole war. | His poem made the bucket the cause of the whole war. | His poem made the bucket the cause of the whole war. | IDENTICAL | [0.98] / [0.98] / [0.98] |
| opera | 37.71-40.82 | And the story stuck. Even an opera was made about it. | And the story stuck, even an opera was made about it. | And the story stuck. Even an opera was made about it. | IDENTICAL | [0.99] / [0.97] / [0.97] |
| bucket | 44.53-46.72 | anyone remembers is the bucket. | anyone remembers is the bucket. | anyone remembers is the bucket. | IDENTICAL | [0.97] / [0.97] / [0.96] |
