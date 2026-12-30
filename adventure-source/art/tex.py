"""Painted pixel textures. Tiles are 128 x 128 and repeat; 32 pixels make one step in the world."""
import sys, numpy as np
from PIL import Image
N = 128
R = np.random.default_rng(7)
def hx(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
def noise(s, seed=0, n=N, m=None):
    m = m or n; r = np.random.default_rng(seed); f = np.fft.fft2(r.normal(size=(n, m))); y = np.fft.fftfreq(n)[:, None]; x = np.fft.fftfreq(m)[None]
    a = np.real(np.fft.ifft2(f * np.exp(-(x * x + y * y) * s * s * 20))); return (a - a.mean()) / a.std()
def fbm(s, seed=0, n=N, m=None): return (noise(s, seed, n, m) + .5 * noise(s / 2, seed + 1, n, m) + .25 * noise(s / 4, seed + 2, n, m)) / 1.2
def pal(v, cols):
    """v (0..1) picks a tone from a list of colours, in flat steps."""
    c = np.array([hx(x) for x in cols]); return c[np.clip((v * len(c)).astype(int), 0, len(c) - 1)]
def voro(pts, n=N, sx=1, sy=1, warp=None):
    y, x = np.mgrid[:n, :n].astype(float)
    if warp is not None: x = x + warp[0]; y = y + warp[1]
    D = []
    for p in pts: dx = (x - p[0] + n / 2) % n - n / 2; dy = (y - p[1] + n / 2) % n - n / 2; D.append(np.hypot(dx * sx, dy * sy))
    D = np.array(D); o = np.argsort(D, 0); i = o[0]; d1 = np.take_along_axis(D, o[:1], 0)[0]; d2 = np.take_along_axis(D, o[1:2], 0)[0]; P = np.array(pts)
    dx = (x - P[i, 0] + n / 2) % n - n / 2; dy = (y - P[i, 1] + n / 2) % n - n / 2; return i, d1, d2, dx, dy
def spread(k, seed, n=N, row=False):
    r = np.random.default_rng(seed); pts = []
    for _ in range(k):
        best = None; bd = -1
        for _ in range(24):
            q = r.random(2) * n; d = min([np.hypot((q[0] - p[0] + n / 2) % n - n / 2, (q[1] - p[1] + n / 2) % n - n / 2) for p in pts] or [99])
            if d > bd: bd, best = d, q
        pts.append(best)
    return pts
def put(a, y, x, c, k=1.0): y %= a.shape[0]; x %= a.shape[1]; a[y, x] = a[y, x] * (1 - k) + c * k
def strokes(a, n, cols, seed, len_=(3, 7), lean=.5, shade=None, mask=None):
    r = np.random.default_rng(seed); cols = [hx(c) for c in cols]; H, W = a.shape[:2]
    for _ in range(n):
        x, y = r.integers(W), r.integers(H)
        if mask is not None and not mask[y, x]: continue
        l = r.integers(*len_); s = r.normal() * lean; b = r.integers(len(cols) - 1)
        if shade is not None: b = int(np.clip(shade[y, x] * (len(cols) - 1) + r.normal() * .6, 0, len(cols) - 2))
        put(a, y + 1, x, cols[0], .55)
        for i in range(l): put(a, y - i, int(round(x + s * i * i / l)), cols[b + 1] if i > l * .55 else cols[b])
def grass(cols, seed, n=5200, base=None, flecks=()):
    s = fbm(9, seed) * .5 + noise(3, seed + 9) * .18; v = np.clip(s * .22 + .5, 0, .999); a = pal(v, cols[1:-1]); strokes(a, n, cols, seed + 3, shade=v)
    r = np.random.default_rng(seed)
    for c, k in flecks:
        for _ in range(k): x, y = r.integers(N, size=2); put(a, y, x, hx(c)); put(a, y, x + 1, hx(c), .7)
    return a
def stones(k, cols, crack, seed, moss=None, sx=1, sy=1, gap=1.5, bevel=1, warp=2.0, big=1, chips=60):
    w = (noise(5, seed + 1) * warp, noise(5, seed + 2) * warp); pts = spread(k, seed); i, d1, d2, dx, dy = voro(pts, sx=sx, sy=sy, warp=w)
    r = np.random.default_rng(seed); tone = r.random(len(pts)); hue = r.normal(size=(len(pts), 3)) * 5; g = d2 - d1
    v = tone[i] * .5 + .25 + noise(4, seed + 4) * .05 + noise(1.2, seed + 5) * .035 - (dx * sx * .35 + dy * sy) / 34 * bevel * .6; e = g < gap + 2.4
    v = np.where(e & (dy + dx * .5 < 0), v + .16 * bevel, v); v = np.where(e & (dy + dx * .5 > 0), v - .2 * bevel, v)
    a = pal(np.clip(v, 0, .999), cols) + hue[i]
    for _ in range(chips):  # little cracks and chips
        x, y = r.integers(N, size=2); q = r.random() * 6.3
        for t in range(r.integers(2, 7)): put(a, int(y + np.sin(q) * t), int(x + np.cos(q) * t), hx(crack), .5); q += r.normal() * .5
    a[g < gap] = hx(crack); a[(g < gap) & (noise(2, seed + 6) > .3)] = hx(crack) * .8
    if moss:
        m = (g < gap + 3.4 + noise(3, seed + 7) * 2.2) & (noise(8, seed + 8) > .1); mv = np.clip(noise(1, seed + 9) * .22 + .5, 0, .99); mm = pal(mv, moss); a[m] = mm[m]
    return a
def bricks(rows, cols, tones, crack, seed, moss=None, jit=2):
    r = np.random.default_rng(seed); a = np.zeros((N, N, 3)); y0 = 0; wob = noise(3, seed) * .8
    yy, xx = np.mgrid[:N, :N]; h = N // rows; w = N / cols
    for j in range(rows):
        cuts = np.sort((np.arange(cols) * w + (j % 2) * w / 2 + r.normal(size=cols) * jit) % N)
        for c in range(cols):
            x0, x1 = cuts[c], cuts[(c + 1) % cols] + (N if c == cols - 1 else 0); X = (xx + wob * 1.0 - x0) % N; m = ((yy + wob * .7).astype(int) % N // h == j) & (X < x1 - x0); Y = (yy + wob * .7) % h
            t = r.random() * .5 + .28; v = t + noise(3, seed + 5) * .06 + noise(1, seed + 6) * .04; v = np.where((Y < 2) | (X < 2), v + .15, v); v = np.where((Y > h - 3) | (X > x1 - x0 - 3), v - .18, v)
            q = pal(np.clip(v, 0, .999), tones) + r.normal(size=3) * 4; a[m] = q[m]; e = m & ((Y > h - 1.2) | (X > x1 - x0 - 1.2)); a[e] = hx(crack)
    if moss:
        m = (noise(7, seed + 8) * .8 + noise(2, seed + 2) * .5 > 1.0); mv = pal(np.clip(noise(1, seed + 9) * .22 + .5, 0, .99), moss); a[m] = mv[m]
    return a
def shingles(tones, line, seed, rows=8, cols=8, point=0):
    r = np.random.default_rng(seed); a = np.zeros((N, N, 3)); h, w = N // rows, N // cols; yy, xx = np.mgrid[:N, :N]; a[:] = hx(line)
    rnd = [[(r.normal() * .5, r.integers(-1, 2), r.random()) for _ in range(cols)] for _ in range(rows)]
    for j in [*range(rows - 1, -1, -1), -1]:  # lower rows first, upper rows lie on top; the last pass wraps round
        for c in range(cols):
            q0 = rnd[j][c]; cx = c * w + (j % 2) * w / 2 + w / 2 + q0[0]; top = j * h - 3; X = (xx - cx + N / 2) % N - N / 2; Y = (yy - top) % N if j >= 0 else yy - top; H = h + 7 + q0[1]
            edge = np.where(np.abs(X) < w / 2, H - (np.abs(X) / (w / 2)) ** (2.6 if not point else 1.3) * 6.5, 0); m = (Y < edge) & (np.abs(X) < w / 2 + .1); t = q0[2] * .34 + .3
            v = t + (Y / H - .4) * .28 + noise(1.3, seed + 4) * .05 - X / w * .14; v = np.where(edge - Y < 2.6, v + .18, v); q = pal(np.clip(v, 0, .999), tones); a[m] = q[m]; e = m & ((edge - Y < 1.2) | (np.abs(X) > w / 2 - .9)); a[e] = hx(line)
    return a
def planks(k, tones, line, seed, nails=True, across=False):
    r = np.random.default_rng(seed); a = np.zeros((N, N, 3)); w = N // k; g = np.random.default_rng(seed + 1).normal(size=(N, N)); f = np.fft.fft2(g); y = np.fft.fftfreq(N)[:, None]; x = np.fft.fftfreq(N)[None]; g = np.real(np.fft.ifft2(f * np.exp(-(x * x * 30 + y * y * 2600)))); g /= g.std(); yy, xx = np.mgrid[:N, :N]
    for c in range(k):
        off = r.integers(N); t = r.random() * .3 + .34; X = xx - c * w; m = (X >= 0) & (X < w); v = t + np.roll(g, off, 0) * .1; v = np.where(X == 1, v + .14, v); v = np.where(X == w - 2, v - .14, v); q = pal(np.clip(v, 0, .999), tones); a[m] = q[m]; a[m & ((X == 0))] = hx(line)
        cut = r.integers(N); a[cut, c * w:c * w + w] = hx(line); a[(cut + 1) % N, c * w + 1:c * w + w - 1] = hx(tones[-1])
        if nails:
            for q in (cut + 5, cut - 5): put(a, q, c * w + 3, hx(line)); put(a, q, c * w + w - 4, hx(line))
    return a.transpose(1, 0, 2) if across else a
def thatch(tones, seed):
    a = pal(np.clip(fbm(6, seed) * .12 + .45, 0, .99), tones); r = np.random.default_rng(seed); cols = [hx(c) for c in tones]
    for y in range(0, N, 1):
        for _ in range(26):
            x = r.integers(N); l = r.integers(6, 15); band = (y % 32) / 32; b = int(np.clip((.2 + band * .62) * len(cols) + r.normal() * .9, 0, len(cols) - 1)); s = r.normal() * .13
            for i in range(l): put(a, y + i, int(x + s * i), cols[max(0, b - (i > l - 3))])
    return a
def bark(tones, seed, moss=None):
    y, x = np.mgrid[:N, :N].astype(float); w = fbm(14, seed) * 5; f = np.zeros((N, N))
    for k, a_ in ((5, 1), (11, .55), (23, .3)): f += a_ * np.sin((x + w * 1.6) / N * 2 * np.pi * k + np.sin(y / N * 2 * np.pi * (1 + k % 3) + k) * 1.4)
    v = f * .15 + .48 + noise(1.2, seed + 3) * .05; a = pal(np.clip(v, 0, .999), tones); r = np.random.default_rng(seed)
    for _ in range(5):  # knots
        cx, cy = r.integers(N, size=2); d = np.hypot((x - cx + 64) % N - 64, ((y - cy + 64) % N - 64) * .6); a[d < 3] = hx(tones[0]); a[(d >= 3) & (d < 4.5)] = hx(tones[-2]); a[(d >= 4.5) & (d < 5.6)] = hx(tones[1])
    if moss: m = noise(9, seed + 6) + noise(2, seed + 7) * .5 > 1.25; q = pal(np.clip(noise(1, seed + 8) * .22 + .5, 0, .99), moss); a[m] = q[m]
    return a
def plaster(tones, seed):
    v = fbm(12, seed) * .13 + .6 + noise(1, seed + 4) * .035; a = pal(np.clip(v, 0, .999), tones); r = np.random.default_rng(seed)
    for _ in range(14):
        x, y = r.integers(N, size=2); q = r.random() * 6
        for t in range(r.integers(4, 13)): put(a, int(y + np.sin(q) * t), int(x + np.cos(q) * t), hx(tones[0]), .7); q += r.normal() * .6
    return a
MOSS = ['#3f5a2a', '#55742f', '#6f8f36', '#8fae45']
G1 = ['#2c4a2c', '#3b6431', '#4d7a35', '#64913b', '#83ab45', '#a9c957']
TILES = {
 'grass': lambda: grass(G1, 1, flecks=(('#d9e27a', 26),)),
 'dirt': lambda: dirt(['#66493a', '#7b5a42', '#8f6d4d', '#a37f5a', '#b6936a', '#c8a97e'], 3),
 'cobble': lambda: stones(30, ['#5d5870', '#716c84', '#857f95', '#9a94a6', '#aea8b4', '#c4bfc4'], '#443f58', 5, MOSS, sy=1.12),
 'rock': lambda: stones(15, ['#4a3a4a', '#5f4a56', '#755c62', '#8c7070', '#a58a82', '#c0a797'], '#33263a', 9, MOSS, sx=.8, sy=1.2, gap=1.7, warp=4, bevel=1.4, chips=110),
 'wall': lambda: bricks(8, 5, ['#5a4f63', '#6d6175', '#817487', '#968999', '#aca0aa', '#c4b9bc'], '#3b3148', 4, MOSS),
 'plaster': lambda: plaster(['#b08f6e', '#cbab84', '#dcc09a', '#e8d2ae', '#f1e0c0'], 6),
 'roof_green': lambda: shingles(['#14433f', '#1c5a50', '#267363', '#348c73', '#4ba585', '#79c49a'], '#0f2f36', 2),
 'roof_red': lambda: shingles(['#5a2430', '#743036', '#93403b', '#b25541', '#cb7049', '#e3985f'], '#3a1a2c', 12),
 'roof_blue': lambda: shingles(['#26345e', '#304777', '#3f5d92', '#5478aa', '#7096bd', '#9dbdd2'], '#1a2145', 13),
 'thatch': lambda: thatch(['#5e4122', '#7d5a2b', '#9c7434', '#b98f40', '#d1aa52', '#e8c973'], 8),
 'planks': lambda: planks(8, ['#4b2f2a', '#643f31', '#7d533b', '#966a48', '#ae8258', '#c69d6e'], '#2f1d24', 5),
 'floor': lambda: planks(8, ['#5b3829', '#744a30', '#8d5f3a', '#a57546', '#ba8b55', '#cfa368'], '#3a2323', 15, across=True),
 'bark': lambda: bark(['#33232d', '#4a3234', '#64463c', '#7e5b48', '#997357', '#b59270'], 3, MOSS),
}
def dirt(cols, seed):
    v = fbm(10, seed) * .13 + .5 + noise(2, seed + 2) * .07; a = pal(np.clip(v, 0, .999), cols); r = np.random.default_rng(seed)
    for _ in range(150):  # pebbles
        x, y = r.integers(N, size=2); c = r.integers(1, len(cols) - 1); w = r.integers(2, 5)
        for i in range(w): put(a, y, x + i, hx(cols[min(c + 2, len(cols) - 1)])); put(a, y + 1, x + i, hx(cols[c])); put(a, y + 2, x + i, hx(cols[0]), .5)
    return a
# ---------- cut-out plants, laid out on one sheet ----------
def leaves(w, h, tones, seed, kind='round', dens=1.0, ragged=1.0):
    """A clump of leaves lit from the upper left."""
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); cols = [hx(c) for c in tones]; k = int(w * h * .13 * dens); q = []
    for _ in range(k):
        t = r.random() * 6.283; d = np.sqrt(r.random()) * (.80 + .2 * r.random() * ragged); q.append((np.cos(t) * d, np.sin(t) * d))
    q.sort(key=lambda p: p[1] * -.2 + r.random() * 1.2)
    shapes = {'round': [(0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, -1), (1, -1)], 'long': [(0, 0), (1, 0), (2, 1), (3, 1), (1, 1), (4, 2)], 'needle': [(0, 0), (0, 1), (0, 2), (1, 3), (0, -1)], 'maple': [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, -1), (-2, -1)]}[kind]
    for i, (px, py) in enumerate(q):
        x, y = w / 2 + px * (w / 2 - 4), h / 2 + py * (h / 2 - 4); l = -px * .4 - py * .62 + r.normal() * .22; b = int(np.clip((l * .5 + .46) * len(cols), 0, len(cols) - 1)); s = 1 if px > 0 else -1
        for j, (sx, sy) in enumerate(shapes):
            X, Y = int(x + sx * s), int(y + sy)
            if 0 <= X < w and 0 <= Y < h: a[Y, X, :3] = cols[max(0, b - (j > len(shapes) * .6))]; a[Y, X, 3] = 255
            if 0 <= X < w and 0 <= Y + 1 < h and j > len(shapes) * .5 and a[Y + 1, X, 3] and r.random() < .5: a[Y + 1, X, :3] = cols[max(0, b - 2)]
    return a
