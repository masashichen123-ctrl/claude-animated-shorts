#!/bin/bash
# bt.sh scene:a-b ... : 12 neighbouring full-quality frames each, for the blink test, into /tmp/zprev/bt/<scene>
cd "$(dirname "$0")"; export FASTINK=1 SKIP=1 PYTHONDONTWRITEBYTECODE=1; unset PREVIEW NOSH; O=/tmp/zprev/bt; mkdir -p $O
for q in $*; do s=${q%%:*}; r=$(python3 -c "import sys; print(\",\".join(str(i) for p in sys.argv[1].split(\",\") for i in range(int(p.split(\"-\")[0]), int(p.split(\"-\")[-1]) + 1)))" ${q#*:}); /tmp/farm/env/bin/python scene_$s.py $O/$s $r 1.0 > $O/$s.log 2>&1; done
