# The Great Stink - soundtrack cue sheet

All sound is original and synthesized in numpy/scipy: instruments in `instruments.py` (guitar pluck, upright bass, brushes, shaker, soft kick, banjo, vibes, glockenspiel, celesta, pizzicato, tuba, bassoon, Rhodes from the shared kit) + a soft honky-tonk upright piano added in `music.py`; SFX in `sfx_stink.py` (stink drone, squelch swells, pegs, despatch box, river, flushes, pipes, sun, thermometer, cauldron, ladle, curtains, ferry, squeaks, calendar, ward, yawn, newspaper, stampede, stamp, coins, till, map, tunnel, pickaxe, footsteps, beam engine, countryside, teacup) with helpers from `sfx_chicago.py` / `sfx_marathon.py` / `sfx_gen.py` / `sfx_emu.py` / `sfx_bat.py` / `sfx_whale.py` / `sfx_pigeon.py` / `sfx_vault.py`; placed by `music.py` / `sfx.py` from `timeline.py` (frames from SHOTS.md), mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch, no time change). Rebuild everything + verify: `bash audio/build.sh` (mix only: `python3 audio/mix.py --fresh`).

## Files
| file | content |
|---|---|
| `public/stink/mix.wav` = `voice/mix_final.wav` | final mix, 48 kHz, stereo, 24-bit, 2,640,000 samples = 55.000 s |
| `audio/out/stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain, after the master limiter's gain curve: voice + music + sfx = mix.wav |
| `audio/check.py` | verification: whisper transcription of voice.wav vs the mix (faster-whisper small.en), sample count |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.01 LUFS**, true peak **-1.30 dBTP**, LRA 2.1 LU, max momentary -9.0 LUFS, max short-term -12.9 LUFS; 0 samples at full scale
- Stems at mix gain: voice -14.0 LUFS (peak -0.9 dBFS, max momentary -9.0 LUFS), music -30.8 LUFS, sfx -36.7 LUFS (master gain +7.56 dB and the limiter gain curve, the same on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.3 dBTP): max gain reduction 8.05 dB, active (>0.1 dB) on 25.70 % of samples; inside speech: max 8.05 dB, 90th / 99th percentile 0.90 / 3.60 dB, active on 29.8 % of speech samples. This peak limiting is the only processing besides gain that reaches the narration (same approach as the emu and bat mixes): the TTS voice's true-peak-to-loudness ratio is too high to reach -14 LUFS at <= -1 dBTP with gain alone.
- Discontinuity check: 203 boundaries (start + end of every placed SFX event, every music cut / re-entry) checked on the SFX and music stems, 0 suspicious.

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.4 LUFS
  Loudness range:
    LRA:         2.1 LU
    Threshold: -34.4 LUFS
    LRA low:   -15.4 LUFS
    LRA high:  -13.4 LUFS
  True peak:
    Peak:       -1.3 dBFS
```

## Voice on top: per-section loudness
Key: words.json spans, widened by the voice's own measured activity. Music: -3 dB gentle duck under speech (attack 250 ms, release 600 ms) + +4 dB bloom in gaps >= 0.55 s; section gain set so the music sits -18.0 LU (+ per-section offset) under the voice over the spoken parts. SFX: -3 dB duck under speech (attack 30 ms, release 250 ms).
Columns: integrated LUFS per stem at mix gain; then over 400 ms windows centred on speech: median voice-music, median and 10th percentile voice-bed (bed = music + sfx); bloom = median music level in the gaps minus in speech (LU).

| section | time s | voice | music | sfx | voice-music (speech, med) | voice-bed med | voice-bed p10 | bloom |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-4.37 | -13.8 | -30.5 | -39.3 | 16.5 | 16.0 | 11.9 | 2.5 |
| river | 4.37-9.33 | -13.6 | -30.0 | -38.3 | 17.2 | 16.6 | 10.1 | 2.2 |
| heat | 9.33-12.27 | -13.6 | -31.1 | -38.0 | 16.2 | 15.7 | 12.4 | -1.4 |
| bank | 12.27-16.70 | -13.2 | -31.4 | -36.8 | 17.5 | 17.4 | 14.4 | -3.2 |
| curtains | 16.70-21.53 | -13.7 | -30.8 | -37.8 | 17.6 | 17.4 | 11.1 | -0.8 |
| dis | 21.53-25.83 | -14.2 | -32.0 | -39.8 | 18.2 | 17.9 | 15.4 | -0.5 |
| ward | 25.83-30.50 | -14.6 | -33.6 | -36.9 | 19.7 | 18.6 | 15.2 | -0.7 |
| rush | 30.50-37.03 | -13.8 | -31.0 | -36.6 | 16.8 | 16.1 | 12.6 | 0.4 |
| treasury | 37.03-42.63 | -14.9 | -31.1 | -35.9 | 17.6 | 16.4 | 12.1 | -3.9 |
| baz | 42.63-51.00 | -14.3 | -30.8 | -41.2 | 17.7 | 16.5 | 11.1 | 2.9 |
| clean | 51.00-53.96 | -13.1 | -31.8 | -37.1 | 19.2 | 19.1 | 14.6 | 0.2 |
| end | 53.96-55.00 | -40.7 | -24.4 | -29.6 | - | - | - | - |

Music under the voice: median over the sections' speech windows **17.6 LU**; in the longer gaps (>= 0.55 s) the music's median momentary level is **11.8 LU** under the voice's integrated loudness.

Applied section gains (dB): hook -16.8, river -17.3, heat -17.4, bank -18.0, curtains -19.1, dis -15.7, ward -16.5, rush -19.7, treasury -18.1, baz -19.3, clean -18.3, end -18.3.

Narration gaps (measured on voice.wav), where the louder hits and the music blooms go: 1.80-2.17, 4.22-4.90, 6.47-6.78, 11.78-12.26, 14.66-14.94, 16.08-16.70, 21.04-21.45, 23.88-24.29, 27.58-27.86, 30.14-30.44, 31.24-31.50, 32.67-33.12, 36.55-37.01, 38.98-39.29, 42.14-42.62, 50.25-50.87, 52.72-53.10.

