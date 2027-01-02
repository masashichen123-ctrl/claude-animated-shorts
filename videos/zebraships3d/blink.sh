#!/bin/bash
# blink.sh : joins every 12-frame run of /tmp/zprev/bt losslessly and runs the blink finder on it
cd "$(dirname "$0")"; B=/tmp/zprev/bt
for r in bow:74 bow:1228 scope:758 scope:776 studio:446 studio:556 above:866 above:1060 hunt:236 hunt:376 harbour:644 harbour:690 sub:738 sub:800 profs:1105 profs:1170; do s=${r%%:*}; a=${r#*:}; [ -f $B/$s/f$(printf %05d $((a + 11))).png ] || continue
  [ -f $B/$s.$a.mkv ] || ffmpeg -v error -y -framerate 30 -start_number $a -i $B/$s/f%05d.png -frames:v 12 -c:v ffv1 $B/$s.$a.mkv; python3 ../five3d/mcblink.py $B/$s.$a.mkv; done
