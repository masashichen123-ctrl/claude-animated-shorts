# The Pig War - soundtrack cue sheet

All sound is original and synthesized in numpy/scipy: instruments in `instruments.py` (guitar pluck, Rhodes, upright bass, brushes, shaker, soft kick, vibes, celesta, pizzicato, fife, snare, timpani, brass from the shared kit; a muted trumpet and ukulele in `music.py`), SFX in `sfx_pig.py` (pig oink / squeal / snuffle / chewing / hooves, flags, cannon wheels, the friendly musket pop + smoke puff, kettle steam whistle, stomps, rowboat, funnel chuffs, ship horn + bell, fuse, tumbleweed, bugle, drum roll, halo ting, calendar leaves, card shuffle, monocle plink, stamp thud, war swirl, fanfare) with helpers from `sfx_gen.py` / `sfx_emu.py` / `sfx_bat.py` / `sfx_whale.py`; placed by `music.py` / `sfx.py` from `timeline.py` (frames from SHOTS.md), mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch, no time change). Rebuild everything + verify: `bash audio/build.sh` (mix only: `python3 audio/mix.py --fresh`).

## Files
| file | content |
|---|---|
| `public/pig/mix.wav` = `voice/mix_final.wav` | final mix, 48 kHz, stereo, 24-bit, 2,640,000 samples = 55.000 s |
| `audio/out/stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain, after the master limiter's gain curve: voice + music + sfx = mix.wav |
| `audio/check.py` | verification: whisper transcription of voice.wav vs the mix (faster-whisper small.en), sample count |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.01 LUFS**, true peak **-1.30 dBTP**, LRA 1.7 LU, max momentary -8.4 LUFS, max short-term -12.9 LUFS; 0 samples at full scale
- Stems at mix gain: voice -13.9 LUFS (peak -0.6 dBFS, max momentary -8.4 LUFS), music -30.3 LUFS, sfx -31.8 LUFS (master gain +7.56 dB and the limiter gain curve, the same on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.3 dBTP): max gain reduction 7.72 dB, active (>0.1 dB) on 29.68 % of samples; inside speech: max 7.72 dB, 90th / 99th percentile 1.16 / 4.09 dB, active on 36.4 % of speech samples. This peak limiting is the only processing besides gain that reaches the narration (same approach as the emu and bat mixes): the TTS voice's true-peak-to-loudness ratio is too high to reach -14 LUFS at <= -1 dBTP with gain alone.
- Discontinuity check: 235 boundaries (start + end of every placed SFX event, every music cut / re-entry) checked on the SFX and music stems, 0 suspicious.

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.4 LUFS
  Loudness range:
    LRA:         1.7 LU
    Threshold: -34.3 LUFS
    LRA low:   -15.2 LUFS
    LRA high:  -13.5 LUFS
  True peak:
    Peak:       -1.3 dBFS
```

## Voice on top: per-section loudness
Key: words.json spans, widened by the voice's own measured activity. Music: -3 dB gentle duck under speech (attack 250 ms, release 600 ms) + +6 dB bloom in gaps >= 0.55 s; section gain set so the music sits -18.0 LU (+ per-section offset) under the voice over the spoken parts. SFX: -3 dB duck under speech (attack 30 ms, release 250 ms).
Columns: integrated LUFS per stem at mix gain; then over 400 ms windows centred on speech: median voice-music, median and 10th percentile voice-bed (bed = music + sfx); bloom = median music level in the gaps minus in speech (LU).

| section | time s | voice | music | sfx | voice-music (speech, med) | voice-bed med | voice-bed p10 | bloom |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-4.90 | -14.1 | -31.4 | -32.5 | 16.3 | 16.1 | 12.9 | -0.8 |
| pig | 4.90-6.47 | -13.6 | -26.3 | -26.5 | 17.9 | 17.5 | 13.2 | 4.9 |
| island | 6.47-10.33 | -13.5 | -32.4 | -36.5 | 18.9 | 18.4 | 13.9 | 2.6 |
| garden | 10.33-15.26 | -14.7 | -32.3 | -34.1 | 17.8 | 17.4 | 13.6 | 1.8 |
| bang | 15.26-15.88 | -12.8 | -39.9 | -27.6 | 23.3 | 14.6 | 8.8 | 3.6 |
| post | 15.88-19.67 | -12.9 | -30.0 | -33.7 | 16.4 | 16.1 | 13.0 | -0.2 |
| landing | 19.67-25.67 | -14.1 | -31.5 | -37.0 | 17.6 | 16.9 | 12.6 | 2.4 |
| standoff | 25.67-27.38 | -13.1 | -30.2 | -36.1 | 18.2 | 17.8 | 14.2 | 0.5 |
| fuse | 27.38-28.90 | -12.8 | -30.5 | -41.3 | 17.8 | 17.3 | 16.5 | 1.2 |
| funeral | 28.90-31.73 | -14.0 | -31.8 | -36.4 | 17.0 | 16.6 | 12.8 | -1.5 |
| surveyor | 31.73-34.33 | -13.7 | -31.1 | -33.3 | 16.0 | 15.8 | 10.0 | 1.1 |
| years | 34.33-40.33 | -13.9 | -31.0 | -34.0 | 17.8 | 17.8 | 14.2 | 1.9 |
| kaiser | 40.33-45.40 | -14.1 | -31.8 | -31.4 | 18.2 | 17.2 | 13.2 | 0.1 |
| goodbye | 45.40-47.40 | -13.5 | -32.3 | -34.4 | 18.7 | 17.8 | 16.5 | -3.6 |
| finale | 47.40-51.60 | -13.4 | -29.7 | -35.9 | 17.0 | 16.7 | 11.5 | -1.4 |
| monument | 51.60-55.00 | -13.7 | -25.0 | -27.4 | 17.6 | 17.6 | 15.3 | 3.7 |

Music under the voice: median over the sections' speech windows **17.8 LU**; in the longer gaps (>= 0.55 s) the music's median momentary level is **10.7 LU** under the voice's integrated loudness.

Applied section gains (dB): hook -17.8, pig -13.0, island -20.3, garden -18.9, bang -0.3, post -16.7, landing -18.4, standoff -19.1, fuse -12.5, funeral -17.2, surveyor -18.4, years -18.3, kaiser -17.9, goodbye -16.8, finale -15.2, monument -19.9. Music rides: 16.05-16.40 s -9.0 dB, 6.85-7.50 s -5.0 dB, 9.30-10.30 s -4.0 dB, 11.45-11.90 s -3.0 dB, 23.25-23.80 s -3.0 dB, 26.90-27.20 s -6.0 dB, 29.80-29.95 s -6.0 dB, 30.05-30.35 s -3.0 dB, 34.66-34.98 s -6.0 dB, 35.20-35.62 s -5.0 dB, 36.85-37.30 s -3.0 dB, 46.20-46.55 s -3.0 dB, 47.45-47.62 s -3.0 dB, 52.70-52.95 s -6.0 dB, 53.00-53.20 s -6.0 dB

Narration gaps (measured on voice.wav), where the louder hits and the music blooms go: 1.96-2.41, 4.78-5.12, 5.78-6.43, 7.77-8.08, 10.20-10.67, 14.74-15.02, 17.89-18.21, 19.42-20.01, 22.38-22.66, 25.76-26.16, 27.20-27.50, 31.39-31.73, 34.28-34.74, 35.65-35.95, 38.20-38.56, 40.37-40.79, 43.18-43.44, 45.24-45.50, 46.88-47.46, 48.36-48.67, 49.24-49.57, 50.20-50.54, 51.29-51.54.

