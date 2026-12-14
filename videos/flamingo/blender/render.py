# Render the exported three.js animation in Blender Cycles.
# /tmp/claude-0/bpyenv/bin/python blender/render.py <frames "a-b" | "x,y,z"> <outdir> [scale=1] [samples=32]
import bpy, json, sys, os, math, time, re
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, 'build')
spec, outdir = sys.argv[1], sys.argv[2]
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
samples = int(sys.argv[4]) if len(sys.argv) > 4 else 32
INK_PCT = int(os.environ.get('INK_PCT', '200'))
frames = list(range(int(spec.split('-')[0]), int(spec.split('-')[1]) + 1)) if '-' in spec else [int(x) for x in spec.split(',')]
os.makedirs(outdir, exist_ok=True)

# ---- tuning ----
K_SUN = 1.55        # three sun intensity -> Blender sun W/m2
K_EMIT = 1.0        # real glow (ei >= 0.9)
K_FAKE = 0.3        # three's fake-ambient emissive (ei < 0.9) is mostly replaced by real bounce light
K_HEMI = 0.55       # three hemi intensity -> world fill strength
FSTOP_K = 0.32      # f-stop = FSTOP_K / aperture

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

C = Matrix.Rotation(math.pi / 2, 4, 'X'); Ci = C.inverted()
def m3(e): return Matrix([[e[0], e[4], e[8], e[12]], [e[1], e[5], e[9], e[13]], [e[2], e[6], e[10], e[14]], [e[3], e[7], e[11], e[15]]])

t0 = time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.join(B, 'scene.glb'))
meta = json.load(open(os.path.join(B, 'meta.json')))
sc = bpy.context.scene
objs = {}
for o in sc.objects:
    m = re.fullmatch(r'n(\d+)', o.name)
    if m: objs[int(m.group(1))] = o
mats = {}
for m in bpy.data.materials:
    r = re.fullmatch(r'm(\d+)', m.name)
    if r: mats[int(r.group(1))] = m
print('imported', len(objs), 'objects', len(mats), 'materials in', round(time.time() - t0, 1), 's', flush=True)

# additive fake light shafts/cones: Cycles has real light, drop them
for i in meta['fx']:
    o = objs.get(i)
    if o: o.hide_render = True

# ---- look pass tags (blender/tags.mjs): [is_char, no_ink, set] per node ----
TP = os.path.join(B, 'tags.json'); TAGS = json.load(open(TP)) if os.path.exists(TP) else []
LOOK = os.environ.get('LOOK', '1') == '1' and bool(TAGS)
MAT_CHAR, MAT_SET = {}, {}
if TAGS:
    for i, o in objs.items():
        if o.type != 'MESH' or i >= len(TAGS): continue
        ch, ni, st = TAGS[i]
        for sl in o.material_slots:
            r = re.fullmatch(r'm(\d+)', sl.material.name) if sl.material else None
            if not r: continue
            k = int(r.group(1)); MAT_CHAR[k] = MAT_CHAR.get(k, True) and bool(ch); MAT_SET.setdefault(k, st)

import colorsys
def push(col, i):
    # storybook albedo: richer chroma, no paper-white walls (characters keep their colours)
    if not LOOK or MAT_CHAR.get(i): return col
    h = col.lstrip('#'); r_, g_, b_ = [int(h[k:k + 2], 16) / 255 for k in (0, 2, 4)]
    hh, ss, vv = colorsys.rgb_to_hsv(r_, g_, b_)
    if MAT_SET.get(i) in ('sky', 'lake', 'zoo') and ss < 0.10: return col  # clouds and snow stay white
    if ss < 0.10 and vv > 0.70:  # whites/light greys -> warm cream
        hh, ss, vv = 0.09, 0.05 + 0.05 * (1 - (vv - 0.7) / 0.3), vv * 0.93
    elif ss < 0.10:  # mid/dark greys -> cool slate
        hh, ss = 0.62, 0.10
    else:
        ss = min(1.0, ss * 1.25 + 0.05); vv = vv * 0.97
    r_, g_, b_ = colorsys.hsv_to_rgb(hh, ss, vv)
    return '#%02x%02x%02x' % tuple(int(round(x * 255)) for x in (r_, g_, b_))

