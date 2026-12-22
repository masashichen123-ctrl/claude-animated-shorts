# Scene lighting and world (owner: LIGHT agent). Called once from demo.py after scene_setup.
import toon3d as T

def setup(sc, scale):
    T.sky(top="#3f7fd6", horizon="#cfe2f4", ground="#a59b94")
    sun = T.sun((0.55, 0.75, -0.62), energy=4.2, col="#fff0d6", angle=2.0)
    return {"sun": sun}
