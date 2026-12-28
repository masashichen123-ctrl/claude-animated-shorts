#!/bin/bash
# all.sh <queue 0..2> : previews of every frame at 0.3 into /tmp/zprev/all/<scene>
cd "$(dirname "$0")"; export NOSH=1 PREVIEW=1 SKIP=1 PYTHONDONTWRITEBYTECODE=1; O=/tmp/zprev/all; mkdir -p $O
case $1 in 0) Q="bow:0-142 hunt:143-270 above:823-920 sub:718-751 profs:1095-1125";; 1) Q="hunt:271-407 studio:408-500 above:921-1035 sub:790-822 profs:1126-1183";; 2) Q="studio:501-597 harbour:598-717 scope:752-789 above:1036-1094 bow:1184-1304";; esac
for q in $Q; do s=${q%%:*}; /tmp/farm/env/bin/python scene_$s.py $O/$s ${q#*:} ${K:-0.3} > $O/$s.${q#*:}.log 2>&1; done
