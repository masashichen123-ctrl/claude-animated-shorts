#!/bin/bash
# pv.sh <folder> <step> <out dir>: small previews of the whole film, 3 scenes at a time, on contact sheets
D=$1; ST=$2; O=$3/pv_$D; mkdir -p $O; cd "$(dirname "$0")/../../$D" || exit 1
grep -oE "scene_[a-z0-9_]+(\.py)?\`? *\| *[0-9]+ *\| *[0-9]+" READY.md | tr -d '|`' | while read s a b; do L=""; for ((f=(a+ST-1)/ST*ST; f<=b; f+=ST)); do L="$L,$f"; done; [ -n "$L" ] && echo "${s%.py}.py ${L#,}"; done | xargs -P ${P:-3} -L 1 bash -c 'FASTINK=1 PREVIEW=1 SKIP=1 /tmp/farm/env/bin/python $1 $0 "$2" 0.35 >>$0/log.txt 2>&1' $O
ls $O/f?????.png | wc -l; ffmpeg -v error -y -pattern_type glob -i "$O/f?????.png" -vf "scale=300:-1,tile=8x4:padding=4" $3/pv_${D}_%d.png; ls $3/pv_${D}_*.png
