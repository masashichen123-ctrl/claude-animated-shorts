#!/bin/bash
# allclips.sh <dir> <clip spec>...: like clips.sh, but ends only when every clip is there (or after 55 minutes)
T="$(dirname "$0")/clips.sh"; e=$(( $(date +%s)+3300 ))
while [ $(date +%s) -lt $e ]; do o=$(timeout $((e-$(date +%s)+5)) bash $T "$@"); echo "$o"; grep -qE "left: 0|all there" <<< "$o" && exit 0; done; echo "TIME OVER"
