#!/bin/bash
# collect2.sh: fetch finished clips from claude/pizzav2-farm-1..19 into out/all; prints which frames are still missing
cd "$(dirname "$0")"; for i in $(seq 1 19); do b=claude/pizzav2-farm-$i; git fetch -q origin +$b:refs/remotes/origin/$b 2>/dev/null || continue
for p in $(git ls-tree --name-only origin/$b farm/pizza/); do o=out/all/$(basename $p); [ -s $o ] || { git show origin/$b:./$p > $o.t && mv $o.t $o; }; done; done
python3 -c "
import glob
h=set()
for p in glob.glob('out/all/p_*.mp4'): h|=set(range(int(p[-13:-9]),int(p[-8:-4])+1))
m=[f for f in range(1026) if f not in h]; print('missing',len(m),'first',m[:1])"
