#!/bin/bash
# fix_collect.sh <branch>...: fetch re-rendered clips from the given branches into out/patch_c as <a>-<b>.mp4
cd "$(dirname "$0")"; for b in "$@"; do git fetch -q origin +$b:refs/remotes/origin/$b || exit 1
for p in $(git ls-tree --name-only origin/$b farm/cap/); do s=$(basename $p .mp4); git show origin/$b:./$p > out/patch_c/$((10#${s:2:4}))-$((10#${s:7:4})).mp4; done; done; ls out/patch_c/*.mp4
