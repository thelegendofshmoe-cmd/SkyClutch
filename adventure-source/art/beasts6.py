"""Three more, for the end of the night: an otter, a bumblebee and a mouse."""
from beast import *
from beasts2 import ears, ruff, zig, R_
SZ = [1, 1.3, 1.65]
def loop(b, c, rx_, rz_, r, m, tilt=.2, n=26, wob=0, a0=0, a1=6.2832, t=0):  # a tube that goes all the way round something
    b.limb([c + V(np.cos(g) * rx_, np.sin(g) * rx_ * tilt + np.sin(g * 3 + t) * wob, np.sin(g) * rz_) for g in np.linspace(a0, a1, n)], [r] * n, m, n=n * 3)
# ---------- Pebblot, tide otter ----------
def pebblot_b(b, f):
    b.mat(body='#8a5a3c', belly='#f0dcb8', patt='#6a4230', nose='#3a2430', whisk='#fff6e4', paw='#6a4230'); S = SZ[f]; o = b.off; H0 = [8, 11.4, 15.2][f]; W = [5.4, 6.4, 7.8][f]; wd = b.sw * .9; c = V(wd * .5, 2.6 + H0, 0) + o; pt = lambda P, N: [('belly', (N[..., 2] > .45) & (np.abs(N[..., 0]) < .72))]
    b.ball(c, (W, H0 * 1.05, W * .9), 'body', paint=pt); b.ball(c - V(0, H0 * .45, .4), (W * 1.16, H0 * .56, W * 1.04), 'body', paint=pt)
    for x in (-1, 1): s = b.sw * x; b.ball(V(x * W * .62, 1.5 + max(0, s) * 2, 2 * S + s * 2.6) + o * .3, V(2.2, 1.3, 3.5) * S, 'paw')
    h = c + V(-wd * .3, H0 + [3, 3.8, 4.8][f], 1 * S) + b.head * .8; H = 5.2 * S; b.ball(h, V(5.7, 4.9, 5.1) * S, 'body', paint=lambda P, N: [('belly', (N[..., 1] < -.12) & (N[..., 2] > .1))]); [b.ball(h + V(x * 4.4, 3, -.6) * S, V(1.5, 1.5, .9) * S, 'patt') for x in (-1, 1)]
    s = h + V(0, -1.3, 4) * S; [b.ball(s + V(x * 1.4, 0, 0) * S, V(1.9, 1.5, 1.7) * S, 'belly') for x in (-1, 1)]; b.ball(s + V(0, 1.3, 1.3) * S, V(1.2, .85, .7) * S, 'nose'); b.eyes(h, 2.9 * S, .9 * S, 4.1 * S, '#3ac0c8')
    if b.mouth: b.mat(gum='#8a2438'); b.ball(s + V(0, -1.4, .3) * S, V(1.5, 1.2, 1.3) * S, 'gum')
    [b.limb([s + V(x * 2.6, k * .5, .6) * S, s + V(x * 5.6, .4 + k * 1.3, -.2) * S], [.26, .12], 'whisk') for x in (-1, 1) for k in (-1, 1)]
    up = b.a.get('lunge', 0) * 4 + b.a.get('cast', 0) * 6 + max(0, b.flap) * .8; st = c + V(0, H0 * .16 + up * .5, W * 1.02 + 1.4 * S)  # both paws hold the stone
    for x in (-1, 1): a = c + V(x * W * .86, H0 * .44, W * .1); b.limb([a, a + V(x * 1.3, -2.6 + up * .3, 2.6) * S, st + V(x * 2.2 * S, 0, .4)], [1.9 * S, 1.6 * S, 1.3 * S], 'body'); b.ball(st + V(x * 2.3 * S, 0, .8 * S), 1.5 * S, 'paw')
    t0 = c + V(0, -H0 * .72, -W * .86); T = [t0, t0 + V(b.tail * .8, -1.2, -3.4) * S, t0 + V(b.tail * 2.2, -.6, -7) * S, t0 + V(b.tail * 3.6, 1.6, -10) * S]; b.limb(T, [2.7 * S, 2.4 * S, 1.8 * S, .7 * S], 'body'); return anchors(h, H, c[1] - o[1] - H0, o, c[1] - o[1] + H0 * .5, T[-1], .6, tail=T, ott=st, S=S, c=c, W=W, H0=H0)
