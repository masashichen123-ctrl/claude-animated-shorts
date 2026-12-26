# Ink lines, colour management and compositor (owner: POST agent).
# setup() is called once from demo.py after the whole set is built, before rendering.
#
# Order in Blender 5.3: EEVEE render (incl. camera DOF) -> Freestyle strokes -> compositor.
# With freestyle_settings.as_render_pass = True the strokes are NOT baked into the combined image; they arrive
# as a separate "Freestyle" RGBA pass. We grade the combined image first and alpha-over the ink AFTER the grade,
# so the black lift / curve / vignette never wash the lines out.
import bpy, math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import toon3d as T

P = dict(
    # ink (px at 1080x1920, multiplied by scale)
    world_px=4.4, world_col="#0b0a0c", far_col="#3e3848", crease=128,
    char_k=0.042,          # character outline = char_k * on-screen head width (ref ~4-5 %)
    char_min=4.0, char_max=14.0,
    char_col="#262022",
    shadow_off=(0.30, -0.40),  # 2D offset of the shadow-side char stroke, in units of the char stroke width
    # grade
    curve=[(0.0, 0.012), (0.1, 0.095), (0.25, 0.32), (0.5, 0.68), (0.75, 0.89), (0.9, 0.962), (1.0, 1.0)],
    lift=(1.0, 1.0, 1.04), gamma=(1.0, 1.0, 0.97), gain=(1.0, 1.0, 1.0),
    sat=1.07, vig=0.20, vig_size=(1.05, 0.92),
    # vibrance: saturation gain as a function of HSV S (x, gain): near-whites untouched (heads stay clean white),
    # pastels / mid chroma enriched, already-rich colours held back so nothing clips to neon
    vib=[(0.0, 1.0), (0.07, 1.0), (0.16, 1.55), (0.26, 1.78), (0.40, 1.55), (0.55, 1.25), (0.70, 1.0), (0.85, 0.92), (1.0, 0.86)], vib_lo=0.8, vib_hi=2.0,
    bloom=0.12, bloom_thr=0.92,
)

def _ls(fs, name, col, px, coll, negate=False):
    ls = fs.linesets.new(name)
    ls.select_by_visibility = True; ls.visibility = "VISIBLE"
    ls.select_by_edge_types = True; ls.select_by_collection = True
    ls.collection = T.coll(coll); ls.collection_negation = "EXCLUSIVE" if negate else "INCLUSIVE"
    for k in ("select_silhouette", "select_border", "select_crease", "select_external_contour"):
        setattr(ls, k, True)
    st = ls.linestyle; st.color = T.hexrgb(col)[:3]; st.thickness = px; st.thickness_position = "CENTER"
    st.caps = "ROUND"; st.chaining = "PLAIN"; st.use_same_object = True
    return ls

def _ink(sc, scale):
    sc.render.use_freestyle = True; sc.render.line_thickness_mode = "ABSOLUTE"; sc.render.line_thickness = 1.0
    vl = bpy.context.view_layer; fs = vl.freestyle_settings
    fs.crease_angle = math.radians(P["crease"]); fs.use_smoothness = True; fs.as_render_pass = True
    for ls in list(fs.linesets): fs.linesets.remove(ls)
    w = _ls(fs, "world", P["world_col"], P["world_px"] * scale, "world")
    st = w.linestyle
    fs.use_material_boundaries = True; w.select_material_boundary = True
    # far lines thinner + lighter (the DOF blurs the background, Freestyle strokes are drawn unblurred)
    m = st.thickness_modifiers.new("far", "DISTANCE_FROM_CAMERA"); m.range_min = 7.0; m.range_max = 40.0
    m.mapping = "LINEAR"; m.value_min = 1.0; m.value_max = 0.5; m.blend = "MULTIPLY"
    # far lines fade to a soft dark violet-grey via COLOUR (not alpha: semi-transparent strokes render dithered/grainy)
    a = st.color_modifiers.new("far", "DISTANCE_FROM_CAMERA"); a.range_min = 12.0; a.range_max = 60.0
    a.blend = "MIX"; a.influence = 1.0
    e0, e1 = a.color_ramp.elements; e0.color = (*T.hexrgb(P["world_col"])[:3], 1); e1.color = (*T.hexrgb(P["far_col"])[:3], 1)
    # one pair of linesets per character (own sub-collection), so each outline follows its own head size
    import os
    chars = {}
    for o in T.coll("chars").objects:
        chars.setdefault(o.name.split("_")[0], []).append(o)
    pairs = {}
    for nm, objs in chars.items():
        cc = T.coll("ink_" + nm)
        for o in objs:
            if cc not in o.users_collection: cc.objects.link(o)
        c = _ls(fs, "ch_" + nm, P["char_col"], 5.0 * scale, "ink_" + nm)
        c.select_crease = False; c.select_border = False
        sh = _ls(fs, "chsh_" + nm, P["char_col"], 5.0 * scale, "ink_" + nm)
        sh.select_crease = False; sh.select_border = False
        sh.linestyle.geometry_modifiers.new("off", "2D_OFFSET")
        if os.environ.get("POST_DBG"): sh.linestyle.color = (1, 0, 0)
        pairs[nm] = (c, sh)
    return pairs

