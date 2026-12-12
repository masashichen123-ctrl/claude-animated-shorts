"""Build the coastal cliff scene and render chosen frames with Cycles on the CPU.

Usage:  python render_cycles_frames.py -- 1,100,181,250,361   (needs the bpy module)
        python render_cycles_frames.py -- all [out_dir]         (whole shot; skips frames already on disk)
"""
import os
import sys
import time

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'coastal_cliff_car_blockout.py')).read())

sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = 32
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
sc.render.resolution_percentage = 50
args = sys.argv[sys.argv.index('--') + 1:]
out = os.path.abspath(args[1]) if len(args) > 1 else os.path.join(HERE, 'frames')
frames = range(sc.frame_start, sc.frame_end + 1) if args[0] == 'all' else [int(a) for a in args[0].split(',')]
for f in frames:
    if args[0] == 'all' and os.path.exists(os.path.join(out, 'cy_%03d.png' % f)):
        continue
    sc.frame_set(f)
    sc.render.filepath = os.path.join(out, 'cy_%03d.png' % f)
    t = time.time()
    bpy.ops.render.render(write_still=True)
    print('F', f, round(time.time() - t, 1), flush=True)
