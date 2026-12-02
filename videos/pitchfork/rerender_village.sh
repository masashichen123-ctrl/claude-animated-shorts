#!/bin/bash
cd "$(dirname "$0")"
for i in 0 1 2; do node render.mjs out/full "$(cat out/vchunk$i.txt)" 1920 $((8821+i)) > out/rv$i.log 2>&1 & done
wait; cat out/rv?.log
node xfade.mjs 8824 && python3 blend.py
ffmpeg -v error -y -framerate 30 -i out/full/f%05d.png -i audio/final_mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/death_by_pitchfork_v2.mp4
ffprobe -v error -show_entries format=duration -of default=nw=1 out/death_by_pitchfork_v2.mp4
