# The Pastry War - soundtrack cue sheet

All sound is original and synthesized in numpy/scipy: instruments in `instruments.py` (guitar pluck, Rhodes, upright bass, brushes, shaker, soft kick, vibes, celesta, pizzicato, pad, musette accordion from the shared kit; a muted trumpet in `music.py`), SFX in `sfx_pastry.py` (ship creaks, soft cartoon cannon booms, pastry boing, shop doorbell, tray crash, alarm bell + siren, scroll unroll, coin tower, bill stamp, hull knocks, brick pops, flag raise, tea cup, handshake, sigh, coin bag, montage ticks, bite crunch) with helpers from `sfx_bucket.py` / `sfx_moon.py` / `sfx_pig.py` / `sfx_gen.py` / `sfx_emu.py` / `sfx_bat.py` / `sfx_whale.py`; placed by `music.py` / `sfx.py` from `timeline.py` (frames from SHOTS.md), mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch, no time change). Rebuild everything + verify: `bash audio/build.sh` (mix only: `python3 audio/mix.py --fresh`).

## Files
| file | content |
|---|---|
| `public/pastry/mix.wav` = `voice/mix_final.wav` | final mix, 48 kHz, stereo, 24-bit, 2,208,000 samples = 46.000 s |
| `audio/out/stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain, after the master limiter's gain curve: voice + music + sfx = mix.wav |
| `audio/check.py` | verification: whisper transcription of voice.wav vs the mix (faster-whisper small.en), sample count |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.02 LUFS**, true peak **-1.30 dBTP**, LRA 1.6 LU, max momentary -10.1 LUFS, max short-term -13.1 LUFS; 0 samples at full scale
- Stems at mix gain: voice -13.9 LUFS (peak -0.8 dBFS, max momentary -10.1 LUFS), music -29.5 LUFS, sfx -31.0 LUFS (master gain +7.76 dB and the limiter gain curve, the same on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.3 dBTP): max gain reduction 7.12 dB, active (>0.1 dB) on 32.37 % of samples; inside speech: max 7.12 dB, 90th / 99th percentile 1.41 / 4.36 dB, active on 38.8 % of speech samples. This peak limiting is the only processing besides gain that reaches the narration (same approach as the emu and bat mixes): the TTS voice's true-peak-to-loudness ratio is too high to reach -14 LUFS at <= -1 dBTP with gain alone.
- Discontinuity check: 192 boundaries (start + end of every placed SFX event, every music cut / re-entry) checked on the SFX and music stems, 1 suspicious: 17.533 s xf_air start (+21.1 dB)

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.4 LUFS
  Loudness range:
    LRA:         1.6 LU
    Threshold: -34.4 LUFS
    LRA low:   -15.1 LUFS
    LRA high:  -13.5 LUFS
  True peak:
    Peak:       -1.3 dBFS
```

## Voice on top: per-section loudness
Key: words.json spans, widened by the voice's own measured activity. Music: -3 dB gentle duck under speech (attack 250 ms, release 600 ms) + +4 dB bloom in gaps >= 0.55 s; section gain set so the music sits -18.0 LU (+ per-section offset) under the voice over the spoken parts. SFX: -3 dB duck under speech (attack 30 ms, release 250 ms).
Columns: integrated LUFS per stem at mix gain; then over 400 ms windows centred on speech: median voice-music, median and 10th percentile voice-bed (bed = music + sfx); bloom = median music level in the gaps minus in speech (LU).

| section | time s | voice | music | sfx | voice-music (speech, med) | voice-bed med | voice-bed p10 | bloom |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-5.87 | -13.8 | -30.2 | -34.4 | 17.2 | 16.8 | 12.0 | 3.0 |
| shop | 5.87-13.33 | -13.9 | -31.3 | -38.2 | 17.4 | 17.2 | 13.0 | -0.9 |
| demand | 13.33-17.83 | -13.6 | -29.8 | -41.0 | 18.1 | 17.7 | 12.5 | 4.1 |
| bill | 17.83-23.00 | -14.1 | -31.9 | -31.4 | 17.4 | 17.0 | 12.8 | -2.1 |
| blockade | 23.00-26.50 | -13.4 | -30.8 | -41.0 | 17.3 | 16.9 | 11.9 | -3.5 |
| fortress | 26.50-32.00 | -14.1 | -31.7 | -43.6 | 17.4 | 17.2 | 12.0 | -4.5 |
| bombard | 32.00-34.83 | -13.9 | -25.7 | -32.0 | 17.4 | 15.9 | 13.6 | 12.4 |
| tea | 34.83-39.17 | -14.1 | -31.2 | -33.4 | 17.3 | 17.1 | 8.8 | 1.9 |
| montage | 39.17-42.07 | -13.8 | -29.0 | -37.4 | 17.9 | 17.1 | 10.5 | 2.0 |
| finale | 42.07-46.00 | -13.7 | -25.9 | -23.5 | 17.1 | 17.0 | 15.0 | 7.2 |

Music under the voice: median over the sections' speech windows **17.4 LU**; in the longer gaps (>= 0.55 s) the music's median momentary level is **10.7 LU** under the voice's integrated loudness.

Applied section gains (dB): hook -17.7, shop -20.6, demand -18.4, bill -20.4, blockade -19.1, fortress -19.3, bombard -13.4, tea -19.7, montage -15.2, finale -18.9. Music rides: 31.58-32.10 s -2.0 dB, 29.60-29.93 s -2.0 dB, 38.76-39.30 s -3.0 dB, 22.76-23.00 s -3.0 dB

