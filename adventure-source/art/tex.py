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
 'marsh': lambda: grass(['#1f3a3c', '#2a4f48', '#356352', '#477a58', '#64955e', '#8fb56c'], 21, flecks=(('#b8d88a', 18),)),
 'mud': lambda: dirt(['#33303a', '#413b42', '#51474a', '#625552', '#75645c', '#8a7668'], 23),
 'autumn': lambda: grass(['#5a3a28', '#7a4c2a', '#9c652e', '#bd8234', '#d7a144', '#efc665'], 31, flecks=(('#d8532f', 90), ('#b8392c', 50), ('#f6dd8a', 40))),
 'field': lambda: furrow(['#4a3226', '#60412d', '#785236', '#906642', '#a87c50', '#c29a68'], 33),
 'snow': lambda: snow(['#7f96bc', '#97accd', '#adc0da', '#bfcfe3', '#cddae9', '#dbe5f0'], 41),
 'ice': lambda: ice(['#4a80b0', '#568ebb', '#629bc6', '#70a9d0', '#8fc0dc', '#e4f6ff'], 43),
 'slate': lambda: stones(26, ['#3a4260', '#4a5474', '#5c6888', '#717e9c', '#8b98b2', '#aab6ca'], '#262b44', 45, sy=1.1),
 'crag': lambda: stones(14, ['#2f3654', '#3f4868', '#52607e', '#6b7a96', '#8c9bb4', '#c4d2e2'], '#1f233c', 47, sx=.8, sy=1.25, gap=1.7, warp=4, bevel=1.5, chips=100),
 'cave': lambda: stones(12, ['#2a2140', '#362b50', '#443862', '#554874', '#6a5c88', '#8878a0'], '#1a1430', 51, ['#1f4a5a', '#2a6a74', '#3a8f8c', '#66c0a8'], sx=.85, sy=1.2, gap=1.6, warp=4, bevel=1.3, chips=90),
 'sand': lambda: sand(['#8c6b48', '#a18055', '#b39466', '#c2a678', '#cfb78c', '#e0cba6'], 71),
 'wetsand': lambda: sand(['#6f6058', '#83715f', '#97836c', '#ab967b', '#bfaa8c', '#d6c3a4'], 73),
 'ash': lambda: crust(['#37303a', '#473e48', '#584d56', '#6b5e65', '#817277', '#9a898b'], 75),
 'basalt': lambda: stones(20, ['#2c232d', '#3a2e38', '#4a3b44', '#5d4a50', '#745d5f', '#907470'], '#8a2f1c', 77, sy=1.15, gap=1.8, bevel=1.2, chips=70),
 'loam': lambda: dirt(['#251d38', '#2f2645', '#3b3053', '#493c62', '#5a4a72', '#6f5e86'], 53),
 'glowmoss': lambda: grass(['#15324a', '#1a4658', '#205c66', '#2c7872', '#48987c', '#7cc490'], 55, flecks=(('#9af0d0', 60),)),
 'cloudstone': lambda: stones(18, ['#a896b8', '#bba9c4', '#cdbdd0', '#ddd0dc', '#ebe2e8', '#f8f2f2'], '#8a789f', 61, sy=1.1),
 'roof_tar': lambda: shingles(['#22303f', '#2d4050', '#3a5264', '#4d6a7a', '#668592', '#8ba8ae'], '#152030', 14),
 'roof_gold': lambda: shingles(['#6a3a22', '#8c5226', '#b06f2c', '#cd8d38', '#e4ab4e', '#f6cf7c'], '#3f2218', 15),
 'roof_snow': lambda: snowroof(['#3f3a5a', '#544c70', '#6d6486', '#8a819c', '#a8a0b4', '#c8c0cc'], '#28243e', 16),
 'log': lambda: planks(6, ['#3a2a30', '#50383a', '#684a45', '#806052', '#9a7a64', '#b89a80'], '#241a24', 17, across=True),
 'bark': lambda: bark(['#33232d', '#4a3234', '#64463c', '#7e5b48', '#997357', '#b59270'], 3, MOSS),
}
def dirt(cols, seed):
    v = fbm(10, seed) * .13 + .5 + noise(2, seed + 2) * .07; a = pal(np.clip(v, 0, .999), cols); r = np.random.default_rng(seed)
    for _ in range(150):  # pebbles
        x, y = r.integers(N, size=2); c = r.integers(1, len(cols) - 1); w = r.integers(2, 5)
        for i in range(w): put(a, y, x + i, hx(cols[min(c + 2, len(cols) - 1)])); put(a, y + 1, x + i, hx(cols[c])); put(a, y + 2, x + i, hx(cols[0]), .5)
    return a
