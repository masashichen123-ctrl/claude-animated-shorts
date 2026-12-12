"""Build the coastal cliff scene and render chosen frames with Cycles on the CPU.

Usage:  python render_cycles_frames.py -- 1,100,181,250,361   (needs the bpy module)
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
out = os.path.join(HERE, 'frames')
for f in [int(a) for a in sys.argv[sys.argv.index('--') + 1].split(',')]:
    sc.frame_set(f)
    sc.render.filepath = os.path.join(out, 'cy_%03d.png' % f)
    t = time.time()
    bpy.ops.render.render(write_still=True)
    print('F', f, round(time.time() - t, 1), flush=True)
