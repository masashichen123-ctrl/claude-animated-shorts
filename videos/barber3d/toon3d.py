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
SHADOW = (0.47, 0.43, 0.72)     # shade = base * this (violet-blue shadows, never brown)
LIGHT_TINT = (1.0, 0.97, 0.92)  # warm tint on the lit side
KEY = 4.0                       # key (sun) energy; look.setup() sets it so the ramp input is normalised to 0..1
SHADE = dict(term=0.10, grad_lo=0.30, grad_hi=0.58, lit_min=0.80, shadow_sat=1.18, lit_sat=1.08, ao=0.30, ao_dist=0.35,
             core=0.88, gloss_rough=0.55, gloss_th=0.16, hz0=0.0, hz1=1.25, hmin=0.84)

def _mix(N, L, a, b, fac=1.0, blend="MIX"):
    m = N.new("ShaderNodeMix"); m.data_type = "RGBA"; m.blend_type = blend
    if isinstance(fac, float): m.inputs["Factor"].default_value = fac
    else: L.new(fac, m.inputs["Factor"])
    for k, v in (("A", a), ("B", b)):
        if isinstance(v, tuple): m.inputs[k].default_value = v if len(v) == 4 else (*v, 1)
        else: L.new(v, m.inputs[k])
    return m.outputs["Result"]

def _math(N, L, op, a, b=None, clamp=False):
    m = N.new("ShaderNodeMath"); m.operation = op; m.use_clamp = clamp
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): m.inputs[i].default_value = v
        else: L.new(v, m.inputs[i])
    return m.outputs[0]

