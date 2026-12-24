#!/bin/bash
# farm_push.sh <branch> <first> <last>: render one frame range, then commit and push the clips to <branch>
cd "$(dirname "$0")"; set -o pipefail; rm -rf farm/elev out/farm_e
bash farm_elev.sh $2 $3 || { tail -5 out/npm.log out/farm_e/log_*.txt; echo "RENDER FAILED"; exit 1; }
git checkout -q -B $1 && git add -f farm/elev/p_*.mp4 && git commit -q -m "Elevator render $2-$3

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01UcxCVr4J6FgXPW1HPW7cWm" || exit 1
for t in 1 2 3 4 5; do git push -q -u origin $1 && echo "PUSHED $1" && exit 0; sleep $((t*4)); done; echo "PUSH FAILED"; exit 1
