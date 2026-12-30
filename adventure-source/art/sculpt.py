"""A tiny sculptor: builds a figure from balls, limbs and flat pieces, then draws it as shaded pixel art.
A figure faces +z, y is up, one unit is one pixel, (0,0,0) is the ground under it."""
import numpy as np
from PIL import Image
SS = 3
def hexrgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
def mix(a, b, t): return a + (b - a) * t
def ramp(h, dark='#2a1f4a', lite='#ffe9b0', k=1.0):
    """Six tones, dark to light, with cool shadows and warm lights."""
    c, d, l = hexrgb(h), hexrgb(dark), hexrgb(lite)
    return [np.clip(x, 0, 255) for x in (mix(c * .34, d, .35 * k), mix(c * .56, d, .22 * k), c * .78, c * 1.0, mix(c * 1.1, l, .22 * k), mix(c * 1.12, l, .5 * k))]
def glow(h, h2='#ffffff'):
    c, l = hexrgb(h), hexrgb(h2); return [mix(c, l, t) for t in (-.12, .06, .25, .45, .7, .9)]
def ry(a): c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rx(a): c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def rz(a): c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
L = np.array([-.55, .74, .52]); L = L / np.linalg.norm(L)
class Fig:
    def __init__(s): s.p = []; s.marks = []
    def ball(s, c, r, m, rot=None, paint=None, bias=0):
        r = np.array([r] * 3 if np.isscalar(r) else r, float)
        s.p.append(('b', np.array(c, float), (np.eye(3) if rot is None else rot) @ np.diag(r), m, paint, bias)); return s
    def limb(s, pts, rad, m, paint=None, bias=0, n=None, flat=None):
        """A smooth tube through points. rad: one radius per point."""
        pts = np.array(pts, float); rad = np.broadcast_to(np.array(rad, float), (len(pts),)).copy()
        k = len(pts); seg = np.linalg.norm(np.diff(pts, axis=0), axis=1).sum(); n = n or max(4, int(seg / max(.3, .17 * max(rad.min(), .8))) + 2)
        P = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
        for u in np.linspace(0, k - 1, n):
            i = min(int(u), k - 2); t = u - i; a, b, c, d = P[i], P[i + 1], P[i + 2], P[i + 3]
            q = .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
            r = max(.18, mix(rad[i], rad[i + 1], t)); s.ball(q, (r, r, r) if flat is None else (r * flat[0], r * flat[1], r * flat[2]), m, paint=paint, bias=bias)
        return s
    def tri(s, a, b, c, m, bias=0, th=0): s.p.append(('t', np.array([a, b, c], float), None, m, None, bias)); return s
    def fan(s, pts, m, bias=0):
        for i in range(1, len(pts) - 1): s.tri(pts[0], pts[i], pts[i + 1], m, bias)
        return s
    def mark(s, pos, face, rows, pal, slack=2.5):
        """A few hand-placed pixels (an eye, a mouth) at a point, seen only from the side it faces."""
        s.marks.append((np.array(pos, float), np.array(face, float) / np.linalg.norm(face), rows, pal, slack)); return s
