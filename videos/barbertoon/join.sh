#!/bin/bash
# join.sh <parts dir> <mix.wav> <out.mp4> <frames>: join rendered parts exactly (video only, fixed lengths) and add the sound
set -e; d=$1; t=$d/v; mkdir -p $t; : > $t/list.txt
for m in $d/p_*.mp4; do s=$(basename $m .mp4); n=$((10#${s:7:4}-10#${s:2:4}+1)); ffmpeg -v error -y -i $m -map 0:v:0 -c copy $t/$s.mp4; echo "file '$s.mp4'" >> $t/list.txt; python3 -c "print('duration %.9f'%($n/30))" >> $t/list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i $t/list.txt -i $2 -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -movflags +faststart $3
ffprobe -v error -select_streams v -show_entries packet=pts_time -of csv=p=0 $3 | tr -d , | sort -n | python3 -c "
import sys; p=[float(x) for x in sys.stdin if x.strip()]; g=[b-a for a,b in zip(p,p[1:])]; print(len(p),'frames; first',p[0],'last',p[-1],'gap',min(g),max(g)); assert len(p)==$4 and max(g)<.0345 and min(g)>.032 and abs(p[-1]-p[0]-($4-1)/30)<.002"
rm -rf $t