# ---- material hooks: base colour multiplier (also on textured), painterly grain, emission, alpha ----
HOOK = {}; FAC0 = {}; COL0 = {}
for i, m in mats.items():
    nt = m.node_tree; bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not bsdf: continue
    bc = bsdf.inputs['Base Color']; mul = None
    src = bc.links[0].from_socket if bc.is_linked else None
    # glTF importer bakes the frame-0 colour as texture x factor; remember that factor so a later colour change can neutralise it
    fac = None
    if src is not None and src.node.type in ('MIX', 'MIX_RGB') and getattr(src.node, 'blend_type', '') == 'MULTIPLY':
        fac = next((x for x in src.node.inputs if x.type == 'RGBA' and not x.is_linked), None)
        if fac is not None: FAC0[i] = (fac, tuple(fac.default_value))
    if src is not None or (LOOK and not MAT_CHAR.get(i)):
        mul = nt.nodes.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 1.0
        if src is not None: nt.links.new(src, mul.inputs['A'])
        else: mul.inputs['A'].default_value = (1, 1, 1, 1)
        out_ = mul.outputs['Result']
        if LOOK and not MAT_CHAR.get(i):
            tco = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2
            nz.inputs['Detail'].default_value = 4.0; nt.links.new(tco.outputs['Object'], nz.inputs['Vector'])
            mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.86; mr.inputs['To Max'].default_value = 1.06
            nt.links.new(nz.outputs['Fac'], mr.inputs['Value'])
            g2 = nt.nodes.new('ShaderNodeMix'); g2.data_type = 'RGBA'; g2.blend_type = 'MULTIPLY'; g2.inputs['Factor'].default_value = 1.0
            nt.links.new(out_, g2.inputs['A']); nt.links.new(mr.outputs['Result'], g2.inputs['B']); out_ = g2.outputs['Result']
        nt.links.new(out_, bc)
    HOOK[i] = (bsdf, mul)
    m.cycles.emission_sampling = 'NONE'
    bsdf.inputs['Roughness'].default_value = 0.62
    bsdf.inputs['Specular IOR Level'].default_value = 0.35 if not LOOK else 0.25
    rg = (meta.get('rough') or [None] * (i + 1))[i] if i < len(meta.get('rough') or []) else None
    if rg is not None:  # glossy surfaces (water): real reflections
        bsdf.inputs['Roughness'].default_value = rg; bsdf.inputs['Specular IOR Level'].default_value = 0.5

FAC_K = float(os.environ.get('FAC_K', '2.0'))
def set_mat(i, v):
    if i not in HOOK: return
    bsdf, mul = HOOK[i]; col, em, ei, op, vis = v
    c = lin(push(col, i)) + [1]
    if i in FAC0:
        COL0.setdefault(i, col); fs, f0 = FAC0[i]
        if col == COL0[i]: fs.default_value = f0
        else:
            k = sum(f0[:3]) / 3 * FAC_K; fs.default_value = (k, k, k, 1)
    if mul: mul.inputs['B'].default_value = c
    else: bsdf.inputs['Base Color'].default_value = c
    ec = bsdf.inputs['Emission Color']
    if em and ei > 0:
        if not ec.is_linked: ec.default_value = lin(em if ei >= 0.9 else push(em, i)) + [1]
        bsdf.inputs['Emission Strength'].default_value = ei * (K_EMIT if ei >= 0.9 else K_FAKE)
        mats[i].cycles.emission_sampling = 'AUTO' if ei >= 0.9 else 'NONE'
    else:
        bsdf.inputs['Emission Strength'].default_value = 0
    a = bsdf.inputs['Alpha']
    if not a.is_linked: a.default_value = (op if vis else 0.0)

