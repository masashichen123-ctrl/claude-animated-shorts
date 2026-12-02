#!/bin/bash
cd "$(dirname "$0")"
python3 -c "
fr=list(range(611,725))+list(range(858,993))+list(range(1227,1272))+list(range(1542,1916))
k=(len(fr)+2)//3
[open(f'out/fchunk{i}.txt','w').write(','.join(map(str,fr[i*k:(i+1)*k]))) for i in range(3)]"
for i in 0 1 2; do node render.mjs out/full "$(cat out/fchunk$i.txt)" 1920 $((8831+i)) > out/rf$i.log 2>&1 & done
wait; cat out/rf?.log
XF_FROM=1600 node xfade.mjs 8834 && python3 blend.py
ffmpeg -v error -y -framerate 30 -i out/full/f%05d.png -i audio/final_mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/death_by_pitchfork_v3.mp4
ffprobe -v error -show_entries format=duration -of default=nw=1 out/death_by_pitchfork_v3.mp4
