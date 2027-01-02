# jumps.py: mean absolute difference between neighbouring preview frames; prints every local peak   python3 jumps.py [first last]
import glob, os, sys; import numpy as np; from PIL import Image; from multiprocessing import Pool
O = "/tmp/zprev/all"; P = {int(os.path.basename(p)[1:6]): p for p in glob.glob(O + "/*/f*.png")}
def load(f): return np.asarray(Image.open(P[f]).convert("RGB").resize((108, 192), Image.BOX), "f4")
if __name__ == "__main__":
    a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 1304); F = [f for f in range(a, b + 1) if f in P]; print("missing", [f for f in range(a, b + 1) if f not in P][:20])
    with Pool(4) as p: I = dict(zip(F, p.map(load, F, 16)))
    D = {f: float(np.abs(I[f] - I[f - 1]).mean()) for f in F if f - 1 in I}
    if 0 in I and 1304 in I: print("loop 1304 -> 0: %.1f" % np.abs(I[0] - I[1304]).mean())
    for f in D:
        n = [D[g] for g in range(f - 4, f + 5) if g in D and g != f]; m = float(np.median(n)) if n else 0
        if D[f] > 2.2 * m + 2.5: print(f"{f}: {D[f]:.1f} (around {m:.1f})")
