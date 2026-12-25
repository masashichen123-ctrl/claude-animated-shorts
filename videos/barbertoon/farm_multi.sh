#!/bin/bash
# farm_multi.sh <branch> <Comp:name:first-last> ...: render frame ranges of several Shorts (4 browsers), push the clips to <branch> after each one. Safe to run again.
cd "$(dirname "$0")"; B=$1; shift; export TMPDIR=${TMPDIR_FARM:-/tmp/rtmp}; mkdir -p "$TMPDIR" out/farm_n
[ -d node_modules/remotion ] || npm ci --no-audit --no-fund > out/npm.log 2>&1 || { tail out/npm.log; exit 1; }
which ffmpeg > /dev/null || { echo "ffmpeg missing"; exit 1; }
git checkout -q -B $B; bad=0
for x in "$@"; do IFS=: read C n r <<< "$x"; a=$((10#${r%-*})); b=$((10#${r#*-})); mkdir -p farm/$n
  python3 - $a $b <<'P' | N=$n C=$C xargs -P 4 -L1 bash -c 'o=farm/$N/p_$0_$1.mp4; [ -s $o ] && exit 0; for try in 1 2 3; do COMP=$C node prof_any.mjs $((10#$0))-$((10#$1)) 1 "{}" out/farm_n/$N$0.mp4 > out/farm_n/log_$N$0.txt 2>&1 && k=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 out/farm_n/$N$0.mp4 | tr -d ,) && [ "$k" = $((10#$1-10#$0+1)) ] && mv out/farm_n/$N$0.mp4 $o && exit 0; done; exit 1' || { echo "RENDER FAILED $x"; tail -4 out/farm_n/log_$n*.txt; bad=1; }
import sys
a,b=int(sys.argv[1]),int(sys.argv[2]); n=b-a+1; c=[a+n*i//4 for i in range(5)]
for i in range(4): print('%04d %04d'%(c[i],c[i+1]-1))
P
  git add -f farm/$n/p_*.mp4 && git commit -q -m "$n render $r

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01UcxCVr4J6FgXPW1HPW7cWm"
  ok=0; for t in 1 2 3 4 5; do git push -q -u origin $B && ok=1 && break; sleep $((t*4)); done; [ $ok = 1 ] && echo "part pushed $x" || { echo "PUSH FAILED $x"; bad=1; }
done
[ $bad = 0 ] && echo "PUSHED $B" || { echo "NOT COMPLETE"; exit 1; }