## Music map (chill score with a Victorian music-hall wink: laid-back acoustic bed, 88 bpm, swung eighths, F major)
Soft honky-tonk upright piano (own additive model) comping lazy after-beats and playing little answers only inside narration gaps; fingerpicked nylon guitar, round upright bass (walking for the rush and the sewer work), brushes + shaker + soft kick, a light banjo plink, a warm Rhodes for the ward, vibes / glockenspiel / pizz for the sparkle, a soft tuba 'bwomp' for the stink and a soft bassoon 'wah' for the sour jokes; a major F6/9 resolve with the wink 'ting'. All composed here (no existing melodies).

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | HOOK: fingerpicked guitar + soft upright piano after-beats + upright bass (F6 - D7 - Bb6), no drums; the green cloud rolls in |
| 1.84 | 55 | a tiny 3-note piano answer (F D C) in the gap after '1858,' (1.80-2.15) |
| 2.27 | 68 | CLOUD @68: a soft tuba 'bwomp' (Bb1, sags) as the stink cloud rolls in; another low one (F1) as the pegs snap @99 |
| 3.93 | 118 | DESPATCH BOX @118: a low piano 'dun' (F1 + F2) |
| 4.37 | 131 | FLASH @131: a soft reversed-vibes shimmer swells into the frame; the band stops on it |
| 4.46 | 134 | THE THAMES: a lazy riverside loop - guitar, bass, piano after-beats, brushes, shaker (F6 Dm7 Gm7 C7) |
| 6.50 | 195 | a rising 3-note lift (F A C) in the gap before 'Every' (6.47-6.78) |
| 7.77 | 233 | PIPES @233 / 257: two low pizz 'bloops' (A2 D2... F3 / D3) and a tuba bwomp (F1) as the pipes empty; a tiny high pizz for the fish's peg @270 |
| 9.33 | 280 | THE HEAT WAVE: a half-time, woozy loop - guitar, bass, detuned piano, shaker (Gm7 C7 F6 Bdim7); a reversed-vibes rise with the sun @280 |
| 10.43 | 313 | THERMOMETER @299: a tiny glockenspiel 'ting' (C7 F7?) in the gap after 'wave,' (10.41-10.66) |
| 10.90 | 327 | CAULDRON @326: three soft low pizz 'bloops' (D3 F3 C3) and a tuba bwomp (C2) for the ladle's blorp in the gap after 'cook.' (11.87-12.28) |
| 12.27 | 368 | PARLIAMENT'S RIVERBANK: a stately loop (F6 C7 F6 Bb6), guitar + bass + piano + brushes |
| 14.24 | 427 | SWELL @426: a long soft tuba bwomp (C2) as the stink swell drifts in; a bigger sagging one (Bb1) at 'moved in' @473 |
| 16.14 | 484 | SNIFF @473: a soft bassoon 'wah-wah-waaah' (C4 B3 A3) in the gap after 'in.' (16.12-16.72) |
| 16.76 | 503 | THE CURTAINS: a plucky walk with a light banjo (F6 D7 G7 C7) |
| 19.70 | 591 | TA-DA @563-577: a 3-note glockenspiel 'ta-da' (F6 A6 C7) + F6/9 in the gap after 'block it.' (19.69-19.99) |
| 21.06 | 632 | HAT @612: a tuba bwomp (D2) as the top hat lands in the gap after 'much.' (21.04-21.45) |
| 21.53 | 646 | DISRAELI: a dramatic half-time loop (Dm7 Gm7 Dm7 C7), a slow bassoon orator's cadence (D3 F3 A3 held) under his speech |
| 23.14 | 694 | STYX @694: a dark vibes chord (A3 C4 E4) swells in the gap after 'pool,' as the underworld opens (not on 'Stygian'); one glockenspiel 'ting' on the lantern in the gap after 'pool,' |
| 24.85 | 746 | MONSTERS @743: four tiny high pizz 'eeps' (C6 E6 D6 G6) |
| 25.83 | 775 | THE WARD: no jokes - a warm Rhodes lullaby over a slow guitar arpeggio + low bass (Dm7 Gm7 Bb6 C9sus), no drums |
| 26.08 | 782 | GASP: a tuba bwomp (D2) as the MPs gasp in the gap after 'horrors.' (26.07-26.48) |
| 30.22 | 907 | a soft F6 in the gap after 'Londoners.' (30.14-30.44) |
| 30.52 | 916 | NOBODY RUSHED @915: a slow lazy slump (F6, half-time guitar + bass + piano) |
| 31.78 | 953 | STAMPEDE @954: the groove bounces up - walking bass, soft kick, brushes, shaker (F6 D7 G7 C7); a banjo plink from 'within weeks' |
| 34.10 | 1023 | STAMP @1023: a low piano 'dun' (F1 + F2); COINS: a four-note glockenspiel cascade (C6 E6 G6 C7) in the gap after 'river.' with the chinks |
| 36.60 | 1098 | a warm F6/9 in the gap after 'river.' (36.58-37.01) |
| 37.03 | 1111 | LUCKILY: bright and cheerful - guitar, bass, piano, brushes, shaker (F6 Bb6 F6 C7) |
| 38.96 | 1169 | KA-CHING @1127: an F6/9 chord with two glockenspiel 'ting's (C7 E7) on the till bell in the gap after 'money.' (38.95-39.29) |
| 39.04 | 1171 | UNLUCKILY: the band stops; a small bassoon 'wah-wah-waaah' (F3 E3 D3 slide) |
| 40.00 | 1200 | THE TUNNEL: a half-time pizz tiptoe over a thin Dm7 / Gm7 guitar + bass; a tuba bwomp for the worker's gulp in the gap after 'city.' (42.14-42.71) |
| 42.76 | 1283 | BAZALGETTE @1284: a confident walking groove, soft kick + brushes (F6 Bb6 F6 C7), in step with his footsteps |
| 45.83 | 1375 | THE GREAT SEWER @1375: spacious - half-time guitar + bass with sustained vibes chords ringing in the cathedral (F6 Dm7 Gm7 C7) |
| 48.87 | 1466 | THE PUMPING STATION @1466: the groove returns, driving but soft (F6 C7) |
| 50.30 | 1509 | THE EDGE OF LONDON @1487-1499: an F6/9 with a rising glockenspiel run (F6 A6 C7 F7) in the gap after 'London.' (50.25-50.87) |
| 51.05 | 1532 | THE CLEAN THAMES (XF @1530): warm and fresh - guitar, bass, piano, brushes, shaker (F6 Bb6 F6 C9sus), major and light |
| 54.04 | 1621 | WINK @1610: a warm F6/9 (rolled guitar, piano, low F) with a pizz 'ting' (A6) + glockenspiel (C7 E7), in the gap after 'could.' (54.03) |

