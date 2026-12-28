#!/bin/bash
# pp.sh <scene> <width> <cols> <scale> frames... : previews the frames with 3 processes, then one sheet /tmp/zprev/<scene>.jpg
cd "$(dirname "$0")"; sc=$1; w=$2; c=$3; k=$4; shift 4; F=(); for q in "$@"; do if [[ $q == *-* ]]; then r=${q%:*}; t=1; [[ $q == *:* ]] && t=${q#*:}; F+=($(seq ${r%-*} $t ${r#*-})); else F+=($q); fi; done
n=${#F[@]}; m=$(( (n+2)/3 )); for i in 0 1 2; do L=("${F[@]:$((i*m)):$m}"); [ ${#L[@]} -gt 0 ] && (export PREVIEW=1 PYTHONDONTWRITEBYTECODE=1; mkdir -p /tmp/zprev; /tmp/farm/env/bin/python scene_$sc.py /tmp/zprev/$sc $(IFS=,; echo "${L[*]}") $k > /tmp/zprev/$sc.$i.log 2>&1) & done; wait
grep -h "Error\|error\|, line [0-9]" /tmp/zprev/$sc.?.log | grep -v EGL | sort -u | tail -5; ./sh.sh $sc $w $c "${F[@]}"
