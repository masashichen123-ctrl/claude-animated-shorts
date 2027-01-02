#!/bin/bash
# quick.sh <scene> <name> <frames> <scale> <sheet width> <cols>: workbench frames + contact sheet in $S
S=${S:-/tmp/claude-0/s/188873715696/scratchpad}; rm -rf $S/$2; FAST=${FAST-1} ./pv.sh $1 $S/$2 $3 ${4:-0.25} > $S/$2.txt 2>&1; tail -n 1 $S/$2.*.log | grep -A1 -B1 Error | cut -c1-400
/tmp/farm/env/bin/python ../barber3d/sheet.py $S/$2.jpg ${5:-190} ${6:-11} $S/$2/f*.png 2>&1 | tail -1
