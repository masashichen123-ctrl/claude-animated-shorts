#!/bin/bash
# renders BarberToon in 8 chunks, 4 separate browsers at a time; skips finished chunks
cd /home/user/claude-animated-shorts/videos/barbertoon
export TMPDIR=/tmp/claude-0/rtmp
printf "%s\n" 0-129 130-259 260-389 390-519 520-649 650-779 780-909 910-1040 | \
  xargs -P 4 -I@ bash -c 'r=@; o=out/chunks/c_${r}.mp4; [ -f "$o" ] && exit 0; node prof.mjs $r 1 "{}" out/chunks/tmp_${r}.mp4 > out/chunks/log_${r}.txt 2>&1 && mv out/chunks/tmp_${r}.mp4 "$o"'
echo ALLDONE