def crust(cols, seed):  # old ash over hot ground: it has split into plates, and here and there the split still glows
    a = dirt(cols, seed); w = (noise(5, seed + 1) * 4, noise(5, seed + 2) * 4); i, d1, d2, dx, dy = voro(spread(9, seed), warp=w); g = d2 - d1; on = noise(12, seed + 3); k = (g < 2.6) & (on > -.35); a[k] = a[k] * .45 + hx('#1c1420') * .55
    e = (g >= 2.6) & (g < 4.2) & (dy + dx * .5 < 0) & (on > -.35); a[e] = np.clip(a[e] * 1.22, 0, 255); h = (g < 1.5) & (on > .55); a[h] = hx('#d8541c'); h = (g < .8) & (on > .85); a[h] = hx('#ffb04a'); return a
def furrow(cols, seed):  # ploughed rows
    a = dirt(cols, seed); y = np.arange(N)[:, None] + noise(6, seed + 4) * 1.6; k = np.sin(y / 16 * 2 * np.pi); c = [hx(x) for x in cols]; a[k < -.55] = a[k < -.55] * .45 + c[0] * .55; m = (k > .62) & (noise(1, seed + 5) > -.4); a[m] = a[m] * .5 + c[5] * .5; return a
def sand(cols, seed):  # ripples left by the wind, and a few shells
    y = np.arange(N)[:, None] + noise(9, seed + 6) * 5 + noise(3, seed + 7) * 1.2; v = fbm(16, seed) * .10 + .56 + np.sin(y / 128 * 2 * np.pi * 12) * .085 * np.clip(.7 + noise(14, seed + 9) * .55, .1, 1.5) + noise(1, seed + 2) * .035; a = pal(np.clip(v, 0, .999), cols); r = np.random.default_rng(seed)
    for _ in range(170): x, y = r.integers(N, size=2); put(a, y, x, hx(cols[r.integers(0, 2) * 5]), .7)
    for _ in range(7): x, y = r.integers(N, size=2); c = ['#fff3e2', '#f4b8a0', '#e8d0e0'][r.integers(3)]; [put(a, y + j, x + i, hx(c) * (1 - .12 * j)) for j in range(2) for i in range(3 - j)]; put(a, y + 2, x + 1, hx(cols[0]), .6)
    return a
def snow(cols, seed):
    v = fbm(14, seed) * .11 + .66 + noise(4, seed + 2) * .05; a = pal(np.clip(v, 0, .999), cols); r = np.random.default_rng(seed)
    for _ in range(120): x, y = r.integers(N, size=2); put(a, y, x, hx('#ffffff')); put(a, y + 1, x, hx(cols[1]), .5)
    return a
def ice(cols, seed):
    v = fbm(7, seed) * .09 + .40; a = pal(np.clip(v, 0, .999), cols); r = np.random.default_rng(seed)
    for _ in range(9):
        x, y = r.random(2) * N; q = r.random() * 6.3
        for t in range(r.integers(20, 60)): put(a, int(y), int(x), hx(cols[5]), .8); put(a, int(y) + 1, int(x), hx(cols[0]), .35); x += np.cos(q); y += np.sin(q); q += r.normal() * .14
    for _ in range(26):
        x, y = r.integers(N, size=2)
        for t in range(r.integers(5, 14)): put(a, y - t, x + t, hx(cols[4]), .6)
    return a