def tuft(w, h, tones, seed, n=16, tip=None, spread_=1.0):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); cols = [hx(c) for c in tones]
    for i in range(n):
        x0 = w / 2 + r.normal() * w * .13; l = h * (.45 + .52 * r.random()); s = r.normal() * .42 * spread_ + (x0 - w / 2) / w * 1.5; b = r.integers(0, len(cols) - 1)
        for t in np.linspace(0, 1, int(l * 1.6)):
            x, y = int(x0 + s * l * t * t * .8), int(h - 1 - l * t)
            if 0 <= x < w and 0 <= y < h: a[y, x, :3] = cols[min(len(cols) - 1, int(b * .5 + t * 3.2))]; a[y, x, 3] = 255
        if tip and r.random() < .75:
            for dx, dy in ((0, 0), (0, -1), (1, 0), (0, 1)):
                if 0 <= x + dx < w and 0 <= y + dy < h: a[y + dy, x + dx, :3] = hx(tip[r.integers(len(tip))]); a[y + dy, x + dx, 3] = 255
    return a
def flower(w, h, stem, petals, seed, n=5, core='#ffe38a'):
    r = np.random.default_rng(seed); a = tuft(w, h, stem, seed, 9, spread_=.8); c = [hx(p) for p in petals]
    for i in range(n):
        x, y = int(w * (.18 + .64 * (i + r.random() * .6) / n)), int(h * (.16 + .42 * r.random()))
        for yy in range(y, h - 1): a[yy, x, :3] = hx(stem[1]); a[yy, x, 3] = 255
        for dx, dy, k in ((-1, -1, 2), (0, -2, 2), (1, -1, 2), (-2, 0, 1), (2, 0, 1), (-1, 1, 0), (1, 1, 0), (0, 1, 0), (-1, 0, 1), (1, 0, 1), (0, -1, 1)):
            if 0 <= x + dx < w and 0 <= y + dy < h: a[y + dy, x + dx, :3] = c[min(k, len(c) - 1)]; a[y + dy, x + dx, 3] = 255
        a[y, x, :3] = hx(core)
    return a
