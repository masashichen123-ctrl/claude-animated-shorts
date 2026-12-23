#!/bin/bash
# one-time machine setup: Blender as a Python module + software GL. Then use /tmp/farm/env/bin/python
ROOT=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); W=/tmp/farm; mkdir -p $W
[ -e /home/user/claude-animated-shorts ] || { mkdir -p /home/user; ln -s "$ROOT" /home/user/claude-animated-shorts; }
[ -x $W/env/bin/python ] || python3.13 -m venv $W/env
$W/env/bin/python -c "import bpy, PIL, numpy" 2>/dev/null || $W/env/bin/pip install -q bpy==5.3.0 pillow==13.0.0 numpy==2.5.5
P="libegl1 libegl-mesa0 libgl1-mesa-dri libgles2 ffmpeg"; apt-get install -y -q $P >/tmp/apt.log 2>&1 || { apt-get update -q >/dev/null 2>&1; apt-get install -y -q $P >/tmp/apt.log 2>&1; }
$W/env/bin/python -c "import bpy; print('ready', bpy.app.version_string)"
