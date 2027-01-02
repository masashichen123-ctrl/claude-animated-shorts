#!/bin/bash
# full.sh <scene> <range> : every frame in real preview colours at 0.3, two processes, into $S/all
S=${S:-/tmp/claude-0/s/188873715696/scratchpad}; mkdir -p $S/all2; PREVIEW=1 GRADE=1 FASTINK=1 /tmp/farm/env/bin/python scene_$1.py $S/all2 $2 0.3 > $S/all.$1.$2.log 2>&1