## SFX events
naive = the event's level vs the voice stem (max momentary, LU); applied = naive - 4 dB + offsets; beds are integrated loudness. 'mix LUFS' = the event's max momentary at mix gain, before the -3 dB speech duck (compare: voice max momentary -9.0 LUFS, integrated -14.0 LUFS). Events moved off their locked frame (bright / sustained part into the measured gap next to the word; a dark short part of most of them stays on the frame): gavel crack 4.31 (frame 118 = 3.93), fish peg 9.29, thermometer ting 10.43 (299 = 9.97), cauldron blorp 11.9 (348 = 11.60), sniff + run-off 16.14 (473 = 15.77), hat landing 21.06 (612 = 20.40), lantern clink 23.95 (706 = 23.53), gasp 26.08 (761 = 25.37), calendar flip 26.14 (798 = 26.60), doctor's tut 30.22 (853 = 28.43), newspaper flap 31.26 (940 = 31.33), stampede tail 32.69 (967 = 32.23), riffle 32.72 (994 = 33.13), coin chinks 36.6 (1060 = 35.33), till 'ching' 38.96 (1127 = 37.57), map 39.76 (1195 = 39.83), gulp 42.16 (1253 = 41.77), tunnel drip 45.58 (1375 = 45.83), birds 50.28 (1499 = 49.97), teacup 52.82 (1554 = 51.8), wink 'ting' 54.06 (1610 = 53.67) s.

## Speech-band masking check (key words)
For every word of words.json (window = word start .. end + 0.10 s): voice level minus SFX / music / bed (music + sfx) level, both band-passed 300-5000 Hz (the consonant / formant band), at mix gain after duck and limiter. 'worst 50 ms' = the smallest voice-minus-SFX margin over 50 ms frames inside the word. Rule from the bat short: SFX >= 12 dB under the voice in this band on every word (low sub content below 300 Hz is allowed, it does not mask consonants).

| word | time s | voice-SFX dB | worst 50 ms | voice-music dB | voice-bed dB |
|---|---|---|---|---|---|
| smell | 2.26-2.52 | 41.6 | 31.4 | 23.3 | 23.3 |
| Parliament | 3.30-3.60 | 31.4 | 15.9 | 19.4 | 19.1 |
| act | 3.92-4.22 | 16.2 | 14.3 | 10.0 | 9.0 |
| smell | 5.00-5.24 | 33.6 | 25.0 | 23.3 | 23.0 |
| Thames | 6.04-6.34 | 27.2 | 18.3 | 18.4 | 18.0 |
| toilet | 6.98-7.26 | 25.8 | 16.7 | 23.5 | 21.5 |
| drained | 7.78-8.20 | 18.8 | 14.2 | 14.3 | 12.9 |
| cook | 11.60-11.78 | 28.0 | 18.5 | 24.6 | 23.0 |
| Parliament | 12.84-13.16 | 38.4 | 30.4 | 19.4 | 19.4 |
| smell | 15.26-15.50 | 36.3 | 26.0 | 30.4 | 29.4 |
| politicians | 16.80-17.18 | 29.7 | 17.8 | 27.0 | 25.4 |
| curtains | 17.92-18.16 | 25.8 | 17.6 | 19.2 | 18.3 |
| chemicals | 18.40-18.76 | 25.4 | 20.9 | 19.3 | 18.2 |
| Disraeli | 21.82-22.42 | 43.9 | 33.0 | 18.6 | 18.6 |
| Stygian | 23.14-23.52 | 26.1 | 16.7 | 16.2 | 15.8 |
| reeking | 24.32-24.60 | 44.1 | 34.2 | 19.3 | 19.3 |
| horrors | 25.38-25.84 | 26.5 | 18.5 | 26.9 | 23.7 |
| cholera | 28.00-28.20 | 42.4 | 34.8 | 26.3 | 26.2 |
| 15 | 28.70-29.08 | 27.1 | 19.3 | 24.1 | 22.2 |
| Londoners | 29.60-30.10 | 30.5 | 15.7 | 15.6 | 15.5 |
| rushed | 30.74-31.14 | 26.5 | 17.3 | 25.5 | 23.0 |
| smell | 31.80-32.00 | 32.2 | 25.2 | 29.7 | 27.8 |
| Parliament | 32.24-32.58 | 30.2 | 20.2 | 19.8 | 19.5 |
| bill | 33.96-34.10 | 27.9 | 15.3 | 23.4 | 21.8 |
| three | 34.76-35.02 | 27.3 | 19.4 | 13.8 | 13.6 |
| million | 35.02-35.34 | 34.4 | 28.0 | 15.3 | 15.2 |
| Luckily | 37.02-37.28 | 28.9 | 18.9 | 18.5 | 18.1 |
| Unluckily | 39.30-39.70 | 26.8 | 18.8 | 17.5 | 17.1 |
| sewer | 40.84-41.06 | 25.2 | 19.5 | 22.9 | 20.7 |
| engineer | 43.54-44.06 | 24.2 | 16.8 | 15.9 | 15.3 |
| Bazalgette | 44.94-45.76 | 20.5 | 38.4 | 14.5 | 13.6 |
| sewers | 46.32-46.76 | 28.7 | 18.2 | 21.8 | 21.0 |
| politicians | 51.80-52.28 | 29.6 | 16.7 | 17.8 | 17.6 |
| act | 52.28-52.72 | 28.2 | 14.4 | 19.5 | 19.1 |
| smell | 53.38-53.66 | 31.7 | 14.0 | 20.3 | 20.0 |

All 161 words: minimum voice-SFX margin 13.6 dB ('it' @ 8.78 s); minimum voice-bed margin 2.6 dB ('it' @ 19.48 s). No word has the SFX within 12 dB.

