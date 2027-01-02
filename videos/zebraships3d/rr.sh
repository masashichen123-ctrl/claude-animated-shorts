#!/bin/bash
# rr.sh scene:range ... : previews of these ranges again, one process
cd "$(dirname "$0")"; export NOSH=1 PREVIEW=1 PYTHONDONTWRITEBYTECODE=1; O=/tmp/zprev/all
unset SKIP; for q in $*; do s=${q%%:*}; /tmp/farm/env/bin/python scene_$s.py $O/$s ${q#*:} 0.3 > $O/$s.rr.${q#*:}.log 2>&1; done