Narration gaps (measured on voice.wav), where the louder hits and the music blooms go: 1.84-2.17, 5.24-5.86, 8.30-8.56, 13.14-13.46, 17.31-17.94, 22.55-22.97, 26.29-26.70, 29.62-29.92, 31.64-32.10, 34.35-34.96, 38.52-39.13, 39.70-40.02, 40.70-41.02, 41.83-42.08.

## Music map (laid-back 4/4 bolero lilt, 78 bpm, D minor with warm major lifts, a light French musette wink)
Fingerpicked nylon guitar (a 3+3+2 tresillo figure in the Mexican scenes), a soft musette accordion, warm Rhodes, round upright bass, brushes + shaker + a soft kick, pizzicato for the comic bits, vibes and celesta glints, a muted-trumpet 'wah' on the Unluckily turn (and again after 'navy.'), stops on the tray crash, the bill stamp and the coin bag, and a warm Dmaj9 resolve with a celesta 'ting' on the final wink. Theme PASTRY (D F E | A D C Bb A) on the accordion; all composed here (no existing melodies).

| time s | frame | music |
|---|---|---|
| 0.30 | 9 | HOOK: a quiet bolero lilt (Dm7 Bbmaj7 Gm7 A7), fingerpicked guitar in a 3+3+2 figure, upright bass, Rhodes, a shaker; an accordion note after 1838 |
| 5.22 | 157 | THE BOUNCE @157: four pizz notes (D A D A) as the pastries bounce after the cannon puff |
| 5.87 | 176 | FLASH @176: a reversed-vibes shimmer swells into the frame; the band stops on it |
| 6.00 | 180 | THE SHOP @180: the lilt starts - guitar, upright bass, Rhodes, brushes, soft kick, musette accordion (Dm7 Gm7 A7 Dm7) |
| 8.65 | 260 | THE STROLL @260: the PASTRY theme (D F E | A D C Bb A) on the accordion as the pastry cook strolls and the street pans by |
| 12.53 | 376 | THE CRASH @376: the music stops dead as the tray flies |
| 13.18 | 395 | after the crash: two sad falling pizz notes (D3 A2) in the gap |
| 13.55 | 406 | THE DEMAND @407: a grumbly Dm7 A7 pulse - bass, guitar, Rhodes; a pizz staccato walk under the king (@447) |
| 17.83 | 535 | THE EMERGENCY @487-535: a rising pizz heave (D F Ab B) into the dissolve; the groove fades at the XF |
| 17.92 | 538 | THE BILL @538 (XF): formal Gm7 A7 Dm7 Bbmaj7, guitar / bass / Rhodes / brushes / accordion; pizz ticks under the coin tower @559 |
| 22.30 | 669 | THE STAMP @669: the music stops dead on the bill stamp |
| 22.78 | 683 | after the stamp: a soft Dm7 shrug-chord in the gap before 'Mexico said no' |
| 23.05 | 692 | MEXICO SAYS NO @690: a firm bolero tresillo on Dm7 (guitar, bass, Rhodes) |
| 24.53 | 736 | THE FLEET @733: Gm7 A7 Dm7 in a low bolero, with four rising pizz steps as the ships line up |
| 26.72 | 802 | LUCKILY @801: the proud lift (Fmaj7 Bbmaj7 C7 Fmaj7), full band with the accordion |
| 29.62 | 889 | THE TURN @890: a tiny muted-trumpet 'wah-waah' (D C) in the gap before 'Unluckily' |
| 29.95 | 898 | UNLUCKILY @898: the band thins to guitar / bass / Rhodes on Dm7 |
| 31.60 | 948 | THE 'WAH' @948: a soft muted-trumpet 'wah-wah-waaah' (D C A, the last falling) after 'navy.' |
| 32.25 | 968 | THE BROADSIDE @966: a low sparse Dm7 pedal (bass, Rhodes, a few guitar notes), no drums, under the cannon booms |
| 33.77 | 1013 | THE FLAG @1013: a little pizz lift (D F A D) as the flag goes up; a warm Bbmaj7 chord blooms in the gap after 'port.' under the cheer |
| 35.03 | 1051 | THE TEA @1051: the relaxed lilt (Fmaj7 Dm7 Gm7 C7), guitar / bass / Rhodes / brushes / accordion |
| 36.50 | 1095 | THE HANDSHAKE @1095: a vibes arpeggio rises (C E G C E) as the dove appears |
| 38.27 | 1148 | THE COIN BAG @1148: the music stops dead as the bag thuds |
| 38.78 | 1163 | after 'pay.': a soft Dm7 shrug-chord (the resigned sigh) |
| 39.35 | 1180 | THE MONTAGE @1181: a hushed Dm7 A7 (bass, Rhodes, thin guitar) with three pizz ticks (D F A) in the narration gaps |
| 42.10 | 1263 | THE PULL-BACK @1262: the warm lilt returns (Bbmaj7 Gm7 Dm7 A7), accordion over the tiny table |
| 44.72 | 1342 | THE BITE @1340: the lilt thins out after the crunch and a warm Dmaj9 resolve blooms (rolled guitar, Rhodes, accordion, low D) |
| 45.33 | 1360 | THE WINK @1360: a celesta 'ting' (A6 E7) over the held Dmaj9 |