ECG = [im for im in bpy.data.images if tuple(im.size) == (1024, 512)]
print('ecg candidates', [(im.name, im.users) for im in ECG], flush=True)
def set_ecg(f):
    p = os.path.join(B, 'ecg', 'e%05d.png' % f)
    for im in ECG:
        im.source = 'FILE'; im.filepath = p; im.reload()
# ---- lights, world, camera ----
sun_d = bpy.data.lights.new('sun', 'SUN'); sun_d.angle = math.radians(2.5)
sun = bpy.data.objects.new('sun', sun_d); sc.collection.objects.link(sun)
world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True; wn = world.node_tree; wn.nodes.clear()
tc = wn.nodes.new('ShaderNodeTexCoord'); sep = wn.nodes.new('ShaderNodeSeparateXYZ'); wn.links.new(tc.outputs['Generated'], sep.inputs[0])
ramp = wn.nodes.new('ShaderNodeValToRGB'); wn.links.new(sep.outputs['Z'], ramp.inputs['Fac'])
ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[1].position = 0.75; ramp.color_ramp.elements.new(0.22)
sky_bg = wn.nodes.new('ShaderNodeBackground'); wn.links.new(ramp.outputs['Color'], sky_bg.inputs['Color'])
# fill: hemisphere sky/ground colours, seen only by indirect rays
mixc = wn.nodes.new('ShaderNodeMix'); mixc.data_type = 'RGBA'
gz = wn.nodes.new('ShaderNodeMapRange'); wn.links.new(sep.outputs['Z'], gz.inputs['Value']); gz.inputs['From Min'].default_value = 0.35; gz.inputs['From Max'].default_value = 0.65
wn.links.new(gz.outputs['Result'], mixc.inputs['Factor'])
fill_bg = wn.nodes.new('ShaderNodeBackground'); wn.links.new(mixc.outputs['Result'], fill_bg.inputs['Color'])
lp = wn.nodes.new('ShaderNodeLightPath'); mix = wn.nodes.new('ShaderNodeMixShader')
wn.links.new(lp.outputs['Is Camera Ray'], mix.inputs['Fac']); wn.links.new(fill_bg.outputs[0], mix.inputs[1]); wn.links.new(sky_bg.outputs[0], mix.inputs[2])
wo = wn.nodes.new('ShaderNodeOutputWorld'); wn.links.new(mix.outputs[0], wo.inputs['Surface'])

cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 24; cam_d.clip_start = 0.02; cam_d.clip_end = 3000

