# Ink lines from Cycles passes: python3 blender/ink.py <p%05d.exr> [--keep]
# Writes i%05d.png next to it (8-bit L: 255 = full ink, 128 = character ink marker in the G channel is not needed:
# R = world ink coverage, G = character ink coverage) and deletes the EXR unless --keep.
import sys, os, numpy as np, OpenEXR
from scipy import ndimage as nd
from PIL import Image

def load(p):
    f = OpenEXR.File(p); ch = {}
    for part in f.parts:
        for k, v in part.channels.items(): ch[k] = v.pixels
    z = ch['ViewLayer.Depth.Z'].astype(np.float32)
    n = np.stack([ch['ViewLayer.Normal.' + a].astype(np.float32) for a in 'XYZ'], -1)
    idx = np.rint(ch['ViewLayer.Object Index.X']).astype(np.int16)
    return z, n, idx

def ink(z, n, idx, cam=None, up=2):
    # passes come from a clean 1-sample, no-DOF render at 2x the frame size (INK_PCT=200): crisp contours after downscaling.
    # Older 1x passes are upsampled instead.
    if not (cam and z.shape[0] >= 1.5 * cam['h']):
        z = nd.zoom(z, up, order=1); n = nd.zoom(n, (up, up, 1), order=1); idx = nd.zoom(idx, up, order=0)
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-6
    sky = z > 2000
    zc = np.where(sky, 5000, z)
    # silhouettes: depth discontinuity relative to distance (second difference ignores slanted planes)
    e = np.zeros(z.shape, bool)
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        a = np.roll(zc, (dy, dx), (0, 1)); b = np.roll(zc, (-dy, -dx), (0, 1))
        d2 = np.abs(a + b - 2 * zc) / np.minimum(np.minimum(a, b), zc)
        d1 = (np.maximum(a, b) - zc) / zc  # only the near side of the jump gets the line
        e |= (d2 > 0.06) & (d1 > 0.05)
    # creases: normal change
    for dy, dx in ((0, 1), (1, 0)):
        nb = np.roll(n, (dy, dx), (0, 1))
        e |= ((n * nb).sum(-1) < 0.55) & ~sky & ~np.roll(sky, (dy, dx), (0, 1)) & (zc < 70)  # far faceted terrain: silhouettes only
    # character outline from object index
    ch = idx == 1
    ce = ch & ~nd.binary_erosion(ch, iterations=1)
    noink = idx == 2
    nz = nd.binary_dilation(noink, iterations=2 * up)
    e &= ~nz & ~sky
    ce &= ~nz  # a see-through no-ink object (ring) in front breaks the 1-sample index pass into noise
    e[:2] = e[-2:] = False; e[:, :2] = e[:, -2:] = False
    # drop specks: tiny isolated components read as noise, not lines
    lab, k = nd.label(e, np.ones((3, 3)))
    if k:
        sz = nd.sum(e, lab, np.arange(1, k + 1)); e &= np.concatenate([[False], sz >= 8 * up])[lab]
    # thicker near the camera (2 px within 5 m, 1 px beyond at 720 wide)
    near = e & (zc < 5)
    w = nd.binary_dilation(e, iterations=up - 1) | nd.binary_dilation(near, iterations=up)
    c = nd.binary_dilation(ce, iterations=up + 1)  # bold, even character outline (~3 px at 1080 wide)
    # lines follow the lens blur: fade with circle of confusion and with distance
    fade = np.clip(1.25 - zc / 60, 0.35, 1.0)
    if cam and cam.get('focus'):
        f_mm = cam['lens']; fd = cam['focus'] * 1000; zm = zc * 1000; A = f_mm / max(cam['fstop'], 0.5)
        coc = A * np.abs(zm - fd) / zm * f_mm / max(fd - f_mm, 1) * cam['h'] / cam['sensor']
        fade = fade * np.clip(1.15 - coc / 10.0, 0.3, 1.0)  # coc in render px: blurred lines go lighter, not away
    fade = nd.grey_erosion(fade, size=3 * up)  # the nearer (blurrier) side wins
    cfade = np.clip(fade * 1.6, 0.7, 1.0)  # characters keep a strong line even when slightly out of focus
    to8 = lambda m, k: (nd.gaussian_filter(m.astype(np.float32), 0.3 * up) * 1.3 * k * 255).clip(0, 255).astype(np.uint8)
    return to8(w, fade), to8(c, cfade)

if __name__ == '__main__':
    p = sys.argv[1]
    z, n, idx = load(p)
    cj = os.path.join(os.path.dirname(p), 'c' + os.path.basename(p)[1:-4] + '.json')
    import json
    w, c = ink(z, n, idx, json.load(open(cj)) if os.path.exists(cj) else None)
    out = os.path.join(os.path.dirname(p), 'i' + os.path.basename(p)[1:-4] + '.png')
    dz = (np.sqrt(np.clip(np.nan_to_num(z, nan=1e4, posinf=1e4), 0, 400) / 400) * 255 + 0.5).astype(np.uint8)  # depth for fog in compose
    if dz.shape != w.shape: dz = np.asarray(Image.fromarray(dz).resize((w.shape[1], w.shape[0]), Image.BILINEAR))
    Image.fromarray(np.stack([w, c, dz], -1)).save(out + '.tmp.png'); os.replace(out + '.tmp.png', out)
    if '--keep' not in sys.argv: os.remove(p)
