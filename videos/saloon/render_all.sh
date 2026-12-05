#!/bin/bash
# full render in 3 parallel chunks, then blend the cross-dissolve frames
cd "$(dirname "$0")"
D=1417
echo "DURATION $D"
N=3; step=$(( (D + N - 1) / N ))
for i in $(seq 0 $((N-1))); do a=$((i*step)); b=$(( (i+1)*step-1 )); [ $b -ge $D ] && b=$((D-1));
  node render.mjs out/full "$a-$b" 1920 $((8800+i)) > out/render_$i.log 2>&1 & done
wait; cat out/render_?.log