# interior fill: soft area lights along the cabin ceiling / lab ceiling (three used a strong hemi light there)
def area(name, loc, size, energy, col='#fff4e4'):
    d = bpy.data.lights.new(name, 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = size; d.energy = energy; d.color = lin(col)
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; return o
cab_fill = []

# ---- render settings ----
r = sc.render; r.engine = 'CYCLES'; sc.cycles.device = 'CPU'
r.resolution_x, r.resolution_y = int(1080 * scale), int(1920 * scale); r.resolution_percentage = 100
sc.cycles.samples = samples; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = 0.04
sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 2; sc.cycles.transparent_max_bounces = 8
sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False; sc.cycles.blur_glossy = 1.0
sc.cycles.use_fast_gi = True; sc.cycles.fast_gi_method = 'ADD'; sc.world.light_settings.ao_factor = 1.0; sc.world.light_settings.distance = 6.0; sc.cycles.ao_bounces_render = 1
sc.cycles.diffuse_bounces = 2; sc.cycles.use_light_tree = True
r.use_persistent_data = True; r.film_transparent = False
sc.view_settings.view_transform = 'Filmic'; sc.view_settings.look = 'Medium High Contrast'; sc.view_settings.exposure = 0.5
if LOOK:
    # ink is drawn in compose.py from depth / normal / object-index passes saved as EXR (Freestyle was 3-5x slower)
    vl = sc.view_layers[0]; vl.use_pass_z = True; vl.use_pass_normal = True; vl.use_pass_object_index = True
    for i, o in objs.items():
        if i < len(TAGS): o.pass_index = 2 if TAGS[i][1] else (1 if TAGS[i][0] else 0)
    sc.view_settings.look = 'Medium High Contrast'; sc.view_settings.exposure = 0.35
exec(os.environ.get('BX', ''))
r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '8'

# ---- replay states ----
def hide_inside():
    # three.js culls back faces, so a camera inside a head sees through it; Cycles does not -> hide the whole character holding the camera
    inv = {o: i for i, o in objs.items()}; ch = lambda o: o in inv and inv[o] < len(TAGS) and TAGS[inv[o]][0]
    CHARS = [o for o in inv if o.type == 'MESH' and ch(o)]
    if not CHARS: return
    bpy.context.view_layer.update(); cp = cam.matrix_world.translation; roots = set()
    for o in CHARS:
        if o.scale.length < 1e-6: continue
        mw = o.matrix_world; q = mw.inverted_safe() @ cp; bb = o.bound_box; m = 0.12 / max(1e-6, mw.to_scale().length / 1.732)
        if all(min(c[k] for c in bb) - m <= q[k] <= max(c[k] for c in bb) + m for k in range(3)):
            r_ = o
            while r_.parent is not None and ch(r_.parent): r_ = r_.parent
            roots.add(r_)
    hid = set()
    for r_ in roots: hid |= {r_} | set(r_.children_recursive)
    for o in CHARS: o.visible_camera = o not in hid
LAST = [None]
def apply(row):
    for k, v in row['n'].items():
        o = objs.get(int(k))
        if o is None: continue
        if v == 0: o.scale = (0, 0, 0)
        else: o.matrix_basis = C @ m3(v) @ Ci
    for k, v in row['m'].items(): set_mat(int(k), v)
    if row.get('ecg'): set_ecg(row['f'])
    cam.matrix_world = C @ m3(row['cam'])
    fov = math.radians(row['fov']); cam_d.lens = 12 / math.tan(fov / 2)
    if row['focus'] and row['ap'] > 0:
        cam_d.dof.use_dof = True; cam_d.dof.focus_distance = row['focus']; cam_d.dof.aperture_fstop = max(0.9, FSTOP_K / row['ap'])
    else: cam_d.dof.use_dof = False
    hide_inside()
    key = json.dumps([row['sun'], row['sky'], row['hemi'], row['set']])
    if key == LAST[0]: return
    LAST[0] = key
    sc_, si, dx, dy, dz = row['sun']; d = (C @ Vector((dx, dy, dz))).normalized()
    sun.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); sun_d.color = lin(sc_); sun_d.energy = si * K_SUN
    top, mid, hor = row['sky']; el = ramp.color_ramp.elements
    el[0].color = lin(hor) + [1]; el[1].color = lin(mid) + [1]; el[2].color = lin(top) + [1]  # positions 0 / 0.22 / 0.75
    sky_bg.inputs['Strength'].default_value = 1.0
    hs, hg, hi = row['hemi']; mixc.inputs['A'].default_value = lin(hg) + [1]; mixc.inputs['B'].default_value = lin(hs) + [1]
    fill_bg.inputs['Strength'].default_value = hi * K_HEMI
    for o in cab_fill: o.hide_render = row['set'] != 'none'

want = set(frames); last = max(frames); INKP = [None]

