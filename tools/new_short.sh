#!/bin/bash
# Scaffold a new short from a finished one (the mechanical part of the pipeline).
# usage: tools/new_short.sh <new> <template>      e.g. tools/new_short.sh pigeon whale
#   <new>/<template> are lowercase names of projects/<name>-short (the template must be a finished project).
# Creates projects/<new>-short with: copied look stack (src/videos/<new>), scripts, audio pipeline, renamed composition
# (<New>Short, <NEW>_FRAMES), voice generator, .gitignore, and a placeholder public/<new>/mix.wav.
# It does NOT write SCRIPT.md / SHOTS.md and does NOT touch the story code: the picture agent rewrites that.
set -e
N=$1; T=$2; [ -n "$N" ] && [ -n "$T" ] || { echo "usage: $0 <new> <template>"; exit 1; }
cd "$(dirname "$0")/../projects"
[ -d "$T-short" ] || { echo "no template projects/$T-short"; exit 1; }
[ -e "$N-short" ] && { echo "projects/$N-short already exists"; exit 1; }
Nc="$(tr '[:lower:]' '[:upper:]' <<<"${N:0:1}")${N:1}"; Tc="$(tr '[:lower:]' '[:upper:]' <<<"${T:0:1}")${T:1}"
NU=$(tr '[:lower:]' '[:upper:]' <<<"$N"); TU=$(tr '[:lower:]' '[:upper:]' <<<"$T")
P="$N-short"; mkdir -p $P/voice $P/scripts $P/src/videos $P/public/$N
cp $T-short/package.json $T-short/tsconfig.json $P/
ln -s ../missile-short/node_modules $P/node_modules                      # one shared node_modules (install it once in missile-short)
cp -r $T-short/src/videos/$T $P/src/videos/$N
cp $T-short/scripts/*.sh $T-short/scripts/*.mjs $P/scripts/
cp -r $T-short/audio $P/audio; rm -rf $P/audio/out $P/audio/_cache $P/audio/__pycache__
cp $T-short/voice/gen_voice.py $P/voice/
mv $P/src/videos/$N/$Tc.tsx $P/src/videos/$N/$Nc.tsx
sed -i "s/${TU}_FRAMES/${NU}_FRAMES/g; s/${Tc}Short/${Nc}Short/g; s#\"$T/mix.wav\"#\"$N/mix.wav\"#" $P/src/videos/$N/$Nc.tsx
sed -i "s#from \"./$Tc\"#from \"./$Nc\"#" $P/src/videos/$N/*.ts
cat > $P/src/index.tsx <<EOT
import React from "react";
import { Composition, registerRoot } from "remotion";
import { ${Nc}Short, ${NU}_FRAMES } from "./videos/$N/$Nc";
const Root: React.FC = () => (<>
  <Composition id="${Nc}Short" component={${Nc}Short} durationInFrames={${NU}_FRAMES} fps={30} width={1080} height={1920} />
</>);
registerRoot(Root);
EOT
sed -i "s#out/$T#out/$N#g; s/${Tc}Short/${Nc}Short/g; s#src/videos/$T#src/videos/$N#g; s/${T}_premium/${N}_premium/g; s#$Tc.tsx#$Nc.tsx#; s#backup/${T}_#backup/${N}_#" $P/scripts/*.sh $P/scripts/*.mjs
printf 'node_modules\n.rtmp/\nout/\n*.wav\npublic/%s/\nbackup/\n__pycache__/\n' "$N" > $P/.gitignore
[ -f $P/voice/voice.wav ] && ffmpeg -y -v error -i $P/voice/voice.wav -af apad=whole_dur=60 -ar 48000 -ac 2 $P/public/$N/mix.wav || true   # placeholder audio until the sound agent finishes
echo "scaffolded projects/$P (composition ${Nc}Short). Next: write SCRIPT.md + SHOTS.md, run voice/gen_voice.py, then start the picture and sound agents."
