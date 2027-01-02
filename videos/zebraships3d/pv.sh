#!/bin/bash
# preview: pv.sh <scene> <frames a-b or list> [scale] [procs]; splits a range over some processes
export PREVIEW=1 PYTHONDONTWRITEBYTECODE=1; S=${OUTD:-/tmp/zprev}; mkdir -p $S; sc=$1; k=${3:-0.35}; n=${4:-1}
if [[ $2 == *-* ]]; then a=${2%-*}; b=${2#*-}; else a=; fi
for ((i=0;i<n;i++)); do
  if [ -n "$a" ]; then l=$(seq -s, $((a+i)) ${STEP:-$n} $b); else l=$2; fi
  /tmp/farm/env/bin/python scene_$sc.py $S/$sc $l $k > $S/$sc.$i.log 2>&1 &
done; wait; grep -h "Error\|error\|line [0-9]" $S/$sc.*.log | tail -5; grep -h polys $S/$sc.0.log