def toon(name, col, shadow=SHADOW, soft=0.06, tex=None, tex_scale=None, emit=0.0, rim=0.0, uvmap=None,
         gloss=0.0, gloss_col=(1.0, 0.97, 0.90), ao=True, grad=1.0):
    """Rich toon: normalised key light -> soft terminator between a deep saturated violet-blue shadow and a lit
    colour that keeps a smooth gradient (lit_min..1 x warm tint); a darker 'core' band just past the terminator;
    optional thresholded gloss highlight (gloss=0..1); AO darkening in corners/contacts (ao=True / float strength);
    grad scales the lit-side gradient (0 = flat lit)."""
    m = bpy.data.materials.get(name)
    if m: return m
    S = SHADE
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial")
    dif = N.new("ShaderNodeBsdfDiffuse"); dif.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = N.new("ShaderNodeShaderToRGB"); L.new(dif.outputs[0], s2r.inputs[0])
    bw = N.new("ShaderNodeRGBToBW"); L.new(s2r.outputs[0], bw.inputs[0])
    n = _math(N, L, "DIVIDE", bw.outputs[0], max(0.01, KEY))                   # ~cos(theta) * shadow
    # terminator: shadow -> lit
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp; cr.interpolation = "EASE"
    t0 = S["term"]; cr.elements[0].position = t0; cr.elements[0].color = (0, 0, 0, 1)
    cr.elements[1].position = t0 + max(0.02, soft); cr.elements[1].color = (1, 1, 1, 1)
    L.new(n, ramp.inputs[0])
    # lit-side gradient: core band near terminator, smooth rise to full light
    g = N.new("ShaderNodeValToRGB"); gr = g.color_ramp; gr.interpolation = "B_SPLINE"
    lo = 1.0 - (1.0 - S["lit_min"]) * grad; core = 1.0 - (1.0 - S["core"] * S["lit_min"] / 0.8) * grad
    core = min(core, lo)
    gr.elements[0].position = t0 + soft; gr.elements[0].color = (core, core, core, 1)
    e = gr.elements.new(S["grad_lo"] * 0.5 + 0.1); e.color = (lo, lo, lo, 1)
    gr.elements[1].position = S["grad_hi"]; gr.elements[1].color = (1, 1, 1, 1)
    L.new(n, g.inputs[0])
    base = N.new("ShaderNodeRGB"); base.outputs[0].default_value = hexrgb(col) if isinstance(col, str) else col
    basec = base.outputs[0]
    if tex:
        img = N.new("ShaderNodeTexImage"); img.image = bpy.data.images.load(tex, check_existing=True)
        img.interpolation = "Linear"
        if tex_scale:
            tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = tex_scale
            L.new(tc.outputs["UV"], mp.inputs[0]); L.new(mp.outputs[0], img.inputs[0])
        basec = _mix(N, L, basec, img.outputs[0], 1.0, "MULTIPLY")
    # shadow colour: base * violet-blue tint, saturation pushed
    shc = _mix(N, L, basec, tuple(shadow), 1.0, "MULTIPLY")
    hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = S["shadow_sat"]
    L.new(shc, hs.inputs["Color"]); shc = hs.outputs[0]
    # lit colour: base * warm tint * gradient
    litc = _mix(N, L, basec, tuple(LIGHT_TINT), 1.0, "MULTIPLY")
    if S["lit_sat"] != 1.0:
        hl = N.new("ShaderNodeHueSaturation"); hl.inputs["Saturation"].default_value = S["lit_sat"]
        L.new(litc, hl.inputs["Color"]); litc = hl.outputs[0]
    litc = _mix(N, L, litc, g.outputs[0], 1.0, "MULTIPLY")
    colr = _mix(N, L, shc, litc, ramp.outputs[0])
    # height falloff: things get a little darker toward the ground (top brighter, like the reference)
    if S["hmin"] < 1.0 and grad > 0:
        geo = N.new("ShaderNodeNewGeometry"); sz = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Position"], sz.inputs[0])
        hm = N.new("ShaderNodeMapRange"); hm.inputs["From Min"].default_value = S["hz0"]; hm.inputs["From Max"].default_value = S["hz1"]
        hm.inputs["To Min"].default_value = 1.0 - (1.0 - S["hmin"]) * grad; hm.inputs["To Max"].default_value = 1.0
        hm.interpolation_type = "SMOOTHSTEP"; L.new(sz.outputs["Z"], hm.inputs["Value"])
        hc = N.new("ShaderNodeCombineXYZ")
        for k in ("X", "Y", "Z"): L.new(hm.outputs[0], hc.inputs[k])
        colr = _mix(N, L, colr, hc.outputs[0], 1.0, "MULTIPLY")
    # ambient occlusion (EEVEE horizon scan): darken creases/contacts toward the shadow tint
    aos = (S["ao"] if ao is True else float(ao or 0.0))
    if aos > 0:
        aon = N.new("ShaderNodeAmbientOcclusion"); aon.inputs["Distance"].default_value = S["ao_dist"]; aon.samples = 8
        aof = _math(N, L, "SUBTRACT", 1.0, aon.outputs["AO"])
        aof = _math(N, L, "MULTIPLY", aof, aos, clamp=True)
        aoc = _mix(N, L, colr, tuple(x * 0.55 for x in shadow), 1.0, "MULTIPLY")
        colr = _mix(N, L, colr, aoc, aof)
    # toon gloss: glossy -> S2R -> thresholded band, added in the light colour
    if gloss > 0:
        gl = N.new("ShaderNodeBsdfAnisotropic") if False else N.new("ShaderNodeBsdfGlossy")
        gl.inputs["Roughness"].default_value = S["gloss_rough"]; gl.inputs["Color"].default_value = (1, 1, 1, 1)
        g2 = N.new("ShaderNodeShaderToRGB"); L.new(gl.outputs[0], g2.inputs[0])
        gb = N.new("ShaderNodeRGBToBW"); L.new(g2.outputs[0], gb.inputs[0])
        gn = _math(N, L, "DIVIDE", gb.outputs[0], max(0.01, KEY))
        gramp = N.new("ShaderNodeValToRGB"); grr = gramp.color_ramp; grr.interpolation = "EASE"
        grr.elements[0].position = S["gloss_th"]; grr.elements[1].position = S["gloss_th"] * 2.2
        L.new(gn, gramp.inputs[0])
        gf = _math(N, L, "MULTIPLY", gramp.outputs[0], float(gloss))
        colr = _mix(N, L, colr, tuple(gloss_col), gf, "SCREEN")
    em = N.new("ShaderNodeEmission"); L.new(colr, em.inputs["Color"]); em.inputs["Strength"].default_value = 1.0 + emit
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

def sky(top="#4f8ad8", horizon="#cfe0f2", ground="#9a8f86", strength=1.0, mid=None):
    sc = bpy.context.scene; w = bpy.data.worlds.new("sky"); sc.world = w; w.use_nodes = True
    N = w.node_tree.nodes; L = w.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputWorld"); bg = N.new("ShaderNodeBackground")
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp; cr.interpolation = "B_SPLINE" if mid else "EASE"
    cr.elements[0].position = 0.45; cr.elements[0].color = hexrgb(ground)
    cr.elements[1].position = 0.5; cr.elements[1].color = hexrgb(horizon)
    if mid:
        e = cr.elements.new(0.52); e.color = hexrgb(horizon)
        e = cr.elements.new(0.62); e.color = hexrgb(mid)
        e = cr.elements.new(0.80); e.color = hexrgb(top)
        e = cr.elements.new(1.0); e.color = hexrgb(top)
    else:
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
