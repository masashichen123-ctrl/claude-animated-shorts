#!/bin/bash
# Install Blender (as a Python module) and ffmpeg on a fresh machine; safe to rerun. Python: /tmp/farm/env/bin/python
set -u; cd "$(dirname "$0")"; ROOT=$(git rev-parse --show-toplevel); W=/tmp/farm; mkdir -p $W/log
[ -e /home/user/claude-animated-shorts ] || { mkdir -p /home/user; ln -s "$ROOT" /home/user/claude-animated-shorts; }
[ -x $W/env/bin/python ] || python3.13 -m venv $W/env
$W/env/bin/python -c "import bpy, PIL, numpy, scipy" 2>/dev/null || $W/env/bin/pip install -q bpy==5.3.0 pillow==13.0.0 numpy==2.5.5 scipy
if ! ldconfig -p | grep -q libEGL_mesa || ! command -v ffmpeg >/dev/null; then
  P="libegl1 libegl-mesa0 libgl1-mesa-dri libgles2 ffmpeg"; apt-get install -y -q $P >$W/log/apt.log 2>&1 || { apt-get update -q >/dev/null 2>&1; apt-get install -y -q $P >$W/log/apt.log 2>&1; }; fi
$W/env/bin/python -c "import bpy, PIL, numpy" && command -v ffmpeg >/dev/null && echo "setup done $(date -u +%T)"