def fern(w, h, tones, seed, n=7, wide=2.6):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); cols = [hx(c) for c in tones]
    for i in range(n):
        q = (i / (n - 1) - .5) * 2.3; L_ = h * (.92 - abs(q) * .16)
        for t in np.linspace(0, 1, 60):
            x = w / 2 + np.sin(q) * L_ * t * .95; y = h - 1 - np.cos(q * .8) * L_ * t + (t ** 2.4) * L_ * .34 * abs(q); wd = np.sin(min(1, t * 1.15) * np.pi) * wide + .4
            for k in np.arange(-wd, wd + .5, .7):
                X, Y = int(x + k * np.cos(q)), int(y + k * .6)
                if 0 <= X < w and 0 <= Y < h: b = 1 + int(t * 1.6) + (k < 0) + (abs(k) < .4); a[Y, X, :3] = cols[min(b, len(cols) - 1)] if abs(k) > .3 else cols[-1]; a[Y, X, 3] = 255
    return a
def ink(a, c='#1f2a2c', k=.7):
    """A dark edge around a cut-out."""
    m = a[..., 3] > 0; p = np.pad(m, 1); e = ~m & (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]); a[e, :3] = hx(c); a[e, 3] = 255 * (1 if k > .5 else 0); return a
LEAF = ['#1d3a30', '#28523a', '#386d3d', '#528a41', '#7aa94a', '#b0cc5c']
GOLD = ['#5a2f2a', '#83432c', '#ad5f2e', '#d08435', '#eaac46', '#fbd76f']
PINK = ['#5b2f55', '#85456e', '#b0628a', '#d487a2', '#eeb0b8', '#ffdcd2']
PINE = ['#142e35', '#1b4240', '#27584a', '#387253', '#54905d', '#86b26d']
def fringe(tones, seed, w=128, h=24):
    """Grass hanging over a ledge."""
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); cols = [hx(c) for c in tones]
    for i in range(330):
        x = r.integers(w); l = r.integers(4, 14) + int(5 * np.sin(x * .19) + 3 * np.sin(x * .43)); b = r.integers(1, 4)
        for t in range(max(3, l)): X = (x + int(np.sin(t * .3 + i) * .8)) % w; a[t, X, :3] = cols[max(0, min(5, b + 1 - t * 3 // max(3, l)))]; a[t, X, 3] = 255
    return a
FLORA = {  # name: (w, h, painter)
 'leaf1': (56, 48, lambda: leaves(56, 48, LEAF, 1)), 'leaf2': (56, 48, lambda: leaves(56, 48, LEAF, 2, 'long')), 'gold1': (56, 48, lambda: leaves(56, 48, GOLD, 3, 'maple')), 'pink1': (56, 48, lambda: leaves(56, 48, PINK, 4)), 'pine1': (56, 48, lambda: leaves(56, 48, PINE, 5, 'needle', 1.2)),
 'bush1': (44, 36, lambda: ink(leaves(44, 36, ['#27442c', '#3a6331', '#558237', '#7ba23e', '#a8c94c', '#d6e76a'], 6, 'long', 1.2))), 'bush2': (44, 36, lambda: ink(leaves(44, 36, LEAF, 7, 'round', 1.2))), 'berry': (44, 36, lambda: berries(ink(leaves(44, 36, LEAF, 8, 'round', 1.2)), 8)),
 'tuft1': (24, 20, lambda: tuft(24, 20, G1, 1)), 'tuft2': (28, 28, lambda: tuft(28, 28, G1, 2, 20)), 'reed': (24, 44, lambda: tuft(24, 44, ['#3c5a35', '#567a3c', '#7a9a48', '#a5b95c', '#c9cf7f'], 3, 13, ['#7a4a2e', '#8f5c38'], .5)), 'wheat': (24, 32, lambda: tuft(24, 32, ['#6b5a2e', '#8f7a35', '#b89c45', '#dcc05f', '#f3df8c'], 4, 18, ['#f8e7a0', '#e3b94f'], .7)),
 'fern1': (48, 34, lambda: ink(fern(48, 34, ['#123a34', '#1c5a48', '#287a58', '#3f9a66', '#73bd78'], 1))), 'fern2': (40, 30, lambda: ink(fern(40, 30, LEAF[1:], 2, 9, 1.7))),
 'blue': (28, 26, lambda: flower(28, 26, G1, ['#1a6fa8', '#2aa3d8', '#7fdcf5'], 1, 4)), 'red': (28, 26, lambda: flower(28, 26, G1, ['#9c2f3a', '#dc5546', '#ffa070'], 2, 5)), 'white': (28, 26, lambda: flower(28, 26, G1, ['#b9a9c9', '#e9e0ee', '#ffffff'], 3, 5, '#f0b040')), 'yellow': (28, 26, lambda: flower(28, 26, G1, ['#c97a1e', '#f2ab2f', '#ffe07a'], 5, 5, '#8a4a1e')),
 'window': (26, 30, lambda: window()), 'window0': (26, 30, lambda: window(lit=False)), 'square': (24, 24, lambda: window(24, 24, False)), 'door': (34, 50, lambda: door()), 'lamp': (10, 11, lambda: art(LAMP, LAMPP)),
 'candle': (5, 16, lambda: candle()), 'candle2': (5, 11, lambda: candle(h=11)), 'flame': (5, 16, lambda: candle('*#ffb43c', '*#fff6c8')), 'flame2': (5, 11, lambda: candle('*#ffb43c', '*#fff6c8', 11)), 'shroom': (26, 24, lambda: mushroom(26, 24, ['#7a2436', '#a33a3a', '#cc5a40', '#ea8450'], 1)), 'shroomb': (26, 24, lambda: mushroom(26, 24, ['#2a3f7a', '#3a62a3', '#4f8fcc', '#86c4ea'], 2)),
 'fringe': (128, 24, lambda: fringe(G1, 1)), 'ivy': (48, 48, lambda: ivy(48, 48, 1)),
}
def art(rows, pal):
    a = np.zeros((len(rows), max(map(len, rows)), 4))
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c in pal: h = pal[c]; a[y, x, :3] = hx(h.strip('*')); a[y, x, 3] = 250 if h[0] == '*' else 255
    return a
def window(w=26, h=30, arch=True, lit=True, frame=('#3a2430', '#6b4634', '#94674a')):
    a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]; cx = (w - 1) / 2; top = w / 2 if arch else 0; inn = lambda m: (x >= m) & (x < w - m) & (y < h - m) & (y >= m) & ((y >= top) | (np.hypot(x - cx, (y - top)) < w / 2 - m) if arch else (y >= m))
    for m, c in ((0, frame[0]), (1, frame[2]), (2, frame[1]), (4, frame[0])): k = inn(m); a[k, :3] = hx(c); a[k, 3] = 255
    k = inn(5); d = np.hypot(x - cx, y - h * .6) / h; v = np.clip(1 - d * 1.5 + noise(2, 3, 64)[:h, :w] * .05, 0, .99); g = pal(v, ['#d9702a', '#ee9434', '#ffb748', '#ffd56e', '#fff0b0'] if lit else ['#26304a', '#31405e', '#40587a', '#5b7a98', '#86a8b8']); a[k, :3] = g[k]; a[k, 3] = 250 if lit else 255
    bar = k & ((np.abs(x - cx) < 1) | (np.abs(y - h * .56) < 1)); a[bar, :3] = hx(frame[0]); a[bar, 3] = 255; return a
def door(w=34, h=50, tones=('#3a2029', '#5c3a30', '#7c5140', '#9c6b4c')):
    a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]; cx = (w - 1) / 2; inn = lambda m: (x >= m) & (x < w - m) & (y >= m) & ((y >= w / 2) | (np.hypot(x - cx, y - w / 2) < w / 2 - m))
    for m, c in ((0, '#33263a'), (1, '#a99aa4'), (3, '#7c6f80'), (4, '#33263a')): k = inn(m); a[k, :3] = hx(c); a[k, 3] = 255
    for i in range(6): j = (np.hypot(x - cx, y - w / 2) < w / 2 - 1) & (np.abs(((np.arctan2(y - w / 2, x - cx) / np.pi * 6) % 1) - .5) > .42) & (y < w / 2) & ~inn(4); a[j, :3] = hx('#4a4058')
    k = inn(5); v = np.clip(.45 + (((x // 5) * 37) % 7 - 3) * .06 + noise(1.5, 5, 64)[:h, :w] * .07 - (x % 5 == 0) * .3, 0, .99); g = pal(v, tones); a[k, :3] = g[k]
    for yy in (18, 38): j = k & (np.abs(y - yy) < 1.2); a[j, :3] = hx('#2c2738'); a[j & (x % 6 == 2), :3] = hx('#8a8498')
    a[28:31, w - 11:w - 8, :3] = hx('#f0c25a'); return a
LAMP = ['...kkkk...', '..kggggk..', '.kkkkkkkk.', '.kaybbyak.', '.kybwwbyk.', '.kybwwbyk.', '.kaybbyak.', '.kaaybaak.', '.kkkkkkkk.', '..kggggk..', '...kkkk...']
LAMPP = {'k': '#2b2233', 'g': '#6a5a6a', 'a': '*#ee8a2a', 'y': '*#ffb43c', 'b': '*#ffd766', 'w': '*#fff8d0'}
CANDLE = ['..b..', '..b..', '.bwb.', '.bwb.', '..c..', '.ycy.', 'yyycd', 'ycyyd', 'yyycd', 'ycyyd', 'yyycd', 'yyyyd', 'ycycd', 'yyycd', 'yyyyd', 'ddddd']
def candle(hot='*#4fc3ff', core='*#f2fdff', h=16): return art(CANDLE[:6] + (CANDLE[6:15] * 3)[:h - 7] + CANDLE[15:], {'b': hot, 'w': core, 'c': '#e9cf94', 'y': '#d3ad6c', 'd': '#8f6a48'})
def mushroom(w, h, cap, seed):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]
    for cx, cy, s in ((w * .34, h * .42, w * .3), (w * .74, h * .62, w * .19)):
        st = (np.abs(x - cx) < s * .28) & (y > cy) & (y < h - 1); a[st, :3] = np.where((x < cx)[..., None], hx('#f4e2c4'), hx('#b89a8a'))[st]; a[st, 3] = 255
        k = (np.hypot((x - cx) / s, (y - cy) / (s * .8)) < 1) & (y < cy + s * .22); v = np.clip(.62 - (x - cx) / s * .25 - (y - cy) / s * .4, 0, .99); g = pal(v, cap); a[k, :3] = g[k]; a[k, 3] = 255
        for _ in range(7): X, Y = int(cx + r.normal() * s * .4), int(cy - s * .3 + r.normal() * s * .25); a[Y:Y + 2, X:X + 2, :3] = np.where(a[Y:Y + 2, X:X + 2, 3:] > 0, hx('#fff2dc'), 0)
    return ink(a)
def disc(n):
    y, x = np.mgrid[:n, :n]; d = np.hypot(x - n / 2 + .5, y - n / 2 + .5) / (n / 2); a = np.zeros((n, n, 4)); a[..., :3] = 255; a[..., 3] = np.clip(1 - d, 0, 1) ** 2 * 255; return a
def berries(a, seed):
    r = np.random.default_rng(seed); h, w = a.shape[:2]
    for _ in range(18):
        x, y = r.integers(6, w - 6), r.integers(6, h - 7)
        if a[y, x, 3]:
            for dx, dy, c in ((0, 0, '#ffb27a'), (1, 0, '#e0483c'), (0, 1, '#e0483c'), (1, 1, '#8f2438'), (2, 1, '#8f2438')): a[y + dy, x + dx, :3] = hx(c)
    return a
def ivy(w, h, seed):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); c = [hx(x) for x in LEAF]
    for i in range(11):
        x, y = r.random() * w, 0; L_ = r.integers(int(h * .4), h)
        for t in range(L_):
            x += r.normal() * .5; y = t
            for _ in range(3):
                X, Y = int(x + r.normal() * 2.2), int(y + r.normal())
                if 0 <= X < w - 1 and 0 <= Y < h: b = r.integers(1, 5); a[Y, X:X + 2, :3] = c[b]; a[Y, X:X + 2, 3] = 255
    return a
def atlas(items, size=512, pad=2):
    im = np.zeros((size, size, 4), np.uint8); x = y = rowh = 0; pos = {}
    for n, (w, h, fn) in sorted(items.items(), key=lambda k: -k[1][1]):
        if x + w + pad > size: x = 0; y += rowh + pad; rowh = 0
        assert y + h <= size, n
        im[y:y + h, x:x + w] = np.clip(fn(), 0, 255); pos[n] = [x, y, w, h]; x += w + pad; rowh = max(rowh, h)
    return im, pos
def save(a, path):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); (im.quantize(200, dither=0) if im.mode == 'RGB' else im).save(path, optimize=True)
if __name__ == '__main__':
    import json
    out = sys.argv[1]; only = sys.argv[2:]
    for n, f in TILES.items():
        if not only or n in only: save(f(), f'{out}/t_{n}.png')
    if not only or 'flora' in only: im, pos = atlas(FLORA); save(im, f'{out}/flora.png'); json.dump(pos, open(f'{out}/flora.json', 'w'))
