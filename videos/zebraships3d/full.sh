#!/bin/bash
# full.sh scene:frames ... : real full-quality frames into /tmp/zprev/full/<scene>, one process
cd "$(dirname "$0")"; export FASTINK=1 PYTHONDONTWRITEBYTECODE=1; unset SKIP PREVIEW NOSH; O=/tmp/zprev/full; mkdir -p $O
for q in $*; do s=${q%%:*}; /tmp/farm/env/bin/python scene_$s.py $O/$s ${q#*:} 1.0 > $O/$s.${q#*:}.log 2>&1; done
