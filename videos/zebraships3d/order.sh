#!/bin/bash
# order.sh scene:list ... : renders single frames in a jumbled order into /tmp/zprev/ord; order.py compares them with the previews
cd "$(dirname "$0")"; export NOSH=1 PREVIEW=1 PYTHONDONTWRITEBYTECODE=1; unset SKIP; O=/tmp/zprev/ord; mkdir -p $O
for q in $*; do s=${q%%:*}; /tmp/farm/env/bin/python scene_$s.py $O/$s ${q#*:} 0.3 > $O/$s.log 2>&1; done
