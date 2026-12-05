#!/bin/bash
cd "$(dirname "$0")"
python3 -c "
fr=list(range(58,178))+list(range(286,357))+list(range(425,652))+list(range(887,950))+list(range(1280,1331))
k=(len(fr)+2)//3
[open(f'out/fchunk{i}.txt','w').write(','.join(map(str,fr[i*k:(i+1)*k]))) for i in range(3)]"
for i in 0 1 2; do node render.mjs out/full "$(cat out/fchunk$i.txt)" 1920 $((8871+i)) > out/rf$i.log 2>&1 & done
wait; cat out/rf?.log
ffmpeg -v error -y -framerate 30 -i out/full/f%05d.png -i audio/final_mix.wav -map 0:v -map 1:a -vf "ass=out/captions.ass" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/salty_saloon.mp4
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact out/salty_saloon.mp4
