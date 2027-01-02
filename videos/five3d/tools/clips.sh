#!/bin/bash
# clips.sh <dir> <id>:<folder>:<scene_first_last>...: fetch every rendered clip as it arrives (several can arrive at once), end when new ones came
D=$1; shift; mkdir -p $D; cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; end=$(( $(date +%s)+3300 ))
while [ $(date +%s) -lt $end ]; do n=0; left=0; for c in "$@"; do IFS=: read id fo cl <<< "$c"; o=$D/${fo}_$cl.mkv; [ -s $o ] && continue; left=$((left+1))
 timeout 90 git fetch -q --depth 1 origin "+refs/heads/claude/five-$id:refs/remotes/origin/claude/five-$id" 2>/dev/null || continue
 git show origin/claude/five-$id:videos/$fo/farm_out/$cl.mkv > $o.t 2>/dev/null && mv $o.t $o && { echo "GOT $id $fo $cl"; n=$((n+1)); left=$((left-1)); }; rm -f $o.t; done
 [ $n -gt 0 ] && { echo "left: $left"; exit 0; }; [ $left = 0 ] && { echo "all there"; exit 0; }; sleep 60; done; echo "waiting, left $left"
