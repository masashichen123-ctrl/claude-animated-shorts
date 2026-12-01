#!/bin/bash
cd "$(dirname "$0")"
node render.mjs out/full 816-1131 1920 8811 > out/rp0.log 2>&1 &
node render.mjs out/full 1132-1448 1920 8812 > out/rp1.log 2>&1 &
node render.mjs out/full 1449-1765 1920 8813 > out/rp2.log 2>&1 &
wait; cat out/rp?.log
XF_FROM=800 node xfade.mjs 8814 && python3 blend.py
ffmpeg -v error -y -framerate 30 -i out/full/f%05d.png -i audio/final_mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/the_kings_criminals_v2.mp4
ffprobe -v error -show_entries format=duration -of default=nw=1 out/the_kings_criminals_v2.mp4
