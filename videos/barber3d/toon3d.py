# Toon 3D toolkit for Blender (EEVEE): toon materials with violet shadows, Freestyle ink, gradient sky, characters built from scratch.
import bpy, bmesh, math, os
from mathutils import Vector, Matrix, Euler

HERE = os.path.dirname(os.path.abspath(__file__))

def hexrgb(h, a=1.0):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*lin, a)

def coll(name, parent=None):
    c = bpy.data.collections.get(name)
    if not c:
        c = bpy.data.collections.new(name); (parent or bpy.context.scene.collection).children.link(c)
    return c

def link(o, c="world"):
    coll(c).objects.link(o); return o

# ---------------------------------------------------------------- materials
SHADOW = (0.50, 0.46, 0.74)     # shade = base * this (violet-blue shadows, never brown)
LIGHT_TINT = (1.0, 0.97, 0.92)

def toon(name, col, shadow=SHADOW, soft=0.06, tex=None, tex_scale=None, emit=0.0, rim=0.0, uvmap=None):
    """Two-tone toon: diffuse -> Shader to RGB -> soft ramp -> mix(shadow colour, lit colour)."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    dif = N.new("ShaderNodeBsdfDiffuse"); dif.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = N.new("ShaderNodeShaderToRGB"); L.new(dif.outputs[0], s2r.inputs[0])
    bw = N.new("ShaderNodeRGBToBW"); L.new(s2r.outputs[0], bw.inputs[0])
    ramp = N.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "EASE"
    ramp.color_ramp.elements[0].position = 0.16; ramp.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp.color_ramp.elements[1].position = 0.16 + soft; ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    L.new(bw.outputs[0], ramp.inputs[0])
    base = N.new("ShaderNodeRGB"); base.outputs[0].default_value = hexrgb(col) if isinstance(col, str) else col
    basec = base.outputs[0]
    if tex:
        img = N.new("ShaderNodeTexImage"); img.image = bpy.data.images.load(tex, check_existing=True)
        img.interpolation = "Linear"
        if tex_scale:
            tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = tex_scale
            L.new(tc.outputs["UV"], mp.inputs[0]); L.new(mp.outputs[0], img.inputs[0])
        mul = N.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs["Factor"].default_value = 1.0
        L.new(basec, mul.inputs["A"]); L.new(img.outputs[0], mul.inputs["B"]); basec = mul.outputs["Result"]
    # light colour carried through: lit = base * normalised light colour (so warm practicals tint)
    sh = N.new("ShaderNodeMix"); sh.data_type = "RGBA"; sh.blend_type = "MULTIPLY"; sh.inputs["Factor"].default_value = 1.0
    L.new(basec, sh.inputs["A"]); sh.inputs["B"].default_value = (*shadow, 1)
    lit = N.new("ShaderNodeMix"); lit.data_type = "RGBA"; lit.blend_type = "MULTIPLY"; lit.inputs["Factor"].default_value = 1.0
    L.new(basec, lit.inputs["A"]); lit.inputs["B"].default_value = (*LIGHT_TINT, 1)
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
    L.new(ramp.outputs[0], mix.inputs["Factor"]); L.new(sh.outputs["Result"], mix.inputs["A"]); L.new(lit.outputs["Result"], mix.inputs["B"])
    em = N.new("ShaderNodeEmission"); L.new(mix.outputs["Result"], em.inputs["Color"]); em.inputs["Strength"].default_value = 1.0 + emit
    L.new(em.outputs[0], out.inputs[0])
    m["base"] = base.name
    return m

def flat(name, col, strength=1.0, alpha=None):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = hexrgb(col) if isinstance(col, str) else col; em.inputs["Strength"].default_value = strength
    if alpha is not None:
        tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); mx.inputs[0].default_value = alpha
        L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
        m.surface_render_method = "BLENDED"
    else:
        L.new(em.outputs[0], out.inputs[0])
    return m

def decal_mat(name, img_path):
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); img = N.new("ShaderNodeTexImage"); img.name = "face"
    img.image = bpy.data.images.load(img_path, check_existing=True); img.extension = "CLIP"
    em = N.new("ShaderNodeEmission"); tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
    L.new(img.outputs["Color"], em.inputs["Color"]); L.new(img.outputs["Alpha"], mx.inputs[0])
    L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    m.surface_render_method = "DITHERED"
    return m

# ---------------------------------------------------------------- mesh helpers
def mesh_obj(name, bm, mat=None, c="world", smooth=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me)
    if mat:
        if isinstance(mat, (list, tuple)):
            for mm in mat: me.materials.append(mm)
        else: me.materials.append(mat)
    return link(o, c)

def bm_sphere(r=1.0, seg=32, rings=16):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r); return bm

def bm_box(sx, sy, sz):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz))
    return bm

def bm_cyl(r, h, seg=24, r2=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h); return bm

def box(name, size, loc, mat, c="world", rot=(0, 0, 0)):
    bm = bm_box(*size); bm.normal_update()
    o = mesh_obj(name, bm, mat, c, smooth=False); o.location = loc; o.rotation_euler = rot
    uv_box(o); return o

def uv_box(o, scale=1.0):
    """world-space box projection UVs (1 UV unit = 1 m / scale) so painted textures keep a fixed texel size."""
    me = o.data
    if not me.uv_layers: me.uv_layers.new()
    uv = me.uv_layers.active.data
    mw = o.matrix_world if o.parent is None else Matrix.Identity(4)
    for p in me.polygons:
        n = p.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        for li in p.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co
            v = Vector((v.x * o.scale.x, v.y * o.scale.y, v.z * o.scale.z)) + o.location
            if ax == 0: u, w = v.y, v.z
            elif ax == 1: u, w = v.x, v.z
            else: u, w = v.x, v.y
            uv[li].uv = (u / scale, w / scale)

def cyl(name, r, h, loc, mat, c="world", seg=24, r2=None, rot=(0, 0, 0)):
    bm = bm_cyl(r, h, seg, r2); o = mesh_obj(name, bm, mat, c); o.location = loc; o.rotation_euler = rot
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o

def ell(name, rad, loc, mat, c="world", seg=32, rings=16):
    bm = bm_sphere(1.0, seg, rings)
    for v in bm.verts: v.co = Vector((v.co.x * rad[0], v.co.y * rad[1], v.co.z * rad[2]))
    o = mesh_obj(name, bm, mat, c); o.location = loc; return o

def stick(o, a, b, r):
    """place a unit cylinder object (radius 1, depth 1 along Z) between points a and b."""
    a, b = Vector(a), Vector(b); d = b - a; L = max(d.length, 1e-4)
    o.location = (a + b) / 2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.scale = (r, r, L)

# ---------------------------------------------------------------- scene / render
def scene_setup(res=(1080, 1920), fps=30):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.resolution_percentage = 100
    sc.render.fps = fps
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
    sc.view_settings.exposure = 0.0; sc.view_settings.gamma = 1.0
    sc.render.film_transparent = False
    ee = sc.eevee
    ee.taa_render_samples = 16
    try:
        ee.use_shadows = True; ee.shadow_ray_count = 2; ee.shadow_step_count = 6
    except Exception: pass
    try: ee.use_raytracing = False
    except Exception: pass
    sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
    return sc

def sky(top="#4f8ad8", horizon="#cfe0f2", ground="#9a8f86", strength=1.0):
    sc = bpy.context.scene; w = bpy.data.worlds.new("sky"); sc.world = w; w.use_nodes = True
    N = w.node_tree.nodes; L = w.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputWorld"); bg = N.new("ShaderNodeBackground")
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp; cr.interpolation = "EASE"
    cr.elements[0].position = 0.45; cr.elements[0].color = hexrgb(ground)
    cr.elements[1].position = 0.5; cr.elements[1].color = hexrgb(horizon)
    e = cr.elements.new(0.85); e.color = hexrgb(top)
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -1; mr.inputs["From Max"].default_value = 1
    L.new(sep.outputs["Z"], mr.inputs["Value"]); L.new(mr.outputs[0], ramp.inputs[0])
    L.new(ramp.outputs[0], bg.inputs["Color"]); bg.inputs["Strength"].default_value = strength
    amb = N.new("ShaderNodeBackground"); amb.inputs["Color"].default_value = hexrgb("#6f7fc0"); amb.inputs["Strength"].default_value = 0.12
    lp = N.new("ShaderNodeLightPath"); mx = N.new("ShaderNodeMixShader")
    L.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); L.new(amb.outputs[0], mx.inputs[1]); L.new(bg.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs[0])
    return w

def sun(direction=(0.5, 0.7, -0.75), energy=4.0, col="#ffe2b8", angle=3.0):
    d = bpy.data.lights.new("sun", "SUN"); d.energy = energy; d.color = hexrgb(col)[:3]; d.angle = math.radians(angle)
    try: d.use_shadow = True
    except Exception: pass
    o = bpy.data.objects.new("sun", d); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = Vector(direction).normalized().to_track_quat("-Z", "Y").to_euler(); return o

def point(name, loc, col="#ffa64a", energy=60, radius=0.1, shadow=False):
    d = bpy.data.lights.new(name, "POINT"); d.energy = energy; d.color = hexrgb(col)[:3]; d.shadow_soft_size = radius
    try: d.use_shadow = shadow
    except Exception: pass
    o = bpy.data.objects.new(name, d); bpy.context.scene.collection.objects.link(o); o.location = loc; return o

def camera(lens=32):
    d = bpy.data.cameras.new("cam"); d.lens = lens; d.sensor_fit = "VERTICAL"; d.sensor_height = 24
    d.clip_start = 0.05; d.clip_end = 400; d.dof.use_dof = True; d.dof.aperture_fstop = 2.8
    o = bpy.data.objects.new("cam", d); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; return o

def aim(cam, pos, tgt, roll=0.0, lens=None, focus=None, fstop=None):
    cam.location = pos; d = Vector(tgt) - Vector(pos)
    q = d.to_track_quat("-Z", "Y"); cam.rotation_euler = q.to_euler()
    if roll: cam.rotation_euler.rotate(Euler((0, 0, 0)));  # placeholder, roll applied below
    if roll:
        cam.rotation_euler = (q @ Euler((0, 0, roll)).to_quaternion()).to_euler()
    if lens: cam.data.lens = lens
    cam.data.dof.focus_distance = focus if focus else d.length
    if fstop: cam.data.dof.aperture_fstop = fstop

def ink(world_px=2.6, char_px=4.2, world_col="#0b0a0c", char_col="#2a1a2a", crease=138):
    """Freestyle: black lines on the world (silhouette, crease, border, contour), thicker plum lines on characters."""
    sc = bpy.context.scene; sc.render.use_freestyle = True; sc.render.line_thickness_mode = "ABSOLUTE"; sc.render.line_thickness = 1.0
    vl = bpy.context.view_layer; fs = vl.freestyle_settings; fs.crease_angle = math.radians(crease); fs.use_smoothness = True
    for ls in list(fs.linesets): fs.linesets.remove(ls)
    def lineset(name, col, px, collection, exclude):
        ls = fs.linesets.new(name); ls.select_by_visibility = True; ls.select_by_edge_types = True; ls.select_by_collection = True
        ls.collection = coll(collection); ls.collection_negation = "EXCLUSIVE" if exclude else "INCLUSIVE"
        ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True; ls.select_external_contour = True
        st = ls.linestyle; st.color = hexrgb(col)[:3]; st.thickness = px; st.thickness_position = "CENTER"
        st.caps = "ROUND"; st.chaining = "PLAIN"
        return ls
    lineset("world", world_col, world_px, "chars", False).select_by_collection = True
    fs.linesets["world"].collection = coll("world")
    lineset("chars", char_col, char_px, "chars", False)
