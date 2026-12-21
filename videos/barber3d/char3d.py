# 3D toon characters built from scratch: bean head (pointed crown, fuller jaw, chin taper), bean torso,
# thin ink stick limbs with dot hands, face decal with swappable expressions. ~3.5 head-heights tall.
import bpy, bmesh, math, os
from mathutils import Vector, Euler, Matrix
from toon3d import toon, flat, decal_mat, mesh_obj, bm_sphere, link, coll, stick, hexrgb

W = 0.40                       # head width (m)
RX, RY, RZ = W / 2, W / 2 * 0.96, W / 2 * 0.93
HIP = 0.50                     # hip height; legs 1.4 HH
LIMB_R = 0.0115
FACES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces")

def _head_bm():
    bm = bm_sphere(1.0, 40, 24)
    for v in bm.verts:
        x, y, z = v.co
        nz = z
        # pointed crown (superellipse exponent <2 up top), fuller jaw, narrower chin (egg)
        if z > 0: z = math.copysign(abs(z) ** 0.9, z)
        k = 1 - 0.12 * max(0.0, -nz) ** 1.4          # chin taper
        k *= 1 + 0.04 * max(0.0, -nz) * (1 - abs(nz))   # jaw fullness
        v.co = Vector((x * RX * k, y * RY * k, z * RZ))
    return bm

def _bean_bm(rx, ry, rz, top_taper=0.16, bot_bulge=0.06):
    bm = bm_sphere(1.0, 32, 20)
    for v in bm.verts:
        x, y, z = v.co
        k = 1 - top_taper * max(0.0, z) + bot_bulge * max(0.0, -z) * (1 - abs(z))
        v.co = Vector((x * rx * k, y * ry * k, z * rz))
    return bm

def _decal_bm(scale=1.0):
    """front shell over the face (-Y side), planar-projected UVs covering x,z in [-RX, RX] x [-RZ, RZ]."""
    bm = bmesh.new(); n = 40; uvl = bm.loops.layers.uv.new()
    grid = {}
    for i in range(n + 1):
        for j in range(n + 1):
            u = -1 + 2 * i / n; w = -1 + 2 * j / n
            q = u * u + w * w
            if q > 0.93: continue
            x, z = u * RX * 0.985, w * RZ * 0.985
            y = -RY * math.sqrt(max(0.0, 1 - q * 0.985 ** 2)) - 0.0035
            grid[(i, j)] = (bm.verts.new((x, y, z)), (u + 1) / 2, (w + 1) / 2)
    for i in range(n):
        for j in range(n):
            ks = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if all(k in grid for k in ks):
                f = bm.faces.new([grid[k][0] for k in ks])
                for lp, k in zip(f.loops, ks): lp[uvl].uv = (grid[k][1], grid[k][2])
    return bm