def snowroof(tones, line, seed):
    a = shingles(tones, line, seed); y, x = np.mgrid[:N, :N]; m = noise(7, seed) * .7 + noise(2, seed + 1) * .3 > -.15; b = snow(['#8fa6cc', '#a9bedd', '#c3d5ea', '#d9e6f3', '#ebf3fa', '#fbfdff'], seed + 2); a[m] = b[m]; e = m & ~np.roll(m, -1, 0); a[e] = hx('#a9bedd'); return a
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
 'willow': (44, 72, lambda: willow(44, 72, ['#1b3f3a', '#285a48', '#3a7855', '#5a9a5e', '#8fc070', '#c8e08a'], 1)), 'pad': (30, 14, lambda: pad(30, 14, 1)), 'pad2': (30, 14, lambda: pad(30, 14, 2, True)), 'cattail': (24, 48, lambda: tuft(24, 48, ['#24474a', '#34605a', '#4f7f62', '#7ba06c', '#a9c07c'], 7, 14, ['#5a3a30', '#6f4a38', '#6f4a38'], .45)),
 'tuftm': (24, 20, lambda: tuft(24, 20, ['#1f3a3c', '#2a4f48', '#356352', '#477a58', '#64955e', '#8fb56c'], 11)), 'glowcap': (26, 24, lambda: mushroom(26, 24, ['#2a5f6a', '#2f8f8a', '#5ac8a8', '#c0ffe0'], 5)),
 'red1': (56, 48, lambda: leaves(56, 48, ['#4a1f2a', '#742a2c', '#a03a2e', '#c85a34', '#e88544', '#ffbe6a'], 13, 'maple')), 'tufta': (24, 20, lambda: tuft(24, 20, ['#6a4428', '#8c5e2c', '#b07f36', '#d0a348', '#eccb6c', '#fff0a8'], 14)), 'corn': (30, 58, lambda: corn(30, 58, 1)), 'sheaf': (34, 40, lambda: ink(sheaf(34, 40, 1))), 'sunflower': (28, 50, lambda: sunflower(28, 50, 1)), 'scarecrow': (48, 64, lambda: scarecrow(48, 64)),
 'snowpine': (56, 48, lambda: snowy(leaves(56, 48, PINE, 15, 'needle', 1.7), 15)), 'snowbush': (44, 36, lambda: ink(snowy(leaves(44, 36, PINE, 16, 'round', 1.2), 16), '#26304e')), 'tufts': (24, 20, lambda: tuft(24, 20, ['#4a6088', '#6a84ac', '#93abc8', '#bccfe2', '#dfeaf4', '#ffffff'], 17, 9)), 'icicle': (40, 22, lambda: icicles(40, 22, 1)),
 'crystal': (30, 40, lambda: crystal(30, 40, ['#2a4f8f', '#3f86c4', '#7fd0ee', '#e2fbff'], 1)), 'crystalp': (30, 40, lambda: crystal(30, 40, ['#5a2f8a', '#8a50c4', '#c48aee', '#f8e2ff'], 2)), 'root': (40, 60, lambda: ink(rootlet(40, 60, 1))),
 'fringea': (128, 24, lambda: fringe(['#6a4428', '#8c5e2c', '#b07f36', '#d0a348', '#eccb6c', '#fff0a8'], 2)), 'fringem': (128, 24, lambda: fringe(['#1f3a3c', '#2a4f48', '#356352', '#477a58', '#64955e', '#8fb56c'], 3)), 'fringes': (128, 24, lambda: fringe(['#8fa6cc', '#a9bedd', '#c3d5ea', '#d9e6f3', '#ebf3fa', '#ffffff'], 4)), 'fringeg': (128, 24, lambda: fringe(['#15324a', '#1a4658', '#205c66', '#2c7872', '#48987c', '#7cc490'], 5)),
 'marram': (30, 32, lambda: tuft(30, 32, ['#5f6b46', '#83895a', '#a8a86e', '#c9c288', '#e6dba6', '#fbf2cb'], 61, 20, ['#d9b978', '#f0dba0'], 1.3)), 'holly': (26, 26, lambda: ink(flower(26, 26, ['#4f6a72', '#6f8f92', '#97b3ae', '#c0d3c8'], ['#4858a8', '#7a8ada', '#c3ccff'], 62, 6, '#e8f0ff'))), 'shells': (22, 14, lambda: shells(22, 14, 63)), 'starfish': (15, 13, lambda: starfish(15, 13)),
 'cinderfern': (44, 30, lambda: ink(fern(44, 30, ['#3a2030', '#5c2a34', '#8a3a34', '#c65a30', '#ffa850'], 64, 9, 1.4), '#1c1420')), 'coals': (22, 14, lambda: coals(22, 14, 65)),
 'fringe': (128, 24, lambda: fringe(G1, 1)), 'ivy': (48, 48, lambda: ivy(48, 48, 1)),
}
def dotted(a, y, x, c, al=255):
    h, w = a.shape[:2]; y, x = int(y), int(x)
    if 0 <= x < w and 0 <= y < h: a[y, x, :3] = hx(c); a[y, x, 3] = al