def _head_px(sc, name, scale):
    """on-screen width of <name>_head in 1080-px units (None if off screen)"""
    o = bpy.data.objects.get(name + "_head")
    if o is None: return None
    cam = sc.camera; W = sc.render.resolution_x
    cs = [world_to_camera_view(sc, cam, o.matrix_world @ Vector(v)) for v in o.bound_box]
    if min(p.z for p in cs) <= 0: return None
    xs = [p.x for p in cs]
    return (max(xs) - min(xs)) * W / scale

def _char_px(sc, name, scale):
    w = _head_px(sc, name, scale) or 150.0
    return min(P["char_max"], max(P["char_min"], P["char_k"] * w)) * scale

def _comp(sc, scale):
    ng = bpy.data.node_groups.new("post", "CompositorNodeTree"); sc.compositing_node_group = ng
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    N = ng.nodes; L = ng.links
    rl = N.new("CompositorNodeRLayers"); out = N.new("NodeGroupOutput")
    # gentle bloom on emissive / near-white areas (scene linear)
    gl = N.new("CompositorNodeGlare"); gl.inputs["Type"].default_value = "Bloom"
    gl.inputs["Threshold"].default_value = P["bloom_thr"]; gl.inputs["Strength"].default_value = P["bloom"]
    gl.inputs["Size"].default_value = 0.5
    L.new(rl.outputs["Image"], gl.inputs["Image"])
    cv = N.new("CompositorNodeCurveRGB"); c = cv.mapping.curves[3]
    while len(c.points) < len(P["curve"]): c.points.new(0.5, 0.5)
    for p, (x, y) in zip(c.points, P["curve"]): p.location = (x, y)
    cv.mapping.update()
    # grade in display-encoded space (~sRGB) so the curve matches the measured Y' targets
    enc = N.new("ShaderNodeGamma"); enc.inputs["Gamma"].default_value = 1 / 2.2
    L.new(gl.outputs["Image"], enc.inputs["Color"]); L.new(enc.outputs["Color"], cv.inputs["Image"])
    # luma-preserving saturation: out = Y + sat * (c - Y)   (HSV saturation darkens pastels)
    cb = N.new("CompositorNodeColorBalance")   # warm lifted blacks (ref black point ~ (35,19,20))
    cb.inputs["Color Lift"].default_value = (*P["lift"], 1.0); cb.inputs["Color Gamma"].default_value = (*P["gamma"], 1.0)
    cb.inputs["Color Gain"].default_value = (*P["gain"], 1.0)
    L.new(cv.outputs["Image"], cb.inputs["Image"])
    bw = N.new("CompositorNodeRGBToBW"); L.new(cb.outputs["Image"], bw.inputs[0])
    sm = N.new("ShaderNodeMix"); sm.data_type = "RGBA"; sm.blend_type = "MIX"; sm.clamp_factor = False
    sep = N.new("CompositorNodeSeparateColor"); sep.mode = "HSV"; L.new(cb.outputs["Image"], sep.inputs[0])
    fc = N.new("ShaderNodeFloatCurve"); c = fc.mapping.curves[0]; lo, hi = P["vib_lo"], P["vib_hi"]
    while len(c.points) < len(P["vib"]): c.points.new(0.5, 0.5)
    for pt, (x, y) in zip(c.points, P["vib"]): pt.location = (x, (y - lo) / (hi - lo))
    fc.mapping.update(); L.new(sep.outputs[1], fc.inputs["Value"])
    vr = N.new("ShaderNodeMapRange")
    vr.inputs["To Min"].default_value = lo * P["sat"]; vr.inputs["To Max"].default_value = hi * P["sat"]
    L.new(fc.outputs[0], vr.inputs["Value"]); L.new(vr.outputs[0], sm.inputs[0])
    L.new(bw.outputs[0], sm.inputs[6]); L.new(cb.outputs["Image"], sm.inputs[7])
    last = sm.outputs[2]
    if P["vig"] > 0:
        em = N.new("CompositorNodeEllipseMask"); em.inputs["Size"].default_value = P["vig_size"]
        bl = N.new("CompositorNodeBlur"); bl.inputs["Size"].default_value = (int(260 * scale), int(400 * scale))
        L.new(em.outputs["Mask"], bl.inputs["Image"])
        mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 1.0 - P["vig"]; mr.inputs["To Max"].default_value = 1.0
        L.new(bl.outputs["Image"], mr.inputs["Value"])
        mul = N.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs[0].default_value = 1.0
        L.new(last, mul.inputs[6]); L.new(mr.outputs[0], mul.inputs[7]); last = mul.outputs[2]
    dec = N.new("ShaderNodeGamma"); dec.inputs["Gamma"].default_value = 2.2
    L.new(last, dec.inputs["Color"]); last = dec.outputs["Color"]
    ao = N.new("CompositorNodeAlphaOver")
    L.new(last, ao.inputs["Background"]); L.new(rl.outputs["Freestyle"], ao.inputs["Foreground"])
    L.new(ao.outputs[0], out.inputs[0])
    import os
    raw = os.environ.get("POST_RAW")   # debug: also dump the ungraded image (EXR) + ink pass (RGBA PNG)
    if raw:
        for nm, sock, fmt in (("raw", rl.outputs["Image"], "OPEN_EXR"), ("ink", rl.outputs["Freestyle"], "PNG")):
            fo = N.new("CompositorNodeOutputFile"); fo.directory = raw; fo.file_name = nm + "_"; fo.label = nm
            
            try: fo.format.media_type = "IMAGE"
            except Exception as e: print("mt", e)
            fo.format.file_format = fmt; fo.format.color_mode = "RGBA"
            if fmt == "OPEN_EXR": fo.format.color_depth = "16"
            it = fo.file_output_items.new("RGBA", "Image"); L.new(sock, fo.inputs[0])
    return ng