## SFX events
naive = the event's level vs the voice stem (max momentary, LU); applied = naive - 8 dB + offsets; beds are integrated loudness. 'mix LUFS' = the event's max momentary at mix gain, before the -3 dB speech duck (compare: voice max momentary -10.1 LUFS, integrated -13.9 LUFS). Events SHOTS.md pins to a frame are placed on it unless the description says 'moved'; events SHOTS.md does not pin (tings, clicks, extra flag snaps) are chosen inside measured narration gaps.

## Speech-band masking check (key words)
For every word of words.json (window = word start .. end + 0.10 s): voice level minus SFX / music / bed (music + sfx) level, both band-passed 300-5000 Hz (the consonant / formant band), at mix gain after duck and limiter. 'worst 50 ms' = the smallest voice-minus-SFX margin over 50 ms frames inside the word. Rule from the bat short: SFX >= 12 dB under the voice in this band on every word (low sub content below 300 Hz is allowed, it does not mask consonants).

| word | time s | voice-SFX dB | worst 50 ms | voice-music dB | voice-bed dB |
|---|---|---|---|---|---|
| In | 0.00-0.24 | 47.3 | 42.1 | 27.8 | 27.8 |
| France | 2.36-2.48 | 35.8 | 20.3 | 21.9 | 21.8 |
| Mexico | 3.32-3.80 | 31.7 | 23.8 | 11.8 | 11.7 |
| Mexico | 9.44-9.88 | 37.9 | 29.2 | 12.8 | 12.7 |
| damaged | 12.52-12.86 | 28.9 | 16.2 | 34.9 | 27.5 |
| France | 14.68-14.98 | 31.9 | 27.1 | 22.3 | 21.9 |
| France | 18.02-18.22 | 32.4 | 24.1 | 20.2 | 20.0 |
| 600 | 18.64-19.12 | 29.1 | 20.5 | 15.0 | 14.9 |
| pesos | 19.88-20.40 | 33.5 | 37.2 | 16.4 | 16.3 |
| Mexico | 23.02-23.28 | 34.8 | 28.3 | 19.8 | 19.7 |
| Mexico | 27.48-27.72 | 35.1 | 22.3 | 18.1 | 18.0 |
| fortress | 28.22-28.52 | 34.3 | 23.2 | 21.1 | 20.9 |
| fortress | 33.12-33.46 | 27.7 | 17.8 | 19.6 | 19.0 |
| Britain | 35.54-35.66 | 57.1 | 49.9 | 25.8 | 25.8 |
| peace | 36.50-36.84 | 27.6 | 13.9 | 14.4 | 14.2 |
| Mexico | 37.32-37.70 | 39.9 | 26.4 | 20.6 | 20.5 |
| agreed | 37.70-38.08 | 32.0 | 22.2 | 21.3 | 20.9 |
| damaged | 42.90-43.40 | 50.5 | 43.3 | 18.5 | 18.4 |

All 115 words: minimum voice-SFX margin 13.2 dB ('It' @ 5.86 s); minimum voice-bed margin 9.5 dB ('near' @ 9.22 s). No word has the SFX within 12 dB.

