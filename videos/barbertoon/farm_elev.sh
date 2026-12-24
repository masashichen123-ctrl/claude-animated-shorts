#!/bin/bash
# farm_elev.sh <first> <last>: render one frame range of ElevatorShort with 4 browsers -> farm/elev/p_<4-digit first>_<4-digit last>.mp4
# safe to run again: finished parts are skipped
set -e; cd "$(dirname "$0")"; A=$1; B=$2
export TMPDIR=${TMPDIR_FARM:-/tmp/rtmp}; mkdir -p "$TMPDIR" out/farm_e farm/elev
[ -d node_modules/remotion ] || npm ci --no-audit --no-fund > out/npm.log 2>&1
which ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
python3 - $A $B <<'P' | xargs -P 4 -L1 bash -c 'o=out/farm_e/p_$0_$1.mp4; [ -f $o ] && exit 0; for try in 1 2 3; do node prof_elev.mjs $((10#$0))-$((10#$1)) 1 "{}" out/farm_e/tmp_$0.mp4 > out/farm_e/log_$0.txt 2>&1 && mv out/farm_e/tmp_$0.mp4 $o && exit 0; done; exit 1'
import sys
a,b=int(sys.argv[1]),int(sys.argv[2]); n=b-a+1; c=[a+n*i//4 for i in range(5)]
for i in range(4): print('%04d %04d'%(c[i],c[i+1]-1))
P
for m in out/farm_e/p_*.mp4; do s=$(basename $m .mp4); a=$((10#${s:2:4})); b=$((10#${s:7:4})); [ $a -ge $A ] && [ $b -le $B ] || continue
  n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $m | tr -d ,); [ "$n" = $((b-a+1)) ] || { echo "BAD COUNT $m $n"; exit 1; }; cp $m farm/elev/; done
echo "FARM DONE $A-$B"; ls -la farm/elev