def merge_static():
    # nodes that change after frame 0 are dynamic; everything else under a top-level node is merged into one mesh per top node
    dyn = set()
    with open(os.path.join(B, 'states.jsonl')) as fh:
        next(fh)
        for line in fh: dyn.update(int(k) for k in json.loads(line)['n'])
    inv = {o: i for i, o in objs.items()}; t = time.time(); drop = []; groups = {}
    for i, o in objs.items():
        if o.type != 'MESH' or i in dyn or o.hide_render or o.children: continue
        p = o.parent; ok = True; top = o
        while p is not None:
            if p.parent is None: top = p; break
            if inv.get(p) in dyn: ok = False; break
            p = p.parent
        if not ok: continue
        if o.parent is None: continue
        if o.matrix_world.to_scale().length < 1e-6: drop.append(o); continue
        groups.setdefault(top, []).append(o)
    gone = {inv[o] for o in drop} | {inv[o] for lst in groups.values() if len(lst) >= 2 for o in lst[1:]}
    for o in drop: bpy.data.objects.remove(o)
    n = 0
    for top, lst in groups.items():
        if len(lst) < 2: continue
        lst = [o for o in lst if o.data.users >= 1]
        for o in lst:
            if o.data.users > 1: o.data = o.data.copy()
        act = lst[0]
        with bpy.context.temp_override(active_object=act, selected_editable_objects=lst, selected_objects=lst):
            bpy.ops.object.join()
        n += len(lst)
    for i in gone: objs.pop(i, None)
    print('merged', n, 'static meshes into', len(groups), 'objects, dropped', len(drop), 'in', round(time.time() - t, 1), 's', flush=True)

with open(os.path.join(B, 'states.jsonl')) as fh:
    for line in fh:
        row = json.loads(line); f = row['f']
        if f > last: break
        apply(row)
        if f == 0 and os.environ.get('MERGE'): merge_static()
        if f in want:
            t = time.time(); r.filepath = os.path.join(outdir, 'f%05d.png' % f)
            bpy.ops.render.render(write_still=True)
            if LOOK:
                # second, cheap pass render for the ink: 1 sample, no lens blur, no denoise (clean geometry edges)
                cy = sc.cycles; keep = (cy.samples, cy.use_denoising, cy.use_adaptive_sampling, cam_d.dof.use_dof)
                cy.samples, cy.use_denoising, cy.use_adaptive_sampling = 1, False, False; usedof = cam_d.dof.use_dof; cam_d.dof.use_dof = False
                r.resolution_percentage = INK_PCT  # outline passes at 2x: crisp lines after downscaling
                bpy.ops.render.render(write_still=False); r.resolution_percentage = 100
                im = r.image_settings; im.media_type = 'MULTI_LAYER_IMAGE'; im.color_depth = '32'; im.exr_codec = 'ZIP'
                bpy.data.images['Render Result'].save_render(os.path.join(outdir, 'p%05d.exr' % f), scene=sc)
                cy.samples, cy.use_denoising, cy.use_adaptive_sampling, _ = keep; cam_d.dof.use_dof = usedof
                dof = cam_d.dof
                json.dump({'focus': dof.focus_distance if dof.use_dof else 0, 'fstop': dof.aperture_fstop, 'lens': cam_d.lens,
                           'sensor': cam_d.sensor_height, 'h': r.resolution_y}, open(os.path.join(outdir, 'c%05d.json' % f), 'w'))
                if INKP[0]: INKP[0].wait()
                import subprocess
                INKP[0] = subprocess.Popen(['python3', os.path.join(HERE, 'ink.py'), os.path.join(outdir, 'p%05d.exr' % f)] + (['--keep'] if os.environ.get('KEEPEXR') else []))
                im.media_type = 'IMAGE'; im.file_format = 'PNG'; im.color_depth = '8'
            for alt in filter(None, os.environ.get('ALTVIEW', '').split(';')):
                vt, lk, ex = alt.split('|'); vs = sc.view_settings; old = (vs.view_transform, vs.look, vs.exposure)
                vs.view_transform = vt; vs.look = lk; vs.exposure = float(ex)
                bpy.data.images['Render Result'].save_render(os.path.join(outdir, 'f%05d_%s.png' % (f, (vt + lk + ex).replace(' ', ''))), scene=sc)
                vs.view_transform, vs.look, vs.exposure = old
            print('frame', f, round(time.time() - t, 1), 's', flush=True)
if INKP[0]: INKP[0].wait()
print('done in', round(time.time() - t0, 1), 's')