| # | time s | frame | cue | what | naive | applied | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0 | amb_sea (bed) | the open sea: swells, a breeze, a creaking hull (shot 1) | -37 | -37.0 | -50.9 | +0.00 |
| 2 | 0.020 | 1 | sails_creak | @0-71 the frigate's timbers and rigging creak as it rolls (dark, low, under 'In 1838') | -26 | -29.0 | -42.9 | +0.00 |
| 3 | 2.367 | 71 | flags_wave | @71-100 the flags wave (a soft dark flutter, under 'France went to war with Mexico') | -29 | -32.0 | -45.9 | +0.30 |
| 4 | 4.633 | 139 | cannon_boom | @139 the ship's cannon fires a puff at the pastry tray: a soft cartoon 'whoomp' (sub only, under 'pastries') | -9 | -12.0 | -25.9 | +0.00 |
| 5 | 4.663 | 140 | cannon_puff | @139 the cannon's puff of smoke (dark, airy, under 'pastries') | -27 | -30.0 | -43.9 | -0.30 |
| 6 | 4.800 | 144 | pastry_pat | @144 the pastries wobble on the tray (1/2; a dark soft pat, under 'some pastries') | -29 | -32.0 | -45.9 | -0.20 |
| 7 | 4.950 | 148 | pastry_pat | @148 the pastries wobble on the tray (2/2; a dark soft pat, under 'some pastries') | -29 | -32.0 | -45.9 | +0.20 |
| 8 | 5.180 | 155 | pastry_boing | @139-165 the pastries bounce: a cute springy boing (moved 16 f into the gap after 'pastries.') | -16 | -19.0 | -32.9 | +0.20 |
| 9 | 5.750 | 172 | amb_street (bed) | a sunny Mexico City street: a hushed breeze, sparrows, a far murmur (shot 2) | -40 | -40.0 | -53.9 | +0.00 |
| 10 | 5.867 | 176 | flash_swell | reverse air swell into the white FLASH @176 (peaks on the frame, in the gap) | -9 | -12.0 | -25.9 | +0.00 |
| 11 | 5.887 | 176 | flash_pff | on the flash: a soft muffled 'pfoomf' (sub + dark air), not a bang | -7 | -10.0 | -23.9 | +0.00 |
| 12 | 6.620 | 199 | cook_step | @199 Remontel steps out of his shop (1/3; a dark soft step, under 'French pastry cook named') | -29 | -32.0 | -45.9 | -0.20 |
| 13 | 6.980 | 209 | cook_step | @209 Remontel steps out of his shop (2/3; a dark soft step, under 'French pastry cook named') | -29 | -32.0 | -45.9 | +0.10 |
| 14 | 7.340 | 220 | cook_step | @220 Remontel steps out of his shop (3/3; a dark soft step, under 'French pastry cook named') | -29 | -32.0 | -45.9 | -0.10 |
| 15 | 9.000 | 270 | street_pan | @270-296 the camera pans along the arched street: a soft dark air drift (under 'shop near Mexico City') | -29 | -32.0 | -45.9 | +0.20 |
| 16 | 11.033 | 331 | door_burst | @331 the officers burst in: a dark wooden bump (under 'Mexican') | -26 | -29.0 | -42.9 | +0.00 |
| 17 | 11.167 | 335 | officer_laugh | @331-356 the officers laugh guiltily (a dark low murmur of chuckles, under 'Mexican army officers') | -31 | -34.0 | -47.9 | +0.20 |
| 18 | 12.533 | 376 | tray_crash_low | @376 the tray of pastries goes flying: a dark thump + muffled splat (under 'damaged') | -15 | -18.0 | -31.9 | +0.00 |
| 19 | 13.230 | 397 | tray_crash_high | @376 the tray's tinny clatter + squishy splat (moved 21 f into the gap after 'it.') | -14 | -17.0 | -30.9 | -0.10 |
| 20 | 13.250 | 398 | amb_court (bed) | the shop, then the king's court: room tone, a few murmuring ministers (shot 3) | -41 | -41.0 | -54.9 | +0.00 |
| 21 | 13.260 | 398 | shop_doorbell | @376 the shop doorbell jangles as the door swings (moved 22 f into the gap after 'it.') | -22 | -25.0 | -38.9 | +0.30 |
| 22 | 13.567 | 407 | coin_bag_shake | @407-415 Remontel shakes his coin bag: a dark chink (under 'wanted money') | -29 | -32.0 | -45.9 | -0.20 |
| 23 | 14.667 | 440 | king_gasp | @440 the king gasps: a soft breath-in (dark, under 'France') | -29 | -32.0 | -45.9 | +0.00 |
| 24 | 14.967 | 449 | siren_wail | @449-498 the alarm siren wails (a rounded wail, low-passed, under 'decided that was a national') | -24 | -27.0 | -40.9 | +0.10 |
| 25 | 15.067 | 452 | alarm_dark | @449-498 the red alarm bell rings (a dark ringing clapper, under 'decided that was a national') | -27 | -30.0 | -43.9 | -0.20 |
| 26 | 16.000 | 480 | ministers_rush | @487-498 ministers rush around with scrolls: soft dark scurrying (under 'national') | -33 | -36.0 | -49.9 | +0.00 |
| 27 | 16.233 | 487 | excl_pop | @487-498 a giant exclamation pictogram pops: a dark round 'bloop' (under 'national emergency') | -29 | -32.0 | -45.9 | +0.10 |
| 28 | 17.220 | 517 | alarm_clear | @449-498 the alarm bell rings out clear (moved 19 f into the gap after 'emergency.') | -17 | -20.0 | -33.9 | -0.20 |
| 29 | 17.700 | 531 | amb_council (bed) | the council room: hushed room tone, a murmur of officials (shot 4) | -41 | -41.0 | -54.9 | +0.00 |
| 30 | 17.833 | 535 | xf_air | soft air swell through the dissolve @535 | -23 | -26.0 | -39.9 | +0.00 |
| 31 | 18.033 | 541 | scroll_unroll | @541-559 the official unrolls the giant scroll across the floor (a dark papery whirr, under 'France demanded') | -25 | -28.0 | -41.9 | +0.10 |
| 32 | 18.633 | 559 | coin_tower | @559-596 big gold coins stack into a tower (dark soft clinks climbing, under '600,000') | -26 | -29.0 | -42.9 | +0.20 |
| 33 | 20.450 | 614 | coin_cascade | @596 the last coins clatter on the tower (moved 18 f onto the quiet word 'and', low-passed) | -23 | -26.0 | -39.9 | -0.20 |
| 34 | 20.967 | 629 | check_tick | @629-640 the pastry-shop line item is ticked off (a dark tiny 'tk', under 'pastry shop') | -29 | -32.0 | -45.9 | +0.20 |
| 35 | 22.300 | 669 | bill_stamp_low | @669 the bill stamp slams down: a dark round THUD (nothing above ~350 Hz, under 'bill') | -7 | -10.0 | -23.9 | +0.00 |
| 36 | 22.530 | 676 | bill_stamp_high | @669 the stamp's slap and ink 'chk' (moved 7 f into the gap after 'bill.') | -12 | -15.0 | -28.9 | +0.00 |
| 37 | 22.900 | 687 | amb_harbour (bed) | the balcony, then the blockaded harbour: sea swell + wind (shot 5) | -38 | -38.0 | -51.9 | +0.00 |
| 38 | 23.100 | 693 | head_shake | @691-710 the official shakes his head and crosses his arms (a dark cloth swish, under 'Mexico said no') | -29 | -32.0 | -45.9 | -0.30 |
| 39 | 23.667 | 710 | x_pop | @710 the big X pictogram pops: a dark round 'bloop' (under 'no') | -28 | -31.0 | -44.9 | +0.20 |
| 40 | 24.433 | 733 | harbour_surf | @733-776 the harbour opens: rolling waves under the line of warships (dark, under 'French warships blockaded') | -28 | -31.0 | -44.9 | +0.00 |
| 41 | 24.833 | 745 | hull_knock | @745 warship hulls knock together as the wall forms (1/3; dark timber knock, under 'blockaded its') | -23 | -26.0 | -39.9 | -0.50 |
| 42 | 25.233 | 757 | hull_knock | @757 warship hulls knock together as the wall forms (2/3; dark timber knock, under 'blockaded its') | -22 | -25.0 | -38.9 | +0.00 |
| 43 | 25.533 | 766 | hull_knock | @766 warship hulls knock together as the wall forms (3/3; dark timber knock, under 'blockaded its') | -21 | -24.0 | -37.9 | +0.50 |
| 44 | 26.200 | 786 | amb_fortress (bed) | the fortress on its reef: waves against rock, a breeze, flags (shot 6) | -39 | -39.0 | -52.9 | +0.00 |
| 45 | 26.220 | 787 | ship_horn | @776 the fleet's wall is complete: a warm low ship's horn toot (moved 11 f into the gap after 'ports.') | -14 | -17.0 | -30.9 | +0.00 |
| 46 | 26.700 | 801 | fortress_flag | @801-868 the Mexican flag flaps over the fortress (a soft dark flutter, under 'Luckily, Mexico had a fortress') | -29 | -32.0 | -45.9 | -0.30 |
| 47 | 28.200 | 846 | commander_salute | @847 the commander salutes: a dark heel click and swish (under 'fortress') | -29 | -32.0 | -45.9 | +0.10 |
| 48 | 29.500 | 885 | amb_rowboat (bed) | the empty harbour: lapping water, a thin breeze (shot 6) | -41 | -41.0 | -54.9 | +0.00 |
| 49 | 30.733 | 922 | rowboat_creak | @922-939 the lone rowboat drifts: a soft oarlock creak and lapping (dark, under 'almost no') | -29 | -32.0 | -45.9 | -0.20 |
| 50 | 31.033 | 931 | plume_droop | @931 the commander's plume droops: a soft airy sigh (dark, under 'no') | -29 | -32.0 | -45.9 | +0.30 |
| 51 | 31.680 | 950 | cricket | @939 a single cricket chirps in the emptiness (moved 11 f into the gap after 'navy.') | -18 | -21.0 | -34.9 | -0.30 |
| 52 | 32.000 | 960 | amb_smoke (bed) | the smoky bombarded harbour: a low wind, fading crowd (shot 7) | -40 | -40.0 | -53.9 | +0.00 |
| 53 | 32.200 | 966 | broadside_boom | @966 warship cannon 1/4 fires a cartoon broadside: a round soft 'whoomp' (sub only, under 'French bombarded the fortress') | -11 | -14.0 | -27.9 | -0.50 |
| 54 | 32.240 | 967 | broadside_puff | @966 the cannon's big cartoon smoke puff 1/4 (dark, airy) | -28 | -31.0 | -44.9 | -0.50 |
| 55 | 32.467 | 974 | broadside_boom | @974 warship cannon 2/4 fires a cartoon broadside: a round soft 'whoomp' (sub only, under 'French bombarded the fortress') | -12 | -15.0 | -28.9 | +0.40 |
| 56 | 32.507 | 975 | broadside_puff | @974 the cannon's big cartoon smoke puff 2/4 (dark, airy) | -28 | -31.0 | -44.9 | +0.40 |
| 57 | 32.700 | 981 | broadside_boom | @981 warship cannon 3/4 fires a cartoon broadside: a round soft 'whoomp' (sub only, under 'French bombarded the fortress') | -13 | -16.0 | -29.9 | -0.20 |
| 58 | 32.740 | 982 | broadside_puff | @981 the cannon's big cartoon smoke puff 3/4 (dark, airy) | -28 | -31.0 | -44.9 | -0.20 |
| 59 | 32.933 | 988 | broadside_boom | @988 warship cannon 4/4 fires a cartoon broadside: a round soft 'whoomp' (sub only, under 'French bombarded the fortress') | -14 | -17.0 | -30.9 | +0.50 |
| 60 | 32.973 | 989 | broadside_puff | @988 the cannon's big cartoon smoke puff 4/4 (dark, airy) | -28 | -31.0 | -44.9 | +0.50 |
| 61 | 33.133 | 994 | bricks_dark | @994-1013 stone-block bricks pop out of the fortress like toys (a dark pattering of tonks, under 'fortress and took') | -25 | -28.0 | -41.9 | +0.00 |
| 62 | 33.767 | 1013 | flag_raise | @1013-1024 the French flag is hauled up the harbour tower (a dark pulley ratchet + cloth snap, under 'took the') | -27 | -30.0 | -43.9 | +0.20 |
| 63 | 33.833 | 1015 | sailors_cheer_dark | @1013-1024 the sailors cheer (a dark murmur of hurrahs, under 'took the port') | -29 | -32.0 | -45.9 | +0.10 |
| 64 | 34.360 | 1031 | bricks_land | @994-1013 the last bricks land (moved 18 f into the gap after 'port.') | -20 | -23.0 | -36.9 | +0.00 |
| 65 | 34.400 | 1032 | cheer_clear | @1013-1024 the cheer opens up (moved 19 f into the gap after 'port.') | -16 | -19.0 | -32.9 | +0.10 |
| 66 | 34.800 | 1044 | amb_tea (bed) | the diplomat's tea table: room tone, a clock, a sparrow (shot 8) | -42 | -42.0 | -55.9 | +0.00 |
| 67 | 34.850 | 1046 | cup_clink | @1051-1066 the diplomat's teacup clinks on its saucer (moved 6 f early into the gap before 'Finally') | -17 | -20.0 | -33.9 | +0.20 |
| 68 | 35.120 | 1054 | diplomat_step | @1054 the diplomat strolls in with his umbrella (1/2; a dark step + tap, under 'Finally, Britain') | -29 | -32.0 | -45.9 | +0.10 |
| 69 | 35.380 | 1061 | diplomat_step | @1061 the diplomat strolls in with his umbrella (2/2; a dark step + tap, under 'Finally, Britain') | -29 | -32.0 | -45.9 | +0.30 |
| 70 | 36.500 | 1095 | handshake | @1095 the admiral and commander shake hands over the treaty (a dark cloth grab + pumps, under 'peace') | -28 | -31.0 | -44.9 | +0.00 |
| 71 | 36.933 | 1108 | dove_wings | @1100-1120 the dove pictogram appears (a dark soft wing flap, under 'and Mexico') | -30 | -33.0 | -46.9 | +0.30 |
| 72 | 37.500 | 1125 | sigh_dark | @1120-1148 the Mexican official sighs and pushes the coin bag (a dark breath, under 'Mexico agreed to') | -29 | -32.0 | -45.9 | +0.20 |
| 73 | 38.267 | 1148 | bag_thud | @1148 the coin bag thuds on the table: a dark round thud (sub only, under 'pay') | -10 | -13.0 | -26.9 | +0.00 |
| 74 | 38.560 | 1157 | coin_jingle | @1148 the coins jingle in the bag (moved 9 f into the gap after 'pay.') | -15 | -18.0 | -31.9 | -0.20 |
| 75 | 38.800 | 1164 | sigh_clear | @1148-1175 the relieved sigh, clear (moved 16 f into the gap after 'pay.') | -22 | -25.0 | -38.9 | +0.20 |
| 76 | 39.000 | 1170 | amb_montage (bed) | the montage: a hushed room tone (shot 9) | -45 | -45.0 | -58.9 | +0.00 |
| 77 | 39.167 | 1175 | xf_air | soft air swell through the dissolve @1175 | -23 | -26.0 | -39.9 | +0.00 |
| 78 | 39.280 | 1178 | tick_clear | @1181 montage tick 1/3, clear (moved -3 f into the gap before the word) | -17 | -20.0 | -33.9 | -0.30 |
| 79 | 39.367 | 1181 | tick_dark | @1181 montage tick 1/3 on the cut (dark, soft, under the word) | -29 | -32.0 | -45.9 | -0.30 |
| 80 | 39.930 | 1198 | tick_clear | @1203 montage tick 2/3, clear (moved -5 f into the gap before the word) | -17 | -20.0 | -33.9 | +0.00 |
| 81 | 40.100 | 1203 | tick_dark | @1203 montage tick 2/3 on the cut (dark, soft, under the word) | -29 | -32.0 | -45.9 | +0.00 |
| 82 | 40.550 | 1216 | shrink_pop | @1216 a montage picture shrinks into a tiny icon (1/2; a quick 'bwip', in a gap) | -20 | -23.0 | -36.9 | -0.20 |
| 83 | 40.970 | 1229 | tick_clear | @1233 montage tick 3/3, clear (moved -4 f into the gap before the word) | -17 | -20.0 | -33.9 | +0.30 |
| 84 | 41.100 | 1233 | tick_dark | @1233 montage tick 3/3 on the cut (dark, soft, under the word) | -29 | -32.0 | -45.9 | +0.30 |
| 85 | 41.700 | 1251 | shrink_pop | @1251 a montage picture shrinks into a tiny icon (2/2; a quick 'bwip', in a gap) | -20 | -23.0 | -36.9 | +0.20 |
| 86 | 42.000 | 1260 | amb_shop (bed) | Remontel's shop, warm and quiet: room tone, a slow clock (shot 9) | -42 | -42.0 | -55.8 | +0.00 |
| 87 | 42.067 | 1262 | pullback | @1262-1287 the camera pulls back to the tiny table (a soft dark air drift, under 'all because somebody') | -28 | -31.0 | -44.9 | +0.00 |
| 88 | 43.600 | 1308 | candle_glow | @1308-1317 the lone cream pastry's candle glows (a dark tiny shimmer, under 'a pastry shop') | -30 | -33.0 | -46.9 | +0.00 |
| 89 | 44.500 | 1335 | cook_pop | @1335 Remontel pops up behind the pastry (a round 'bloop', after the last word) | -20 | -23.0 | -36.9 | +0.10 |
| 90 | 44.667 | 1340 | bite_crunch | @1340 Remontel's satisfied bite: a crisp flaky crunch, a cream squish and a chomp (after the last word) | -8 | -11.0 | -24.9 | +0.00 |
| 91 | 45.333 | 1360 | wink_ting | @1360 Remontel winks at the camera: a small, very high 'ting' (E8) over a cute bell (A6) | -4 | -7.0 | -20.9 | +0.30 |
| 92 | 45.620 | 1369 | wink_sparkle | a tiny trail of bells after the wink (the end gap) | -16 | -19.0 | -32.9 | -0.20 |

