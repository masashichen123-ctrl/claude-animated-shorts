#!/bin/bash
# usage: scripts/merge.sh sets char light post cam   — copy each sandbox's OWNED files into src/videos/pigeon (backup first)
cd "$(dirname "$0")/.."
declare -A OWN=( [sets]="build.ts paint.ts" [char]="toon.ts cast.ts cardshade.ts" [light]="world.ts lights.ts shade.ts grade.ts" [post]="ink.ts lensblur.ts Pigeon.tsx" [cam]="story.ts" )
B=backup/pigeon_$(date +%H%M%S); mkdir -p $B; cp src/videos/pigeon/* $B/
for n in "$@"; do for f in ${OWN[$n]}; do cp -f src/videos/pigeon_$n/$f src/videos/pigeon/$f; echo "merged $n/$f"; done; done
