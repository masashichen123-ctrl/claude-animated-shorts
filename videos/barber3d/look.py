# Scene lighting and world (owner: LIGHT agent). Called once from demo.py after scene_setup.
import toon3d as T

KEY_ENERGY = 4.2

PRESETS = dict(
    day=dict(top="#1d64d8", mid="#4f97ec", hor="#bfe0fb", gnd="#a59b94", sun=(0.62, 0.70, -0.55), col="#fff0d6", tint=(1.02, 1.0, 0.95), k=1.0),
    golden=dict(top="#3f63b8", mid="#e79a6a", hor="#ffd79a", gnd="#a58a7c", sun=(0.72, 0.60, -0.40), col="#ffd9a0", tint=(1.10, 0.97, 0.80), k=1.0),
    interior=dict(top="#2a2430", mid="#3a3038", hor="#4a3c3c", gnd="#3a3038", sun=(0.52, 0.72, -0.62), col="#ffe6bf", tint=(1.06, 0.98, 0.86), k=1.0),
)

def setup(sc, scale, preset="day"):
    q = PRESETS[preset]
    T.KEY = KEY_ENERGY                      # toon() normalises its ramp input by this
    T.LIGHT_TINT = q["tint"]               # warm key on the lit side
    T.sky(top=q["top"], mid=q["mid"], horizon=q["hor"], ground=q["gnd"])
    sun = T.sun(q["sun"], energy=KEY_ENERGY * q["k"], col=q["col"], angle=2.0)
    try: sc.eevee.fast_gi_distance = 0.6
    except Exception: pass
    return {"sun": sun}