## Events moved off their frame
Everything not listed here sits on its SHOTS.md frame (within 1-2 f), dark and low where it falls on a spoken word. Moved (picture frame -> placed time; negative = early):

| event | picture frames | placed | shift (f) | why |
|---|---|---|---|---|
| pastry boing (bright) | 139-165 | 5.18 s (f155), the gap after 'pastries.' | +16 | tonal springy boing on 'pastries'; a dark soft pat stays on the frames |
| tray crash, clear half + shop doorbell | 376 | 13.23 / 13.26 s (f397 / f398), the gap after 'it.' | +21 | tinny tray clatter and bell jangle on 'damaged'; a dark thump + muffled splat stay on 376 |
| alarm bell rings (clear) | 449-498 | 17.22 s (f517), the gap after 'emergency.' | +19 | tonal bell on 'decided that was a national emergency'; a dark siren wail stays on the frames |
| coin cascade (bright) | 596 | 20.45 s (f614), on the quiet word 'and', low-passed | +18 | bright clinks on 'pesos'; the dark coin tower stays on 559-596 |
| bill stamp, slap half | 669 | 22.53 s (f676), the gap after 'bill.' | +7 | slap + ink 'chk' on 'bill'; the dark thud stays on 669 |
| ship horn toot | 776 | 26.22 s (f787), the gap after 'ports.' | +11 | tonal horn on 'ports'; dark hull knocks stay on 752-776 |
| cricket chirp | 939 | 31.68 s (f950), the gap after 'navy.' | +11 | 4.5 kHz chirp on 'navy'; the lone-rowboat water creak stays on 922-939 |
| bricks landing (clear half) | 994-1013 | 34.36 s (f1031), the gap after 'port.' | +18 | stone tonks on 'fortress and took'; a dark shower stays on the frames |
| cheer (clear) | 1013-1024 | 34.40 s (f1032), the gap after 'port.' | +19 | voiced hurrahs on 'took the port'; a dark murmur of cheering stays on the frames |
| tea cup clink | 1051-1066 | 34.85 s (f1045), the gap before 'Finally' | -6 | china clink on 'Finally, Britain' |
| coin bag jingle (clear) | 1148 | 38.56 s (f1157), the gap after 'pay.' | +9 | coin chk-ching on 'pay'; the dark thud stays on 1148 |
| relieved sigh (clear) | 1120-1148 | 38.80 s (f1164), the gap after 'pay.' | +16 | a dark sigh stays under 'Mexico agreed to pay'; the clear breath lands in the gap |
| montage ticks (clear) | 1181 / 1203 / 1233 | 39.28 / 39.93 / 40.97 s (f1178 / f1198 / f1229) | -3 | clear ticks land just before each cut, inside the gaps; dark ticks stay on the frames |
| montage shrink pops (clear) | 1195-1260 | 40.55 / 41.70 s (f1216 / f1251) | +0 | icon pops inside the gaps before / after 'bombardment' |