| # | time s | frame | cue | what | naive | applied | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0 | amb_hook_river (bed) | hot hazy day on the Thames at Westminster: lapping, a breeze, bluebottles (shot 1) | -37 | -37.0 | -51.0 | +0.00 |
| 2 | 0.000 | 0 | stink_drone (bed) | @0-131 the growing low 'stink' drone (52 / 55 / 78 Hz cluster, queasy 0.6 Hz sway, dark below ~420 Hz) swelling to the flash and cut off with it | -29 | -29.0 | -43.0 | +0.00 |
| 3 | 2.270 | 68 | squelch_swell | @68-99 the green stink cloud rolls in off the Thames: a slow squelchy swell of dark gurgles (below ~700 Hz, under 'smell forced the British') | -20 | -24.0 | -38.0 | -0.20 |
| 4 | 3.300 | 99 | peg_snaps | @99 the MPs pinch their noses: three wooden clothes-peg 'tak's, tiny and dark (on 'Parliament') | -25 | -29.0 | -43.0 | +0.25 |
| 5 | 3.933 | 118 | despatch_thump | @118 the MP bangs the despatch box: a deep oak 'dunk' (sub + box resonance, dark; on 'act.') | -13 | -17.0 | -31.0 | +0.00 |
| 6 | 3.973 | 118 | green_puff | @118 ...and the green stink puff bursting from the box: a round dark 'ffwoomp' | -21 | -25.0 | -39.0 | -0.20 |
| 7 | 4.310 | 129 | gavel_crack | ...the gavel's crisp 'tok' lands in the gap after 'act.' (4.29-4.93; the frame is 3.93) | -10 | -14.0 | -28.0 | +0.10 |
| 8 | 4.350 | 130 | amb_river_street (bed) | the riverside street, hot: sticky lapping Thames, bubbles, flies, far gulls (shot 2) | -36 | -36.0 | -50.0 | +0.00 |
| 9 | 4.367 | 131 | flash_pff | @131 the white FLASH: a soft muffled 'pfoomf' (sub + dark air), not a bang (in the gap 4.29-4.93) | -8 | -12.0 | -26.0 | +0.00 |
| 10 | 4.750 | 142 | barge_creak | a barge's timbers and mooring rope creaking on the swell (dark) | -24 | -28.0 | -42.0 | -0.50 |
| 11 | 5.000 | 150 | stink_wobble | @150-181 stink lines rise off the Thames: a queasy low 'wah-wah-wah' (dark, under 'The smell came from') | -22 | -26.0 | -40.0 | -0.25 |
| 12 | 6.547 | 203 | toilet_flush | @203 a toilet flushes in the terrace cutaway: the chain 'clunk' lands in the gap before 'Every' (6.47-6.78), the swirl runs dark under 'toilet in London' | -17 | -21.0 | -35.0 | +0.00 |
| 13 | 7.000 | 210 | pipe_run | @203-233 water runs down the wall pipe (a hollow gurgle, dark) | -23 | -27.0 | -41.0 | +0.40 |
| 14 | 7.767 | 233 | pipe_bloop1 | @233 the first pipe empties into the river: a round 'bloop' (dark; under 'drained') | -19 | -23.0 | -37.0 | -0.35 |
| 15 | 7.980 | 239 | flush2 | another house, another flush (small, dark) | -25 | -29.0 | -43.0 | +0.50 |
| 16 | 8.567 | 257 | pipe_bloop2 | @257 the last pipe 'bloop's into the river (dark, under 'into') | -22 | -26.0 | -40.0 | +0.30 |
| 17 | 9.230 | 268 | drips | ...and the drips after the last bloop, in the gap after 'it.' (8.92-9.36) | -24 | -28.0 | -42.0 | -0.30 |
| 18 | 9.250 | 278 | amb_heat (bed) | the heat wave: a dry buzzing heat haze over the river, flies (shot 3) | -37 | -37.0 | -51.0 | +0.00 |
| 19 | 9.290 | 279 | fish_peg_snap | the fish in the tiny top hat clips a peg on its fin: a tiny bright 'tik' (gap after 'it.') | -21 | -25.0 | -39.0 | +0.25 |
| 20 | 9.333 | 280 | sun_rise | @280-299 the sun beats down: a rising shimmering whistle (dark, quiet; under 'Then came a heat wave') | -28 | -32.0 | -46.0 | +0.00 |
| 21 | 9.967 | 299 | thermo_pop | @299 the thermometer's bulb pops: a dark 'bwip-pop' + a wobbling 'bwoing' (on 'wave') | -21 | -25.0 | -39.0 | +0.10 |
| 22 | 10.430 | 313 | thermo_ting | ...and the glass 'ting' of the bulb in the gap after 'wave,' (10.41-10.66; the frame is 9.97) | -15 | -19.0 | -33.0 | +0.20 |
| 23 | 10.550 | 316 | cauldron (bed) | @316-348 the river bubbling like a cauldron (big slow green bubbles + simmer + steam; dark) | -31 | -31.0 | -45.0 | +0.00 |
| 24 | 10.887 | 326 | ladle_stir | @326-348 a giant ladle stirs the cauldron river: a thick swirling slosh + a wooden knock (dark; under 'river started to') | -19 | -23.0 | -37.0 | -0.10 |
| 25 | 11.900 | 348 | big_blorp | @348 a huge green bubble belches up: a low 'blorp' in the gap after 'cook.' (11.87-12.28) | -12 | -16.0 | -30.0 | +0.20 |
| 26 | 12.200 | 366 | amb_bank (bed) | Parliament's riverbank, hot: lapping Thames, a barge far off, flies (shot 4) | -37 | -37.0 | -51.0 | +0.00 |
| 27 | 14.100 | 423 | stink_drone2 (bed) | @426-473 the stink drifting in: the low stink drone fades up under 'so the smell moved in' | -32 | -32.0 | -46.0 | +0.00 |
| 28 | 14.200 | 426 | stink_swell | @426-473 the stink swell drifts in from the river across the terrace (a slow dark squelchy swell; under 'riverbank, so the smell') | -19 | -23.0 | -37.0 | -0.30 |
| 29 | 15.767 | 473 | sniff_dark | @473 the top-hatted MP sniffs and goes green: a tiny dark inhale (on 'in.') | -23 | -27.0 | -41.0 | +0.20 |
| 30 | 16.140 | 484 | sniff_run | ...his sniff-sniff in the gap after 'in.' (16.12-16.72) | -13 | -17.0 | -31.0 | +0.20 |
| 31 | 16.220 | 487 | runoff | ...and he runs off: quick dark scuffing steps fading before 'The politicians' | -17 | -21.0 | -35.0 | -0.45 |
| 32 | 16.600 | 498 | amb_chamber (bed) | the House, hot and stuffy: room tone, a restless murmuring, a creaking bench, flies (shots 5-6) | -38 | -38.0 | -52.0 | +0.00 |
| 33 | 17.187 | 515 | curtain_dunk1 | @515 an MP dunks a huge velvet curtain into a bucket of glowing green chemical: a cloth 'whumph' + a thick slosh (dark; on 'soaked') | -16 | -20.0 | -34.0 | -0.40 |
| 34 | 17.950 | 538 | curtain_dunk2 | @538 the second MP dunks his curtain: a heavier splash (dark; under 'the curtains') | -17 | -21.0 | -35.0 | +0.40 |
| 35 | 18.420 | 552 | chem_fizz | @552 the chemical fizzes in the bucket (tiny bubbles, quiet; under 'chemicals') | -27 | -31.0 | -45.0 | +0.00 |
| 36 | 18.777 | 563 | curtain_flap | @563-577 the soaked curtains are flung up and hung: a heavy 'whomp-whomp' flap + rings on the rail (dark; under 'block') | -17 | -21.0 | -35.0 | -0.20 |
| 37 | 20.020 | 600 | green_tickle | @600 a green stink finger pokes through the curtain and tickles an MP's nose: a wiggly 'wheeoo' (dark, quiet; under 'did not') | -24 | -28.0 | -42.0 | +0.30 |
| 38 | 20.380 | 612 | hat_pop | @612 his hat pops up off his head: a dull 'fwup' (dark; under 'help') | -17 | -21.0 | -35.0 | +0.30 |
| 39 | 21.060 | 632 | hat_land | ...and the top hat lands and rolls: a hollow 'bonk' + wobble in the gap after 'much.' (21.04-21.45) | -13 | -17.0 | -31.0 | +0.35 |
| 40 | 21.400 | 642 | amb_chamber2 (bed) | the debating chamber: a hush and a restless murmur (shot 6) | -38 | -38.0 | -52.0 | +0.00 |
| 41 | 23.133 | 694 | ferry_creak | @694-706 the ferryman's boat on the black Styx: slow oar-lock creaks + dark water (very dark; under 'Stygian') | -22 | -26.0 | -40.0 | -0.40 |
| 42 | 23.950 | 706 | lantern_clink | @706 the ferryman's lantern clinks on its hook, in the gap after 'pool,' (23.92-24.29; the frame is 23.53) | -14 | -18.0 | -32.0 | +0.45 |
| 43 | 24.767 | 743 | monster_squeaks | @743-761 tiny green stink monsters pop out of the river with tiny 'eep' squeaks (thin, mostly above 3.5 kHz, very quiet; under 'intolerable') | -23 | -27.0 | -41.0 | +0.10 |
| 44 | 25.420 | 763 | gasp_dark | @761 the MPs begin to gasp (a dark, quiet 'ooh'; under 'horrors') | -22 | -26.0 | -40.0 | -0.30 |
| 45 | 25.700 | 771 | amb_ward (bed) | a dull day, a long hospital ward: weak murmurs, a sheet rustle, a slow far clock (shot 7) | -36 | -36.0 | -50.0 | +0.00 |
| 46 | 25.833 | 775 | xf_air | soft warm-air swell through the dissolve @775 | -26 | -30.0 | -44.0 | +0.00 |
| 47 | 26.080 | 782 | mp_gasp | ...the MPs' gasp 'ooooh' as they hold their pegs tighter, in the gap after 'horrors.' (26.07-26.48) | -13 | -17.0 | -31.0 | +0.00 |
| 48 | 26.140 | 784 | calendar_flip | @798 the calendar page flips back: soft page 'fwip's, the first in the gap before 'five' (26.07-26.48) | -15 | -19.0 | -33.0 | +0.30 |
| 49 | 26.660 | 800 | calendar_flip2 | @808-815 two more pages (dark, quiet; under 'five years') | -23 | -27.0 | -41.0 | +0.35 |
| 50 | 27.580 | 827 | ward_cough2 | @810 another weak cough in the gap after 'earlier,' (27.55-27.86) | -19 | -23.0 | -37.0 | +0.50 |
| 51 | 28.433 | 853 | tut_dark | @853 the doctor shakes his head 'tsk' (dark and quiet; under 'killed') | -23 | -27.0 | -41.0 | +0.20 |
| 52 | 28.550 | 856 | ward_cough | @840 a sick Londoner coughs in the ward (dark, soft; under 'cholera had killed') | -21 | -25.0 | -39.0 | -0.50 |
| 53 | 28.900 | 867 | funeral_cart | @~870 a tiny funeral cart passes the window: a slow wheel creak and far hoof clops (very quiet, gentle) | -31 | -35.0 | -49.0 | +0.55 |
| 54 | 30.220 | 907 | doctor_tut | ...the doctor's tut 'tsk, tsk' in the gap after 'Londoners.' (30.14-30.44) | -11 | -15.0 | -29.0 | -0.15 |
| 55 | 30.400 | 912 | amb_commons (bed) | Parliament again, bright: a lazy room tone, a clock, a far murmur (shot 8) | -39 | -39.0 | -53.0 | +0.00 |
| 56 | 30.500 | 915 | yawn | @915 an MP yawns, lounging in slow motion (a low breathy 'aaah-hum', dark; under 'Nobody') | -22 | -26.0 | -40.0 | -0.30 |
| 57 | 30.920 | 928 | paper_rustle | @927 an MP shakes out his newspaper, feet up (a soft crackle, dark; under 'rushed') | -22 | -26.0 | -40.0 | +0.40 |
| 58 | 31.260 | 940 | paper_flap | @940 the newspaper flaps shut: a dry flap in the gap after 'rushed,' (31.24-31.65) | -14 | -18.0 | -32.0 | +0.40 |
| 59 | 31.500 | 945 | whiff | @945 a green whiff wafts in: a thin queasy wobble (dark; under 'but a smell') | -25 | -29.0 | -43.0 | +0.00 |
| 60 | 31.800 | 954 | stampede | @954-967 they all leap up and sprint, pegs on, hats flying: a stampede of boots (dark, no brightness; under 'smell in Parliament') | -19 | -23.0 | -37.0 | +0.00 |
| 61 | 31.950 | 958 | hats_flap | @967 hats flapping on the sprint (a leathery 'fwap-fwap', dark) | -24 | -28.0 | -42.0 | -0.30 |
| 62 | 32.690 | 981 | stampede_tail | ...the stampede's last boots and flapping hats spilling into the gap after 'Parliament.' (32.67-33.13) | -16 | -20.0 | -34.0 | +0.30 |
| 63 | 32.720 | 994 | riffle | @994 the calendar riffles fast: a speeding page flutter, mostly in the gap before 'Within weeks' (32.67-33.13; the frame is 33.13) | -14 | -18.0 | -32.0 | +0.00 |
| 64 | 34.100 | 1023 | stamp | @1023 a big stamp slams on the bill: a heavy desk 'thud' + a papery slap (dark; on 'passed') | -13 | -17.0 | -31.0 | +0.00 |
| 65 | 34.767 | 1043 | coin_crash | @1043-1060 a mountain of coin bags crashes down: bag thumps + a rumble of rolling coins (dark; under 'three million') | -18 | -22.0 | -36.0 | +0.00 |
| 66 | 36.600 | 1060 | coin_chinks | ...and the coins settle with bright little chinks in the gap after 'river.' (36.58-37.01) | -15 | -19.0 | -33.0 | +0.20 |
| 67 | 36.950 | 1108 | amb_treasury (bed) | the treasury, bright: a quiet room tone, a wall clock, a far street (shot 9) | -39 | -39.0 | -53.0 | +0.00 |
| 68 | 37.060 | 1111 | cheque_flutter | @1111 the treasurer waves his cheque: a quick papery flutter (dark, quiet; under 'Luckily') | -26 | -30.0 | -44.0 | +0.35 |
| 69 | 37.567 | 1127 | till_thunk | @1127 the cheerful 'ka-' of the till drawer (dark; under 'government finally') | -17 | -21.0 | -35.0 | -0.10 |
| 70 | 38.150 | 1144 | cheque_flutter2 | @1145 the cheque flutters again (dark, quiet) | -27 | -31.0 | -45.0 | +0.30 |
| 71 | 38.960 | 1162 | till_ching | ...and the bright 'CHING' of the till bell in the gap after 'money.' (38.95-39.29; the frame is 37.57) | -10 | -14.0 | -28.0 | +0.05 |
| 72 | 39.760 | 1195 | map_unroll | @1195 a big map of London unrolls over the treasurer's face: a crackly paper curl (starts in the gap after 'Unluckily,' 39.75-39.96, then low under 'someone had to') | -20 | -24.0 | -38.0 | -0.20 |
| 73 | 40.840 | 1225 | pick_tap | @1225-1253 a worker's pickaxe taps the clay under the city (1/3): a dull iron 'tonk' with the tunnel's echo (dark; under 'sewer under an entire') | -19 | -23.0 | -37.0 | -0.30 |
| 74 | 41.260 | 1238 | pick_tap | @1225-1253 a worker's pickaxe taps the clay under the city (2/3): a dull iron 'tonk' with the tunnel's echo (dark; under 'sewer under an entire') | -20 | -24.0 | -38.0 | +0.20 |
| 75 | 41.620 | 1249 | pick_tap | @1225-1253 a worker's pickaxe taps the clay under the city (3/3): a dull iron 'tonk' with the tunnel's echo (dark; under 'sewer under an entire') | -19 | -23.0 | -37.0 | -0.10 |
| 76 | 42.160 | 1253 | gulp | @1253 the tiny worker gulps at the dark: a round 'glunk' in the gap after 'city.' (42.14-42.71; the frame is 41.77) | -12 | -16.0 | -30.0 | +0.00 |
| 77 | 42.550 | 1276 | amb_study (bed) | Bazalgette's study, warm: a quiet room tone and a clock (shot 10a) | -39 | -39.0 | -53.0 | +0.00 |
| 78 | 42.633 | 1279 | xf_air | soft warm-air swell through the dissolve @1279 | -26 | -30.0 | -44.0 | +0.00 |
| 79 | 42.800 | 1284 | bazalgette_steps | @1284 Bazalgette strides in with rolled drawings: four confident leather heels on the study floor (dark; under 'That someone was') | -19 | -23.0 | -37.0 | +0.00 |
| 80 | 43.700 | 1314 | drawing_unroll | @1306-1348 he unrolls the drawing on his desk: a paper curl (dark; under 'engineer named Joseph'), its end flopping flat in the gap before 'Bazalgette' (44.14-44.35) | -21 | -25.0 | -39.0 | +0.25 |
| 81 | 45.580 | 1375 | tunnel_drip | @1375 the cut to the vast tunnel: a drip with a long echo in the gap before the cut (45.53-45.86) | -15 | -19.0 | -33.0 | -0.20 |
| 82 | 45.750 | 1372 | tunnel_room (bed) | @1375-1449 the vast brick tunnel like a cathedral: a deep room tone and far drips with a long echo | -33 | -33.0 | -47.0 | +0.00 |
| 83 | 45.780 | 1373 | tunnel_stream (bed) | @1390-1449 a neat channel carrying the brown stream past the camera (smooth flow, dark) | -34 | -34.0 | -48.0 | +0.00 |
| 84 | 46.300 | 1389 | navvy_shovel | @1390 navvies shovel the sewer floor (1/3, dark; echoing) | -23 | -27.0 | -41.0 | -0.40 |
| 85 | 47.000 | 1410 | navvy_shovel | @1390 navvies shovel the sewer floor (2/3, dark; echoing) | -23 | -27.0 | -41.0 | +0.35 |
| 86 | 47.560 | 1427 | navvy_shovel | @1390 navvies shovel the sewer floor (3/3, dark; echoing) | -17 | -21.0 | -35.0 | -0.10 |
| 87 | 48.800 | 1464 | beam_engine (bed) | @1466 the pumping station: the great beam engine's heavy dark 'chuff-thump' stroke and rocking creak | -29 | -29.0 | -43.0 | +0.00 |
| 88 | 48.817 | 1466 | steam_hiss | @1466 the beam engine lets off steam (a soft dark 'pssh'; under 'river') | -22 | -26.0 | -40.0 | +0.30 |
| 89 | 49.500 | 1485 | countryside (bed) | @1487-1499 the green edge of London: a light breeze, rustling leaves, far birdsong | -36 | -36.0 | -50.0 | +0.00 |
| 90 | 50.280 | 1508 | birds | @1487-1499 birdsong at the green edge of London (sparrows + blackbird) in the gap after 'London.' (50.25-50.87) | -16 | -20.0 | -294.0 | +0.00 |
| 91 | 50.300 | 1509 | blackbird | ...and a blackbird's fluting phrase (same gap) | -18 | -22.0 | -294.0 | -0.30 |
| 92 | 50.900 | 1527 | amb_clean_river (bed) | the clean sparkling Thames in sunshine: gentle lapping, a fresh breeze, a few gulls (shot 11) | -36 | -36.0 | -50.0 | +0.00 |
| 93 | 51.000 | 1530 | xf_air | soft warm-air swell through the dissolve @1530 | -26 | -30.0 | -44.0 | +0.00 |
| 94 | 51.830 | 1554 | inhale1 | @1554 the MPs take deep, happy breaths on the terrace (a soft airy inhale, dark; under 'politicians') | -26 | -30.0 | -44.0 | -0.30 |
| 95 | 52.200 | 1566 | inhale2 | @1566 a second deep contented breath (dark; under 'act.') | -30 | -34.0 | -48.0 | +0.30 |
| 96 | 52.267 | 1568 | hat_tip | @1568 an MP tips his hat to the camera: a soft felt 'fwip' (dark; on 'act.') | -29 | -33.0 | -47.0 | +0.20 |
| 97 | 52.820 | 1585 | teacup | ...the bright 'clink' of the teacup in the gap after 'act.' (52.80-53.12; the frame is 51.8) | -14 | -18.0 | -32.0 | -0.35 |
| 98 | 52.980 | 1589 | fish_unpeg | @1593 the fish unpegs its fin: a tiny 'tik-pop' in the same gap | -17 | -21.0 | -35.0 | +0.30 |
| 99 | 53.250 | 1593 | fish_sniff | @1593-1610 the fish takes a big happy sniff (a dark inhale; under 'bad smell') | -23 | -27.0 | -41.0 | +0.00 |
| 100 | 54.060 | 1610 | wink_ting | @1610 the fish winks: a small bright 'ting' on A7 (in the gap after 'could.' 54.03; the frame is 53.67) | -9 | -13.0 | -27.0 | +0.20 |
| 101 | 54.450 | 1634 | gull_end | a far gull over the clean Thames as the picture ends (quiet) | -22 | -26.0 | -40.0 | -0.40 |

