#!/bin/bash
# collect_keys.sh: fetch finished clips from claude/keys-farm-1..19 into out/all_keys; prints which frames are still missing
cd "$(dirname "$0")"; for i in $(seq 1 19); do b=claude/keys-farm-$i; git fetch -q origin +$b:refs/remotes/origin/$b 2>/dev/null || continue
for p in $(git ls-tree --name-only origin/$b farm/keys/); do o=out/all_keys/$(basename $p); [ -s $o ] || { git show origin/$b:./$p > $o.t && mv $o.t $o; }; done; done
python3 -c "
import glob
h=set()
for p in glob.glob('out/all_keys/p_*.mp4'): h|=set(range(int(p[-13:-9]),int(p[-8:-4])+1))
m=[f for f in range(int(__import__('re').search(r'TOTAL = (\d+)',open('src/keys/cues.ts').read()).group(1))) if f not in h]; print('missing',len(m),'first',m[:1])"
