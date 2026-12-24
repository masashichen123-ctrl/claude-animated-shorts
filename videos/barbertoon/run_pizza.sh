#!/bin/bash
# renders PizzaShort in chunks cut at the place changes, 4 separate browsers at a time; skips finished chunks
cd "$(dirname "$0")"; export TMPDIR=/tmp/claude-0/rtmp; mkdir -p out/pchunks
printf "%s\n" 0-127 128-255 256-383 384-511 512-639 640-767 768-895 896-1025 | \
  xargs -P 4 -I@ bash -c 'r=@; o=out/pchunks/c_${r}.mp4; [ -f "$o" ] && exit 0; node prof_pizza.mjs $r 1 "{}" out/pchunks/tmp_${r}.mp4 > out/pchunks/log_${r}.txt 2>&1 && mv out/pchunks/tmp_${r}.mp4 "$o"'
echo ALLDONE