## Verification
- Mix stream: `stream|sample_rate=48000|channels=2|bits_per_sample=24|duration_ts=2640000`
- exact length 2,640,000 samples, stereo: OK; voice/mix_final.wav identical to public/stink/mix.wav: OK
- whisper small.en (int8, cpu) on voice.wav: "In 1858, a smell forced the British Parliament to act. The smell came from the river Thames. Every toilet in London drained straight into it. Then came a heat wave and the river started to cook. The Houses of Parliament stand right on the riverbank, so the smell moved in. The politicians soaked the curtains in chemicals to block it. It did not help much. Benjamin Disraeli called the river a Stygian pool, school, reeking with intolerable horrors. Just five years earlier, Cholera had killed 15 ,000 Londoners. Nobody rushed, but a smell in Parliament. Within weeks, a bill passed with three million pounds to fix the river. Luckily, the government finally had the money. Unluckily, someone had to build a sewer under an entire city. That someone was an engineer named Joseph Basiljet. His giant sewers caught the waste and carried it away from the river to the edge of London. Cholera could not make politicians act. A bad smell could."
- whisper small.en on the mix: "In 1858, a smell forced the British Parliament to act. The smell came from the River Thames. Every toilet in London drained straight into it. Then came a heat wave, and the river started to cook. The Houses of Parliament stand right on the riverbank, so the smell moved in. The politicians soaked the curtains in chemicals to block it. It did not help much. Benjamin Disraeli called the river a Stygian pool, wreaking with intolerable horrors. Just five years earlier, Cholera had killed 15 ,000 Londoners. Nobody rushed, but a smell in Parliament. Within weeks, a bill passed with three million pounds to fix the river. Luckily, the government finally had the money. Unluckily, someone had to build a sewer under an entire city. That someone was an engineer named Joseph Bazalgette. His giant sewers caught the waste and carried it away from the river to the edge of London. Cholera could not make Politicians Act. A bad smell could."
- word-level diff voice.wav -> mix: - school - reeking + wreaking - basiljet + bazalgette
- word-level diff voice.wav -> voice stem alone (same voice, +master gain and limiter, no music / SFX): - school - reeking + wreaking - basiljet + bazalgette
- word-level diff voice stem alone -> mix (what the music + SFX change): IDENTICAL
- SCRIPT.md words not literally in the voice-only transcript (whisper writes numbers as digits): ['bazalgette']
- SCRIPT.md words not literally in the mix transcript: ['reeking']
- 'smell': voice-only probs [1.0, 1.0, 1.0, 1.0, 1.0], mix probs [1.0, 1.0, 1.0, 1.0, 1.0]
- 'parliament': voice-only probs [0.7, 0.99, 0.68], mix probs [0.66, 0.99, 0.7]
- 'thames': voice-only probs [1.0], mix probs [1.0]
- 'toilet': voice-only probs [1.0], mix probs [1.0]
- 'drained': voice-only probs [0.95], mix probs [0.93]
- 'cook': voice-only probs [1.0], mix probs [1.0]
- 'curtains': voice-only probs [0.99], mix probs [0.99]
- 'chemicals': voice-only probs [0.99], mix probs [0.99]
- 'disraeli': voice-only probs [0.95], mix probs [0.95]
- 'stygian': voice-only probs [0.77], mix probs [0.71]
- 'reeking': voice-only probs [0.73], mix probs []
- 'horrors': voice-only probs [0.99], mix probs [1.0]
- 'cholera': voice-only probs [0.81, 0.89], mix probs [0.79, 0.99]
- 'fifteen': voice-only probs [0.92], mix probs [0.96]
- 'londoners': voice-only probs [0.99], mix probs [0.99]
- 'rushed': voice-only probs [1.0], mix probs [1.0]
- 'bill': voice-only probs [1.0], mix probs [0.99]
- 'three': voice-only probs [0.58], mix probs [0.41]
- 'million': voice-only probs [0.99], mix probs [0.99]
- 'luckily': voice-only probs [0.99], mix probs [0.99]
- 'unluckily': voice-only probs [0.98], mix probs [0.95]
- 'sewer': voice-only probs [1.0], mix probs [1.0]
- 'bazalgette': voice-only probs [], mix probs [0.68]
- 'engineer': voice-only probs [0.99], mix probs [0.99]
- 'sewers': voice-only probs [1.0], mix probs [0.99]
- 'politicians': voice-only probs [0.99, 0.95], mix probs [0.99, 0.75]
- 'act': voice-only probs [1.0, 0.99], mix probs [1.0, 0.71]

