# The graveyard by moonlight: far parts (moon, hills, church, trees, fence, mist) that the three grave scenes share. Import after setting BLIGHT = "grave".
from cgkit import *; from cgkit import _em, _hull, _cyl, _add, _tor
sc.view_settings.exposure = .04
def far(cx=0., mx=1.2, mz=8.8, mr=2.9, chx=-3.4, seed=1, my=34):
    """background round x = cx; the moon stands at (cx + mx, my, mz)"""
    M = moon("moon", (cx + mx, my, mz), mr); starsky("stars", 90, cx - 26, cx + 26, 6.5, 30, my + 6, .055, seed)
    hill3("h2", 21, 2.9, cx - 34, cx + 34, "#3f4cae", 1.1 + seed, 7., ol=.05); hill3("h1", 13.5, 1.7, cx - 26, cx + 26, "#33589c", 3.0 + seed, 5., ol=.04); hill3("h0", 9.2, .85, cx - 20, cx + 20, "#2f6590", .4 + seed, 3.6, ol=.03)
    church("ch", cx + chx, 15.5, 1.12).location.z = 1.35; bpy.data.objects["chg"].location.z += 1.35
    return M
def mists(cx=0., n=5, y0=2.2):
    L = [];
    for i in range(n): L.append((mist(f"mi{i}", 0, 0, 0, 2.6 + .5 * (i % 3), .42 + .08 * (i % 2), .30), cx - 4.6 + 2.4 * i, y0 + 1.7 * (i % 3), .24 + .10 * (i % 2), i))
    return L
def drift(L, f): [setattr(o, "location", (x + .35 * math.sin(f * .012 + i * 1.7), y, z)) for o, x, y, z, i in L]