def shells(w, h, seed):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]
    for cx, cy, q, cs in ((w * .3, h * .62, 5.2, ['#b8786a', '#e8a88e', '#fbd6bf']), (w * .72, h * .74, 3.8, ['#8f86a8', '#c9bfda', '#f4eefb']), (w * .58, h * .4, 2.8, ['#b59a6a', '#e6cf9c', '#fff3d2'])):
        dx, dy = x - cx, y - cy; t = np.arctan2(dx, -dy + q * .8); d = np.hypot(dx, dy * 1.25); m = d < q; k = np.where(np.sin(t * 13) > .2, 2, 1) - (d > q - 1.1); a[m, :3] = np.array([hx(c) for c in cs])[np.clip(k, 0, 2)][m]; a[m, 3] = 255
    return ink(a, '#5a4438')
def starfish(w, h):
    a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]; dx, dy = (x - w / 2 + .5) / (w / 2 - 1), (y - h / 2 + .5) / (h / 2 - 1); t = np.arctan2(dx, -dy); d = np.hypot(dx, dy); m = d < .46 + .52 * np.clip(np.cos(t * 5), -.2, 1) ** 1; q = pal(np.clip(.75 - d * .5 + np.where(np.abs(np.sin(t * 2.5)) < .12, .2, 0), 0, .99), ['#a33a2c', '#d2603a', '#ee8a4e', '#ffc07a']); a[m, :3] = q[m]; a[m, 3] = 255; return ink(a, '#5a2a28')
def coals(w, h, seed):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]
    for cx, cy, q in sorted(((w * (.2 + .6 * r.random()), h * (.45 + .3 * r.random()), 2.4 + 2 * r.random()) for _ in range(6)), key=lambda c: c[1]):
        d = np.hypot(x - cx, (y - cy) * 1.2); m = d < q; k = np.clip(((y - cy) / q + 1) * .5, 0, .99); c = pal(k, ['#6a5a62', '#4a3c46', '#7a2c20', '#e0601e', '#ffc45a']); a[m, :3] = c[m]; a[m, 3] = 255
    return ink(a, '#1c1420')
def willow(w, h, tones, seed):  # long hanging strings of leaves
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4))
    for i in range(30):
        x = w * (.08 + .84 * r.random()); L_ = h * (.45 + .53 * r.random()) * (1 - abs(x / w - .5) * .35); b = r.integers(0, 3); s = r.normal() * .05
        for t in range(int(L_)):
            x += s + r.normal() * .16; k = min(5, b + int(t / L_ * 2.6) + (r.random() < .25)); dotted(a, t, x, tones[k])
            if t % 3 == 0: d = -1 if (t // 3) % 2 else 1; dotted(a, t, x + d, tones[min(5, k + 1)]); dotted(a, t + 1, x + d * 2, tones[k])
    return a
def pad(w, h, seed, bloom=False):
    a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]
    for cx, cy, s in ((w * .36, h * .6, w * .32), (w * .78, h * .45, w * .2)):
        k = np.hypot((x - cx) / s, (y - cy) / (s * .42)) < 1; k &= ~((x > cx) & (np.abs(y - cy - (x - cx) * .1) < (x - cx) * .16)); v = np.clip(.55 - (y - cy) / s * .7 - (x - cx) / s * .2, 0, .99); g = pal(v, ['#1f5a4a', '#2f7a55', '#4f9a5c', '#86c46c']); a[k, :3] = g[k]; a[k, 3] = 255
    if bloom:
        for dx, dy, c in ((-2, 0, '#e88fb0'), (2, 0, '#e88fb0'), (-1, -1, '#ffc4d4'), (1, -1, '#ffc4d4'), (0, -2, '#ffe4ec'), (0, 0, '#ffe38a'), (0, -1, '#ffffff'), (-1, 1, '#c86a90'), (1, 1, '#c86a90')): dotted(a, h * .45 + dy, w * .4 + dx, c)
    return a