## Music map (chill acoustic bed with a light military-farce wink, 88 bpm, swung eighths, D major)
Fingerpicked nylon guitar, warm Rhodes, round upright bass, brushes + shaker + soft kick, vibes sparkles, with a farce wink: a very soft muted snare 'tattoo', a muted-trumpet call and a little fife. Themes: a tongue-in-cheek HEROIC theme (A D F#-- E D E F#) for the standoff that loses its nerve at the foot stamp, a slow gently comic B-minor FUNERAL tread that turns major on the ghost's thumbs-up, and the heroic theme made sincere over a Dmaj9 resolve with a celesta 'ting' on the wink. All composed here (no existing melodies; no anthems, no famous marches).

| time s | frame | music |
|---|---|---|
| 0.36 | 11 | HOOK: fingerpicked nylon guitar + Rhodes, no drums (Dmaj7 - Gmaj7 - A7sus), the two armies glare |
| 4.43 | 133 | PIG TROTS IN @133: three tiny damped vibes notes (F# A C#) climb |
| 4.90 | 147 | FLASH @147: a soft reversed-vibes shimmer swells into the frame; the band stops on it |
| 5.00 | 150 | THE PIG CU: a soft held Dmaj colour under the deadpan chewing |
| 5.95 | 178 | a flat two-note pizz 'hmph' (A - G) after 'pig,' as the pig stares |
| 6.47 | 194 | MAP ZOOM @194: the groove starts - guitar, upright bass, Rhodes, brushes + shaker + soft kick (Dmaj7 Bm7 Gmaj7 A7sus) |
| 9.20 | 276 | ROPE-PULL @276: a little back-and-forth pizz tug (D G D G) as the officers pull the map |
| 10.33 | 310 | GARDEN (XF-ish soft cut @310): lighter groove, no kick, a ukulele-ish chop on the offbeats (Gmaj7 Dmaj7) |
| 12.72 | 382 | THE PIG ROOTS @382: a wobbly Rhodes smear, the band thins to bass, Rhodes and guitar (Em9) |
| 14.75 | 442 | HE RAISES THE MUSKET @451: a low E pedal + a held Rhodes chord ... the music STOPS dead at 15.26 for the BANG @460 |
| 15.88 | 476 | THE POST: the groove creeps back in after the BANG - guitar, bass, Rhodes, shaker (Bm7 Em9), a little sly |
| 17.93 | 538 | the whistle gag @537: a little falling pizz (F# F E) in the gap after 'company,' |
| 19.67 | 590 | LANDING (XF-ish @590): the day groove returns with a faint muted snare tap on 2 and 4 - the first hint of the military |
| 22.40 | 672 | WARSHIPS: a soft muted-trumpet 'call' (D D F#) in the gap before 'The British' |
| 22.80 | 684 | THREE WARSHIPS: the groove thickens (Gmaj7 A7sus) with a soft snare tattoo; a tiny fife flourish (F# A C#) at 'and hundreds' |
| 25.70 | 771 | STANDOFF: the HEROIC theme (A D F#-- E D E F#), muted trumpet + fife an octave up over a marching groove, tattoo on the snare - a very serious little band |
| 27.20 | 816 | THE FUSE @836: the band drops to a tremolo Rhodes chord, a little rising pizz tick (D E F# G# A#) of tension |
| 28.42 | 853 | THE FOOT STAMPS IT OUT @851: the heroic tune deflates - a sad muted-trumpet 'wah-wah-wah-waah' (F# E D B, last falling) |
| 29.00 | 870 | FUNERAL: a slow oom-pah tread (Bm F#7), pizz bass + chord taps, a tapping muted snare |
| 29.40 | 882 | FUNERAL march tune: B B D C#-- on a muted trumpet, mock-solemn |
| 31.40 | 942 | THE GHOST'S THUMBS-UP: the key turns major - a celesta run (F# A D F#) up out of the minor |
| 31.78 | 953 | THE SURVEYOR'S TABLE: a curious pizz-bass walk (B C# D E) under Bm7 - Em9, a few vibes 'hmm' notes |
| 34.28 | 1028 | QUESTION MARK @1019: a rising vibes pair (A B) left hanging, unresolved |
| 34.40 | 1032 | TWELVE YEARS (XF @1030): the full bright groove (Dmaj7 Bm7 Gmaj7 A7sus), uke chop and shaker |
| 35.72 | 1072 | CALENDAR @1065: a little vibes arpeggio up (D F# A C# E) as the last leaves go |
| 38.45 | 1154 | PAN ACROSS THE ISLAND @1157: the groove thins to guitar, bass, Rhodes, shaker (Gmaj7 Dmaj7) under the crickets |
| 40.45 | 1214 | THE KAISER (XF @1210): a stately groove (Gmaj7 A7 Dmaj7 A7sus), guitar, bass, Rhodes, shaker; the trumpet hints the heroic theme (A D F#) |
| 42.66 | 1280 | THE STAMP @1282: the music stops dead for the THUD |
| 43.90 | 1317 | after the stamp: silence through '1872' begins, then a gentle Bm7 - Em9 groove (guitar, bass, Rhodes) slips back in under the long number |
| 45.58 | 1367 | THE MARINES GO HOME: warm and wistful - Gmaj7 Bm7 with brushes |
| 46.88 | 1406 | a tiny fife 'goodbye' (C# B A) in the gap after 'home.' |
| 47.48 | 1424 | TWO GREAT POWERS @1424: the day groove with the snare tattoo |
| 49.20 | 1476 | SOLDIERS @1499: the tattoo builds with the marching feet, a soft timpani tick underneath |
| 50.55 | 1516 | THE WAR CLOUD @1516: a stormy Gm shiver - tremolo Rhodes, low pedal, a soft timpani rumble |
| 51.60 | 1548 | THE MONUMENT @1546 (golden hour): the heroic theme, now sincere on a muted trumpet over the full groove (Gmaj7 A7 Dmaj7) |
| 53.67 | 1610 | THE WINK @1610: warm resolve on Dmaj9 (rolled guitar, Rhodes, low D) with a celesta 'ting' (D6 - A7); the trumpet sings the theme's first notes |

## SFX events
naive = the event's level vs the voice stem (max momentary, LU); applied = naive - 8 dB + offsets; beds are integrated loudness. 'mix LUFS' = the event's max momentary at mix gain, before the -3 dB speech duck (compare: voice max momentary -8.4 LUFS, integrated -13.9 LUFS). Events SHOTS.md pins to a frame are placed on it unless the description says 'moved'; events SHOTS.md does not pin (ghost ting, taps, extra flag snaps, bells) are chosen inside measured narration gaps.

## Speech-band masking check (key words)
For every word of words.json (window = word start .. end + 0.10 s): voice level minus SFX / music / bed (music + sfx) level, both band-passed 300-5000 Hz (the consonant / formant band), at mix gain after duck and limiter. 'worst 50 ms' = the smallest voice-minus-SFX margin over 50 ms frames inside the word. Rule from the bat short: SFX >= 12 dB under the voice in this band on every word (low sub content below 300 Hz is allowed, it does not mask consonants).

| word | time s | voice-SFX dB | worst 50 ms | voice-music dB | voice-bed dB |
|---|---|---|---|---|---|
| States | 2.78-3.20 | 34.5 | 19.9 | 21.8 | 21.6 |
| Britain | 3.44-3.68 | 39.1 | 41.3 | 21.2 | 21.2 |
| nearly | 3.68-4.04 | 24.5 | 15.2 | 10.9 | 10.7 |
| war | 4.44-4.78 | 18.8 | 13.3 | 15.1 | 13.4 |
| pig | 5.46-5.64 | 30.8 | 22.3 | 21.5 | 20.9 |
| Island | 7.38-7.74 | 34.0 | 33.4 | 18.5 | 18.4 |
| island | 8.56-8.96 | 45.9 | 37.4 | 22.7 | 22.6 |
| claimed | 9.78-10.20 | 37.6 | 32.4 | 14.5 | 14.5 |
| Cutlar | 12.32-12.72 | 35.3 | 39.8 | 19.5 | 19.4 |
| pig | 13.36-13.58 | 32.8 | 21.2 | 23.0 | 22.5 |
| potato | 13.88-14.26 | 26.7 | 12.7 | 19.8 | 19.0 |
| shot | 15.32-15.56 | 22.9 | 13.9 | 35.8 | 22.7 |
| pig | 16.24-16.48 | 36.4 | 33.8 | 22.4 | 22.3 |
| Company | 18.88-19.26 | 32.1 | 23.3 | 14.7 | 14.6 |
| soldiers | 20.82-21.18 | 37.2 | 24.4 | 22.1 | 22.0 |
| island | 22.06-22.38 | 19.3 | 34.9 | 16.4 | 14.6 |
| warships | 23.74-24.12 | 34.9 | 22.7 | 20.6 | 20.4 |
| Marines | 25.22-25.48 | 33.4 | 26.7 | 16.5 | 16.4 |
| single | 27.88-28.08 | 34.6 | 31.0 | 15.1 | 15.0 |
| shot | 28.08-28.36 | 33.3 | 24.6 | 18.0 | 17.9 |
| fired | 28.54-28.88 | 32.2 | 19.7 | 15.5 | 15.4 |
| Luckily | 28.88-29.62 | 15.8 | 26.7 | 17.8 | 13.7 |
| pig | 29.90-30.10 | 41.9 | 34.5 | 23.4 | 23.4 |
| casualty | 30.78-31.36 | 23.9 | 23.4 | 15.2 | 14.6 |
| Unluckily | 31.74-32.20 | 25.5 | 15.3 | 13.9 | 13.7 |
| nobody | 32.44-32.72 | 45.3 | 35.1 | 24.5 | 24.4 |
| decided | 32.94-33.32 | 54.6 | 45.1 | 21.1 | 21.1 |
| owned | 33.58-33.82 | 49.8 | 40.8 | 15.8 | 15.8 |
| island | 33.98-34.28 | 12.9 | 36.7 | 18.4 | 11.8 |
| years | 35.22-35.60 | 26.0 | 15.5 | 12.0 | 11.9 |
| soldiers | 36.08-36.28 | 52.5 | 42.1 | 24.0 | 24.0 |
| island | 37.84-38.20 | 31.8 | 35.5 | 15.8 | 15.7 |
| emperor | 42.18-42.46 | 42.8 | 34.1 | 16.0 | 15.9 |
| settle | 42.74-42.98 | 24.8 | 15.6 | 51.7 | 24.8 |
| 1872 | 43.52-45.10 | 40.2 | 24.3 | 19.1 | 19.1 |
| Marines | 45.86-46.24 | 30.2 | 25.4 | 15.3 | 15.1 |
| warships | 48.72-49.00 | 39.7 | 31.9 | 24.0 | 23.8 |
| soldiers | 49.98-49.98 | 38.1 | 35.0 | 19.2 | 19.2 |
| whole | 50.64-50.88 | 34.3 | 24.8 | 22.5 | 22.0 |
| war | 50.88-51.24 | 29.2 | 18.6 | 18.1 | 17.8 |
| casualty | 52.00-52.48 | 48.4 | 38.1 | 19.2 | 19.2 |
| pig | 52.92-53.14 | 43.6 | 39.7 | 22.3 | 22.2 |

All 145 words: minimum voice-SFX margin 3.8 dB ('it' @ 15.56 s); minimum voice-bed margin 3.1 dB ('it' @ 15.56 s). Words with voice-SFX < 12 dB: 'it' 15.56 s (3.8 dB), 'it' 42.98 s (7.2 dB).

| # | time s | frame | cue | what | naive | applied | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0 | amb_bay_hook (bed) | San Juan Island bay on a bright day: gentle surf, a steady wind over the headland (shot 1) | -38 | -38.0 | -51.9 | +0.00 |
| 2 | 2.280 | 68 | flag_snap | the first flag snaps taut in the gust (gap after '1859,'; picture @74-103) | -6 | -14.0 | -27.9 | -0.50 |
| 3 | 2.370 | 71 | flag_snap | the second flag snaps (still in the gap) | -7 | -15.0 | -28.9 | +0.50 |
| 4 | 3.267 | 98 | flag_snap_soft | @98 a third soft snap, dark, under 'and' | -21 | -29.0 | -42.9 | +0.00 |
| 5 | 3.667 | 110 | cannon_wheels | @110-122 the two cannon barrels swing round on creaky wooden wheels (dark, under 'nearly went') | -14 | -22.0 | -35.9 | +0.00 |
| 6 | 4.433 | 133 | pig_trot | @133 the pig's little hooves trot into the frame (dark, soft, under 'war') | -21 | -29.0 | -42.9 | +0.00 |
| 7 | 4.533 | 133 | pig_chew_hook | @133 happy chewing as he trots in (dark, low, under 'war') | -24 | -32.0 | -45.9 | +0.00 |
| 8 | 4.800 | 144 | gasp_both | @137-147 both sides gasp (two breathy intakes, L and R) in the gap after 'war.' | -9 | -17.0 | -30.9 | +0.00 |
| 9 | 4.850 | 146 | amb_pig_cu (bed) | the pig close-up: a hushed breeze, the bay far off (shot 2) | -44 | -44.0 | -57.9 | +0.00 |
| 10 | 4.900 | 147 | flash_swell | reverse air swell into the white FLASH @147 (peaks on the frame, in the gap) | -9 | -17.0 | -30.9 | +0.00 |
| 11 | 4.920 | 147 | flash_pff | on the flash: a soft muffled 'pfoomf' (sub + dark air), not a bang | -7 | -15.0 | -28.9 | +0.00 |
| 12 | 5.133 | 154 | pig_chew | @154-164 the pig chews its potato in close-up (soft wet munches, dark, under 'Over a pig') | -17 | -25.0 | -38.9 | +0.00 |
| 13 | 5.820 | 175 | pig_oink | the pig's deadpan oink (moved off @154-164 into the gap after 'pig,') | -1 | -9.0 | -22.9 | +0.00 |
| 14 | 6.400 | 192 | amb_island_map (bed) | the map zooms into the island: water, a breath of sea wind (shot 2) | -39 | -39.0 | -52.9 | +0.00 |
| 15 | 6.400 | 192 | map_whoosh | @194 the map zooms into the island: a whoosh rising in the gap, its tail dark under 'it happened on' | -15 | -23.0 | -36.9 | +0.00 |
| 16 | 7.800 | 234 | gull_far | a far gull over the water (gap after 'Island,') | -15 | -23.0 | -36.9 | -0.50 |
| 17 | 7.880 | 236 | flag_snap | @242-247 the US flag snaps on the hilltop (moved into the gap after 'Island,') | -11 | -19.0 | -32.9 | -0.35 |
| 18 | 8.020 | 241 | flag_snap | @247 the Union Jack snaps beside it (gap) | -11 | -19.0 | -32.9 | +0.35 |
| 19 | 8.050 | 242 | amb_flagpoles (bed) | the hilltop with two flagpoles: wind, cloth flutter (shot 2) | -40 | -40.0 | -53.9 | +0.00 |
| 20 | 9.200 | 276 | rope_pull | @276-293 the two officers tug the map: a rope-pull creak (dark, low, under 'both countries claimed') | -24 | -32.0 | -45.9 | +0.00 |
| 21 | 10.300 | 309 | amb_garden (bed) | Cutlar's potato garden at morning: a soft breeze, sparrows, a few crickets (shot 3) | -40 | -40.0 | -53.9 | +0.00 |
| 22 | 10.420 | 313 | hoe_scrape | @320 the hoe scrapes the soil (gap after 'claimed.') | -13 | -21.0 | -34.9 | -0.20 |
| 23 | 10.540 | 316 | hoe_scrape | ...a second scrape in the gap | -17 | -25.0 | -38.9 | +0.10 |
| 24 | 10.667 | 320 | crickets | @320-344 a few crickets in the potato rows (very high, very soft) | -26 | -34.0 | -47.9 | +0.00 |
| 25 | 11.267 | 338 | hoe_scrape | @338 one more scrape, dark, under 'named' | -21 | -29.0 | -42.9 | +0.00 |
| 26 | 12.760 | 383 | pig_snuffle | @382 the pig snuffles in the dirt (starts in the gap after 'found'; dark under the words) | -21 | -29.0 | -42.9 | +0.20 |
| 27 | 13.360 | 401 | spud_fly | @396-428 a potato flies out of the soil (1/6; dark 'thup', under 'a pig in his potato garden') | -28 | -36.0 | -49.9 | -0.50 |
| 28 | 13.620 | 409 | spud_fly | @396-428 a potato flies out of the soil (2/6; dark 'thup', under 'a pig in his potato garden') | -28 | -36.0 | -49.9 | +0.40 |
| 29 | 13.900 | 417 | spud_fly | @396-428 a potato flies out of the soil (3/6; dark 'thup', under 'a pig in his potato garden') | -28 | -36.0 | -49.9 | -0.20 |
| 30 | 14.070 | 422 | spud_fly | @396-428 a potato flies out of the soil (4/6; dark 'thup', under 'a pig in his potato garden') | -28 | -36.0 | -49.9 | +0.50 |
| 31 | 14.320 | 430 | spud_fly | @396-428 a potato flies out of the soil (5/6; dark 'thup', under 'a pig in his potato garden') | -28 | -36.0 | -49.9 | +0.00 |
| 32 | 14.500 | 435 | spud_fly | @396-428 a potato flies out of the soil (6/6; dark 'thup', under 'a pig in his potato garden') | -28 | -36.0 | -49.9 | -0.40 |
| 33 | 14.720 | 442 | spud_land | a last spud lands in the dirt (gap after 'garden,') | -13 | -21.0 | -34.9 | +0.30 |
| 34 | 14.800 | 444 | musket_cock | @451 the musket is cocked: click-click-clack (moved 6 f early into the gap before 'so he shot') | -3 | -11.0 | -24.9 | +0.15 |
| 35 | 15.333 | 460 | musket_pop | @460 the BANG: a friendly low 'pomp' (everything above ~450 Hz rolled off), short; the crack is left out | -2 | -10.0 | -23.9 | +0.00 |
| 36 | 15.363 | 460 | smoke_puff | @460 the big white smoke puff: a soft dark 'fwoomf' bloom | -12 | -20.0 | -33.9 | +0.00 |
| 37 | 15.567 | 467 | pig_tumble | @467 the pig tumbles away over the fence: soft bouncing thuds (dark, under 'it.') | -24 | -32.0 | -45.9 | +0.40 |
| 38 | 15.800 | 474 | amb_post (bed) | the Hudson's Bay trading post: breeze through the logs, far chatter (shot 4) | -42 | -42.0 | -55.8 | +0.00 |
| 39 | 15.800 | 474 | pig_squeal | @467 the pig's surprised squealing 'oink' (moved +10 f into the gap after 'it.') | -2 | -10.0 | -23.9 | +0.45 |
| 40 | 16.467 | 494 | fence_creak | @494 the pig-sized hole in the fence: a woody creak (dark, low, under 'belonged') | -20 | -28.0 | -41.9 | -0.30 |
| 41 | 17.167 | 515 | steam_puffs | @515-521 Griffin goes red, steam puffs from his ears (soft dark hiss, under 'British company') | -19 | -27.0 | -40.9 | +0.00 |
| 42 | 17.910 | 537 | kettle_whistle | @521 Griffin's steam whistle, kettle-like (moved +16 f into the gap after 'company,') | -5 | -13.0 | -26.9 | +0.00 |
| 43 | 18.867 | 566 | foot_stomp | @566 Griffin stamps his foot (dark round thump, under 'Company') | -13 | -21.0 | -34.9 | -0.10 |
| 44 | 19.450 | 584 | rowing | @602-662 the rowboat of American soldiers pulls in: oarlocks creak, oars dip (starts in the gap before 'Soon'; dark) | -22 | -30.0 | -43.9 | +0.00 |
| 45 | 19.850 | 596 | amb_beach (bed) | the beach: gentle surf, wind, far gulls (shot 5) | -39 | -39.0 | -52.9 | +0.00 |
| 46 | 20.100 | 603 | boat_landing | @602 the boat's keel grinds up the sand (dark, under 'Soon') | -18 | -26.0 | -39.9 | +0.00 |
| 47 | 20.667 | 620 | boots_sand | @615-662 boots on the sand as the soldiers leap out (dark thuds) | -22 | -30.0 | -43.9 | +0.00 |
| 48 | 21.500 | 645 | flag_plant | @~640 Pickett plants the Stars and Stripes: a soft pole thunk (dark) | -17 | -25.0 | -38.9 | +0.00 |
| 49 | 22.400 | 672 | ship_horn_toot | @683 a short ship's horn toot as the warships appear (moved 11 f early into the gap before 'The British') | -5 | -13.0 | -26.9 | +0.00 |
| 50 | 22.600 | 678 | amb_bay_ships (bed) | the bay: open water slosh, wind over the three warships (shot 5) | -39 | -39.0 | -52.9 | +0.00 |
| 51 | 22.767 | 683 | funnel_chuffs | @683-712 the three warships' steam funnels chuff in a line (soft, dark, L-C-R) | -24 | -32.0 | -45.9 | +0.00 |
| 52 | 23.000 | 690 | ship_horn_long | @690-712 a long low horn from the line of warships (very dark, under 'answered with three') | -18 | -26.0 | -39.9 | +0.00 |
| 53 | 24.450 | 734 | amb_deck (bed) | the Marines' deck: water lapping, rigging wind (shot 5) | -42 | -42.0 | -55.9 | +0.00 |
| 54 | 24.800 | 744 | marines_stomp | @744 the Marines stamp to attention in unison (1/3, dark, under 'hundreds of Marines') | -17 | -25.0 | -38.9 | +0.00 |
| 55 | 25.030 | 751 | marines_stomp | @751 the Marines stamp to attention in unison (2/3, dark, under 'hundreds of Marines') | -18 | -25.5 | -39.4 | +0.00 |
| 56 | 25.270 | 758 | marines_stomp | @758 the Marines stamp to attention in unison (3/3, dark, under 'hundreds of Marines') | -18 | -26.0 | -39.9 | +0.00 |
| 57 | 25.620 | 769 | marines_stomp_big | @769 the final big unison stamp in the gap after 'Marines.' | -4 | -12.0 | -25.9 | +0.00 |
| 58 | 26.050 | 782 | amb_standoff (bed) | the standoff valley: wind in the grass, very quiet (shot 6) | -42 | -42.0 | -55.9 | +0.00 |
| 59 | 26.330 | 790 | shovel | @799-808 a shovel digs in (1/3; dark, under 'dug in') | -26 | -34.0 | -47.9 | -0.50 |
| 60 | 26.550 | 796 | shovel | @799-808 a shovel digs in (2/3; dark, under 'dug in') | -26 | -34.0 | -47.9 | +0.40 |
| 61 | 26.620 | 799 | sandbag | @785-816 a sandbag thuds onto the wall (1/4; the last one in the gap) | -18 | -26.0 | -39.9 | -0.40 |
| 62 | 26.760 | 803 | shovel | @799-808 a shovel digs in (3/3; dark, under 'dug in') | -26 | -34.0 | -47.9 | -0.10 |
| 63 | 26.840 | 805 | sandbag | @785-816 a sandbag thuds onto the wall (2/4; the last one in the gap) | -18 | -26.0 | -39.9 | +0.45 |
| 64 | 27.020 | 811 | sandbag | @785-816 a sandbag thuds onto the wall (3/4; the last one in the gap) | -18 | -26.0 | -39.9 | -0.20 |
| 65 | 27.220 | 817 | sandbag | @785-816 a sandbag thuds onto the wall (4/4; the last one in the gap) | -9 | -17.0 | -30.9 | +0.35 |
| 66 | 27.230 | 817 | fuse_sizzle1 | @836 the long fuse sputters on the American cannon, loud only in the gap before 'and not a single shot' | -9 | -17.0 | -30.9 | -0.40 |
| 67 | 27.550 | 826 | fuse_sizzle2 | @828-851 ...the sizzle carries on, dark and low, under 'not a single shot was' | -25 | -33.0 | -46.9 | -0.40 |
| 68 | 28.360 | 851 | tumbleweed | @856 a tumbleweed rolls across no-man's-land (dry rustle, very dark under 'was fired') | -25 | -33.0 | -46.9 | +0.20 |
| 69 | 28.367 | 851 | fuse_stomp | @851 a soldier calmly stamps the fuse out (dark thump, under 'was') | -14 | -22.0 | -35.9 | -0.40 |
| 70 | 28.620 | 859 | bird_tweet | @856 a bird chirps (tiny, soft, under the tail of 'fired') | -23 | -31.0 | -44.9 | +0.45 |
| 71 | 28.850 | 866 | amb_funeral (bed) | the quiet funeral: a still breeze, a bird or two (shot 7) | -42 | -42.0 | -55.9 | +0.00 |
| 72 | 29.000 | 870 | bugle_call | @896 the funeral bugle's comic call (moved into the gap after 'Luckily,'): three notes and a droop | -8 | -16.0 | -29.9 | -0.10 |
| 73 | 29.460 | 884 | drum_roll | @896-923 a muffled ceremonial drum roll under 'the pig was the only casualty' (dark, crescendo) | -20 | -28.0 | -41.9 | +0.15 |
| 74 | 31.410 | 942 | drum_tap | @923 a last soft drum tap after 'casualty.' | -12 | -20.0 | -33.9 | +0.15 |
| 75 | 31.420 | 944 | halo_ting | the halo-and-wings ghost: a tiny angelic 'ting' (gap after 'casualty.') | -9 | -17.0 | -30.9 | +0.30 |
| 76 | 31.450 | 946 | wing_flap | ...and a soft wing flap (gap) | -17 | -25.0 | -38.9 | -0.20 |
| 77 | 31.700 | 951 | amb_surveyor (bed) | the surveyor's table: room tone, one soft far bird (shot 7) | -44 | -44.0 | -57.9 | +0.00 |
| 78 | 32.300 | 969 | pencil_tap | @973 the officers' pencil taps the table (moved +4 f into the gap before 'nobody') | -7 | -15.0 | -28.9 | -0.20 |
| 79 | 34.250 | 1028 | amb_seasons (bed) | seasons turning: spring birdsong into summer breeze (shot 8) | -39 | -39.0 | -52.9 | +0.00 |
| 80 | 34.300 | 1029 | question_pop | @1019 the big question mark pops up over the island: a rising 'huh?' + bubble (moved +10 f into the gap after 'island.') | -5 | -13.0 | -26.9 | +0.00 |
| 81 | 34.333 | 1030 | xf_air | soft air swell through the dissolve @1030 | -18 | -26.0 | -39.9 | +0.00 |
| 82 | 34.430 | 1035 | leaves_a | @1042 calendar leaves start flying off the wall (a first flurry in the gap before 'So for') | -10 | -18.0 | -31.9 | +0.00 |
| 83 | 35.020 | 1044 | leaves_b | @1042-1065 more leaves flip off the wall (dark, low, under 'So for 12 years') | -26 | -34.0 | -47.9 | +0.00 |
| 84 | 35.690 | 1070 | leaves_c | @1065 the last leaves in the gap after 'years,' | -9 | -17.0 | -30.9 | +0.00 |
| 85 | 36.000 | 1080 | amb_camps_play (bed) | the two camps: far friendly chatter, a light breeze (shot 8) | -42 | -42.0 | -55.9 | +0.00 |
| 86 | 36.450 | 1094 | friendly_laugh_far | @1118-1135 a bit of trading and friendly chatter: a far 'hey!' (dark, under 'from both countries') | -26 | -34.0 | -47.9 | +0.50 |
| 87 | 37.300 | 1119 | cards_shuffle | @1118 soldiers shuffle cards (dark and low, under 'shared one') | -22 | -30.0 | -43.9 | -0.30 |
| 88 | 38.240 | 1147 | cards_shuffle2 | @1135 one more shuffle in the gap after 'island,' | -12 | -20.0 | -33.9 | +0.30 |
| 89 | 38.450 | 1154 | amb_pan_crickets (bed) | the slow pan across the island at dusk: crickets, a warm breeze (shot 8) | -42 | -42.0 | -55.9 | +0.00 |
| 90 | 40.300 | 1209 | amb_kaiser_study (bed) | the Kaiser's study: room tone and a slow wall clock tick (shot 9) | -40 | -40.0 | -53.9 | +0.00 |
| 91 | 40.333 | 1210 | xf_air | soft air swell through the dissolve @1210 | -18 | -26.0 | -39.9 | +0.00 |
| 92 | 41.160 | 1234 | monocle_plink | @1238-1265 the monocle glints: a tiny glassy 'plink' (moved into the micro-gap before 'they asked') | -13 | -21.0 | -34.9 | +0.25 |
| 93 | 42.733 | 1282 | stamp_thud | @1282 the Kaiser's big red STAMP: a dark round THUD (sub + desk; nothing above ~420 Hz), under 'settle' | -2 | -10.0 | -23.9 | +0.00 |
| 94 | 43.200 | 1294 | dust_puff | @1282 the dust puff off the map (moved into the gap after 'it.') | -12 | -20.0 | -33.9 | +0.00 |
| 95 | 43.270 | 1298 | leaf_flip | @1303 a calendar leaf flips (gap before '1872') | -11 | -19.0 | -32.9 | +0.10 |
| 96 | 45.200 | 1356 | amb_bay_goodbye (bed) | the bay at morning: surf, wind, a gull or two (shot 9) | -39 | -39.0 | -52.9 | +0.00 |
| 97 | 45.200 | 1356 | rowing_out | @1365-1396 the Marines row away: oars creaking and dipping (dark, under 'the British Marines went home') | -23 | -31.0 | -44.9 | +0.00 |
| 98 | 45.250 | 1358 | ship_bell_a | @1365 a ship's bell rings (gap before 'the British Marines') | -10 | -18.0 | -31.9 | -0.30 |
| 99 | 45.950 | 1378 | waves_goodbye | @1376-1396 shakos wave goodbye (soft cloth swishes, dark, under 'Marines went home') | -25 | -33.0 | -46.9 | +0.30 |
| 100 | 46.900 | 1407 | ship_bell_b | @1396 the ships' bells clang farewell (gap after 'home.') | -9 | -17.0 | -30.9 | +0.35 |
| 101 | 46.920 | 1408 | waves_goodbye2 | the Americans wave back from the shore (gap after 'home.') | -15 | -23.0 | -36.9 | -0.40 |
| 102 | 47.000 | 1410 | amb_flags_cloud (bed) | the flags, warships, soldiers and the war cloud: a rising wind (shot 10) | -39 | -39.0 | -52.9 | +0.00 |
| 103 | 47.330 | 1420 | flag_snap | @1424 the American flag snaps (gap before 'Two'; 4 f early) | -9 | -17.0 | -30.9 | -0.45 |
| 104 | 47.410 | 1422 | flag_snap | @1424 and the Union Jack, right behind (gap, 2 f early) | -9 | -17.0 | -30.9 | +0.45 |
| 105 | 48.400 | 1452 | ship_horn_toot | @1462 a line of warships: a short horn toot in the gap after 'powers,' | -6 | -14.0 | -27.9 | +0.00 |
| 106 | 48.680 | 1460 | funnel_chuffs | @1462 warships steaming past (soft dark chuffs, under 'warships') | -22 | -30.0 | -43.9 | +0.00 |
| 107 | 49.250 | 1478 | marching | @1499 a line of soldiers marches (first steps in the gap before 'soldiers', then dark and low under the words) | -15 | -23.0 | -36.9 | +0.00 |
| 108 | 50.220 | 1507 | war_swirl | @1516-1526 the giant war cloud swirls: wind roar, low rumble, far thunder (dark, under 'a whole war') | -14 | -22.0 | -35.9 | +0.00 |
| 109 | 51.450 | 1544 | amb_monument (bed) | the monument at golden hour: birds, soft breeze, far surf (shot 10) | -38 | -38.0 | -51.9 | +0.00 |
| 110 | 53.300 | 1595 | fanfare | @1560-1588 the ceremonial fanfare for the pig monument, brass (in the gap after 'pig.') | -9 | -17.0 | -30.9 | +0.00 |
| 111 | 53.450 | 1598 | applause_soft | @1560-1588 a soft ripple of applause for the monument (after 'pig.') | -22 | -30.0 | -43.9 | +0.00 |
| 112 | 53.667 | 1610 | wink_ting | @1610 the real pig winks at the camera: a small, very high 'ting' (E8 over a soft E7) | -3 | -11.0 | -24.9 | +0.30 |
| 113 | 53.900 | 1617 | pig_oink_happy | a tiny happy oink after the wink | -10 | -18.0 | -31.9 | +0.10 |

## Events moved off their frame
Everything not listed here sits on its SHOTS.md frame (within 1-2 f), dark and low where it falls on a spoken word. Moved (picture frame -> placed time; negative = early):

| event | picture frames | placed | shift (f) | why |
|---|---|---|---|---|
| flags snap (hook) | 74-103 | 2.28 / 2.37 s (f68 / f71), the gap after '1859,' | -6 | tonal / bright cloth snap on 'the United States' |
| pig oink | 154-164 | 5.82 s (f175), the gap after 'pig,' | +11 | voiced sound on 'Over a pig'; the chewing stays on the frame, dark and low |
| flag snaps (hilltop) | 247-269 | 7.88 / 8.02 s (f236 / f241), the gap after 'Island,' | -11 | bright cloth snap on 'a small island' |
| hoe scrapes | 320-344 | 10.42 / 10.54 s (f313 / f316), the gap after 'claimed.' | -4 | noisy scrape on 'American farmer'; a dark third scrape stays under 'named' |
| musket cock | ~451 | 14.80 s (f444), the gap before 'so he shot it' | -7 | metal clicks on 'so' |
| squealing oink | 467 | 15.80 s (f474), the gap after 'it.' | +7 | voiced squeal on 'it.'; the tumble thuds stay on 467, dark |
| kettle steam whistle | 515-521 | 17.91 s (f537), the gap after 'company,' | +16 | tonal whistle on 'British company'; the steam hiss stays on the frame, dark |
| ship's horn toot | 683 | 22.40 s (f672), the gap before 'The British' | -11 | brass-like tone on 'British'; a very dark long horn stays under 'answered with three' |
| big Marines stamp (extra) | 739-757 | 25.62 s (f769), the gap after 'Marines.' | +12 | the three unison stamps on 744 / 751 / 758 stay on frame, dark and low |
| fuse sizzle (loud part) | 836-842 | 27.23 s (f817), the gap before 'and not a single shot' | -19 | crackle on 'single shot'; a dark soft sizzle continues under the words |
| bugle call | 896-923 | 29.00 s (f870), the gap after 'Luckily,' (the muffled drum roll stays on 896-923) | -26 | brass on 'the pig was the only casualty' |
| pencil tap | 973 | 32.30 s (f969), the gap before 'nobody' | -4 | woody tap on 'nobody' |
| question-mark 'huh?' pop | 1019 | 34.30 s (f1029), the gap after 'island.' | +10 | tonal pop on 'island' |
| calendar leaves | 1042-1065 | 34.43 s (f1033) + 35.69 s (f1071) in the gaps; dark leaves under 'So for 12 years' | -9 | paper noise on 'So for 12' |
| monocle plink | 1238-1265 | 41.16 s (f1235), the micro-gap before 'they asked' | -3 | glassy ping on 'they asked' |
| dust puff off the map | 1282 | 43.20 s (f1296), the gap after 'it.' (the stamp THUD itself stays on 1282, nothing above ~420 Hz) | +14 | noise on 'settle it' |
| calendar leaf flip | 1303 | 43.27 s (f1298), the gap before '1872' | -5 | paper noise on 'In 1872' |
| ship's bell | 1365-1396 | 45.25 s (f1357) and 46.90 s (f1407), the gaps around 'the British Marines went home.' | -8 | bell partials on the words |
| flag snaps (finale) | 1424 | 47.33 / 47.41 s (f1420 / f1422), the gap before 'Two' | -4 | cloth snap on 'Two' |
| brass fanfare | 1560-1588 | 53.30 s (f1599), after 'pig.' | +11 | brass on 'casualty was the pig' (the music's muted trumpet plays the theme under it) |

## Verification
- Mix stream: `stream|sample_rate=48000|channels=2|bits_per_sample=24|duration_ts=2640000`
- exact length 2,640,000 samples, stereo: OK; voice/mix_final.wav identical to public/pig/mix.wav: OK
- whisper small.en (int8, cpu) on voice.wav: "In 1859, the United States and Britain nearly went to war. Over a pig. It happened once in Juan Island, a small island that both countries claimed. American farmer named Lyman Cutler found a pig in his potato garden, so he shot it. The pig belonged to a British company, the Hudson's Bay Company. Soon, American soldiers arrived on the island. The British answered with three warships and hundreds of Marines. Both sides dug in, and not a single shot was fired. Luckily the pig was the only casualty. Unluckily nobody had decided who owned the island. So for 12 years soldiers from both countries shared one island in separate camps at opposite ends. Finally they asked the German Emperor to settle it. In 1872 the British Marines went home. Two great powers, warships, soldiers, a whole war and the only casualty was the pig."
- whisper small.en on the mix: "In 1859, the United States and Britain nearly went to war. Over a pig, it happened on Sinhuan Island, a small island that both countries claimed. American farmer named Lyman Cutler found a pig in his potato garden, so he shot it. The pig belonged to a British company, the Hudson's Bay Company. Soon, American soldiers arrived on the island. The British answered with three warships and hundreds of Marines. Both sides dug in, and not a single shot was fired. Luckily, the pig was the only casualty. Unluckily, nobody had decided who owned the island. So for 12 years, soldiers from both countries shared one island, in separate camps at opposite ends. Finally, they asked the German emperor to settle it. In 1872, the British marines went home. Two great powers, warships, soldiers, a whole war, and the only casualty was the pig."
- word-level diff voice.wav -> mix: + on + sinhuan - once - in - juan
- word-level diff voice.wav -> voice stem alone (same voice, +master gain and limiter, no music / SFX): IDENTICAL
- word-level diff voice stem alone -> mix (what the music + SFX change): + on + sinhuan - once - in - juan
- SCRIPT.md words not literally in the voice-only transcript (whisper writes numbers as digits): ['san', 'an', 'cutlar', 'twelve']
- SCRIPT.md words not literally in the mix transcript: ['san', 'juan', 'an', 'cutlar', 'twelve']
- 'united': voice-only probs [0.99], mix probs [0.99]
- 'states': voice-only probs [1.0], mix probs [1.0]
- 'britain': voice-only probs [1.0], mix probs [1.0]
- 'nearly': voice-only probs [1.0], mix probs [0.99]
- 'war': voice-only probs [1.0, 1.0], mix probs [1.0, 1.0]
- 'pig': voice-only probs [0.99, 1.0, 0.99, 0.88, 0.98], mix probs [0.99, 1.0, 0.98, 0.89, 0.99]
- 'island': voice-only probs [0.92, 0.95, 0.98, 0.95, 0.9], mix probs [0.84, 0.97, 0.98, 0.96, 0.97]
- 'claimed': voice-only probs [1.0], mix probs [0.99]
- 'lyman': voice-only probs [0.97], mix probs [0.96]
- 'cutlar': voice-only probs [], mix probs []
- 'potato': voice-only probs [0.96], mix probs [0.96]
- 'shot': voice-only probs [1.0, 1.0], mix probs [1.0, 1.0]
- 'hudson's': voice-only probs [0.98], mix probs [0.98]
- 'company': voice-only probs [0.99, 0.9], mix probs [1.0, 0.9]
- 'soldiers': voice-only probs [1.0, 0.61, 0.99], mix probs [1.0, 0.96, 1.0]
- 'warships': voice-only probs [1.0, 0.95], mix probs [1.0, 0.94]
- 'marines': voice-only probs [0.63, 0.9], mix probs [0.56, 0.48]
- 'single': voice-only probs [1.0], mix probs [1.0]
- 'luckily': voice-only probs [0.85], mix probs [0.74]
- 'casualty': voice-only probs [1.0, 1.0], mix probs [1.0, 1.0]
- 'unluckily': voice-only probs [0.98], mix probs [0.97]
- 'nobody': voice-only probs [0.43], mix probs [0.98]
- 'decided': voice-only probs [1.0], mix probs [1.0]
- 'owned': voice-only probs [0.99], mix probs [0.99]
- 'years': voice-only probs [0.99], mix probs [0.99]
- 'emperor': voice-only probs [0.53], mix probs [0.63]
- 'settle': voice-only probs [1.0], mix probs [1.0]
- '1872': voice-only probs [0.97], mix probs [0.98]
- 'whole': voice-only probs [1.0], mix probs [1.0]
- 'fired': voice-only probs [1.0], mix probs [1.0]

Key-word windows (~3.5 s around each word, voice.wav vs the voice stem alone vs the mix, same cut; edges snapped to the quietest 10 ms of the voice within +-0.8 s, whisper on voice.wav vs on the mix, same cut):

| word | window s | voice.wav | voice stem (mix gain + limiter) | mix | mix vs voice stem | key-word prob voice / stem / mix |
|---|---|---|---|---|---|---|
| united | 0.07-4.87 | In 1859, the United States and Britain nearly went to war. | In 1859, the United States and Britain nearly went to war. | In 1859, the United States and Britain nearly went to war. | IDENTICAL | [1.0] / [1.0] / [0.99] |
| states | 1.57-4.87 | The United States and Britain nearly went to war. | The United States and Britain nearly went to war. | The United States and Britain nearly went to war. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| britain | 2.07-4.87 | The United States and Britain nearly went to war. | The United States and Britain nearly went to war. | The United States and Britain nearly went to war. | IDENTICAL | [1.0] / [1.0] / [0.99] |
| nearly | 2.07-4.87 | The United States and Britain nearly went to war. | The United States and Britain nearly went to war. | The United States and Britain nearly went to war. | IDENTICAL | [1.0] / [1.0] / [0.99] |
| war | 2.07-5.87 | The United States and Britain nearly went to war. Over a pig. | The United States and Britain nearly went to war. Over a pig. | The United States and Britain nearly went to war over a pig. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| pig | 3.05-7.86 | States and Britain nearly went to war. Over a pig. It happened on Sinhuan Island. | States and Britain nearly went to war. Over a pig. It happened once in one island. | States and Britain nearly went to war. Over a pig. It happened once in one island. | IDENTICAL | [0.98] / [0.98] / [0.98] |
| island | 5.01-8.65 | over a pig. It happened once in Juan Island, a small... | over a pig. It happened once in Wan Island, a small | over a pig. It happened once in Juan Island, a small... | word OK, context differs | [0.91] / [0.72] / [0.92] |
| island | 6.21-10.34 | It happened on Senhuan Island, a small island that both countries claimed. | It happened on San Juan Island, a small island that both countries claimed. | It happened on San Juan Island, a small island that both countries claimed. | IDENTICAL | [0.8, 0.99] / [0.74, 0.99] / [0.76, 0.99] |
| claimed | 7.86-11.00 | a small island that both countries claimed. | a small island that both countries claimed. | A small island that both countries claimed. | IDENTICAL | [0.98] / [0.99] / [0.82] |
| lyman | 10.34-13.89 | American farmer named Lyman Cutler found a pig in his... | American farmer named Lyman Cutler found a pig in his... | American farmer named Lyman Cutler found a pig in his | IDENTICAL | [0.95] / [0.93] / [0.94] |
| cutlar | 10.34-14.83 | American farmer named Lyman Cutler found a pig in his potato garden. | American farmer named Lyman Cutler found a pig in his potato garden. | American farmer named Lyman Cutler found a pig in his potato garden. | IDENTICAL | [] / [] / [] |
| pig | 11.00-14.83 | farmer named Lyman Cutler found a pig in his potato garden. | farmer named Lyman Cutler found a pig in his potato garden. | An American farmer named Lyman Cutler found a pig in his potato garden. | word OK, context differs | [1.0] / [0.99] / [1.0] |
| potato | 13.01-15.02 | found a pig in his potato garden. | found a pig in his potato garden. | found a pig in his potato garden. | IDENTICAL | [0.96] / [0.96] / [0.95] |
| shot | 13.89-17.98 | potato garden. So he shot it. The pig belonged to a British company. | potato garden. So he shot it. The pig belonged to a British company. | potato garden. So he shot it. The pig belonged to a British company. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| pig | 14.83-17.98 | So he shot it. The pig belonged to a British company. | So he shot it. The pig belonged to a British company. | So he shot it. The pig belonged to a British company. | IDENTICAL | [0.94] / [0.95] / [0.93] |
| company | 15.84-19.49 | The pig belonged to a British company, the Hudson's Bay Company. | The pig belonged to a British company, the Hudson's Bay Company. | The pig belonged to a British company, the Hudson's Bay Company. | IDENTICAL | [0.99, 0.89] / [0.99, 0.89] / [0.99, 0.84] |
| hudson's | 15.95-19.49 | The pig belonged to a British company, the Hudson's Bay Company. | The pig belonged to a British company, the Hudson's Bay Company. | The pig belonged to a British company, the Hudson's Bay Company. | IDENTICAL | [0.98] / [0.97] / [0.98] |
| company | 17.98-20.72 | The Hudson's Bay Company. Soon, America... | The Hudson's Bay Company. Soon, America... | The Hudson's Bay Company. Soon, Ameri - | word OK, context differs | [0.89] / [0.89] / [0.8] |
| soldiers | 19.49-22.45 | Soon, American soldiers arrived on the island. | Soon, American soldiers arrived on the island. | Soon, American soldiers arrived on the island. | IDENTICAL | [0.99] / [0.99] / [0.98] |
| island | 19.66-24.18 | Soon, American soldiers arrived on the island. The British answered with three warships. | Soon, American soldiers arrived on the island. The British answered with three warships. | Soon American soldiers arrived on the island. The British answered with three warships | IDENTICAL | [0.97] / [0.97] / [0.93] |
| warships | 22.45-25.83 | The British answered with three warships and hundreds of Marines. | The British answered with three warships and hundreds of Marines. | The British answered with three warships and hundreds of Marines. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| marines | 24.18-27.29 | and hundreds of Marines. Both sides dug in. | ships, and hundreds of Marines. Both sides dug in. | and hundreds of Marines. Both sides dug in. | word OK, context differs | [0.75] / [0.5] / [0.68] |
| single | 25.83-29.06 | Both sides dug in, and not a single shot was fired. | Both sides dug in, and not a single shot was fired. | Both sides dug in, and not a single shot was fired. | IDENTICAL | [1.0] / [1.0] / [1.0] |
| shot | 25.83-29.17 | Both sides dug in, and not a single shot was fired. | Both sides dug in, and not a single shot was fired. | Both sides dug in, and not a single shot was fired. | IDENTICAL | [0.98] / [0.99] / [0.99] |
| fired | 27.29-30.53 | and not a single shot was fired. Luckily, the pig was the... | and not a single shot was fired. Luckily, the pig was the... | and not a single shot was fired. Luckily, the pig was the... | IDENTICAL | [1.0] / [1.0] / [1.0] |
| luckily | 27.29-31.50 | and not a single shot was fired. Luckily, the pig was the only casualty. | and not a single shot was fired. Luckily, the pig was the only casualty. | and not a single shot was fired. Luckily the pig was the only casualty. | IDENTICAL | [0.99] / [0.99] / [0.99] |
| pig | 27.45-31.50 | and not a single shot was fired. Luckily, the pig was the only casualty. | and not a single shot was fired. Luckily, the pig was the only casualty. | and not a single shot was fired. Luckily, the pig was the only casualty. | IDENTICAL | [0.93] / [0.92] / [0.94] |
| casualty | 29.06-32.38 | Luckily, the pig was the only casualty. Unluckily, | Luckily, the pig was the only casualty. Unluckily, | Luckily, the pig was the only casualty. Unluckily, | IDENTICAL | [0.99] / [0.98] / [0.95] |
| unluckily | 30.53-34.42 | only casually. Unluckily, nobody had decided who owned the island. | only casually. Unluckily, nobody had decided who owned the island. | only casually. Unluckily, nobody had decided who owned the island. | IDENTICAL | [0.97] / [0.97] / [0.97] |
| nobody | 31.50-34.42 | Unluckily, nobody had decided who owned the island. | Unluckily, nobody had decided who owned the island. | Unluckily, nobody had decided who owned the island. | IDENTICAL | [0.99] / [0.99] / [0.98] |
| decided | 31.50-34.42 | Unluckily, nobody had decided who owned the island. | Unluckily, nobody had decided who owned the island. | Unluckily, nobody had decided who owned the island. | IDENTICAL | [1.0] / [0.99] / [0.99] |
| owned | 31.50-34.65 | Unluckily, nobody had decided who owned the island. | Unluckily, nobody had decided who owned the island. | Unluckily, nobody had decided who owned the island. | IDENTICAL | [0.99] / [0.99] / [0.98] |
| island | 31.57-35.91 | Unluckily, nobody had decided who owned the island, so for 12 years, | Unluckily, nobody had decided who owned the island, so for 12 years, | Unluckily, nobody had decided who owned the island, so for 12 years, | IDENTICAL | [0.96] / [0.96] / [0.96] |
| years | 34.42-36.95 | So for 12 years, soldiers from both | So for 12 years, soldiers from both | So for 12 years, soldiers from both | IDENTICAL | [0.99] / [0.99] / [0.99] |
| soldiers | 34.42-38.35 | So for 12 years, soldiers from both countries shared one island. | So for 12 years, soldiers from both countries shared one island. | So for 12 years, soldiers from both countries shared one island. | IDENTICAL | [0.98] / [0.98] / [0.95] |
| island | 36.95-40.45 | countries shared one island in separate camps at opposite ends. | countries shared one island in separate camps at opposite ends. | countries shared one island in separate camps at opposite ends. | IDENTICAL | [0.96] / [0.97] / [0.94] |
| emperor | 40.45-43.27 | Finally, they asked the German emperor to settle it. | Finally, they asked the German emperor to settle it. | Finally, they asked the German emperor to settle it. | IDENTICAL | [0.7] / [0.62] / [0.6] |
| settle | 40.45-44.95 | Finally, they asked the German emperor to settle it. | Finally, they asked the German emperor to settle it in 1872. | Finally, they asked the German emperor to settle it. | word OK, context differs | [1.0] / [1.0] / [1.0] |
| 1872 | 43.21-45.52 | in 1 ,872. | In 1872, | in 1 ,872. | KEY WORD MISSING | [] / [0.96] / [] |
| marines | 44.95-47.00 | too. The British Marines went home. | too. The British Marines went home. | The British Marines went home. | word OK, context differs | [0.92] / [0.9] / [0.91] |
| warships | 47.00-50.28 | Two great powers. Warships. Soldiers. | Two great powers. Warships. Soldiers. | Two great powers. Warships. Soldiers. | IDENTICAL | [0.93] / [0.94] / [0.93] |
| soldiers | 47.43-51.36 | to great powers, warships, soldiers, a whole war. | to great powers, warships, soldiers, a whole war. | Two great powers. Warships. Soldiers. A whole war. | word OK, context differs | [0.99] / [0.99] / [0.96] |
| whole | 48.43-53.28 | Warships, soldiers, a whole war, and the only casualty was the pig. | Warships, soldiers, a whole war, and the only casualty was the pig. | warships, soldiers, a whole war, and the only casualty was the pick. | word OK, context differs | [1.0] / [1.0] / [1.0] |
| war | 48.51-53.28 | Warships, soldiers, a whole war, and the only casualty was the pig. | Warships, soldiers, a whole war, and the only casualty was the pig. | Warships, soldiers, a whole war, and the only casualty was the pick. | word OK, context differs | [1.0] / [1.0] / [1.0] |
| casualty | 50.28-53.28 | A whole war, and the only casualty was the pig. | A whole war, and the only casualty was the pig. | A whole war, and the only casualty was the pick. | word OK, context differs | [0.98] / [0.99] / [0.98] |
| pig | 50.48-53.98 | a whole war, and the only casualty was the pig. | a whole war, and the only casualty was the pig. | a whole war, and the only casualty was the pick. | KEY WORD MISSING | [0.88] / [0.88] / [] |