Key-word windows (~3.5 s around each word, voice.wav vs the voice stem alone vs the mix, same cut; edges snapped to the quietest 10 ms of the voice within +-0.8 s, whisper on voice.wav vs on the mix, same cut):

| word | window s | voice.wav | voice stem (mix gain + limiter) | mix | mix vs voice stem | key-word prob voice / stem / mix |
|---|---|---|---|---|---|---|
| smell | 0.00-4.36 | In 1858, a smell forced the British Parliament to act. | In 1858, a smell forced the British Parliament to act. | In 1858, a smell forced the British Parliament to act. | IDENTICAL | [0.97] / [0.96] / [0.97] |
| parliament | 1.48-4.40 | A smell forced the British Parliament to act. | A smell forced the British Parliament to act. | A smell forced the British Parliament to act. | IDENTICAL | [0.74] / [0.75] / [0.72] |
| act | 1.85-6.55 | A smell forced the British Parliament to act. The smell came from the River Thames. | A smell forced the British Parliament to act. The smell came from the River Thames. | A smell forced the British Parliament to act. The smell came from the River Thames. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| smell | 3.34-6.55 | Parliament to act. The smell came from the River Thames. | Parliament to act. The smell came from the River Thames. | Parliament to act. The smell came from the River Thames. | IDENTICAL | [1.0] / [0.99] / [0.99] |
| thames | 4.36-8.01 | The smell came from the river Thames, every toilet in London. | The smell came from the river Thames, every toilet in London. | The smell came from the river Thames, every toilet in London. | IDENTICAL | [0.99] / [1.0] / [0.93] |
| toilet | 4.57-9.02 | The smell came from the river Thames, every toilet in London drained straight into it. | The smell came from the river Thames, every toilet in London drained straight into it. | The smell came from the river Thames, every toilet in London drained straight into it. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| drained | 6.55-9.02 | Every toilet in London drains straight into it. | Every toilet in London drains straight into it. | Every toilet in London drains straight into it. | IDENTICAL | [] / [] / [] |
| cook | 9.13-13.99 | Then came a heat wave, and the river started to cook. The Houses of Parliament stand right on the ground. | Then came a heat wave, and the river started to cook. The Houses of Parliament stand right on the ground. | Then came a heat wave, and the river started to cook. The Houses of Parliament stand right | word OK, context differs | [1.0] / [1.0] / [1.0] |
| parliament | 11.95-14.79 | The Houses of Parliament stand right on the riverbank. | The Houses of Parliament stand right on the riverbank. | The Houses of Parliament stand right on the riverbank. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| smell | 13.99-16.32 | on the riverbank, so the smell moved in. | on the riverbank, so the smell moved in. | on the riverbank, so the smell moved in. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| politicians | 14.79-19.14 | So the smell moved in. The politicians soaked the curtains in chemicals. | So the smell moved in. The politicians soaked the curtains in chemicals. | So the smell moved in. The politicians soaked the curtains in chemicals. | IDENTICAL | [0.98] / [0.96] / [0.97] |
| curtains | 16.20-19.76 | The politicians soaked the curtains in chemicals to block it. | The politicians soaked the curtains in chemicals to block it. | The politicians soaked the curtains in chemicals to block it. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| chemicals | 16.20-19.76 | The politicians soaked the curtains in chemicals to block it. | The politicians soaked the curtains in chemicals to block it. | The politicians soaked the curtains in chemicals to block it. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| disraeli | 19.76-23.96 | It did not help much. Benjamin Disraeli called the river a Stygian pool. | It did not help much. Benjamin Disraeli called the river a Stygian pool. | It did not help much. Benjamin Disraeli called the river a Stygian pool. | IDENTICAL | [0.96] / [0.96] / [0.96] |
| stygian | 21.12-24.47 | Benjamin Disraeli called the river a Stygian pool. | Benjamin Disraeli called the river a Stygian pool. | Benjamin Disraeli called the river a Stygian pool. | IDENTICAL | [0.88] / [0.88] / [0.86] |
| reeking | 23.21-26.15 | and pool, reeking with intolerable horrors. | Stygian pool, reeking with intolerable horrors. | pool, reeking with intolerable horrors. | word OK, context differs | [0.72] / [0.71] / [0.64] |
| horrors | 23.96-27.85 | wreaking with intolerable horrors, just five years earlier. | wreaking with intolerable horrors. Just five years earlier, | wreaking with intolerable horrors, just five years earlier. | IDENTICAL | [0.99] / [0.99] / [0.98] |
| cholera | 26.15-30.21 | Just five years earlier, cholera had killed 15 ,000 Londoners | Just five years earlier, cholera had killed 15 ,000 Londoners | Just five years earlier, cholera had killed 15 ,000 Londoners | IDENTICAL | [0.83] / [0.83] / [0.85] |
| fifteen | 26.34-30.21 | Just five years earlier, Cholera had killed 15 ,000 Londoners. | Just five years earlier, Cholera had killed 15 ,000 Londoners. | Just five years earlier, cholera had killed 15 ,000 Londoners. | IDENTICAL | [0.95] / [0.95] / [0.9] |
| londoners | 28.47-31.32 | killed 15 ,000 Londoners. Nobody rushed. | killed 15 ,000 Londoners. Nobody rushed. | killed 15 ,000 Londoners. Nobody rushed. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| rushed | 28.47-32.76 | killed 15 ,000 Londoners. Nobody rushed, but a smell in Parliament. | killed 15 ,000 Londoners. Nobody rushed, but a smell in Parliament. | killed 15 ,000 Londoners. Nobody rushed, but a smell in Parliament. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| smell | 30.21-32.86 | Nobody rushed, but a smell in Parliament. | Nobody rushed, but a smell in Parliament. | Nobody rushed, but a smell in Parliament. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| parliament | 30.21-33.82 | Nobody rushed, but a smell in Parliament, within weeks of... | Nobody rushed, but a smell in parliament, within weeks of | Nobody rushed, but a smell in Parliament, within weeks. | word OK, context differs | [0.63] / [0.41] / [0.54] |
| bill | 31.48-36.21 | But a smell in Parliament. Within weeks, a bill passed, with three million pounds to fix them. | But a smell in Parliament. Within weeks, a bill passed with three million pounds to fix the... | but a smell in parliament. Within weeks, a bill passed with 3 million pounds to fix this. | word OK, context differs | [0.99] / [0.98] / [1.0] |
| three | 32.76-36.68 | Within weeks, a bill passed with three million pounds to fix the river. | Within weeks, a bill passed with three million pounds to fix the river. | Within weeks, a bill passed with three million pounds to fix the river. | IDENTICAL | [0.54] / [0.5] / [0.52] |
| million | 32.76-36.68 | Within weeks, a bill passed with three million pounds to fix the river. | Within weeks, a bill passed with three million pounds to fix the river. | Within weeks, a bill passed with three million pounds to fix the river. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| luckily | 34.62-39.06 | with three million pounds to fix the river. Luckily, the government finally had the money. | with three million pounds to fix the river. Luckily, the government finally had the money. | with three million pounds to fix the river. Luckily, the government finally had the money. | IDENTICAL | [1.0] / [0.99] / [0.99] |
| unluckily | 36.95-41.56 | Luckily, the government finally had the money. Unluckily, someone had to build a sewer under an in... | Luckily, the government finally had the money. Unluckily, someone had to build a sewer under an in - | Luckily, the government finally had the money. Unluckily, someone had to build a sewer under an... | word OK, context differs | [0.97] / [0.96] / [0.93] |
| sewer | 39.06-42.24 | Unluckily, someone had to build a sewer under an entire city. | Unluckily, someone had to build a sewer under an entire city. | Unluckily, someone had to build a sewer under an entire city. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| engineer | 42.24-45.61 | that someone was an engineer named Joseph Bazalgette. | that someone was an engineer named Joseph Bazalgette. | that someone was an engineer named Joseph Basiljack. | word OK, context differs | [0.99] / [0.99] / [0.99] |
| bazalgette | 43.57-47.45 | engineer named Joseph Bazalgette. His giant sewers caught the waste. | engineer named Joseph Bazalgette. His giant sewers caught the waste. | engineer named Joseph Bazalgette. His giant sewers caught the waste. | IDENTICAL | [0.78] / [0.76] / [0.67] |
| sewers | 45.00-47.50 | Basil Gen. His giant sewers caught the waste. | Basil Gen. His giant sewers caught the waste. | Basil Jet. His giant sewers caught the waste. | word OK, context differs | [0.99] / [0.99] / [0.98] |
| cholera | 49.36-52.88 | to the edge of London. Cholera could not make politicians act. | to the edge of London. Cholera could not make politicians act. | to the edge of London. Cholera could not make politicians act. | IDENTICAL | [0.84] / [0.84] / [0.84] |
| politicians | 50.36-52.99 | Cholera could not make politicians act. | Cholera could not make politicians act. | Cholera could not make politicians act. | IDENTICAL | [0.71] / [0.69] / [0.82] |
| act | 50.36-54.12 | cholera could not make politicians act a bad smell could | cholera could not make politicians act a bad smell could | cholera could not make politicians act a bad smell could | IDENTICAL | [0.99] / [0.99] / [0.98] |
| smell | 51.81-54.47 | Politicians Act. A bad smell could. | Politicians Act. A bad smell could. | Politicians Act, a bad smell could. | IDENTICAL | [1.0] / [1.0] / [1.0] |