def render(fig, mats, w, h, yaw=0, pitch=18, foot=5, outline=True, ink='#1c1430', shift=(0, 0), squash=1, flat_shadow=True, scale=1.0, lean=0):
    W, H = w * SS, h * SS; names = list(mats); idx = {n: i for i, n in enumerate(names)}
    V = rx(np.radians(pitch)) @ ry(np.radians(yaw)) @ rz(np.radians(lean)); S = np.diag([scale * (2 - squash), scale * squash, scale * (2 - squash)])
    zb = np.full((H, W), -1e9); mat = np.full((H, W), -1); val = np.zeros((H, W)); ox, oy = W / 2 + shift[0] * SS, H - foot * SS - shift[1] * SS
    def put(y0, y1, x0, x1, z, N, ok, m, paint, bias):
        sub = zb[y0:y1, x0:x1]; ok &= z > sub
        if not ok.any(): return
        sub[ok] = z[ok]; mi = np.full(z.shape, idx[m] if isinstance(m, str) else 0)
        if paint is not None:
            yy, xx = np.mgrid[y0:y1, x0:x1]; P = np.stack([(xx + .5 - ox) / SS, (oy - yy - .5) / SS, z], -1) @ V; Nm = N @ V  # back to the figure's own space
            for name, cond in paint(P / scale, Nm): mi = np.where(cond, idx[name], mi)
        mat[y0:y1, x0:x1][ok] = mi[ok]; v = N @ L * .5 + .5 + bias; val[y0:y1, x0:x1][ok] = v[ok]
    for kind, a, M, m, paint, bias in fig.p:
        if kind == 'b':
            c = V @ S @ a; M2 = V @ S @ M; ext = np.sqrt((M2 ** 2).sum(1)); cx, cy = ox + c[0] * SS, oy - c[1] * SS
            x0, x1, y0, y1 = max(0, int(cx - ext[0] * SS) - 1), min(W, int(cx + ext[0] * SS) + 2), max(0, int(cy - ext[1] * SS) - 1), min(H, int(cy + ext[1] * SS) + 2)
            if x0 >= x1 or y0 >= y1: continue
            yy, xx = np.mgrid[y0:y1, x0:x1]; K = np.linalg.inv(M2); D = np.stack([(xx + .5 - cx) / SS, (cy - yy - .5) / SS], -1); A = D @ K[:, :2].T; b = K[:, 2]
            bb = b @ b; ab = A @ b; disc = ab * ab - bb * ((A * A).sum(-1) - 1); ok = disc > 0
            if not ok.any(): continue
            dz = (-ab + np.sqrt(np.maximum(disc, 0))) / bb; N = (A + dz[..., None] * b) @ K; N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9
            put(y0, y1, x0, x1, c[2] + dz, N, ok, m, paint, bias)
        else:
            q = a @ S.T @ V.T; X, Y = ox + q[:, 0] * SS, oy - q[:, 1] * SS; x0, x1, y0, y1 = max(0, int(X.min()) - 1), min(W, int(X.max()) + 2), max(0, int(Y.min()) - 1), min(H, int(Y.max()) + 2)
            if x0 >= x1 or y0 >= y1: continue
            det = (Y[1] - Y[2]) * (X[0] - X[2]) + (X[2] - X[1]) * (Y[0] - Y[2])
            if abs(det) < 1e-6: continue
            yy, xx = np.mgrid[y0:y1, x0:x1]; px, py = xx + .5, yy + .5
            u = ((Y[1] - Y[2]) * (px - X[2]) + (X[2] - X[1]) * (py - Y[2])) / det; v = ((Y[2] - Y[0]) * (px - X[2]) + (X[0] - X[2]) * (py - Y[2])) / det; t = 1 - u - v
            ok = (u >= -.02) & (v >= -.02) & (t >= -.02); n = np.cross(q[1] - q[0], q[2] - q[0]); n = n / (np.linalg.norm(n) + 1e-9); n = n if n[2] > 0 else -n
            put(y0, y1, x0, x1, u * q[0, 2] + v * q[1, 2] + t * q[2, 2], np.broadcast_to(n, u.shape + (3,)), ok, m, paint, bias)
    # shade in six tones; lower parts get a little darker
    tone = np.clip(np.digitize(val, [.24, .42, .62, .82, .95]), 0, 5); code = np.where(mat < 0, -1, mat * 8 + tone)
    C = code.reshape(h, SS, w, SS).transpose(0, 2, 1, 3).reshape(h, w, SS * SS); Z = zb.reshape(h, SS, w, SS).transpose(0, 2, 1, 3).reshape(h, w, SS * SS)
    cnt = (C[..., :, None] == C[..., None, :]).sum(-1) + np.where(C < 0, 0, 0); on = (C >= 0).sum(-1) >= 4; cnt = np.where(C < 0, -1, cnt); best = np.take_along_axis(C, cnt.argmax(-1)[..., None], -1)[..., 0]
    depth = np.where(on, np.where(C >= 0, Z, -1e9).max(-1), -1e9); best = np.where(on, best, -1)
    # lone pixels join their neighbours
    pad = np.pad(best, 1, constant_values=-1); nb = np.stack([pad[:-2, 1:-1], pad[2:, 1:-1], pad[1:-1, :-2], pad[1:-1, 2:]], -1)
    lone = on & (nb != best[..., None]).all(-1); same = np.where(nb // 8 == (best // 8)[..., None], nb, -1); best = np.where(lone & (same.max(-1) >= 0), same.max(-1), best)
    out = np.zeros((h, w, 4), np.uint8); R = np.array([mats[n][0] if isinstance(mats[n], tuple) else mats[n] for n in names]); lit = np.array([isinstance(mats[n], tuple) for n in names])
    m, t = np.maximum(best, 0) // 8, np.maximum(best, 0) % 8
    if outline:  # a darker line where one part passes in front of another
        dp = np.pad(depth, 1, mode='edge'); front = np.stack([dp[:-2, 1:-1], dp[2:, 1:-1], dp[1:-1, :-2], dp[1:-1, 2:]], -1).max(-1); fold = on & (front - depth > 2.6 * scale) ; t = np.where(fold, np.maximum(t - 2, 0), t)
    out[..., :3] = R[m, t]; out[..., 3] = np.where(on, np.where(lit[m], 250, 255), 0)
    for pos, face, rows, pal, slack in fig.marks:
        c = V @ S @ pos; f = V @ face
        if f[2] < .12: continue
        X, Y = int(np.floor(w / 2 + shift[0] + c[0])), int(np.floor(h - foot - shift[1] - c[1])); rw = max(len(r) for r in rows)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                y, x = Y + j - len(rows) // 2, X + i - rw // 2
                if ch in pal and 0 <= y < h and 0 <= x < w and on[y, x] and depth[y, x] < c[2] + slack:
                    col, em = (pal[ch][1:], 1) if pal[ch][0] == '*' else (pal[ch], 0); out[y, x, :3] = hexrgb(col); out[y, x, 3] = 250 if em else 255
    if outline:
        a = out[..., 3] > 0; p = np.pad(a, 1); q = np.pad(out[..., :3].astype(float), ((1, 1), (1, 1), (0, 0))); near = np.zeros((h, w, 3)); k = np.zeros((h, w)); I = hexrgb(ink)
        for sl in ((slice(0, -2), slice(1, -1)), (slice(2, None), slice(1, -1)), (slice(1, -1), slice(0, -2)), (slice(1, -1), slice(2, None))): near += q[sl] * p[sl][..., None]; k += p[sl]
        e = ~a & (k > 0); col = np.clip(mix(near / np.maximum(k, 1)[..., None] * .3, I, .55), 0, 255); out[e, :3] = col[e]; out[e, 3] = 255
    return Image.fromarray(out)
