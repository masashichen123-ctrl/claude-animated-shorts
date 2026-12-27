#!/bin/sh
# quick look: pv.sh <scene> <out dir> <frames> [scale]    (three processes share the frames)
cd "$(dirname "$0")"; export MESA_SHADER_CACHE_DIR=${MESA_SHADER_CACHE_DIR:-/tmp/claude-0/s/679927714315/scratchpad/shc}; for i in 0 1 2; do L=$(python3 - "$3" $i <<'P'
import sys
a=[]
for p in sys.argv[1].split(","):
    q=p.split(":"); r=q[0].split("-"); s=int(q[1]) if len(q)>1 else 1
    a+=range(int(r[0]),int(r[-1])+1,s)
i=int(sys.argv[2]); n=len(a); print(",".join(map(str,a[n*i//3:n*(i+1)//3])))
P
); [ -n "$L" ] && PREVIEW=1 FASTINK=1 /tmp/farm/env/bin/python scene_$1.py $2 $L ${4:-0.3} > $2.$i.log 2>&1 & done; wait; grep -h "Error\|error\|REACH" $2.?.log | sort | uniq -c | tail -20
