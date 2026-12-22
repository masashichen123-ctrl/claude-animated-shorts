# Scene lighting and world (owner: LIGHT agent). Called once from demo.py after scene_setup.
import toon3d as T

KEY_ENERGY = 4.2

def setup(sc, scale):
    T.KEY = KEY_ENERGY                      # toon() normalises its ramp input by this
    T.LIGHT_TINT = (1.03, 0.99, 0.93)       # warm key on the lit side
    T.sky(top="#1d64d8", mid="#4f97ec", horizon="#bfe0fb", ground="#a59b94")
    sun = T.sun((0.62, 0.70, -0.55), energy=KEY_ENERGY, col="#fff0d6", angle=2.0)
    try:
        ee = sc.eevee
        ee.fast_gi_distance = 0.6
    except Exception: pass
    return {"sun": sun}
