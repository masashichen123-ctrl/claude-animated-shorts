#!/bin/bash
# contact sheet: sh.sh <scene> <width> <cols> frames...  or a-b:step
S=${OUTD:-/tmp/zprev}; sc=$1; w=$2; c=$3; shift 3; L=(); for q in "$@"; do if [[ $q == *-* ]]; then r=${q%:*}; t=1; [[ $q == *:* ]] && t=${q#*:}; for i in $(seq ${r%-*} $t ${r#*-}); do L+=($S/$sc/f$(printf %05d $i).png); done; else L+=($S/$sc/f$(printf %05d $q).png); fi; done
python3 ../barber3d/sheet.py $S/$sc.jpg $w $c "${L[@]}"