def setup(sc, scale):
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
    pairs = _ink(sc, scale)
    _comp(sc, scale)
    wst = bpy.context.view_layer.freestyle_settings.linesets["world"].linestyle
    def pre(scene, *a):
        # world lines behind the focus plane get thinner/lighter, like the reference's DOF-blurred background ink
        cd = scene.camera.data; fd = cd.dof.focus_distance if cd.dof.use_dof else 6.0
        m = wst.thickness_modifiers["far"]; m.range_min = fd * 1.25; m.range_max = fd * 4.0
        a = wst.color_modifiers["far"]; a.range_min = fd * 1.25; a.range_max = fd * 4.0
        heads = [p for p in (_head_px(scene, nm, scale) for nm in pairs) if p]
        prop_px = min(P["char_max"], max(P["char_min"], P["char_k"] * max(heads or [150.0]))) * scale * 0.6
        for nm, (c, sh) in pairs.items():
            px = _char_px(scene, nm, scale) if bpy.data.objects.get(nm + "_head") else prop_px
            c.linestyle.thickness = px; sh.linestyle.thickness = px * 0.9
            off = sh.linestyle.geometry_modifiers["off"]; off.x = P["shadow_off"][0] * px; off.y = P["shadow_off"][1] * px
            print("char ink px", nm, round(px, 2), flush=True)
        ng = scene.compositing_node_group
        for n in ng.nodes:
            if n.bl_idname == "CompositorNodeOutputFile": n.file_name = f"{n.label}{scene.frame_current:04d}_"
    bpy.app.handlers.render_pre.append(pre)

def fast_ink(sc):
    """same picture, faster ink (opt in with FASTINK=1): characters rely on their hull outline alone
    (their Freestyle strokes are hidden under it anyway). The hulls must stay in the line pass: they hide the lines of things behind;
    without them little stubs poke over every outline. Call after setup(), once all objects exist.
    No view culling here: with it Freestyle misjudges which lines are hidden, and they blink from frame to frame."""
    true_lines(sc)
    fs = bpy.context.view_layer.freestyle_settings; fs.use_culling = False
    for ls in fs.linesets:
        if ls.name.startswith(("ch_", "chsh_")): ls.show_render = False

