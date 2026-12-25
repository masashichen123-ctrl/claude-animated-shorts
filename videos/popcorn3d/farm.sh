#!/bin/bash
# Render one slice of the Short on its own machine and push it as a near-lossless clip.
# usage: farm.sh <id> <scene: scene name> <first> <last>      (safe to rerun: it carries on where it stopped)
set -u; ID=$1; SET=$2; A=$3; B=$4
cd "$(dirname "$0")"; ROOT=$(git rev-parse --show-toplevel); W=/tmp/farm; F=$W/f_${SET}_$A; mkdir -p $F $W/log
[ -n "$(ls ../barber3d/faces/bs_want_0_1.png ../barber3d/faces/ck_dizzy_0_1.png ../barber3d/faces/pt_scream_0_1.png 2>/dev/null)" ] || { echo "faces missing"; exit 1; }
[ -e /home/user/claude-animated-shorts ] || { mkdir -p /home/user; ln -s "$ROOT" /home/user/claude-animated-shorts; }
[ -x $W/env/bin/python ] || python3.13 -m venv $W/env
$W/env/bin/python -c "import bpy, PIL, numpy" 2>/dev/null || $W/env/bin/pip install -q bpy==5.3.0 pillow==13.0.0 numpy==2.5.5
if ! ldconfig -p | grep -q libEGL_mesa || ! command -v ffmpeg >/dev/null; then
  P="libegl1 libegl-mesa0 libgl1-mesa-dri libgles2 ffmpeg"; apt-get install -y -q $P >$W/log/apt.log 2>&1 || { apt-get update -q >/dev/null 2>&1; apt-get install -y -q $P >$W/log/apt.log 2>&1; }; fi
echo "setup done $(date -u +%T)"
$W/env/bin/python scene_$SET.py $F $A 1.0 >$W/log/first.log 2>&1       # paints the textures before the others start
N=$((B-A+1)); T=$(( (N+2)/3 ))
for pass in 1 2 3; do
  for k in 0 1 2; do a=$((A+k*T)); b=$((a+T-1)); ((b>B)) && b=$B; ((a>B)) && continue
    SKIP=1 $W/env/bin/python scene_$SET.py $F $a-$b 1.0 >$W/log/p$k.log 2>&1 & done; wait
  [ $(ls $F/f?????.png | wc -l) -ge $N ] && break
done
G=$(ls $F/f?????.png | wc -l); echo "rendered $G / $N $(date -u +%T)"; [ $G -eq $N ] || { tail -5 $W/log/*.log; exit 1; }
mkdir -p farm_out; ffmpeg -v error -y -framerate 30 -start_number $A -i $F/f%05d.png -c:v libx264rgb -crf 8 -preset medium farm_out/${SET}_${A}_${B}.mkv || exit 1
C=$(ffprobe -v error -count_frames -show_entries stream=nb_read_frames -of csv=p=0 farm_out/${SET}_${A}_${B}.mkv); echo "clip frames $C, $(du -h farm_out/${SET}_${A}_${B}.mkv | cut -f1)"; [ "$C" = "$N" ] || exit 1
git add -f farm_out/${SET}_${A}_${B}.mkv && git commit -qm "Rendered frames: $SET $A-$B"
for t in 1 2 3 4 5; do git push -q -u origin HEAD:claude/pop3d-full-$ID && { echo "FARM DONE $ID"; exit 0; }; sleep $((t*8)); done; echo "push failed"; exit 1