def pebblot_f(b, f, q):  # a stone it has kept since it was small, and the river that comes with it
    b.mat(peb='#9ac0c8', pebd='#5f8a9a', peb2='#c8a8b8', peb3='#a8b88a', wat='#3f9ad8', watl='#a8e4ff').glow('gl', '#7af0ff', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; own = 'ott' in q; S = q.get('S', 1.65); r = [2.3, 3, 3.9][f]
    sp = q['ott'] if own else h + V(0, H * 1.5, H * .1); b.ball(sp + V(0, .3, .5), (r, r * .82, r * .72), 'peb', paint=lambda P, N: [('gl', np.abs(np.sin(N[..., 0] * 3 + N[..., 1] * 5)) > .86)])
    if f == 0: return [b.ball(h + V(x, 6.2 + abs(x) * -.2, 1), .8, 'gl') for x in (0,)]
    if own: c = q['c'] - V(0, q['H0'] * .22, 0); rx_, rz_ = q['W'] * 1.62, q['W'] * 1.5
    else: c = V(0, q['y'] + 2.5, -1 * q['L']) + o; rx_, rz_ = 12.6, 13.6
    ph = b.t * 1.5
    loop(b, c, rx_, rz_, .9 + f * .32, 'wat', .22, 30, .7, t=ph); loop(b, c + V(0, 1 + f * .4, 0), rx_ * 1.02, rz_ * 1.02, .42 + f * .1, 'watl', .22, 30, .7, t=ph)
    if f == 2: loop(b, c + V(0, 6.4, 0), rx_ * .84, rz_ * .84, .95, 'wat', -.26, 30, .6, t=ph + 1); loop(b, c + V(0, 7.6, 0), rx_ * .86, rz_ * .86, .45, 'watl', -.26, 30, .6, t=ph + 1)
    for i, g in enumerate(np.linspace(.3, 5.9, 4 + f * 2)): g += b.t * .1; p = c + V(np.cos(g) * rx_ * 1.04, np.sin(g) * rx_ * .22 + 1.4 + (i % 2) * 1.2, np.sin(g) * rz_ * 1.04); b.ball(p, V(1.5, 1.15, 1.4) * (1 + f * .22) * (1 + .3 * (i % 3 == 0)), ['peb', 'peb2', 'peb3', 'pebd'][i % 4])
    for i in range(3 + f * 2): g = i * 2.4 + .4; p = c + V(np.cos(g) * rx_ * 1.12, 3 + (i * 2.7 + b.t * 2) % (6 + f * 5), np.sin(g) * rz_); b.ball(p, .55 + f * .12, 'watl' if i % 2 else 'gl')
    if f == 2:  # two waves that stand up behind it
        for x in (-1, 1):
            r0 = c + V(x * rx_ * .8, 0, -rz_ * .75); P = [r0, r0 + V(x * 4.5, 8, -2), r0 + V(x * 5 , 17 + b.flap * 2, -1.6), r0 + V(x * 1.5, 23.5 + b.flap * 2, .5), r0 + V(-x * 2.4, 22 + b.flap * 2, 3)]; b.limb(P, [3.4, 3, 2.5, 1.7, .5], 'wat'); b.limb([p + V(x * 1.3, .6, .9) for p in P], [1.3, 1.2, 1.2, 1.2, .8], 'watl'); [b.ball(P[4] + V(-x * k * 1.7, -1.4 * k + b.t, 1), .9 - k * .18, 'watl') for k in (1, 2, 3)]
    if f == 2:  # a little cairn, balanced on its head
        y = h + V(0, H * .95, -H * .15); k = 0
        for j, (w, m) in enumerate(((3.6, 'pebd'), (2.7, 'peb2'), (1.9, 'peb'), (1.1, 'gl'))): y = y + V((-1) ** j * .4, w * .55, 0); b.ball(y, (w, w * .58, w * .9), m); y = y + V(0, w * .5, 0)
# ---------- Bumblit, storm bee ----------
def bumblit_b(b, f):
    b.mat(body='#f2b838', belly='#fff0c0', patt='#3a3560', ruff='#fff4d8', leg='#3a3560'); S = SZ[f]; o = b.off; y = [15, 21, 29][f] + b.t * 1.4 - b.flap; c = V(0, y, -1.5 * S) + o; L_ = [6.6, 7.6, 8.6][f] * S; pt = lambda P, N: [('patt', (np.sin(N[..., 2] * [6, 7.5, 9][f] + 1.1) > .25) & (N[..., 2] < .72))]
    b.ball(c, (5.9 * S, 5.6 * S, L_), 'body', paint=pt); b.limb([c + V(0, -.6, -L_ * .85), c + V(0, -1.4 - b.tail, -L_ * 1.12), c + V(0, -2.6 - b.tail * 1.6, -L_ * (1.36 + .3 * b.a.get('lunge', 0)))], [2.4 * S, 1.5 * S, .2], 'patt')
    h = c + V(0, 1.6 * S, L_ * .98) + b.head * .5; H = 4.9 * S; ruff(b, h + V(0, -.6, -H * .82), H * .84, 13 + f * 3, H * .55, 'ruff', 3, .8); b.ball(h, V(5.1, 4.8, 4.6) * S, 'body'); [b.ball(h + V(x * 3, -1.7, 3) * S, V(1, .8, .7) * S, 'belly') for x in (-1, 1)]; b.eyes(h, 2.5 * S, .5 * S, 3.7 * S, '#5a78f0', glowing=f == 2)
    if b.mouth: b.mat(gum='#8a2438'); b.ball(h + V(0, -2, 3.9) * S, V(1.1, 1.1, .7) * S, 'gum')
    else: b.limb([h + V(-1, -1.9, 4.2) * S, h + V(0, -2.4, 4.3) * S, h + V(1, -1.9, 4.2) * S], [.3 * S] * 3, 'patt')
    for i, z in enumerate((.5, 0, -.45)):
        for x in (-1, 1): a = c + V(x * 3.2 * S, -4.2 * S, z * L_); b.limb([a, a + V(x * 1.6, -2 - b.t * .4, .6) * S, a + V(x * .9, -4 - b.t * .4, 1.4) * S], [1 * S, .8 * S, .5 * S], 'leg')
    T = c + V(0, -.6, -L_); return anchors(h, H, y - 5 * S, o, y + 4.6 * S, T, .7, tail=[T, T - V(0, .6, 1) * S, T - V(0, 1.2, 2) * S, T - V(0, 2, 3) * S], bee=c, S=S, BL=L_)
def bumblit_f(b, f, q):  # feelers of lightning, glass wings, and honeycomb it carries about in case
    b.mat(wing='#bcd8f8', wingl='#eaf6ff', comb='#e08a28', combd='#a85a20', honey='#ffc84a', cl='#8a90b8', cll='#c4cae4').glow('bolt', '#ffe45a', '#ffffff').glow('hon', '#ffb82a', '#fff0b0'); h, H, o = q['h'], q['H'], q['o']; own = 'bee' in q; S = q.get('S', 1.65)
    for x in (-1, 1): p = h + V(x * H * .42, H * .8, 0); zig(b, p, (x * .62, 1, .25 + b.t * .1), 2 + f, 2.4 + f * .8, .75 + f * .22); e = p + V(x * .62, 1, .25) * (4.6 + f * 3.6); b.ball(e, 1 + f * .45, 'bolt')
    a = (q['bee'] + V(0, 4.8 * S, 1.2 * S)) if own else V(0, q['back'], 1 * q['L']) + o; n = [1, 2, 2][f]; sp = [10, 16, 23][f] * (1 if own else .9)
    for x in (-1, 1):
        for k in range(2): L_ = sp * (1 - k * .3); g = .75 - k * .5 + b.flap * .55; r = a + V(x * 1.2, 0, -k * 3 * S); d = V(x * np.cos(g), np.sin(g), -.32 - k * .3); u = V(-x * np.sin(g), np.cos(g), 0); P = [r, r + d * L_ * .45 + u * L_ * .24, r + d * L_ * .85 + u * L_ * .2, r + d * L_, r + d * L_ * .8 - u * L_ * .14, r + d * L_ * .4 - u * L_ * .1]; b.fan(P, 'wing') if hasattr(b, 'fan') else [b.tri(P[0], P[i], P[i + 1], 'wing' if i % 2 else 'wingl', .04) for i in range(1, 5)]; [b.limb([r, P[j]], [.45 + f * .12, .2], 'wingl') for j in (2, 4)]
    if f:  # comb
        c = (q['bee'] + V(0, 5.2 * S, -q['BL'] * .42)) if own else V(0, q['back'] + 1, -5 * q['L']) + o; r = [0, 2.5, 3][f]
        for i, (u, w) in enumerate([(0, 0), (1, .5), (-1, .5), (0, 1), (1, 1.5), (-1, 1.5), (0, 2)][:3 if f == 1 else 7]):
            p = c + V(u * r * 1.62, .6 * r + w * r * 1.05 - abs(u) * .8, -w * r * 1.3); pts = [p + V(np.cos(g) * r, np.sin(g) * r * .8 * .7, -np.sin(g) * r * .75) for g in np.arange(6) * 1.0472]; top = [z + V(0, 1.2, .6) for z in pts]
            for j in range(6): b.quad(pts[j], pts[(j + 1) % 6], top[(j + 1) % 6], top[j], 'combd'); b.limb([top[j], top[(j + 1) % 6]], [.6, .6], 'comb')
            b.ball(p + V(0, .7, .3), (r * .72, r * .4, r * .6), 'hon')
    if f == 2:  # and a small cloud under it, which is working very hard
        c = (q['bee'] - V(0, 7.6 * S, 0)) if own else V(0, max(5, q['y'] - 7), -8 * q['L']) + o; W = 1 if own else .66
        for i, (x, z, r) in enumerate([(-9, 0, 4), (-4.4, 2, 5), (1.4, 1, 5.6), (7, 0, 4.6), (11, -1, 3), (-1, -4, 5), (4, -4.4, 4.4)]): b.ball(c + V(x * W, np.sin(i * 2 + b.t) * .6, z * W), r * W, 'cl' if i % 2 else 'cll')
        [zig(b, c + V(x * W, -2.4, 1), (x * .04, -1, .2), 2, 3.4, .9) for x in ((-5, 6) if own else (0,))]
# ---------- Thimblet, iron mouse ----------
def thimblet_b(b, f):
    b.mat(body='#a99aa8', belly='#f4e6e0', patt='#85788c', inner='#f0a0a0', nose='#e8707a', whisk='#ffffff', tail='#e8a8a0', cloth='#3f6aa8', clothd='#2f4f86'); S = SZ[f]; o = b.off; H0 = [6.6, 9.8, 13.4][f]; W = [5.2, 6.2, 7.6][f]; wd = b.sw * .8; c = V(wd * .4, 2.4 + H0, 0) + o; pt = lambda P, N: [('belly', (N[..., 2] > .5) & (np.abs(N[..., 0]) < .66))]
    b.ball(c, (W, H0 * 1.02, W * .9), 'body', paint=pt); b.ball(c - V(0, H0 * .4, 0), (W * 1.16, H0 * .58, W * 1.06), 'body', paint=pt)
    for x in (-1, 1): s = b.sw * x; b.ball(V(x * W * .6, 1.3 + max(0, s) * 2, 1.8 * S + s * 2.6) + o * .3, V(1.8, 1.1, 3) * S, 'tail')
    if f: b.ball(c + V(0, H0 * .30, 0), (W * 1.03, H0 * .52, W * .97), 'cloth', paint=lambda P, N: [('clothd', (N[..., 1] < -.55))])
    h = c + V(-wd * .3, H0 + [3.2, 4, 5][f], 1 * S) + b.head * .8; H = 5 * S; b.ball(h, V(5.2, 4.7, 5) * S, 'body'); s = h + V(0, -1.3, 4.4) * S; b.ball(s, V(2.5, 1.9, 2.4) * S, 'belly'); b.ball(s + V(0, .7, 2.1) * S, V(.95, .8, .7) * S, 'nose')
    for x in (-1, 1): e = h + V(x * 5.2, 4.2 + b.t * .2, -1) * S; b.ball(e, V(3.6, 3.7, 1.1) * S, 'body'); b.ball(e + V(0, -.1, .7) * S, V(2.6, 2.7, .8) * S, 'inner'); [b.limb([s + V(x * 1.6, k * .5, 1) * S, s + V(x * 5, .6 + k * 1.5, .2) * S], [.25, .12], 'whisk') for k in (-1, 1)]
    b.eyes(h, 2.6 * S, .9 * S, 4 * S, '#5aa0e8')
    if b.mouth: b.mat(gum='#8a2438'); b.ball(s + V(0, -1.5, .8) * S, V(1.2, 1, 1) * S, 'gum')
    t0 = c + V(0, -H0 * .7, -W * .9); T = [t0, t0 + V(2 + b.tail, -1, -3.4) * S, t0 + V(3.6 + b.tail * 1.6, 1.2, -6.4) * S, t0 + V(2.4 + b.tail * 2.6, 5, -8) * S]; b.limb(T, [1.1 * S, .9 * S, .75 * S, .4 * S], 'tail')
    up = b.a.get('lunge', 0) * 2 + b.a.get('cast', 0) * 5; hd = {}
    for x in (-1, 1): a = c + V(x * W * .84, H0 * .46, W * .1); e = a + V(x * 2.2, -3 + up * (1 if x > 0 else .3), 3.4 + b.a.get('lunge', 0) * 3) * S; b.limb([a, a + V(x * 1.8, -2 + up * .3, 1.2) * S, e], [1.7 * S, 1.5 * S, 1.1 * S], 'cloth' if f else 'body'); b.ball(e, 1.4 * S, 'tail'); hd[x] = e
    return anchors(h, H, c[1] - o[1] - H0, o, c[1] - o[1] + H0 * .5, T[-1], .6, tail=T, mouse=hd, S=S, c=c, W=W, H0=H0)
def thimblet_f(b, f, q):  # a thimble for a helmet, a needle for a sword, and everything else out of the sewing box
    b.mat(th='#dbe4f6', thd='#93a0c0', band='#e8c050', ndl='#eef4ff', red='#d8485a', redd='#a83048', wood='#c89058', teal='#3fae9a', pin='#d0d8e8').glow('gl', '#ffffff', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; own = 'mouse' in q; S = q.get('S', 1.65); l = b.a.get('lunge', 0)
    t0 = h + V(0, H * .62, -H * .1); r = H * .62; hh = H * [.95, 1.05, 1.15][f]; dm = lambda P, N: [('thd', (np.sin(P[..., 1] * 2.1) * np.sin(np.arctan2(N[..., 0], N[..., 2]) * 9) > .55))]
    b.limb([t0, t0 + V(0, hh * .55, 0), t0 + V(0, hh, 0)], [r, r * .9, r * .74], 'th', paint=dm, flat=(1, .5, 1)); loop(b, t0 + V(0, -r * .3, 0), r * 1.06, r * 1.06, .7 + f * .2, 'band', 0, 22)
    def spool(p, ax, R0, L_, m, md):  # a wooden reel with thread on it
        ax = ax / np.linalg.norm(ax); b.limb([p - ax * L_, p + ax * L_], [R0 * .82] * 2, m, paint=lambda P, N: [(md, np.sin((P @ ax) * 3) > .35)]); [b.limb([p + ax * L_ * s, p + ax * (L_ * s + .5 * s)], [R0, R0], 'wood', flat=(1, 1, .5) if abs(ax[2]) > .7 else (.5, 1, 1) if abs(ax[0]) > .7 else (1, .5, 1)) for s in (-1, 1)]
    if own: g = q['mouse'][1]; d = V(.25 - l * .1, 1 - l * .9 + b.a.get('cast', 0) * .2, .25 + l * 1.5); d = d / np.linalg.norm(d); L_ = [9, 15, 22][f]; b.limb([g - d * L_ * .22, g + d * L_ * .4, g + d * L_], [.55 + f * .2, .6 + f * .22, .15], 'ndl'); e = g - d * L_ * .3; b.ball(e, .9 + f * .35, 'ndl'); b.limb([e, e + V(1, -2, -1) * S, e + V(-1 + b.tail, -4, -2) * S], [.4 + f * .1] * 3, 'red'); b.ball(g + d * L_, .5 + f * .2, 'gl')
    else: [b.limb([V(x * 5, q['back'] - 2, -3 * q['L']) + o, V(x * 9, q['back'] + 20, -8 * q['L']) + o], [1, .2], 'ndl') for x in (-1, 1)]; [b.ball(V(x * 9, q['back'] + 20, -8 * q['L']) + o, .9, 'gl') for x in (-1, 1)]
    if f == 0: return
    if own and f: g = q['mouse'][-1]; R0 = [0, 4.4, 6.6][f]; p = g + V(-1, .5, 1.6) * S; b.ball(p, (R0, R0, R0 * .3), 'red', paint=lambda P, N: [('band', (np.abs(P[..., 0] - p[0] * b.k) < .1))]); [b.ball(p + V(x, y, R0 * .3) * (R0 * .27 if 0 else 1), .8 + f * .15, 'redd') for x, y in ((-1.3, 1.3), (1.3, 1.3), (-1.3, -1.3), (1.3, -1.3))]; [b.ball(p + V(np.cos(a) * R0, np.sin(a) * R0, 0), .65 + f * .16, 'band') for a in np.linspace(0, 6.28, 13)]
    bk = q['c'] + V(0, q['H0'] * .3, -q['W'] * 1.15) if own else V(0, q['back'] + 2, -2 * q['L']) + o; ax = V(1, 0, 0); spool(bk, ax, 3 + f * .8, 3.4 + f * 1.2, 'red', 'redd')
    if f == 2: spool(bk + V(0, 6.6, -.4), ax, 3.2, 4.2, 'teal', 'th'); P = [bk + V(4, 0, -3), bk + V(9 + b.tail, 4, -5), bk + V(7, 12 + b.t, -3), bk + V(12 + b.tail * 1.5, 17, -5), bk + V(9, 23, -4)]; b.limb(P, [.6] * 5, 'red'); [b.limb([t0 + V(x * r * .7, hh * .6, 0), t0 + V(x * r * 1.6, hh * 1.5, -1), t0 + V(x * r * 1.9, hh * 1.1, -3)], [1.5, 1.2, .3], 'red' if x > 0 else 'teal') for x in (-1, 1)]
    for i, a in enumerate(np.linspace(-.9, .9, 1 + f * 2)): p = t0 + V(np.sin(a) * r * .5, hh * 1.0, -r * .2); e = p + V(np.sin(a) * 1, 1, -.2) * (3 + f * 1.6); b.limb([p, e], [.3 + f * .08] * 2, 'pin'); b.ball(e, .9 + f * .3, ['red', 'teal', 'band'][i % 3])
BEASTS = {'pebblot': Kind(pebblot_b, pebblot_f, '#8a5a3c', '#3f9ad8', 4), 'bumblit': Kind(bumblit_b, bumblit_f, '#f2b838', '#3a3560', 2), 'thimblet': Kind(thimblet_b, thimblet_f, '#a99aa8', '#c4cbdc', 3)}
SIZE = {'pebblot': [1.12, 1.24, 1.36], 'bumblit': [1.1, 1.2, 1.3], 'thimblet': [1.12, 1.24, 1.34]}