def corn(w, h, seed):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); T = ['#5a5a2a', '#7a7a34', '#a09a44', '#c8bc5c', '#ecdc8a']
    for c in (.3, .68):
        x = w * c; top = r.integers(0, 6)
        for y in range(h - 1, top, -1): dotted(a, y, x, T[1]); dotted(a, y, x + 1, T[2])
        for i in range(7):
            y = h - 6 - i * 7; d = -1 if i % 2 else 1; L_ = 11 - i * .7
            for t in np.linspace(0, 1, 26): X = x + d * L_ * t; Y = y - np.sin(t * 2.5) * 6; dotted(a, Y, X, T[min(4, 1 + int(t * 3))]); dotted(a, Y + 1, X, T[1])
        for j in range(8): dotted(a, h * .5 + j - 8, x + 3 + (j % 2), '#f6c84a'); dotted(a, h * .5 + j - 8, x + 4, '#d99a2e')
        for j in range(7): dotted(a, top + j, x + r.integers(-2, 3), '#e8d08a')
    return a
def sheaf(w, h, seed):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); T = ['#7a5426', '#a07634', '#c89a44', '#e6bf62', '#fbe39a']
    for i in range(150):
        u = r.normal() * .3; u = np.clip(u, -.5, .5)
        for y in range(h): t = y / h; wd = .30 + abs(t - .58) * 1.05; X = w / 2 + u * w * wd * 1.2 + np.sin(i) * .6; dotted(a, y, X, T[int(np.clip(1.6 + (i % 5) * .5 - t * .8 - u * 2, 0, 4))]) if y > r.integers(0, 5) else None
    for x in range(w): 
        for y in range(int(h * .55), int(h * .55) + 4):
            if a[y, x, 3]: a[y, x, :3] = hx('#9c3f2e' if y % 4 else '#c8603e')
    return a
def sunflower(w, h, seed):
    a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]
    for cx, cy, s in ((w * .4, h * .22, 7.5), (w * .74, h * .42, 5.5)):
        for yy in range(int(cy), h): dotted(a, yy, cx, '#4f7a34'); dotted(a, yy, cx + 1, '#6f9a40')
        for q in (.55, .75): 
            for t in range(7): dotted(a, h * q + abs(t - 3) * .4, cx + (t if q < .6 else -t), '#6f9a40'); dotted(a, h * q + 1 + abs(t - 3) * .4, cx + (t if q < .6 else -t), '#4f7a34')
        q = np.arctan2(y - cy, x - cx); d = np.hypot(x - cx, y - cy); k = d < s * (.8 + .2 * np.cos(q * 9)); g = np.where((d > s * .72)[..., None], hx('#f09a2a'), hx('#ffcf4a')); a[k, :3] = g[k]; a[k, 3] = 255; k = d < s * .45; a[k, :3] = hx('#5a3424'); k = np.hypot(x - cx + 1, y - cy + 1) < s * .2; a[k, :3] = hx('#8a5434')
    return ink(a)
