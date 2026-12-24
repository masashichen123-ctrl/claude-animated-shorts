#!/bin/bash
# fetch finished parts from the render branches into out/all
cd "$(dirname "$0")"; for i in 1 2 3 4 5 6 7 8 9; do b=claude/pizzatoon-farm-$i; git fetch -q origin $b:refs/remotes/origin/$b 2>/dev/null || { echo "$i none"; continue; }
for p in $(git ls-tree --name-only origin/$b farm/pizza/); do [ -s out/all/$(basename $p) ] || git show origin/$b:./$p > out/all/$(basename $p); done; done; ls out/all
