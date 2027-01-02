#!/bin/bash
# Render one slice of a Short on its own machine and push it as a near-lossless clip.
# usage: farm.sh <id> <folder: elevator3d ...> <scene name> <first> <last>      (safe to rerun: it carries on where it stopped)
set -u; ID=$1; D=$2; SET=$3; A=$4; B=$5; export FASTINK=1
cd "$(dirname "$0")"; W=/tmp/farm; F=$W/f_${D}_${SET}_$A; mkdir -p $F $W/log; bash setup.sh || exit 1; cd ../$D || exit 1
$W/env/bin/python scene_$SET.py $F $A 1.0 >$W/log/first.log 2>&1       # paints the textures before the others start
J=3; case $D in weddingdress3d|oldbell3d|ghostbus3d|zebraships3d|coffingun3d|ropebed3d) J=2;; esac   # these need more memory per process
N=$((B-A+1)); T=$(( (N+J-1)/J ))
for pass in 1 2 3; do
  for ((k=0; k<J; k++)); do a=$((A+k*T)); b=$((a+T-1)); ((b>B)) && b=$B; ((a>B)) && continue
    SKIP=1 $W/env/bin/python scene_$SET.py $F $a-$b 1.0 >$W/log/p$k.log 2>&1 & done; wait
  [ $(ls $F/f?????.png | wc -l) -ge $N ] && break
done
G=$(ls $F/f?????.png | wc -l); echo "rendered $G / $N $(date -u +%T)"; [ $G -eq $N ] || { tail -5 $W/log/*.log; exit 1; }
O=farm_out/${SET}_${A}_${B}.mkv; mkdir -p farm_out; ffmpeg -v error -y -framerate 30 -start_number $A -i $F/f%05d.png -c:v libx264rgb -crf 8 -preset medium $O || exit 1
C=$(ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 $O); echo "clip frames $C, $(du -h $O | cut -f1)"; [ "$C" = "$N" ] || exit 1
git add -f $O && git commit -qm "Rendered frames: $D $SET $A-$B"
for t in 1 2 3 4 5; do git push -q -u origin HEAD:claude/five-$ID && { echo "FARM DONE $ID"; exit 0; }; sleep $((t*8)); done; echo "push failed"; exit 1