def scarecrow(w, h):
    a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]; cx = w / 2
    def r_(x0, y0, x1, y1, c): a[int(y0):int(y1), int(x0):int(x1), :3] = hx(c); a[int(y0):int(y1), int(x0):int(x1), 3] = 255
    r_(cx - 2, 20, cx + 2, h, '#6a4632'); r_(cx - 2, 20, cx, h, '#8a6044'); r_(4, 27, w - 4, 30, '#7a5238')
    for i in range(12): r_(cx - 9 - i * .15, 26 + i * 2, cx + 9 + i * .15, 28 + i * 2, ['#8f3f2f', '#a84c36'][(i // 2) % 2])
    r_(6, 25, cx - 6, 33, '#a84c36'); r_(cx + 6, 25, w - 6, 33, '#8f3f2f'); r_(cx - 5, 36, cx, 41, '#d8a83a'); r_(cx + 3, 41, cx + 8, 46, '#5f7a4a')
    for i in range(16):
        for t in range(6): dotted(a, 26 + (i % 8) + t * .3, (5 - t) if i < 8 else (w - 6 + t), '#e6c062'); dotted(a, 49 + t, cx - 9 + i * 1.2, '#e6c062')
    k = np.hypot((x - cx) / 8, (y - 17) / 8) < 1; g = np.where((x < cx + 2)[..., None], hx('#e8cf9a'), hx('#c9a870')); a[k, :3] = g[k]; a[k, 3] = 255
    for dx in (-3, 3): r_(cx + dx - 1, 15, cx + dx + 1, 18, '#3a2430')
    for dx in range(-4, 5): dotted(a, 21 + (abs(dx) < 3), cx + dx, '#5a3424')
    k = np.hypot((x - cx) / 15, (y - 10) / 2.6) < 1; a[k, :3] = hx('#b98f40'); a[k, 3] = 255; k = (np.abs(x - cx) < 4 + (y) * .42) & (y < 10) & (y > 0); a[k, :3] = hx('#d1aa52'); a[k, 3] = 255; r_(cx - 7, 7, cx + 8, 9, '#9c3f2e'); return ink(a)
def snowy(a, seed, line=.50):  # a thick pillow of snow on whatever faces up, blue where it turns under, the green showing below it
    h, w = a.shape[:2]; y, x = np.mgrid[:h, :w]; n = noise(7, seed, 64)[:h, :w]; n2 = noise(3, seed + 2, 64)[:h, :w]; r = np.random.default_rng(seed); edge = h * (line + .075 * np.sin(x / w * 17 + r.random() * 6) + .05 * np.sin(x / w * 31 + r.random() * 6)) - ((x / w - .5) * 2) ** 2 * h * .12
    solid = a[..., 3] > 0
    for _ in range(5): solid = solid | np.roll(solid, 1, 0) & np.roll(solid, -1, 0) | np.roll(solid, 1, 1) & np.roll(solid, -1, 1)
    solid = solid | (((x / w - .5) * 2) ** 2 + ((y / h - .5) * 2) ** 2 < .62); d = edge - y; m = solid & (d > 0); k = np.clip(.30 + d / (h * .26) * .55 + n2 * .07 - (x / w - .5) * .28, 0, .99); q = pal(k, ['#8aa3cc', '#a9c0de', '#c8d9ec', '#e2ecf6', '#f4f9fd', '#ffffff']); a[m, :3] = q[m]; a[m, 3] = 255; return a
def icicles(w, h, seed):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4))
    for x0 in range(2, w - 2, 4):
        L_ = r.integers(6, h)
        for t in range(L_): k = 1.6 * (1 - t / L_); [dotted(a, t, x0 + d, '#ffffff' if d < 0 else '#a9d4ec', 255) for d in np.arange(-k, k + .1, .7)]
    return a
def crystal(w, h, tones, seed):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); y, x = np.mgrid[:h, :w]
    for bx, L_, s, wd in ((.3, .6, -.28, 3.4), (.72, .56, .3, 3.2), (.5, .97, .02, 4.6), (.16, .32, -.4, 2.2), (.87, .34, .42, 2.2)):
        H = h * L_; cy = h - 1 - y; t = cy / H; cx = w * bx + s * cy; wdt = wd * np.where(t < .72, 1, np.clip((1 - t) / .28, 0, 1)); k = (np.abs(x - cx) < wdt) & (t <= 1) & (t >= 0); f = np.where(x - cx < -wdt * .25, 3, np.where(x - cx < wdt * .45, 2, 1)); e = np.abs(x - cx) > wdt - 1.05; q = np.array([hx(c) for c in tones]); a[k, :3] = q[f][k]; a[k, 3] = 250; a[k & e, :3] = q[0]; a[k & e, 3] = 255
    return a
def rootlet(w, h, seed):
    r = np.random.default_rng(seed); a = np.zeros((h, w, 4)); T = ['#3a2a38', '#5a4248', '#7a5c56', '#a08068']
    for i in range(5):
        x = w * (.2 + .15 * i); L_ = h * (.5 + .48 * r.random()); s = 0
        for t in range(int(L_)): s += r.normal() * .06; x += s * .4; k = 3.2 * (1 - t / L_) + .6; [dotted(a, t, x + d, T[3 if d < -k * .3 else 2 if d < k * .3 else 1]) for d in np.arange(-k, k + .1, .8)]
    return a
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
def atlas(items, size=1024, tall=256, pad=2):
    im = np.zeros((tall, size, 4), np.uint8); x = y = rowh = 0; pos = {}
    for n, (w, h, fn) in sorted(items.items(), key=lambda k: -k[1][1]):
        if x + w + pad > size: x = 0; y += rowh + pad; rowh = 0
        assert y + h <= tall, n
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