## Verification
- Mix stream: `stream|sample_rate=48000|channels=2|bits_per_sample=24|duration_ts=2208000`
- exact length 2,208,000 samples, stereo: OK; voice/mix_final.wav identical to public/pastry/mix.wav: OK
- whisper small.en (int8, cpu) on voice.wav: "In 1838, France went to war with Mexico, over some pastries. It started with a French pastry cook named Romontal. He ran a shop near Mexico City and said Mexican army officers had damaged it. He wanted money, and France decided that was a national emergency. France demanded 600 ,000 pesos, and a pastry shop was part of the bill. Mexico said no, so French warships blockaded its ports. Luckily, Mexico had a fortress guarding Veracruz. Unluckily, it had almost no navy. The French bombarded the fortress and took the port. Finally, Britain stepped in to make peace and Mexico agreed to pay. Warships, a blockade, a bombardment, all because somebody damaged a pastry shop."
- whisper small.en on the mix: "In 1838, France went to war with Mexico over some pastries. It started with a French pastry cook named Romontal. He ran a shop near Mexico City and said Mexican army officers had damaged it. He wanted money and France decided that was a national emergency. France demanded 600 ,000 pesos and a pastry shop was part of the bill. Mexico said no, so French warships blockaded its ports. Luckily, Mexico had a fortress guarding Veracruz. Unluckily, it had almost no navy. The French bombarded the fortress and took the port. Finally, Britain stepped in to make peace, and Mexico agreed to pay. Warships? A blockade? A bombardment? All because somebody damaged a pastry shop."
- word-level diff voice.wav -> mix: IDENTICAL
- word-level diff voice.wav -> voice stem alone (same voice, +master gain and limiter, no music / SFX): - romontal + remental
- word-level diff voice stem alone -> mix (what the music + SFX change): - remental + romontal
- SCRIPT.md words not literally in the voice-only transcript (whisper writes numbers as digits): ['remontel', 'six', 'hundred', 'thousand']
- SCRIPT.md words not literally in the mix transcript: ['remontel', 'six', 'hundred', 'thousand']
- '1838': voice-only probs [0.93], mix probs [0.92]
- 'france': voice-only probs [0.99, 1.0, 1.0], mix probs [0.99, 1.0, 0.99]
- 'mexico': voice-only probs [1.0, 0.98, 0.99, 1.0, 1.0], mix probs [1.0, 0.98, 0.99, 1.0, 1.0]
- 'pastries': voice-only probs [0.99], mix probs [0.99]
- 'remontel': voice-only probs [], mix probs []
- 'damaged': voice-only probs [1.0, 1.0], mix probs [1.0, 0.99]
- '600': voice-only probs [0.96], mix probs [0.97]
- 'pesos': voice-only probs [0.98], mix probs [0.98]
- 'luckily': voice-only probs [0.99], mix probs [0.99]
- 'unluckily': voice-only probs [0.98], mix probs [0.77]
- 'fortress': voice-only probs [0.99, 1.0], mix probs [1.0, 0.99]
- 'veracruz': voice-only probs [0.96], mix probs [0.95]
- 'britain': voice-only probs [1.0], mix probs [1.0]