def true_lines(sc, eps=.012, step=5.):
    """Decide by ray casting which world lines are seen; Freestyle's own answer flips from frame to frame on big or touching shapes.
    Lines Freestyle shows go when the ray to them and four rays right beside them (1.6 px) all meet something solid clearly nearer.
    Lines Freestyle hides come back only where they are a real edge in plain sight: nothing before them, and open depth right beside them."""
    import os, parameter_editor as PE
    from freestyle.types import StrokeShader
    from mathutils import Vector as V3
    for ls in bpy.context.view_layer.freestyle_settings.linesets:
        if ls.name.startswith("world"): ls.select_by_visibility = False
    kind = {}                                                                            # 0 solid, 1 outline shell, 2 glass and light beams, 3 not rendered
    def kd(o):
        k = o.name
        if k not in kind:
            m = o.data.materials[0] if getattr(o.data, "materials", None) and len(o.data.materials) else None
            kind[k] = 3 if o.hide_render else 2 if m is None or m.surface_render_method == "BLENDED" else 1 if m.name == "char_outline" else 0
        return kind[k]
    class True_(StrokeShader):
        def __init__(s, scene):
            StrokeShader.__init__(s); s.sc = scene; s.dg = bpy.context.evaluated_depsgraph_get(); c = scene.camera.evaluated_get(s.dg); s.m = c.matrix_world.copy(); s.o = s.m.translation.copy()
            s.px = 1.6 * 2 * math.tan(c.data.angle / 2) / max(scene.render.resolution_x, scene.render.resolution_y); s.n = s.t = s.r = s.h = 0; s.x = None; s.why = {}; s.last = ""
        def first(s, p, far, skip):
            """depth of the first hit on the ray through p, relative to p, looking up to far behind it; None when nothing is met"""
            u = p - s.o; L = u.length; u /= L; a = s.o; done = 0.
            for _ in range(24):
                h, loc, nor, i, ob, mw = s.sc.ray_cast(s.dg, a, u, distance=max(L + far - done, 1e-4))
                if not h: return None
                if kd(ob) < skip: s.last = ob.name; return (loc - s.o).length - L
                a = loc + u * 1e-4; done = (a - s.o).length
                if done >= L + far: return None
            return None
        def test(s, v):
            q = v.point_3d; r = -q.z * s.px; L = q.length; e = max(eps, .004 * L)
            try: seen = v.fedge.viewedge.qi == 0
            except Exception as x: seen = None; s.x = x
            R = [s.m @ V3((q.x + dx * r, q.y + dy * r, q.z)) for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7))]
            if seen: return not any(d is None or d > -e for d in (s.first(p, -e, 1) for p in R[:5])), seen
            g = max(.03, .005 * L); D = []; s.h += 1                                      # own surface on one side, open depth on the other, nothing before either
            for p in R[1:]:
                d = s.first(p, g, 2)
                if d is not None and d < -g: s.why[s.last] = s.why.get(s.last, 0) + 1; return True, seen
                D.append(d is None)
            ok = any(D) and not all(D); s.r += ok; return not ok, seen
        def shade(s, stroke):
            stroke.resample(step); vs = [v for v in stroke]; n = len(vs); bad = [None] * n; s.t += n
            for i in list(range(0, n, 4)) + [n - 1]: bad[i] = s.test(vs[i])               # every 20 px, and all points where the answer changes
            for i in range(0, n, 4):
                j = min(i + 4, n - 1)
                for k in range(i + 1, j): bad[k] = bad[i] if bad[i] == bad[j] else s.test(vs[k])
            for i, v in enumerate(vs):                                                   # lone verdicts follow their neighbours
                w = [b[0] for b in bad[max(0, i - 2):i + 3]]
                if sum(w) * 2 > len(w): v.attribute.alpha = 0.; v.attribute.thickness = (0., 0.); s.n += bool(bad[i][1])
    keep = []
    def add(scene, layer, lineset): h = True_(scene); keep[:] = keep[-3:] + [h]; return [h]
    PE.callbacks_modifiers_post.append(add); PE.callbacks_lineset_post.append(lambda *a: print("line points", keep[-1].t, "hidden", keep[-1].n, "brought back", keep[-1].r, "of", keep[-1].h, keep[-1].x or "", sorted(keep[-1].why.items(), key=lambda q: -q[1])[:6] if os.environ.get("INKWHY") else "", flush=True) if keep else None)
