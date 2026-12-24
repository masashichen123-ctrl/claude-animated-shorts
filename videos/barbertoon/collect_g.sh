#!/bin/bash
# collect_g.sh: fetch finished clips from claude/pig-farm-1..19 into out/all_g; prints which frames are still missing
cd "$(dirname "$0")"; for i in $(seq 1 19); do b=claude/pig-farm-$i; git fetch -q origin +$b:refs/remotes/origin/$b 2>/dev/null || continue
for p in $(git ls-tree --name-only origin/$b farm/pig/); do o=out/all_g/$(basename $p); [ -s $o ] || { git show origin/$b:./$p > $o.t && mv $o.t $o; }; done; done
python3 -c "
import glob
h=set()
for p in glob.glob('out/all_g/p_*.mp4'): h|=set(range(int(p[-13:-9]),int(p[-8:-4])+1))
m=[f for f in range(1069) if f not in h]; print('missing',len(m),'first',m[:1])"
