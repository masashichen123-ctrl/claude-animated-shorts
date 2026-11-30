# The Dancing Plague - soundtrack cue sheet

All sound is original and synthesized in numpy/scipy: instruments in `instruments.py` (guitar pluck, upright bass, brushes, shaker, soft kick, vibes, glockenspiel, pizzicato, tuba, bassoon, Rhodes from the shared kit + the new fiddle, recorder, bagpipe drone, hand drum and lute pluck) + a soft honky-tonk upright piano added in `music.py`; SFX in `sfx_dance.py` (dancing feet and heel steps, purse, tuning-up fiddles, saw, hammers, plank crash, door boom, swishes, star chimes, wobble, flops, drum thud, paper, prayer murmur) with helpers from `sfx_chicago.py` / `sfx_marathon.py` / `sfx_gen.py` / `sfx_emu.py` / `sfx_bat.py` / `sfx_whale.py` / `sfx_pigeon.py` / `sfx_vault.py` / `sfx_stink.py`; placed by `music.py` / `sfx.py` from `timeline.py` (frames from SHOTS.md), mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch, no time change). Rebuild everything + verify: `bash audio/build.sh` (mix only: `python3 audio/mix.py --fresh`).

## Files
| file | content |
|---|---|
| `public/dance/mix.wav` = `voice/mix_final.wav` | final mix, 48 kHz, stereo, 24-bit, 2,784,000 samples = 58.000 s |
| `audio/out/stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain, after the master limiter's gain curve: voice + music + sfx = mix.wav |
| `audio/check.py` | verification: whisper transcription of voice.wav vs the mix (faster-whisper small.en), sample count |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.02 LUFS**, true peak **-1.30 dBTP**, LRA 1.8 LU, max momentary -9.8 LUFS, max short-term -13.1 LUFS; 0 samples at full scale
- Stems at mix gain: voice -14.0 LUFS (peak -1.0 dBFS, max momentary -9.8 LUFS), music -29.2 LUFS, sfx -35.5 LUFS (master gain +7.53 dB and the limiter gain curve, the same on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.3 dBTP): max gain reduction 7.81 dB, active (>0.1 dB) on 25.93 % of samples; inside speech: max 7.81 dB, 90th / 99th percentile 0.85 / 3.93 dB, active on 30.8 % of speech samples. This peak limiting is the only processing besides gain that reaches the narration (same approach as the emu and bat mixes): the TTS voice's true-peak-to-loudness ratio is too high to reach -14 LUFS at <= -1 dBTP with gain alone.
- Discontinuity check: 161 boundaries (start + end of every placed SFX event, every music cut / re-entry) checked on the SFX and music stems, 0 suspicious.

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.4 LUFS
  Loudness range:
    LRA:         1.8 LU
    Threshold: -34.4 LUFS
    LRA low:   -15.3 LUFS
    LRA high:  -13.5 LUFS
  True peak:
    Peak:       -1.3 dBFS
```

## Voice on top: per-section loudness
Key: words.json spans, widened by the voice's own measured activity. Music: -3 dB gentle duck under speech (attack 250 ms, release 600 ms) + +4 dB bloom in gaps >= 0.55 s; section gain set so the music sits -18.0 LU (+ per-section offset) under the voice over the spoken parts. SFX: -3 dB duck under speech (attack 30 ms, release 250 ms).
Columns: integrated LUFS per stem at mix gain; then over 400 ms windows centred on speech: median voice-music, median and 10th percentile voice-bed (bed = music + sfx); bloom = median music level in the gaps minus in speech (LU).

| section | time s | voice | music | sfx | voice-music (speech, med) | voice-bed med | voice-bed p10 | bloom |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-5.50 | -13.8 | -31.5 | -40.5 | 17.6 | 17.2 | 13.3 | -0.3 |
| street | 5.50-12.33 | -14.2 | -31.3 | -34.4 | 18.6 | 18.2 | 13.9 | 2.1 |
| join | 12.33-17.27 | -13.3 | -30.0 | -38.9 | 17.4 | 17.0 | 11.9 | 1.4 |
| chamber | 17.27-22.07 | -13.6 | -30.6 | -43.0 | 17.3 | 17.1 | 12.6 | -1.2 |
| plan | 22.07-26.93 | -14.2 | -30.1 | -38.5 | 19.2 | 18.8 | 13.2 | 5.7 |
| guild | 26.93-31.33 | -14.1 | -31.0 | -35.2 | 17.1 | 16.3 | 10.7 | -1.6 |
| chaos | 31.33-36.67 | -14.1 | -31.0 | -38.0 | 21.1 | 19.1 | 13.0 | 2.7 |
| ban | 36.67-43.00 | -13.5 | -31.1 | -35.6 | 25.4 | 19.8 | 14.9 | 2.9 |
| road | 43.00-46.17 | -14.3 | -31.2 | -39.8 | 17.3 | 16.9 | 13.6 | 1.1 |
| library | 46.17-51.33 | -14.6 | -31.6 | -44.7 | 17.4 | 17.3 | 13.3 | 2.4 |
| dusk | 51.33-56.57 | -14.1 | -31.2 | -47.4 | 17.2 | 17.1 | 13.3 | -0.3 |
| end | 56.57-58.00 | - | -17.2 | -25.9 | - | - | - | - |

Music under the voice: median over the sections' speech windows **17.4 LU**; in the longer gaps (>= 0.55 s) the music's median momentary level is **11.4 LU** under the voice's integrated loudness.

Applied section gains (dB): hook -19.2, street -19.1, join -17.2, chamber -18.2, plan -18.6, guild -13.0, chaos -20.3, ban -14.5, road -14.9, library -18.0, dusk -14.2, end -14.2. Music rides: 3.25-4.20 s -4.0 dB

