# Ink lines, colour management and compositor (owner: POST agent).
# setup() is called once from demo.py after the whole set is built, before rendering.
import toon3d as T

def setup(sc, scale):
    T.ink(world_px=2.6 * scale, char_px=4.4 * scale)
