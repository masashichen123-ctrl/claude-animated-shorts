#!/bin/bash
# merge.sh <short>: inspect and merge a finished build branch
X=$1; cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; B=claude/six-build-$X; timeout 80 git fetch -q origin +refs/heads/$B:refs/remotes/origin/$B; git log origin/$B -1 --format=%s
O=$(git diff --name-only HEAD...origin/$B | grep -v "^videos/${X}3d/"); [ -n "$O" ] && { echo "OUTSIDE ITS FOLDER: $O"; exit 1; }
git show origin/$B:videos/${X}3d/READY.md
git merge -q --no-edit origin/$B -m "$X Short: merge the built scenes

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01UcxCVr4J6FgXPW1HPW7cWm" && git push -q origin HEAD:claude/dreamy-johnson-4eur7b && echo pushed
