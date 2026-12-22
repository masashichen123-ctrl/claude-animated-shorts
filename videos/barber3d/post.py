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
    world_px=4.4, world_col="#0b0a0c", crease=128,
    char_k=0.042,          # character outline = char_k * on-screen head width (ref ~4-5 %)
    char_min=4.0, char_max=14.0,
    char_col="#262022",
    shadow_off=(0.30, -0.40),  # 2D offset of the shadow-side char stroke, in units of the char stroke width
    # grade
    curve=[(0.0, 0.025), (0.1, 0.135), (0.25, 0.37), (0.5, 0.675), (0.75, 0.875), (0.9, 0.957), (1.0, 1.0)],
    lift=(1.05, 1.03, 1.0), gamma=(1.0, 1.02, 0.94), gain=(1.0, 1.0, 1.0),
    sat=1.55, vig=0.34, vig_size=(1.05, 0.92),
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
    a = st.alpha_modifiers.new("far", "DISTANCE_FROM_CAMERA"); a.range_min = 12.0; a.range_max = 60.0
    a.mapping = "LINEAR"; a.blend = "MULTIPLY"; a.invert = True; a.influence = 0.45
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
    sm.inputs[0].default_value = P["sat"]; L.new(bw.outputs[0], sm.inputs[6]); L.new(cb.outputs["Image"], sm.inputs[7])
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
        a = wst.alpha_modifiers["far"]; a.range_min = fd * 1.25; a.range_max = fd * 4.0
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
