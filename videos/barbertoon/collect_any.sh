#!/bin/bash
# collect_any.sh <branch prefix> <name:total> ...: fetch finished clips into out/all_<name>; prints what is still missing
cd "$(dirname "$0")"; P=$1; shift; for b in $(git ls-remote --heads origin "$P*" | sed 's#.*refs/heads/##'); do git fetch -q origin +$b:refs/remotes/origin/$b
for x in "$@"; do n=${x%:*}; mkdir -p out/all_$n; for p in $(git ls-tree --name-only origin/$b farm/$n/ 2>/dev/null); do o=out/all_$n/$(basename $p); [ -s $o ] || { git show origin/$b:./$p > $o.t && mv $o.t $o; }; done; done; done
for x in "$@"; do python3 - ${x%:*} ${x#*:} <<'P'
import glob,sys
n,t=sys.argv[1],int(sys.argv[2]); h=set()
for p in glob.glob(f'out/all_{n}/p_*.mp4'): h|=set(range(int(p[-13:-9]),int(p[-8:-4])+1))
m=[f for f in range(t) if f not in h]; print(n,'missing',len(m),'first',m[:1])
P
done