Narration gaps (measured on voice.wav), where the louder hits and the music blooms go: 1.91-2.24, 5.28-5.94, 7.87-8.24, 12.13-12.46, 13.37-13.72, 15.46-15.72, 16.93-17.28, 19.56-19.86, 21.01-21.31, 22.32-22.96, 24.26-24.56, 26.26-26.70, 28.05-28.26, 29.01-29.24, 31.58-31.94, 32.97-33.28, 35.08-35.25, 36.34-36.78, 39.12-39.40, 40.26-40.52, 43.13-43.56, 45.67-46.27, 48.66-48.84, 54.62-54.86.

## Music map (chill score with a light medieval-fair wink: laid-back acoustic bed at 92 bpm swung, a straight 138 (152 in the chaos) dance feel for the dancing shots, D dorian / D major)
Soft honky-tonk upright piano (own additive model) comping lazy after-beats and little answers inside narration gaps; fingerpicked nylon guitar, round upright bass, brushes + shaker + soft kick, a warm Rhodes, vibes / glockenspiel / pizz for the sparkle, a soft tuba 'bwomp' and a soft bassoon 'wah' for the sour jokes; the medieval colour: a soft recorder, a hand (frame) drum, a lute-like pluck, and for the in-world band (shots 1, 3, 6, 7) a bowed fiddle, a bagpipe drone and a mellow cornett playing one ORIGINAL 8-bar tune (D dorian, composed here, no existing melody); a D6/9 resolve with the wink 'ting'.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | HOOK: a soft medieval-fair underlay at 138 bpm - lute-like ostinato, upright bass, hand drum, shaker, a recorder tune (D dorian: Dm7 Cmaj7 Dm7 Am7) |
| 4.97 | 149 | BAND @149: the band strikes up - a fiddle run (D3 A3 D4 F4), the band's original 8-bar tune on fiddle, cornett, bagpipe drone, louder hand drum; stops dead on the flash @165 |
| 5.62 | 169 | THE MORNING: a lazy loop - guitar, bass, piano after-beats, brushes, shaker (Dm7 G6 Dm7 Am7); a rising lift (D F# A) in the gap after 'band.' |
| 7.23 | 217 | SPIRE @217: a vibes chord (D4 F#4 A4) rings with the far cathedral bell; a 3-note recorder answer in the door gap (7.87-8.24) |
| 11.12 | 334 | FRAU TROFFEA @336: the music stops - only her heels keep the rhythm (SFX) until the baker drops his loaf |
| 13.87 | 416 | LOAF @416: a hand drum + shaker join the footsteps' beat; lute ostinato @14.2 (cobbler), recorder tune + bass @14.7 (child, merchants) |
| 15.77 | 473 | SWELL @472-494: the fiddle, a cornett and the bagpipe drone join as the square fills with hundreds |
| 17.00 | 510 | THE COUNCIL CHIEF: a small bassoon 'wah-wah-waaah' (D3 C#3 B2) in the gap after 'hundreds.' |
| 17.45 | 524 | THE CHAMBER: a warm loop - guitar, bass, piano, brushes, a Rhodes pad (Dm7 G6 Dm7 Am7) |
| 21.60 | 648 | JIG @648-661: the doctors' tiny jig - the dance tune's first notes on lute at 160 bpm |
| 22.12 | 664 | LUCKILY: bright and warm - guitar, bass, piano, brushes, shaker in D major (D6/9 G6 D6/9 A7); a glockenspiel 'ta-da' (D6 F#6 A6) for the scroll @718 |
| 24.29 | 729 | UNLUCKILY: the band stops, a small bassoon 'wah-wah-waaah' (E3 Eb3 D3) in the gap after 'plan.'; then a thin Dm7 / Gm7 guitar + bass |
| 25.83 | 775 | FREEZE @775: everything stops; a soft tuba 'bwomp' (D2) with the gulp in the gap after 'dancing.'; three tiptoe pizz notes |
| 26.97 | 809 | DOORS @809: a low bagpipe drone swells with the guildhall doors; a hand drum + lute pick up the hammers' beat @27.5-28.9 |
| 29.00 | 870 | TUNING UP @883-893: the music hushes to the drone while the SFX fiddles and pipes tune |
| 30.47 | 914 | FLOURISH @914: a fiddle run (D3 A3 D4 F4 A4 D5) + cornett, then the band's tune from the professional dancers @928 |
| 31.93 | 958 | FRANTIC @958: the band plays faster (152 bpm) - fiddle, recorder an octave up, cornett, drone, drum, lute (manic but soft) |
| 33.28 | 998 | WOBBLE @999: the band winds down - the music stops, a fiddle slides down a 6th (D5 -> F4); a woozy half-time loop (76 bpm, detuned piano, Dm7 Gm7 Dm7 Am7) |
| 34.05 | 1021 | FLOPS @1015-1075: glockenspiel star chimes (A6 C7 E7) and soft tuba 'bwomps' (D2 G1 C2) as the dancers flop onto benches |
| 36.82 | 1105 | THE DUSK: a gentle half-time loop (Dm7 Bb6 Gm7 Am7), guitar + bass + piano + a Rhodes pad; a sigh 'wah' in the gap after 'banned'/'minds' |
| 39.88 | 1196 | THE RED X @1197: the music STOPS dead on the stamp (a low hand-drum 'dum'); hush through the stage teardown and the nailed-up sign |
| 43.18 | 1295 | GOLDEN HOUR: a hopeful slow loop (Fmaj9 Cmaj7 Dm7 Am7), guitar + bass + piano after-beats |
| 45.00 | 1350 | SHRINE @1349: a hush - one Rhodes chord (Fmaj9) and a soft vibes chord, nothing else; one foot keeps tapping (SFX) |
| 46.30 | 1389 | THE LIBRARY: a curious walk at 100 bpm (Dm7 G6 Em7 A7), guitar + bass + piano + brushes; a vibes note on the pointer @1415 |
| 49.50 | 1485 | FAMINE @1484: two falling vibes notes and the band thins; a small sour 'wah' under 'disease' @1504 |
| 50.72 | 1522 | STRESS @1520-1533: a rising pizz run (A3 C4 D4 E4 F4 G4 A4) with the clock's ticks, cut at the dissolve @1540 |
| 51.45 | 1544 | THE DUSK SQUARE: a lone, quiet guitar + bass (Dm7 Am7), half-time |
| 53.00 | 1590 | SWAY @1590: a soft lute pulse at 96 bpm with bass, hand drum, shaker; the band's tune on a faint recorder from 'remember' - the in-joke |
| 56.63 | 1699 | WINK @1700: a warm D6/9 (rolled guitar, piano, low D) with a pizz 'ting' (D6) + glockenspiel (A6 D7) |

## SFX events
naive = the event's level vs the voice stem (max momentary, LU); applied = naive - 4 dB + offsets; beds are integrated loudness. 'mix LUFS' = the event's max momentary at mix gain, before the -3 dB speech duck (compare: voice max momentary -9.8 LUFS, integrated -14.0 LUFS). Events moved off their locked frame (bright / sustained part into the measured gap next to the word; a dark short part of most of them stays on the frame): door creak 8.0 (frame 247 = 8.23, inside the gap 7.87-8.24), X slap 39.27 (frame 1182 = 39.4, gap 39.12-39.40), freeze-gulp 26.34 (frame 775 = 25.83, gap 26.26-26.70), star chimes 33.0 and 36.4 (gaps 32.97-33.28 and 36.34-36.78), the cathedral bell's second stroke 7.93, the tuning-up start 29.02 (gap 29.01-29.24) and the saw start 28.02 (gap 28.05-28.26); everything else sits on its frame (dark / low-passed) or just before the word it covers.

## Speech-band masking check (key words)
For every word of words.json (window = word start .. end + 0.10 s): voice level minus SFX / music / bed (music + sfx) level, both band-passed 300-5000 Hz (the consonant / formant band), at mix gain after duck and limiter. 'worst 50 ms' = the smallest voice-minus-SFX margin over 50 ms frames inside the word. Rule from the bat short: SFX >= 12 dB under the voice in this band on every word (low sub content below 300 Hz is allowed, it does not mask consonants).

| word | time s | voice-SFX dB | worst 50 ms | voice-music dB | voice-bed dB |
|---|---|---|---|---|---|
| dancing | 3.34-3.68 | 29.0 | 17.9 | 21.7 | 21.0 |
| plague | 3.68-3.98 | 25.6 | 16.2 | 18.4 | 17.6 |
| hiring | 4.48-4.84 | 29.2 | 17.3 | 20.9 | 20.3 |
| band | 4.98-5.28 | 25.8 | 21.7 | 13.4 | 13.2 |
| Strasbourg | 7.24-7.80 | 27.3 | 20.5 | 16.4 | 16.0 |
| Frau | 9.06-9.42 | 34.5 | 25.8 | 20.0 | 19.8 |
| Troffea | 9.42-9.88 | 38.0 | 25.8 | 22.4 | 22.3 |
| dance | 11.68-11.96 | 29.7 | 17.9 | 77.9 | 29.7 |
| joined | 14.76-15.20 | 29.0 | 18.3 | 19.8 | 19.3 |
| hundreds | 16.48-16.76 | 20.7 | 12.0 | 13.6 | 12.9 |
| council | 17.58-17.92 | 29.3 | 20.4 | 20.6 | 20.3 |
| doctors | 18.56-18.90 | 34.2 | 23.1 | 21.8 | 21.6 |
| doctors | 19.94-20.26 | 30.8 | 22.7 | 25.7 | 24.5 |
| dance | 21.60-21.88 | 29.1 | 21.2 | 19.3 | 18.8 |
| Luckily | 23.00-23.22 | 44.7 | 39.5 | 21.3 | 21.3 |
| plan | 23.94-24.18 | 27.7 | 22.8 | 12.6 | 12.5 |
| Unluckily | 24.56-24.94 | 27.1 | 19.6 | 24.7 | 22.7 |
| plan | 25.18-25.44 | 32.5 | 14.8 | 32.1 | 29.2 |
| dancing | 25.84-26.26 | 22.5 | 15.4 | 62.8 | 22.5 |
| guildhalls | 27.52-28.00 | 29.3 | 20.2 | 15.2 | 15.0 |
| stage | 28.58-28.92 | 21.5 | 15.1 | 18.0 | 16.1 |
| musicians | 29.76-30.24 | 25.4 | 15.2 | 23.3 | 21.3 |
| dancers | 30.94-31.38 | 28.5 | 19.4 | 10.5 | 10.4 |
| worse | 32.52-32.78 | 25.0 | 14.2 | 17.3 | 16.7 |
| dancers | 33.46-33.84 | 24.8 | 18.4 | 22.5 | 20.4 |
| collapsed | 33.84-34.22 | 30.1 | 18.1 | 21.0 | 20.3 |
| exhaustion | 35.82-36.28 | 38.9 | 22.7 | 26.1 | 25.9 |
| banned | 39.50-39.74 | 40.7 | 32.8 | 30.0 | 29.6 |
| music | 39.90-40.26 | 21.1 | 13.2 | 26.7 | 20.0 |
| tore | 40.52-40.78 | 31.5 | 19.0 | 86.1 | 31.5 |
| stage | 41.18-41.54 | 30.3 | 20.0 | 120.4 | 30.3 |
| restricted | 41.78-42.14 | 29.9 | 15.2 | 180.3 | 29.9 |
| dancing | 42.60-43.12 | 27.1 | 14.1 | 25.7 | 23.3 |
| shrine | 44.98-45.24 | 27.0 | 15.8 | 17.4 | 16.5 |
| psychogenic | 47.46-48.10 | 41.2 | 33.5 | 18.4 | 18.4 |
| famine | 49.46-49.82 | 28.9 | 35.5 | 18.7 | 18.3 |
| stress | 51.10-51.50 | 23.6 | 15.7 | 16.9 | 16.0 |
| dancing | 53.52-53.96 | 33.4 | 28.2 | 17.9 | 17.8 |
| Strasbourg | 55.04-55.28 | 43.4 | 34.9 | 18.2 | 18.2 |
| band | 55.68-55.88 | 25.6 | 9.9 | 14.4 | 14.1 |
| first | 55.88-56.22 | 27.9 | 27.1 | 15.7 | 15.4 |

All 163 words: minimum voice-SFX margin 13.5 dB ('remember' @ 54.50 s); minimum voice-bed margin -4.8 dB ('remember' @ 54.50 s). No word has the SFX within 12 dB.

| # | time s | frame | cue | what | naive | applied | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0 | amb_market (bed) | the Strasbourg market square, bright summer day: a big crowd murmur (shot 1) | -32 | -32.0 | -46.0 | +0.00 |
| 2 | 0.000 | 0 | dancing_feet (bed) | @0-165 hundreds of frantic dancing feet on the cobbles (dark), DOUBLING in speed and level @149 when the band strikes up | -27 | -27.0 | -41.0 | +0.00 |
| 3 | 4.447 | 134 | purse_chink | @134 the council chief hands the heavy purse to the fiddler: a dull coin-bag thump + coin chinks (dark; lands just before 'hiring') | -17 | -17.0 | -31.0 | -0.15 |
| 4 | 5.500 | 165 | amb_morning (bed) | a quiet July morning in a narrow street: a soft breeze, a far dog, a faint stir (shot 2) | -36 | -36.0 | -50.0 | +0.00 |
| 5 | 5.500 | 165 | flash_pff | @165 the white FLASH: a soft muffled 'pfoomf' (sub + dark air), not a bang (in the gap 5.28-5.94) | -8 | -8.0 | -22.0 | +0.00 |
| 6 | 6.530 | 198 | calendar_flip | @198 a calendar page flips over to the sun (a soft dark 'fwip-fwip', under 'in' / 'July') | -26 | -26.0 | -40.0 | -0.30 |
| 7 | 6.850 | 206 | dawn_birds (bed) | @217 dawn birds over the rooftops, fading as she dances (shot 2) | -38 | -38.0 | -52.0 | +0.00 |
| 8 | 7.233 | 217 | cathedral_bell | @217 a distant cathedral bell over the rooftops (far, dark, long tail; first stroke under 'Strasbourg') | -24 | -24.0 | -38.0 | -0.35 |
| 9 | 7.930 | 238 | cathedral_bell2 | the bell's second stroke in the gap before 'when' (7.87-8.24) | -22 | -22.0 | -36.0 | -0.35 |
| 10 | 7.940 | 247 | door_creak | @247 a door creaks open: a short wooden creak and a latch 'tok', inside the gap 7.87-8.24 (frame 247 = 8.23) | -14 | -14.0 | -28.0 | +0.30 |
| 11 | 11.180 | 336 | troffea_heels | @336-350 Frau Troffea kicks up her heels and begins to dance: a step on every beat of the 138 bpm dance grid (dark), her footsteps ARE the beat until the baker joins @416 | -23 | -23.0 | -37.0 | -0.10 |
| 12 | 12.300 | 369 | amb_square (bed) | the square at morning, filling with people: a growing murmur (shot 3) | -35 | -35.0 | -49.0 | +0.00 |
| 13 | 13.827 | 416 | loaf_thud | @416 the baker drops his loaf: a soft dark floury 'phlump' (under 'soon') | -19 | -19.0 | -33.0 | +0.25 |
| 14 | 14.147 | 425 | join_boing1 | @425 the cobbler join with a jolt: a small dark 'boing' + a step flurry (under 'other people joined') | -27 | -27.0 | -41.0 | -0.35 |
| 15 | 14.200 | 426 | crowd_swell (bed) | @472-494 the square fills with hundreds: a swelling tide of dancing feet and voices (dark) | -27 | -27.0 | -41.0 | +0.00 |
| 16 | 14.413 | 433 | join_boing2 | @433 the child join with a jolt: a small dark 'boing' + a step flurry (under 'other people joined') | -27 | -27.0 | -41.0 | +0.30 |
| 17 | 14.747 | 443 | join_boing3 | @443 the merchants join with a jolt: a small dark 'boing' + a step flurry (under 'other people joined') | -27 | -27.0 | -41.0 | -0.10 |
| 18 | 15.733 | 472 | crowd_cheer | @472 the crowd swells: a soft murmur of voices rising (dark, under 'By some accounts') | -24 | -24.0 | -38.0 | +0.00 |
| 19 | 17.200 | 516 | amb_chamber (bed) | the council chamber, warm: room tone, a quiet murmur, a creaking bench (shot 4) | -34 | -34.0 | -48.0 | +0.00 |
| 20 | 17.883 | 538 | plead | @538 the council chief leans forward, pleading: a tiny worried 'ooh' (dark, quiet; under 'asked') | -25 | -25.0 | -39.0 | -0.20 |
| 21 | 18.517 | 557 | beard_murmur | @557 the doctors confer, stroking their beards: low 'hm-hm' murmurs (dark; under 'doctors') | -24 | -24.0 | -38.0 | +0.20 |
| 22 | 19.600 | 596 | chart_rustle | @596-619 the chart is held up: paper rustle (starts in the gap 19.56-19.86, then dark and quiet under 'doctors had a theory') | -22 | -22.0 | -36.0 | +0.20 |
| 23 | 21.600 | 648 | jig_shoes | @648-661 the doctors' tiny jig: six little shoe taps (dark; under 'dance it out') | -24 | -24.0 | -38.0 | +0.10 |
| 24 | 22.000 | 660 | amb_chamber2 (bed) | the council chamber, bright: room tone and a restless shuffle (shot 5) | -34 | -34.0 | -48.0 | +0.00 |
| 25 | 23.433 | 703 | scroll_unroll | @703-718 the chief unrolls a big scroll: a papery unroll (dark, under 'the city had a plan') | -22 | -22.0 | -36.0 | +0.10 |
| 26 | 23.993 | 718 | applause | @718 the councillors applaud: a small round of clapping, swelling into the gap after 'plan.' (24.26-24.56) and gone before 'Unluckily' | -21 | -21.0 | -35.0 | +0.00 |
| 27 | 25.267 | 755 | scroll_tap | @755 the chief proudly taps the scroll (a dull paper-and-wood tap, under 'plan') | -27 | -27.0 | -41.0 | +0.15 |
| 28 | 25.833 | 775 | held_breath | @775 a dark held-breath hush as the smiles freeze (under 'dancing') | -27 | -27.0 | -41.0 | +0.10 |
| 29 | 26.340 | 790 | freeze_gulp | @775 the councillors' smiles freeze, one gulps: a small gulp in the gap after 'dancing.' (frame 775 = 25.83; a 'held breath' sits on the frame) | -16 | -16.0 | -30.0 | -0.10 |
| 30 | 26.900 | 807 | amb_guild (bed) | the golden guildhall square: a light murmur, a breeze (shot 6) | -35 | -35.0 | -49.0 | +0.00 |
| 31 | 26.967 | 809 | doors_boom | @809-826 the huge guildhall doors swing open with a boom (a long low creak, then a deep boom @826, dark; under 'Officials opened the guildhalls') | -15 | -15.0 | -29.0 | +0.00 |
| 32 | 28.020 | 841 | saw | @848 carpenters saw planks: saw strokes begin in the gap 28.05-28.26 and run dark under 'built a stage' | -26 | -26.0 | -40.0 | -0.40 |
| 33 | 28.267 | 848 | hammering | @848-857 carpenters hammer the stage together: six dark hammer blows on the beat (under 'built a stage') | -19 | -19.0 | -33.0 | +0.35 |
| 34 | 29.020 | 883 | tuning_up | @883-893 the musicians arrive tuning up: fiddles and pipes tuning from the gap 29.01-29.24, quiet and round under 'hired musicians' | -22 | -22.0 | -36.0 | +0.00 |
| 35 | 30.467 | 914 | dancers_swish | @914-928 the professional dancers leap on and pirouette: three ribbon swishes (dark air; under 'professional dancers') | -31 | -31.0 | -45.0 | +0.00 |
| 36 | 30.883 | 928 | dancer_landing | @928 the dancer lands the pirouette on the stage (a soft dark plank 'tap') | -26 | -26.0 | -40.0 | +0.00 |
| 37 | 31.250 | 938 | chaos_feet (bed) | @958-1075 the whole crowd spinning into chaos (frantic feet + voices, dark), thinning as the dancers wobble and flop | -27 | -27.0 | -40.9 | +0.00 |
| 38 | 31.833 | 958 | spin_whirl | @958-976 the crowd spins into chaos: whirling swishes of bonnets and skirts (dark; under 'It made things worse') | -23 | -23.0 | -37.0 | +0.00 |
| 39 | 33.000 | 990 | star_chimes0 | @999 little star chimes start in the gap 32.97-33.28 (comic) | -19 | -19.0 | -33.0 | +0.30 |
| 40 | 33.280 | 999 | wobble | @999 individual dancers wobble, eyes swirling: a dizzy low 'woo-ooo' (dark; under 'Some dancers') | -21 | -21.0 | -35.0 | -0.30 |
| 41 | 33.833 | 1015 | flop1 | @1015 a dancer flops onto a bench ('collapsed'): a soft dark thud | -26 | -26.0 | -40.0 | -0.40 |
| 42 | 34.467 | 1034 | flop2 | @1034-1062 two more dancers flop onto the ground (soft, dark; under 'heart attacks, strokes') | -26 | -26.0 | -40.0 | +0.40 |
| 43 | 34.560 | 1037 | star_chimes1 | @1039 tiny star chimes circling a fallen dancer (quiet) | -26 | -26.0 | -40.0 | -0.30 |
| 44 | 35.400 | 1062 | flop3 | @1062 a baker spread-eagles on the ground, loaf on his chest (a soft dark thud + a loaf 'bop') | -25 | -25.0 | -39.0 | +0.00 |
| 45 | 35.833 | 1075 | drum_sleep | @1075 a child falls asleep on a drum: one soft low drum thud (dark; under 'exhaustion') | -22 | -22.0 | -36.0 | +0.30 |
| 46 | 36.400 | 1092 | star_chimes2 | @1075 the last star chimes, in the gap after 'exhaustion.' (36.34-36.78) | -17 | -17.0 | -31.0 | +0.25 |
| 47 | 36.600 | 1098 | amb_dusk (bed) | the council steps at dusk: a hushed, tired murmur and a breeze (shot 8) | -36 | -36.0 | -50.0 | +0.00 |
| 48 | 37.983 | 1138 | head_shake | @1138-1159 the exhausted chief slowly shakes his head: a soft cloth swish (dark; under 'changed their minds') | -26 | -26.0 | -40.0 | -0.20 |
| 49 | 38.583 | 1159 | sigh | @1159 a long tired sigh (dark, quiet; under 'minds') | -25 | -25.0 | -39.0 | +0.10 |
| 50 | 39.270 | 1178 | x_slap | @1182 a hand slaps the big red X onto the drum: a crisp 'smack' in the gap 39.12-39.40 (frame 1182 = 39.4), just before 'banned' | -13 | -13.0 | -27.0 | +0.10 |
| 51 | 39.900 | 1197 | x_thud | @1197 the red X thud on the drum: a dark hollow drum boom (under 'music') | -17 | -17.0 | -31.0 | +0.10 |
| 52 | 40.533 | 1216 | planks_crash | @1216-1235 carpenters tear the stage down: timber tearing and planks crashing to the ground (dark; under 'tore down the stage') | -15 | -15.0 | -29.0 | +0.00 |
| 53 | 41.633 | 1249 | nail_hammer | @1249-1278 a crier nails up the sign: four hammer blows (dark; under 'restricted public dancing') | -23 | -23.0 | -37.0 | +0.30 |
| 54 | 42.950 | 1288 | amb_country (bed) | a country road at golden hour: a light breeze, rustling leaves, far birdsong (shot 9) | -33 | -33.0 | -47.0 | +0.00 |
| 55 | 43.150 | 1294 | wagon (bed) | @1310-1336 a creaking wagon rolling over a country road (clip-clop, wheels, wood creak; dark) | -30 | -30.0 | -44.0 | +0.00 |
| 56 | 44.533 | 1336 | wagon_wheel | @1336 the wagon's wheels lurch over a rut (a dark knock) | -26 | -26.0 | -40.0 | +0.40 |
| 57 | 44.967 | 1349 | chapel_bell | @1349 the hilltop chapel bell: a far, dark bell stroke (under 'shrine') | -23 | -23.0 | -37.0 | +0.30 |
| 58 | 44.980 | 1349 | prayer (bed) | @1349-1363 a hushed murmur of prayer at the chapel (dark) | -35 | -35.0 | -49.0 | +0.00 |
| 59 | 45.780 | 1373 | foot_tap1 | @1363 one foot keeps tapping: a lone soft tap in the gap 45.67-46.27 | -20 | -20.0 | -34.0 | +0.00 |
| 60 | 46.020 | 1381 | foot_tap2 | ...and again | -22 | -22.0 | -36.0 | +0.00 |
| 61 | 46.100 | 1383 | amb_library (bed) | the university library, warm: a quiet room tone, a far clock, a page turn (shot 10) | -35 | -35.0 | -49.0 | +0.00 |
| 62 | 46.167 | 1385 | xf_air | soft warm-air swell through the dissolve @1385 | -27 | -27.0 | -41.0 | +0.00 |
| 63 | 47.137 | 1415 | pointer_tap | @1415 the historian taps the chart with her pointer: a dark wooden tap (before 'mass') | -24 | -24.0 | -38.0 | -0.10 |
| 64 | 49.467 | 1484 | bowl_clink | @1484 an empty bowl clinks (a small ceramic 'tink', dark; under 'famine') | -26 | -26.0 | -40.0 | +0.20 |
| 65 | 50.133 | 1504 | cough | @1504 a green-faced figure coughs: a small far cough (dark; under 'disease') | -26 | -26.0 | -40.0 | +0.40 |
| 66 | 50.667 | 1520 | steam_hiss | @1520-1533 steam hisses from the stressed figure's ears (dark; under 'enormous stress') | -29 | -29.0 | -43.0 | -0.20 |
| 67 | 50.717 | 1520 | clock_tick | @1520-1540 a clock ticks beside the steaming face (dark ticks, quicker and quicker) | -27 | -27.0 | -41.0 | +0.30 |
| 68 | 51.250 | 1538 | amb_dusk_square (bed) | the quiet dusk square: a far murmur, a breeze, a few crickets (shot 11) | -36 | -36.0 | -50.0 | +0.00 |
| 69 | 51.333 | 1540 | xf_air | soft warm-air swell through the dissolve @1540 | -27 | -27.0 | -41.0 | +0.00 |
| 70 | 52.467 | 1574 | foot_tap | @1574 a lone figure taps a foot (one soft, dark tap; just after 'a') | -26 | -26.0 | -40.0 | +0.00 |
| 71 | 52.950 | 1588 | sway_murmur (bed) | @1590-1606 a small crowd starts to sway: a soft murmur and slow shuffle (dark) | -33 | -33.0 | -47.0 | +0.00 |
| 72 | 55.867 | 1676 | shrug | @1676 he peeks at the camera and shrugs: a soft cloth rustle (dark; under 'first') | -29 | -29.0 | -43.0 | +0.15 |
| 73 | 56.667 | 1700 | wink_ting | @1700 the drummer winks: a bright 'ting' (the voice has ended at 56.2) | -9 | -9.0 | -23.0 | +0.20 |
| 74 | 57.000 | 1710 | gull_end | a last far swallow-like chirp over the dusk square as the picture ends (quiet) | -26 | -26.0 | -40.0 | -0.40 |
| 75 | 1650.990 | 1651 | face_palm | @1651 the chief puts his face in his hand: a dull dark 'pap' (low-passed; on 'Strasbourg' it is deliberately soft) | -22 | -22.0 | -36.0 | -0.10 |

## Verification
- Mix stream: `stream|sample_rate=48000|channels=2|bits_per_sample=24|duration_ts=2784000`
- exact length 2,784,000 samples, stereo: OK; voice/mix_final.wav identical to public/dance/mix.wav: OK
- whisper small.en (int8, cpu) on voice.wav: "In 1518, a city tried to stop a dancing plague by hiring a band. It started in July in Strasbourg, when a woman named Frau Trofea stepped into the street and began to dance. She did not stop, and soon other people joined her. By some accounts hundreds. The city council asked the doctors what to do. The doctors had a theory. Let them dance it out. Luckily, the city had a plan. Unluckily, the plan was more dancing. Officials opened the guild halls, built a stage, stage, and hired musicians and professional dancers. It made things worse. Some dancers collapsed from heart attacks, strokes, and exhaustion. After a while, the authorities changed their minds. They banned the music, tore down the stage, and restricted public dancing. The worst cases were sent to a shrine to pray. Historians think it was mass psychogenic illness, caused by famine, disease, and enormous stress. So if a crowd ever can't stop dancing, remember, Strasbourg tried the band first. first."
- whisper small.en on the mix: "In 1518, a city tried to stop a dancing plague by hiring a band. It started in July in Strasbourg, when a woman named Frau Trofea stepped into the street and began to dance. She did not stop, and soon other people joined her. By some accounts hundreds. City council asked the doctors what to do. The doctors had a theory, let them dance it out. Luckily the city had a plan. Unluckily the plan was more dancing. Officials opened the guild halls, built a stage, and hired musicians and professional dancers. It made things worse. Some dancers collapsed from heart attacks, strokes, and exhaustion. After a while, the authorities changed their minds. They banned the music, tore down the stage, and restricted public dancing. The worst cases were sent to a shrine to pray. Historians think it was mass psychogenic illness caused by famine, disease, and enormous stress. So if a crowd ever can't stop dancing, remember. Strasburg tried the band first."
- word-level diff voice.wav -> mix: - the - stage - strasbourg + strasburg - first
- word-level diff voice.wav -> voice stem alone (same voice, +master gain and limiter, no music / SFX): - the - stage - crowd - first
- word-level diff voice stem alone -> mix (what the music + SFX change): + crowd - strasbourg + strasburg
- SCRIPT.md words not literally in the voice-only transcript (whisper writes numbers as digits): ['troffea', 'guildhalls']
- SCRIPT.md words not literally in the mix transcript: ['troffea', 'guildhalls']
- 'dancing': voice-only probs [0.99, 0.99, 1.0, 1.0], mix probs [0.99, 0.99, 1.0, 1.0]
- 'plague': voice-only probs [0.97], mix probs [0.67]
- 'band': voice-only probs [1.0, 0.99], mix probs [1.0, 0.97]
- 'strasbourg': voice-only probs [0.84, 0.75], mix probs [0.78]
- 'frau': voice-only probs [0.93], mix probs [0.92]
- 'troffea': voice-only probs [], mix probs []
- 'hundreds': voice-only probs [0.58], mix probs [0.57]
- 'council': voice-only probs [0.99], mix probs [0.58]
- 'doctors': voice-only probs [0.96, 0.99], mix probs [0.95, 0.99]
- 'luckily': voice-only probs [0.98], mix probs [0.97]
- 'unluckily': voice-only probs [0.98], mix probs [0.97]
- 'guildhalls': voice-only probs [], mix probs []
- 'stage': voice-only probs [1.0, 0.05, 1.0], mix probs [1.0, 1.0]
- 'musicians': voice-only probs [1.0], mix probs [1.0]
- 'dancers': voice-only probs [1.0, 0.99], mix probs [0.99, 1.0]
- 'worse': voice-only probs [1.0], mix probs [1.0]
- 'collapsed': voice-only probs [0.93], mix probs [0.9]
- 'exhaustion': voice-only probs [1.0], mix probs [1.0]
- 'banned': voice-only probs [0.99], mix probs [0.98]
- 'restricted': voice-only probs [1.0], mix probs [1.0]
- 'shrine': voice-only probs [1.0], mix probs [1.0]
- 'psychogenic': voice-only probs [0.99], mix probs [0.98]
- 'famine': voice-only probs [1.0], mix probs [1.0]
- 'stress': voice-only probs [1.0], mix probs [1.0]
- 'first': voice-only probs [1.0, 0.03], mix probs [1.0]

Key-word windows (~3.5 s around each word, voice.wav vs the voice stem alone vs the mix, same cut; edges snapped to the quietest 10 ms of the voice within +-0.8 s, whisper on voice.wav vs on the mix, same cut):

| word | window s | voice.wav | voice stem (mix gain + limiter) | mix | mix vs voice stem | key-word prob voice / stem / mix |
|---|---|---|---|---|---|---|
| dancing | 1.95-5.42 | A city tried to stop a dancing plague by hiring a band. | a city tried to stop a dancing plague by hiring a band. | A city tried to stop a dancing plague by hiring a band. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| plague | 1.95-5.42 | A city tried to stop a dancing plague by hiring a band. | a city tried to stop a dancing plague by hiring a band. | A city tried to stop a dancing plague by hiring a band. | IDENTICAL | [0.91] / [0.97] / [0.68] |
| band | 4.16-7.64 | by hiring a band. It started in July in Strasbourg. | by hiring a band. It started in July in Strasbourg. | by hiring a band. It started in July in Strasbourg. | IDENTICAL | [1.0] / [0.99] / [1.0] |
| strasbourg | 5.42-9.97 | It started in July in Strasbourg when a woman named Frau Trofeus | It started in July in Strasbourg when a woman named Frau Trofeus | It started in July in Strasbourg, when a woman named Frau Trofeus | IDENTICAL | [0.81] / [0.81] / [0.77] |
| frau | 7.92-10.99 | when a woman named Frau Trofea stepped into the street. | when a woman named Frau Trofea stepped into the street. | when a woman named Frau Troffea stepped into the street. | word OK, context differs | [0.81] / [0.81] / [0.75] |
| troffea | 7.92-12.19 | when a woman named Frau Trofea stepped into the street and began to dance. | when a woman named Frau Trofea stepped into the street and began to dance. | when a woman named Frau Trofea stepped into the street and began to dance. | IDENTICAL | [] / [] / [] |
| hundreds | 15.49-18.14 | By some accounts, hundreds. City Council | By some accounts, hundreds. City Council | by some accounts hundreds. City Council | IDENTICAL | [0.95] / [0.94] / [0.78] |
| council | 15.49-19.63 | By some accounts, hundreds. City Council asked the doctors what to do. | By some accounts, hundreds. City Council asked the doctors what to do. | by some accounts hundreds. City Council asked the doctors what to do. | IDENTICAL | [0.93] / [0.92] / [0.89] |
| doctors | 17.00-19.67 | City Council asked the doctors what to do. | City Council asked the doctors what to do. | The City Council asked the doctors what to do. | word OK, context differs | [0.89] / [0.83] / [0.79] |
| doctors | 18.14-21.08 | Ask the doctors what to do. The doctors had a theory. | Ask the doctors what to do. The doctors had a theory. | Ask the doctors what to do. The doctors had a theory. | IDENTICAL | [0.93, 0.99] / [0.93, 0.98] / [0.93, 0.98] |
| luckily | 21.08-24.33 | Let them dance it out. Luckily, the city had a plan. | Let them dance it out. Luckily, the city had a plan. | Let them dance it out. Luckily, the city had a plan. | IDENTICAL | [1.0] / [1.0] / [0.99] |
| unluckily | 22.45-26.36 | Luckily, the city had a plan. Unluckily, the plan was more dancing. | Luckily, the city had a plan. Unluckily, the plan was more dancing. | Luckily, the city had a plan. Unluckily, the plan was more dancing. | IDENTICAL | [0.97] / [0.97] / [0.97] |
| dancing | 24.33-28.14 | Unluckily, the plan was more dancing. Officials opened the guild halls. | Unluckily, the plan was more dancing. Officials opened the guild halls. | Unluckily, the plan was more dancing. Officials opened the guild halls. | IDENTICAL | [0.95] / [0.95] / [0.94] |
| guildhalls | 26.36-29.04 | Officials opened the guild halls, built a stage. | Officials opened the guild halls, built a stage. | Officials opened the guild halls, built a stage. | IDENTICAL | [] / [] / [] |
| stage | 26.36-30.85 | Officials opened the guild halls, built a stage, and hired musicians and professionals. | Officials opened the guild halls, built a stage, and hired musicians and professionals. | Officials opened the guild halls, built a stage, and hired musicians and professionals. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| musicians | 28.14-31.65 | built a stage, and hired musicians and professional dancers. | built a stage, and hired musicians and professional dancers. | built a stage, and hired musicians and professional dancers. | IDENTICAL | [1.0] / [1.0] / [0.99] |
| dancers | 28.62-33.05 | stage, and hired musicians and professional dancers. It made things worse. | stage, and hired musicians and professional dancers. It made things worse. | stage and hired musicians and professional dancers. It made things worse. | IDENTICAL | [1.0] / [1.0] / [0.99] |
| worse | 31.65-35.00 | It made things worse. Some dancers collapsed from heart attack. | It made things worse. Some dancers collapsed from heart attack. | It made things worse. Some dancers collapsed from heart attack. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| dancers | 31.65-35.21 | It made things worse. Some dancers collapsed from heart attacks. | It made things worse. Some dancers collapsed from heart attacks. | It made things worse. Some dancers collapsed from heart attacks. | IDENTICAL | [0.98] / [0.98] / [0.98] |
| collapsed | 31.65-36.45 | It made things worse. Some dancers collapsed from heart attacks, strokes and exhaustion. | It made things worse. Some dancers collapsed from heart attacks, strokes, and exhaustion. | It made things worse. Some dancers collapsed from heart attacks, strokes, and exhaustion. | IDENTICAL | [0.62] / [0.61] / [0.57] |
| exhaustion | 35.00-37.44 | strokes, and exhaustion. After a while... | strokes, and exhaustion. After a while... | strokes, and exhaustion. After a while, | IDENTICAL | [1.0] / [1.0] / [1.0] |
| banned | 37.44-42.16 | the authorities changed their minds. They banned the music, tore down the stage, and restricted | the authorities changed their minds. They banned the music, tore down the stage, and restricted | the authorities changed their minds. They banned the music, tore down the stage, and restricted | IDENTICAL | [0.95] / [0.94] / [0.95] |
| stage | 39.19-43.27 | They banned the music, tore down the stage, and restricted public dancing. | They banned the music, tore down the stage and restricted public dancing. | They banned the music, tore down the stage, and restricted public dancing. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| restricted | 40.57-43.27 | tore down the stage and restricted public dancing. | tore down the stage and restricted public dancing. | tore down the stage and restricted public dancing. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| dancing | 40.57-43.98 | tore down the stage and restricted public dancing. The worst... | tore down the stage and restricted public dancing. | tore down the stage and restricted public dancing. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| shrine | 43.27-46.06 | The worst cases were sent to a shrine to pray. | The worst cases were sent to a shrine to pray. | The worst cases were sent to a shrine to pray. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| psychogenic | 45.80-48.99 | Historians think it was mass psychogenic illness. | Historians think it was mass psychogenic illness. | Historians think it was mass psychogenic illness. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| famine | 47.79-51.69 | illness caused by famine, disease, and enormous stress. | illness caused by famine, disease, and enormous stress. | illness caused by famine, disease, and enormous stress. | IDENTICAL | [0.99] / [0.98] / [0.99] |
| stress | 48.99-53.36 | caused by famine, disease, and enormous stress. So if a crowd ever can't st - | caused by famine, disease, and enormous stress. So if a crowd ever can't sta - | caused by famine, disease, and enormous stress. So if a crowd ever can't stop. | word OK, context differs | [1.0] / [1.0] / [1.0] |
| dancing | 51.69-54.69 | So if a crowd ever can't stop dancing, remember. | So if a crowd ever can't stop dancing, remember. | So if a crowd ever can't stop dancing, remember. | IDENTICAL | [1.0] / [0.99] / [1.0] |
| strasbourg | 53.36-56.47 | Stop dancing, remember. Strasburg tried the band first. | Stop dancing, remember. Strasburg tried the band first. | Stop dancing, remember. Strasburg tried the band first. | IDENTICAL | [] / [] / [] |
| band | 54.62-56.73 | Strasburg tried the band first. | Strasburg tried the band first. | Strasburg tried the band first. | IDENTICAL | [0.99] / [0.99] / [0.98] |
| first | 54.62-57.00 | Strasburg tried the band first. | Strasburg tried the band first. | Strasburg tried the band first. | IDENTICAL | [0.99] / [0.99] / [0.99] |