Key-word windows (~3.5 s around each word, voice.wav vs the voice stem alone vs the mix, same cut; edges snapped to the quietest 10 ms of the voice within +-0.8 s, whisper on voice.wav vs on the mix, same cut):

| word | window s | voice.wav | voice stem (mix gain + limiter) | mix | mix vs voice stem | key-word prob voice / stem / mix |
|---|---|---|---|---|---|---|
| 1838 | 0.00-2.13 | in 1 ,838. | in 1 ,838. | in 1 ,838. | IDENTICAL | [] / [] / [] |
| france | 0.00-3.95 | In 1838, France went to war with Mexico. | In 1838, France went to war with Mexico. | In 1838, France went to war with Mexico. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| mexico | 1.88-5.32 | France went to war with Mexico over some pastries. | France went to war with Mexico over some pastries. | France went to war with Mexico over some pastries. | IDENTICAL | [1.0] / [0.99] / [1.0] |
| pastries | 3.92-5.83 | over some pastries. | over some pastries. | over some pastries. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| remontel | 5.45-10.43 | It started with a French pastry cook named Romontal. He ran a shop near Mexico City. | It started with a French pastry cook named Romontal. He ran a shop near Mexico City. | It started with a French pastry cook named Romanto. He ran a shop near Mexico City. | missing in the voice stem too (whisper window artifact) | [] / [] / [] |
| mexico | 8.34-11.65 | He ran a shop near Mexico City and said Mexican... | He ran a shop near Mexico City and said Mexican... | He ran a shop near Mexico City and said Mexican... | IDENTICAL | [0.99] / [0.98] / [0.99] |
| damaged | 11.65-14.36 | army officers had damaged it. He wanted money. | army officers had damaged it. He wanted money. | army officers had damaged it. He wanted money. | IDENTICAL | [1.0] / [1.0] / [0.99] |
| france | 13.14-15.79 | He wanted money, and France decided that | He wanted money, and France decided that | He wanted money, and France decided that | IDENTICAL | [0.94] / [0.97] / [0.95] |
| france | 15.79-20.47 | was a national emergency. France demanded 600 ,000 pesos. | was a national emergency. France demanded 600 ,000 pesos. | was a national emergency. France demanded 600 ,000 pesos. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| 600 | 17.42-20.47 | France demanded 600 ,000 pesos. | France demanded 600 ,000 pesos. | France demanded 600 ,000 pesos. | IDENTICAL | [0.95] / [0.96] / [0.95] |
| pesos | 17.59-22.64 | France demanded 600 ,000 pesos, and a pastry shop was part of the bill. | France demanded 600 ,000 pesos, and a pastry shop was part of the bill. | France demanded 600 ,000 pesos, and a pastry shop was part of the bill. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| mexico | 21.88-24.10 | part of the bill. Mexico said no. | part of the bill. Mexico said no. | part of the bill. Mexico said no. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| luckily | 25.88-29.22 | Luckily, Mexico had a fortress guarding Veracruz. | Luckily, Mexico had a fortress guarding Veracruz. | Luckily, Mexico had a fortress guarding Veracruz. | IDENTICAL | [0.44] / [0.41] / [0.6] |
| mexico | 26.37-29.69 | Luckily, Mexico had a fortress guarding Veracruz. | Luckily, Mexico had a fortress guarding Veracruz. | Luckily, Mexico had a fortress guarding Veracruz. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| fortress | 26.37-29.69 | Luckily, Mexico had a fortress guarding Veracruz. | Luckily, Mexico had a fortress guarding Veracruz. | Luckily, Mexico had a fortress guarding Veracruz. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| veracruz | 26.72-31.77 | Luckily, Mexico had a fortress guarding Veracruz. Unluckily, it had almost no navy. | Luckily, Mexico had a fortress guarding Veracruz. Unluckily, it had almost no navy. | Luckily, Mexico had a fortress guarding Veracruz. Unluckily, it had almost no navy. | IDENTICAL | [0.95] / [0.94] / [0.94] |
| unluckily | 28.41-31.77 | guarding Veracruz. Unluckily, it had almost no Navy. | guarding Veracruz. Unluckily, it had almost no navy. | guarding Veracruz. Unluckily, it had almost no Navy. | IDENTICAL | [0.97] / [0.97] / [0.97] |
| fortress | 31.77-34.44 | The French bombarded the fortress and took the port. | The French bombarded the fortress and took the port. | The French bombarded the fortress and took the port. | IDENTICAL | [0.99] / [0.98] / [0.97] |
| britain | 34.44-36.54 | Finally, Britain stepped in to make | Finally, Britain stepped in to make | Finally, Britain stepped in to make | IDENTICAL | [0.94] / [0.93] / [0.93] |
| mexico | 36.07-38.62 | in to make peace, and Mexico agreed to pay. | in to make peace, and Mexico agreed to pay. | in to make peace, and Mexico agreed to pay. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| damaged | 40.78-44.35 | of bombardment, all because somebody damaged a pastry shop. | A bombardment, all because somebody damaged a pastry shop. | A bombardment, all because somebody damaged a pastry shop. | IDENTICAL | [1.0] / [1.0] / [0.99] |
