import os; os.environ["BLIGHT"] = "day"
from fkit import *; from fkit import _em, _hull, _cyl
gr = wbx("gr", 20, 14, .1, (0, 2, -.05), ttex("gra", tex("fb_grass", (768, 768), grass)), 1.6)
A_ = [parkkid(), baker(), eater(), worker(), student(0), student(1), professor(), fred(), beachgoer(0), beachgoer(2), alien(0), alien(1), boss1(), boss2()]
for i, a in enumerate(A_): a.at(-1.8 + .6 * (i % 7), 0 if i < 7 else -1.2, 12)
D_ = [Disc("d0", "tin"), Disc("d1", "red"), Disc("d2", "pluto"), Disc("d3", "tin", pie="cream"), Disc("d4", "tin", pie="cherry"), Disc("d5", "tin", pie="apple"), Disc("d6", "red", pie="cream"), Disc("d7", "tin")]
W_ = [wedge(f"w{i}", D_[7].root, i) for i in range(5)]
tree("t1", -1.9, 1.7, 1., 1); bush("b1", 1.4, 1.3, 1., 2, "#ff7fa8"); flower("fl", 1.9, .5, "#ff5f8a"); cloud("c", .3, 4, 4.2, 1.1); DG = Dog("dog", 1.15); DG.pose(0, .3, 1., 0, 20)
finish_uv()
def anim(f):
    E_ = ["dl_joy", "smile", "bs_want", "ip_sly", "grin", "dl_joy", "pt_scream", "smile", "ck_awe", "dl_joy", "gr_awe", "ck_awe", "smug", "bs_huh"]
    for i, a in enumerate(A_): a.pose(f, E_[i]); (worn(a.hat, a) if hasattr(a, "hat") else None)
    for i, d in enumerate(D_): d.put((-1.55 + .62 * (i % 6), -.9, 1.95 + .55 * (i // 6)), (0, -1, .5) if i > 2 else (0, .6, -1) if i else (0, -.7, 1), .4)
    T.aim(cam, V((0, -6.4, 1.9)), V((0, 0, 1.25)), roll=0, lens=LENS(40), focus=6, fstop=20)
if __name__ == "__main__": run2(anim)
