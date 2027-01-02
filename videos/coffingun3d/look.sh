#!/bin/sh
# look.sh <scene> <tag> <frames> [scale] [sheet width] [columns]: preview + contact sheet (for checks only)
S=/tmp/claude-0/s/793353850952/scratchpad; rm -rf "$S/$2"; sh "$(dirname "$0")/pv.sh" $1 $S/$2 $3 ${4:-0.3}; python3 "$(dirname "$0")/../barber3d/sheet.py" $S/$2.jpg ${5:-290} ${6:-7} $S/$2/*.png