class Char:
    def __init__(self, name, shirt="#d8463c", skin="#fbf3ec", hair="#3a2a24", hair_style="mop", hat=None, hat_col="#c8323a",
                 pants="#1e1a22", stripes=None, moustache=False, scale=1.0, apron=None, coll_name="chars"):
        self.name = name; self.scale = scale
        self.root = bpy.data.objects.new(name, None); link(self.root, "rigs")
        self.mats = {}
        skin_m = toon(f"skin_{name}", skin, shadow=(0.90, 0.86, 0.95), soft=0.10)
        shirt_m = toon(f"shirt_{name}", shirt, soft=0.08)
        hair_m = toon(f"hair_{name}", hair, soft=0.08)
        ink_m = flat("limb_ink", "#2a1a2a")
        # torso
        self.torso = mesh_obj(f"{name}_torso", _bean_bm(0.135, 0.11, 0.215), shirt_m, coll_name)
        self.torso.parent = self.root; self.torso_base = Vector((0, 0, HIP + 0.17))
        if apron:
            ap = mesh_obj(f"{name}_apron", _bean_bm(0.122, 0.112, 0.185, 0.1, 0.05), toon(f"apron_{name}", apron, soft=0.08), coll_name)
            ap.parent = self.torso; ap.location = (0, -0.008, -0.03); ap.scale = (1.0, 1.0, 1.0)
        if stripes:
            sm = toon(f"stripe_{name}", stripes, soft=0.08)
            for k in range(3):
                s = mesh_obj(f"{name}_str{k}", _bean_bm(0.138, 0.113, 0.03, 0, 0), sm, "noline")
                s.parent = self.torso; s.location = (0, 0, -0.12 + 0.1 * k)
        # neck pivot + head
        self.neck = bpy.data.objects.new(f"{name}_neck", None); link(self.neck, "rigs"); self.neck.parent = self.torso
        self.neck.location = (0, 0, 0.215)
        self.head = mesh_obj(f"{name}_head", _head_bm(), skin_m, coll_name); self.head.parent = self.neck; self.head.location = (0, 0, RZ * 0.95)
        self.face_m = decal_mat(f"face_{name}", os.path.join(FACES, "neutral_0_1.png"))
        self.face = mesh_obj(f"{name}_face", _decal_bm(), self.face_m, "noline"); self.face.parent = self.head
        self.face_img = self.face_m.node_tree.nodes["face"]; self.cur_face = None
        if hair_style == "mop":
            hb = bm_sphere(1.0, 32, 16)
            for v in hb.verts:
                x, y, z = v.co; v.co = Vector((x * RX * 1.06, y * RY * 1.07 + 0.012, z * RZ * 0.62 + RZ * 0.52))
            hh = mesh_obj(f"{name}_hair", hb, hair_m, coll_name); hh.parent = self.head
            # fringe tufts over the brow
            for k, xo in enumerate((-0.1, -0.03, 0.05, 0.11)):
                t = bm_sphere(1.0, 16, 10)
                for v in t.verts:
                    x, y, z = v.co; v.co = Vector((x * 0.05, y * 0.04, z * 0.05))
                to = mesh_obj(f"{name}_fr{k}", t, hair_m, coll_name); to.parent = self.head
                to.location = (xo, -RY * 0.78, RZ * 0.58 - 0.01 * (k % 2))
        if hat == "cap":
            hm = toon(f"hat_{name}", hat_col, soft=0.08)
            cb = bm_sphere(1.0, 32, 16)
            for v in cb.verts:
                x, y, z = v.co; z = max(z, -0.15); v.co = Vector((x * RX * 1.05, y * RY * 1.05, z * RZ * 0.55 + RZ * 0.6))
            c = mesh_obj(f"{name}_cap", cb, hm, coll_name); c.parent = self.head
            bb = bm_sphere(1.0, 24, 8)
            for v in bb.verts:
                x, y, z = v.co; v.co = Vector((x * 0.15, y * 0.1 - RY * 0.98, z * 0.012 + RZ * 0.55))
            b = mesh_obj(f"{name}_brim", bb, hm, coll_name); b.parent = self.head
        if moustache:
            mm = mesh_obj(f"{name}_mo", _bean_bm(0.075, 0.02, 0.022, 0, 0), toon(f"mo_{name}", hair, soft=0.08), coll_name)
            mm.parent = self.head; mm.location = (0, -RY * 0.93, -RZ * 0.28)
        # limbs: unit cylinders scaled per frame, hands/feet ink dots
        def unit(nm):
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=1, radius2=1, depth=1)
            o = mesh_obj(nm, bm, ink_m, "noline"); o.parent = self.root; return o
        self.seg = {k: unit(f"{name}_{k}") for k in ("uarmL", "farmL", "uarmR", "farmR", "thighL", "shinL", "thighR", "shinR")}
        self.hand = {}
        for s in "LR":
            h = mesh_obj(f"{name}_hand{s}", bm_sphere(0.034, 16, 10), ink_m, "noline"); h.parent = self.root; self.hand[s] = h
        self.foot = {}
        for s in "LR":
            fb = bm_sphere(1.0, 16, 10)
            for v in fb.verts:
                x, y, z = v.co; v.co = Vector((x * 0.045, y * 0.07 - 0.03, max(z, -0.4) * 0.03))
            f = mesh_obj(f"{name}_foot{s}", fb, ink_m, "noline"); f.parent = self.root; self.foot[s] = f
        self.root.scale = (scale,) * 3
        self.props = {}

    # ------------------------------------------------------------ posing
    def set_face(self, expr, blink=0, look=0):
        key = f"{expr}_{int(blink)}_{int(round(look)) + 1}.png"
        if key != self.cur_face:
            self.face_img.image = bpy.data.images.load(os.path.join(FACES, key), check_existing=True); self.cur_face = key

    @staticmethod
    def ik(a, t, l1, l2, pole):
        a, t, pole = Vector(a), Vector(t), Vector(pole)
        d = t - a; L = min(d.length, l1 + l2 - 1e-4); dn = d.normalized() if d.length > 1e-6 else Vector((0, 0, -1))
        t = a + dn * L
        ca = (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L); ca = max(-1, min(1, ca)); sa = math.sqrt(1 - ca * ca)
        side = (pole - a) - dn * (pole - a).dot(dn)
        side = side.normalized() if side.length > 1e-6 else Vector((0, -1, 0))
        e = a + dn * (l1 * ca) + side * (l1 * sa)
        return e, t

    def pose(self, x, y, yaw=0.0, z=0.0, bob=0.0, lean=0.0, head_yaw=0.0, head_tilt=0.0, head_nod=0.0,
             expr="neutral", blink=0, look=0, armL=None, armR=None, legs=None, squash=1.0):
        """arm targets: hand position in root-local metres (x right, -y front, z up). legs: (footL, footR) local or None."""
        self.root.location = (x, y, z); self.root.rotation_euler = (0, 0, yaw)
        tb = self.torso_base + Vector((0, 0, bob))
        self.torso.location = tb; self.torso.rotation_euler = (lean, 0, 0); self.torso.scale = (1 / math.sqrt(squash), 1 / math.sqrt(squash), squash)
        self.neck.rotation_euler = (head_nod, head_tilt, head_yaw)
        self.set_face(expr, blink, look)
        Mt = self.torso.matrix_basis
        def tl(p): return Mt @ Vector(p)
        for s, sx, tgt in (("L", 1, armL), ("R", -1, armR)):
            sh = tl((0.11 * sx, 0, 0.13))
            hand = Vector(tgt) if tgt is not None else tl((0.17 * sx, 0.0, -0.24)) + Vector((0, 0, 0))
            e, t = self.ik(sh, hand, 0.19, 0.19, sh + Vector((0.4 * sx, 0.25, -0.2)))
            stick(self.seg[f"uarm{s}"], sh, e, LIMB_R); stick(self.seg[f"farm{s}"], e, t, LIMB_R)
            self.hand[s].location = t
        fl = legs or ((0.075, 0, 0), (-0.075, 0, 0))
        for s, sx, ft in (("L", 1, fl[0]), ("R", -1, fl[1])):
            hip = tl((0.06 * sx, 0, -0.17))
            ft = Vector(ft); fpos = ft + Vector((0, 0, 0.028))
            k, t = self.ik(hip, fpos, 0.236, 0.236, hip + Vector((0, -0.6, -0.2)))
            stick(self.seg[f"thigh{s}"], hip, k, LIMB_R); stick(self.seg[f"shin{s}"], k, t, LIMB_R)
            self.foot[s].location = ft
        bpy.context.view_layer.update()

    def hand_world(self, s):
        return self.root.matrix_world @ self.hand[s].location
