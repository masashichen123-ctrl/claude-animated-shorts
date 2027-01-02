#!/bin/bash
# ready.sh <state file> <short>...: ends when a build branch that was not reported yet has READY as its last commit
S=$1; shift; touch $S; cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; end=$(( $(date +%s)+3300 ))
while [ $(date +%s) -lt $end ]; do for x in "$@"; do grep -qx $x $S && continue
 timeout 60 git fetch -q origin "+refs/heads/claude/six-build-$x:refs/remotes/origin/claude/six-build-$x" 2>/dev/null || continue
 [ "$(git log -1 --format=%s origin/claude/six-build-$x)" = "READY $x" ] && { echo $x >> $S; echo "READY $x"; exit 0; }; done; sleep 60; done
for x in "$@"; do git log -1 --format="$x %ad %s" --date=relative origin/claude/six-build-$x; done
