#!/bin/bash
# usage: scripts/merge.sh sets char light post cam   — copy each sandbox's OWNED files into src/videos/dance (backup first)
cd "$(dirname "$0")/.."
declare -A OWN=( [sets]="build.ts paint.ts" [char]="toon.ts cast.ts cardshade.ts" [light]="world.ts lights.ts shade.ts grade.ts" [post]="ink.ts lensblur.ts Dance.tsx" [cam]="story.ts" )
B=backup/dance_$(date +%H%M%S); mkdir -p $B; cp src/videos/dance/* $B/
for n in "$@"; do for f in ${OWN[$n]}; do cp -f src/videos/dance_$n/$f src/videos/dance/$f; echo "merged $n/$f"; done; done
