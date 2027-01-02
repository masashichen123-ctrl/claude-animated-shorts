#!/bin/bash
# local.sh <folder> <scene> <first> <last> <clip dir>: render a slice here (2 processes), no git
D=$1; SC=$2; A=$3; B=$4; C=$5; export FASTINK=1 SKIP=1; F=/tmp/farm/l_${D}_${SC}_$A; mkdir -p $F $C; cd "$(dirname "$0")/../../$D" || exit 1; P=/tmp/farm/env/bin/python
$P scene_$SC.py $F $A 1.0 >$F/log0 2>&1; M=$(((A+B)/2)); for i in 1 2; do $P scene_$SC.py $F $A-$M 1.0 >$F/log1 2>&1 & $P scene_$SC.py $F $((M+1))-$B 1.0 >$F/log2 2>&1 & wait; done
n=$(ls $F/f?????.png | wc -l); [ $n = $((B-A+1)) ] || { echo "only $n"; tail -3 $F/log1 $F/log2; exit 1; }
ffmpeg -v error -y -framerate 30 -start_number $A -i $F/f%05d.png -c:v libx264rgb -crf 8 -preset medium $C/t_$A.mkv && mv $C/t_$A.mkv $C/${D}_${SC}_${A}_$B.mkv && echo "LOCAL DONE $SC $A $B"
