"""Four from the valley where lost things go: a raccoon, a peacock, a skunk and a dormouse."""
from beast import *
from beasts2 import ears, ruff, R_
from beasts6 import SZ, loop
def slab(b, c, sx, sy, sz, m, top=None, side=None):  # a box, seen from any side
    P = lambda x, y, z: V(*c) + V(x * sx, y * sy, z * sz)
    for q, k in (((P(-1, -1, 1), P(1, -1, 1), P(1, 1, 1), P(-1, 1, 1)), m), ((P(1, -1, -1), P(-1, -1, -1), P(-1, 1, -1), P(1, 1, -1)), m), ((P(1, -1, 1), P(1, -1, -1), P(1, 1, -1), P(1, 1, 1)), side or m), ((P(-1, -1, -1), P(-1, -1, 1), P(-1, 1, 1), P(-1, 1, -1)), side or m), ((P(-1, 1, 1), P(1, 1, 1), P(1, 1, -1), P(-1, 1, -1)), top or m)): b.quad(*q, k); b.quad(*q[::-1], k)
def key(b, p, L_, m, d=(0, -1, 0), r=1):  # an old iron key hanging by its loop
    d = V(*d) / np.linalg.norm(d); p = V(*p); e = p + d * L_; [b.ball(p + V(np.cos(g) * L_ * .24, np.sin(g) * L_ * .24, 0), .55 * r + .1, m) for g in np.arange(8) * .785]; b.limb([p + d * L_ * .2, e], [.5 * r, .5 * r], m); [b.limb([p + d * L_ * k, p + d * L_ * k + V(L_ * .24, 0, L_ * .1)], [.45 * r, .45 * r], m) for k in (.78, .98)]
# ---------- Scrumble, shade raccoon ----------
def scrumble_b(b, f):
    b.mat(body='#7d7a90', belly='#e4dcd6', patt='#2f2a40', leg='#3a3448', inn='#efe4dc', nose='#1c1626', tail2='#c4bccb'); S = SZ[f]; q = quadruped(b, f, long=[.7, .8, .94][f], fat=[1.06, 1.14, 1.24][f], neck=[(3, 3.4), (3.8, 4), (5, 4.8)][f], head=[1.14, 1.2, 1.34][f], leglen=[-3.6, -2.4, -.8][f], legr=[2.3, 2.6, 3.1][f], snout=(2.5, 2.0, 3.6), tail=(8, 3, 0), claw=None, foot='leg'); h, H, o = q['h'], q['H'], q['o']; lo = [.7, .8, .94][f]; fa = [1.06, 1.14, 1.24][f]
    for i, (x, z) in enumerate([(-4.6, 7 * lo), (4.6, 7 * lo), (-4.6, -6.5 * lo), (4.6, -6.5 * lo)]): b.leg(x * fa, q['y'] - 3.4, z, i, 'leg', [2.4, 2.75, 3.3][f], 'leg')
    for x in (-1, 1):
        b.ball(h + V(x * H * .5, H * .18, H * .56), (H * .46, H * .30, H * .36), 'patt'); b.ball(h + V(x * H * .46, H * .56, H * .5), (H * .34, H * .13, H * .26), 'inn'); b.ball(h + V(x * H * .72, -H * .3, H * .34), (H * .34, H * .28, H * .4), 'belly')
        e = h + V(x * H * .72, H * .84 - b.hurt * 2, -H * .05); b.ball(e, (H * .32, H * .36, H * .16), 'body'); b.ball(e + V(0, -.2, H * .1), (H * .2, H * .23, H * .1), 'inn')
    b.ball(h + V(0, -H * .1, H * 1.32), (H * .19, H * .14, H * .12), 'nose'); b.eyes(h, H * .46, H * .2, H * .82, '#ffd25a', lid='#1c1626')
    n = 7; t0 = V(0, q['y'] + 1.2, -9 * q['L']) + o * .7; T = [t0 + V(b.tail * .5 * i, [0, .4, 1.6, 3.6, 6.4, 9.6, 12.4, 14.6][i] * S * .72, -[0, 3.2, 6.2, 8.8, 10.6, 11.4, 11.2, 10.4][i] * S * .72) for i in range(n + 1)]
    for i in range(n): b.limb([T[i], T[i + 1]], [(2.3 + np.sin((i + .6) / n * 3) * 2.0) * S * .86, (2.3 + np.sin((i + 1.6) / n * 3) * 1.8) * S * .86], 'patt' if i % 2 else 'tail2')
    q['tip'] = T[-1]; q['tail'] = [T[1], T[3], T[5], T[7]]; q['coon'] = 1; q['S'] = S; return q
def scrumble_f(b, f, q):  # everything it has ever found, in case somebody comes back for it
    b.mat(sack='#a5783f', sackd='#7a5630', patch='#c9564a', patchb='#4f8fa8', rope='#e8cf98', key='#c9a24a', keyd='#9a9ab4', but='#e8604a', butb='#5ab0c8', butg='#7fb85a', wood='#8a5a3a', cloth='#4a3a6e', clothl='#6a549a', umb='#d8506a', umbl='#f49aa0').glow('lam', '#b48aff', '#f2e6ff').glow('wsp', '#9a6cff', '#e8dcff'); h, H, o = q['h'], q['H'], q['o']; own = 'coon' in q; S = q.get('S', 1.65); r_ = R_(5); L_ = q['L']; by = q['back']
    n0 = h + V(0, -H * .8, H * .1)
    if own: loop(b, n0 - V(0, .6, 1), H * .82, H * .78, .5 + f * .15, 'rope', .1, 18); key(b, n0 + V(0, -H * .3, H * .74), 3.6 + f * 1.4, 'key', r=1 + f * .35)
    c = V(0, by, -1.6 * L_) + o
    if f == 0: b.ball(c + V(0, 1.8, 0), (4, 3.6, 4), 'sack'); b.ball(c + V(0, 5.2, .3), (1.6, 1.1, 1.6), 'rope'); b.ball(c + V(0, 6.6, .4), (2.2, 1.2, 2), 'sack'); b.ball(c + V(3.2, 2.2, 1.6), (.8, 1.3, 1.3), 'patch'); b.ball(c + V(-3.2, 2.2, 1.6), (.8, 1.3, 1.3), 'patchb'); return
    R0 = [0, 6.4, 8.6][f]; k = c + V(0, R0 * .62, 0)
    if f == 2:  # the mantle: a cloak of patches, sewn all over with buttons and keys
        for x in (-1, 1):
            for i in range(7):
                z = (6.4 - i * 2.3) * L_; a0 = V(x * 3.4, by + 1.2, z) + o; w = 1.6 + b.t * .5 * (i % 2); m1 = V(x * 10.4, by - 3.4, z - .6) + o; e0 = V(x * (11.6 + w * .4), by - 11.5 - (i % 2) * 1.6, z - 1) + o; b.limb([a0, m1, e0], [2.3, 2.1, 1.2], ['cloth', 'clothl'][i % 2], flat=(.7, 1, 1.1))
                for j, t in enumerate((.3, .62, .92)): p = (a0 * (1 - t) ** 2 + 2 * m1 * t * (1 - t) + e0 * t * t) + V(x * 2.4, 1.2, 0); b.ball(p, (.6, 1.05, 1.05), ['but', 'key', 'butb', 'butg', 'keyd'][(i * 2 + j * 3) % 5])
                if i % 2 == 0: key(b, e0 + V(x * .6, -.4, 0), 4.4, 'key' if i % 4 else 'keyd', r=1.3)
    b.ball(k, (R0, R0 * .92, R0 * .96), 'sack', paint=lambda P, N: [('sackd', np.sin(P[..., 0] * 1.1 + P[..., 1] * .5) > .86)]); tp = k + V(0, R0 * .86, 0); b.ball(tp, (R0 * .52, 1.2, R0 * .5), 'rope')
    for g in np.arange(8) * .785: b.limb([tp, tp + V(np.cos(g) * R0 * .62, R0 * .42, np.sin(g) * R0 * .56)], [1.2 + f * .3, .8], 'sack')
    for x, m in ((1, 'patch'), (-1, 'patchb')): b.ball(k + V(x * R0 * .9, -.4, R0 * .2), (R0 * .16, R0 * .34, R0 * .34), m)
    u = tp + V(-.4, 0, -1.6); e = u + V(-1.6, R0 * 1.5, -3 - f * 1.4); b.limb([u, e], [.5, .45], 'wood'); b.ball(e, (3 + f, 1.8 + f * .5, 3 + f), 'umb', paint=lambda P, N: [('umbl', np.sin(np.arctan2(N[..., 0], N[..., 2]) * 5) > .3)]); b.limb([e, e + V(0, 3 + f * .6, 0)], [.45, .2], 'wood')  # an umbrella
    s = tp + V(2.6, .4, 1.6); b.limb([s, s + V(1.4, R0 * .8, .8)], [.55, .5], 'keyd'); b.ball(s + V(1.8, R0 * 1.0, 1), (1.4 + f * .3, 2 + f * .4, .7), 'keyd')  # a spoon
    if f == 2:
        a = tp + V(3.4, -.4, 3.4); p1 = a + V(1.4, 11, 4); p2 = p1 + V(0, 1.6, 6); b.limb([a, p1, p1 + V(0, 2.8, 2.6), p2], [1, .85, .75, .6], 'wood'); l = p2 + V(0, -4.4 + b.t * .4, 0); b.limb([p2, l + V(0, 2, 0)], [.3, .3], 'rope'); b.ball(l, (2.3, 2.7, 2.3), 'lam'); b.ball(l + V(0, 2.6, 0), (2.2, .7, 2.2), 'patt' if own else 'wood'); b.ball(l - V(0, 2.6, 0), (2, .6, 2), 'wood')
    for i in range(3 + f * 4): g = i * 2.4; b.ball(c + V(np.cos(g) * (R0 + 5), 4 + (i * 4.1 + b.t * 2) % (10 + f * 9), np.sin(g) * R0), .6 + f * .16, 'wsp')
# ---------- Winklet, star peacock ----------
def winklet_b(b, f):
    b.mat(body='#3a4f9e', belly='#6f9ad8', patt='#232a5e', leg='#a88a6a', beak='#e8c070', wing='#5a78c8', wing2='#2f3f86', cheek='#fff2d8'); o = b.off; L_ = [5, 8, 11.5][f]; S = [1, 1.24, 1.56][f]
    for x in (-1, 1): s = b.sw * x; b.limb([V(x * 2, L_ + 1, 0) + o, V(x * 2.1, L_ * .52, -1 - s) + o * .5, V(x * 2.1, 1, 1 + s * 3.4)], [1.3, 1, .85], 'leg'); [b.limb([V(x * 2.1, 1, 1 + s * 3.4), V(x * 2.1 + c * 1.9, .7, 4 + s * 3.4 - abs(c))], [.8, .4], 'leg') for c in (-1, 0, 1)]
    c = V(0, L_ + 4.6 * S, -.4) + o; b.ball(c, V(5, 5, 6.6) * S, 'body', paint=belly('belly', -.35)); b.ball(c + V(0, 1.4, 4) * S, V(4, 4.6, 3.6) * S, 'body', paint=lambda P, N: [('belly', N[..., 2] > .72)]); nk = [2.6, 7, 11][f]; h = c + V(0, 4.6 * S + nk, 5.2 * S) + b.head * 1.1
    b.limb([c + V(0, 2.2, 3.6) * S, c + V(0, 2.8 * S + nk * .4, 6.4 * S), h - V(0, 2, .6), h], [3.6 * S, 2.7 * S, 2.1 * S, 2.3], 'body', paint=lambda P, N: [('belly', N[..., 2] > .8)]); k = [1.24, 1.16, 1.26][f]; b.ball(h, V(3.7, 3.5, 3.8) * k, 'body'); [b.ball(h + V(x * 2.5 * k, .3, 1.7 * k), V(1.4, 1.5, 1.6) * k, 'cheek') for x in (-1, 1)]; bl = [3.4, 4.6, 6][f]; op = b.mouth * 1.4
    b.limb([h + V(0, -.2, 2.8 * k), h + V(0, -.8 + op * .5, 2.6 * k + bl)], [1.5 * k, .4], 'beak'); b.limb([h + V(0, -1.1, 2.6 * k), h + V(0, -1.5 - op, 2.2 * k + bl * .85)], [1.1 * k, .35], 'beak'); b.eyes(h, 2.8 * k, .8, 2.2 * k, '#ffd86a')
    for x in (-1, 1):
        up = b.flap * .5; s0 = c + V(x * 4.2, 1.8, 1.4) * S
        for i in range(5): t = i / 4; b.leaf(s0 + V(0, -t * 1.6, -t * 2) * S, V(x * (.3 + up * .7), up * .9 - t * .5 - .1, -.9), (9 - t * 2.6) * S, 1.8 * S, 'wing' if i % 2 else 'wing2', .04)
    t0 = c + V(0, 1.4, -6) * S; return anchors(h, 3.9 * k, L_ + 2, o, c[1] - o[1] + 4.6 * S, t0 + V(0, 1 + b.tail, -5) * S, .8, c=c, S=S, pea=1)
def winklet_f(b, f, q):  # a fan, and on the fan there is a sky, and it is always the right sky for tonight
    b.mat(fan='#24306e', fanl='#3c55a8', quill='#e8c070', rim='#b08ae8').glow('eye', '#ffdc78', '#ffffff').glow('halo', '#6ac0ff', '#e8f8ff').glow('st', '#ffffff', '#ffffff').glow('ln', '#8ab8ff', '#dff0ff'); h, H, o = q['h'], q['H'], q['o']; own = 'pea' in q; S = q.get('S', 1.56); r_ = R_(12)
    for i in range(3 + (f > 0) * 2): g = (i - (1 + (f > 0))) * .34; a = h + V(0, H * .8, -.6); e = a + V(np.sin(g) * (4 + f * 2.4), np.cos(g) * (4 + f * 2.4), -1.4); b.limb([a, e], [.4 + f * .08, .3], 'quill'); b.ball(e, .95 + f * .3, 'eye')
    c = (q['c'] + V(0, 1.6, -5) * S) if own else V(0, q['back'] - 1, -5.4 * q['L']) + o; sp = .06 * b.t + b.flap * .06
    if f == 0:
        for i in range(5): g = (i - 2) * (.36 + sp); d = V(np.sin(g), np.cos(g) * .92, -.62); b.leaf(c, d, 10.5, 2.2, 'fan' if i % 2 else 'fanl', .03); b.leaf(c, d, -.01 + 10.5, -2.2, 'fan' if i % 2 else 'fanl', .03); b.ball(c + d * 8.2 + V(0, 0, .5), 1.7, 'halo'); b.ball(c + d * 8.2 + V(0, 0, 1.4), 1, 'eye')
        return
    n, L_ = [(0, 0), (9, 19), (13, 29)][f]; sw = [0, 2.3, 2.75][f]; P = []
    for ring, (k, wd) in enumerate([(1, 1), (.68, .8)][:f]):
        N = n - ring * 2
        for i in range(N):
            g = (i / (N - 1) - .5) * (sw + sp) * (1 - ring * .08); d = V(np.sin(g), np.cos(g) * .96 + .1, -.34 + ring * .22); d = d / np.linalg.norm(d); l = L_ * k; w = l * .13 * wd + .9
            for u in (w, -w): b.leaf(c, d, l, u, ['fan', 'fanl'][(i + ring) % 2], .03 + ring * .03)
            b.limb([c, c + d * l * .92], [.55, .35], 'quill'); e = c + d * l * .84 + V(0, 0, .8 + ring * .6); b.ball(e, w * .86, 'rim'); b.ball(e + V(0, 0, w * .4), w * .66, 'halo'); b.ball(e + V(0, 0, w * .72), w * .4, 'eye'); P.append(e)
    m = n // 2; J = [P[i] + V(0, 0, 1.4) for i in (1, 3, 4, 6, 7)] if f == 1 else [P[i] + V(0, 0, 1.6) for i in (1, 3, n + 3, 5, 7, n + 7, 9, 11)]
    for a, e in zip(J, J[1:]): b.limb([a, e], [.3, .3], 'ln')
    for i in range(8 + f * 10): g = (r_.random() - .5) * sw; d = V(np.sin(g), np.cos(g), -.2); b.ball(c + d * L_ * (.25 + r_.random() * .95) + V(0, 0, 1.5), .42 + r_.random() * .4, 'st')

# ---------- Whifflet, venom skunk ----------
def whifflet_b(b, f):
    b.mat(body='#3a3148', belly='#f6efe4', patt='#f6efe4', leg='#2a2236', inn='#d8a0b8', nose='#e88a9a', pl='#5a4a70'); S = SZ[f]; q = quadruped(b, f, long=[.72, .84, .98][f], fat=[1, 1.04, 1.12][f], neck=[(3, 3.8), (4, 4.4), (5.4, 5)][f], head=[1.04, 1.1, 1.2][f], leglen=[-3.8, -2.6, -1][f], legr=[2.2, 2.5, 3][f], snout=(2.4, 1.9, 4), tail=(8, 3, 0), claw=None, foot='leg', paint=lambda P, N: [('patt', (np.abs(np.abs(N[..., 0]) - .32) < .17) & (N[..., 1] > .2))]); h, H, o = q['h'], q['H'], q['o']
    b.limb([h + V(0, H * .5, H * .9), h + V(0, H * .92, H * .3), h + V(0, H * .9, -H * .5)], [H * .13, H * .2, H * .24], 'patt'); b.ball(h + V(0, -H * .1, H * 1.36), (H * .18, H * .14, H * .12), 'nose'); b.eyes(h, H * .54, H * .24, H * .74, '#c07aff')
    for x in (-1, 1): e = h + V(x * H * .7, H * .74 - b.hurt * 2, -H * .1); b.ball(e, (H * .27, H * .28, H * .16), 'body'); b.ball(e + V(0, -.1, H * .1), (H * .17, H * .17, H * .1), 'inn'); b.ball(h + V(x * H * .7, -H * .2, H * .46), (H * .22, H * .16, H * .2), 'inn')
    t0 = V(0, q['y'] + 2, -8.4 * q['L']) + o * .7; T = [t0 + V(b.tail * .6 * i, [0, 4, 9.4, 14.4, 17, 15.4][i] * S * .84, -[0, 4.4, 6.6, 5.8, 2.2, -2][i] * S * .84) for i in range(6)]
    for i in range(5): r0, r1 = [2.4, 4.2, 5.4, 5.6, 4.4, 2][i] * S * .8, [2.4, 4.2, 5.4, 5.6, 4.4, 2][i + 1] * S * .8; b.limb([T[i], T[i + 1]], [r0, r1], 'body'); b.limb([T[i] + V(0, r0 * .3, -r0 * .5), T[i + 1] + V(0, r1 * .45, -r1 * .35)], [r0 * .7, r1 * .72], 'patt')
    q['tip'] = T[-1]; q['tail'] = [T[1], T[2], T[3], T[4]]; q['sku'] = 1; q['S'] = S; return q
def whifflet_f(b, f, q):  # scent bottles, with a label on each. You are meant to ask before you smell one
    b.mat(brass='#d8a84a', brassd='#a87838', bulb='#e0607a', rub='#6a4a5a', cork='#c89a6a', strap='#9a5a3a', glass='#8ad8c0', glassb='#f0a0d0', glassc='#b0a0ff').glow('ma', '#c06aff', '#f6dcff').glow('mb', '#9ae060', '#f4ffd8').glow('mc', '#ff8ac8', '#ffe8f6'); h, H, o = q['h'], q['H'], q['o']; own = 'sku' in q; S = q.get('S', 1.65); by, L_ = q['back'], q['L']
    def bottle(p, r, g, m):  # a round bottle with something bright in it
        p = V(*p); b.ball(p, r, g); b.ball(p + V(0, -r * .15, r * .42), (r * .66, r * .6, r * .62), m); [b.ball(p + V(x * r * .5, -r * .15, 0), (r * .56, r * .58, r * .6), m) for x in (-1, 1)]; b.limb([p + V(0, r * .8, 0), p + V(0, r * 1.5, 0)], [r * .34, r * .3], g); b.ball(p + V(0, r * 1.6, 0), (r * .46, r * .24, r * .46), 'brass')
    def puff(p, r, m, n=5, sd=1):
        r_ = R_(sd); [b.ball(p + V(r_.normal() * r * .7, r_.normal() * r * .5, r_.normal() * r * .5), r * (.4 + r_.random() * .4), m) for _ in range(n)]
    c = V(0, by + .6, -1 * L_) + o; tp = q['tip'] if own else V(0, by + 16, -10) + o
    if f == 0: bottle(c + V(0, 2.6, 0), 2.7, 'glassb', 'ma'); [b.limb([c + V(x * 1.6, 1.4, 0), c + V(x * 5, -3.6, 0)], [.6, .6], 'strap') for x in (-1, 1)]; [puff(tp + V((i - 1) * 2, 4 + i * 2.6 + b.t, 1), 1.5 - i * .3, 'ma', 2, i) for i in range(2)]; return
    for z in (3 * L_, -4.6 * L_):
        for x in (-1, 1): b.limb([c + V(x * 1, .6, z), c + V(x * 6.6, -2.4, z), c + V(x * 6.4, -8, z)], [.8, .8, .7], 'strap')
    for x in (-1, 1): bottle(V(x * (8 + f), by - 4.6, 1.6 * L_) + o, 2.6 + f * .6, 'glass', 'mb'); bottle(V(x * (8 + f), by - 4.4, -4.6 * L_) + o, 2.3 + f * .6, 'glassc', 'mc')
    R0 = [0, 4.6, 6.6][f]; p = c + V(0, R0 + .6, -.6); bottle(p, R0, 'glassb', 'ma'); nk = p + V(0, R0 * 1.7, 0); b.limb([nk, nk + V(0, 1, 2.6 + f)], [1.1 + f * .3, .9 + f * .2], 'brass'); b.limb([nk, nk + V(0, .6, -3), nk + V(0, -1.6, -5 - f * 1.4)], [.75, .7, .7], 'rub'); b.ball(nk + V(0, -3.2 - f * .6, -6.4 - f * 1.8), (2.2 + f * .7, 2 + f * .7 - b.t * .3, 2.8 + f * .7), 'bulb')  # the squeezer
    for i in range(3 + f * 2): t = (i + b.t * .5) / (3 + f * 2); puff(nk + V(np.sin(i * 1.7) * (2 + t * 6), 2 + t * (10 + f * 9), 4 + f + t * 5), 1.6 + t * (2 + f * 1.2), ['ma', 'mc', 'ma', 'mb'][i % 4], 3, i + 3)
    if f == 2:
        for i, m in enumerate(['mb', 'mc', 'ma', 'mc', 'mb']): g = i / 5 * 6.283 + b.t * .2; puff(tp + V(np.cos(g) * 7, 3 + np.sin(g * 2) * 3, np.sin(g) * 4), 2.7, m, 4, i + 11)
        loop(b, p, R0 * 1.12, R0 * 1.1, .7, 'brass', 0, 28); [bottle(c + V(x * 7.4, 2.4, -7 * L_), 2.3, 'glass', 'mc') for x in (-1, 1)]
# ---------- Windlet, iron dormouse ----------
def windlet_b(b, f):
    b.mat(body='#c79a5e', belly='#fbeed4', patt='#8a6038', inn='#f0a898', nose='#5a3230', paw='#f0c0a0', whisk='#fff6e4'); S = SZ[f]; o = b.off; H0 = [6.4, 9.2, 12.6][f]; W = [6, 7.4, 9.4][f]; wd = b.sw * .9; c = V(wd * .5, 2 + H0, 0) + o; pt = lambda P, N: [('belly', (N[..., 2] > .5) & (np.abs(N[..., 0]) < .7))]
    b.ball(c, (W, H0, W * .94), 'body', paint=pt); b.ball(c - V(0, H0 * .4, 0), (W * 1.12, H0 * .6, W * 1.08), 'body', paint=pt)
    for x in (-1, 1): s = b.sw * x; b.ball(V(x * W * .62, 1.6 + max(0, s) * 1.6, 3.6 * S + s * 2) + o * .3, V(2, 1.4, 3.4) * S, 'paw')
    h = c + V(-wd * .3, H0 * .9 + [2.8, 3.4, 4][f], 1.6 * S) + b.head * .6; H = 5.6 * S; b.ball(h, V(5.7, 5.1, 5.2) * S, 'body'); b.ball(h + V(0, -1.6, 3.2) * S, V(3.6, 2.6, 3) * S, 'belly'); b.ball(h + V(0, -.9, 6.1) * S, V(1, .8, .7) * S, 'nose'); b.eyes(h, 2.9 * S, .7 * S, 4 * S, '#6a4aa0', big=1 if f == 0 else 0)
    for x in (-1, 1):
        e = h + V(x * 4.7, 4.6 - b.hurt * 2, -.6) * S; b.ball(e, V(3.4, 3.5, 1.2) * S, 'body'); b.ball(e + V(0, 0, .7) * S, V(2.4, 2.5, .8) * S, 'inn')
        for k in (-1, 0, 1): b.limb([h + V(x * 2.2, -1.4 + k * .5, 5) * S, h + V(x * 6.4, -1.2 + k * 1.5, 4.4) * S], [.24, .16], 'whisk')
        l, ca = b.a.get('lunge', 0), b.a.get('cast', 0); a = c + V(x * W * .8, H0 * .4, W * .4); e = a + V(-x * 1.2, -1.6 + ca * 5 + l * 2, 3.4 + l * 3) * S; b.limb([a, (a + e) / 2 + V(x * 1.2, -.6, 0) * S, e], [1.7 * S, 1.4 * S, 1.2 * S], 'body'); b.ball(e, 1.35 * S, 'paw')
    if b.mouth: b.mat(gum='#8a2438'); b.ball(h + V(0, -2.9, 5) * S, V(1.2, 1, .8) * S, 'gum')
    else: b.limb([h + V(-.5, -2.1, 5.9) * S, h + V(-.5, -3, 5.7) * S], [.5 * S, .4 * S], 'belly')
    t0 = c + V(0, -H0 * .6, -W * .9); T = [t0, t0 + V(b.tail * 2, -.4, -5) * S, t0 + V(b.tail * 4, 2, -9.4) * S, t0 + V(b.tail * 5, 6, -11.6) * S]; b.limb(T, [1.7 * S, 1.8 * S, 2 * S, 1 * S], 'body', paint=lambda P, N: [('patt', np.abs(N[..., 0]) < .25)]); return anchors(h, H, c[1] - o[1] - H0, o, c[1] - o[1] + H0 * .6, T[-1], .7, tail=T, dor=1, S=S, c=c, W=W, H0=H0)
def windlet_f(b, f, q):  # somebody has to keep the time. It sleeps at the half hours
    b.mat(brass='#e0ac4a', brassd='#a87434', steel='#a8b0c4', steeld='#707890', case='#8a4a34', casel='#b0683f', cased='#5e3028', hand='#2a2038', num='#6a5040', bell='#f0c860').glow('face', '#fff0c4', '#fffdf2').glow('tk', '#ffd070', '#fff6d8'); h, H, o = q['h'], q['H'], q['o']; own = 'dor' in q; S = q.get('S', 1.65); c0 = q['c'] if own else V(0, q['back'] - 4, -2 * q['L']) + o; W = q['W'] if own else 7; ang = b.t * .5
    def dial(p, r, n, u):  # a clock face, looking along n
        n, u = V(*n), V(*u); p = V(*p); rr = np.abs(n) * .5 * r * .3 + (1 - np.abs(n)) * r; b.ball(p, rr * 1.18 + np.abs(n) * .2, 'brass'); b.ball(p + n * r * .16, rr, 'face'); q_ = p + n * r * .36; [b.ball(q_ + (u * np.cos(g) + V(0, np.sin(g), 0)) * r * .74 - n * .1, .34 + r * .05, 'num') for g in np.arange(4) * 1.571]; b.limb([q_, q_ + V(0, r * .6, 0)], [.5 + r * .05, .35], 'hand'); b.limb([q_, q_ + (u * np.cos(-.5 - ang) + V(0, np.sin(-.5 - ang), 0)) * r * .5], [.5 + r * .05, .35], 'hand'); b.ball(q_, .6 + r * .05, 'brass')
    def wkey(p, r, d):  # the key in its back
        p, d = V(*p), V(*d); e = p + d * r * 1.3; b.limb([p, e], [r * .26, r * .22], 'steel'); g = ang * 1.6; [b.ball(e + V(np.cos(g + k), 0, 0) * r * .78 + V(0, np.sin(g + k), 0) * r * .78, (r * .56, r * .56, r * .24), 'steel') for k in (0, 3.1416)]; b.ball(e, r * .36, 'steeld')
    if f == 0: wkey(c0 + V(0, 1, -W * .86), 3.2, (0, .25, -1)) if own else wkey(V(0, q['back'], -4) + o, 3.2, (0, 1, -.3)); dial(h + V(0, H * .95, -H * .1), 2.6, (0, .3, .95), (1, 0, 0)); return
    if f == 1:
        p = c0 + V(0, W * .8, -W * 1.18) if own else V(0, q['back'] + 5, -2) + o; s = 5.2; slab(b, p, s, s * 1.12, s * .8, 'casel', 'case', 'case'); slab(b, p + V(0, s * 1.2, 0), s * 1.16, .8, s * .96, 'brass'); slab(b, p - V(0, s * 1.2, 0), s * 1.16, .8, s * .96, 'brass'); [dial(p + V(x * s, 0, 0), 3.7, (x, 0, 0), (0, 0, 1)) for x in (-1, 1)]; dial(p + V(0, 0, -s * .8), 3.7, (0, 0, -1), (1, 0, 0)); loop(b, p + V(0, s * 1.2, 0), 3, .8, .6, 'brass', 1.5, 16, 0, 0, 3.1416)
        for x in (-1, 1): b.limb([c0 + V(x * W * .8, W * .6, -W * .4), c0 + V(x * W * .72, W * .5, W * .5)], [.8, .7], 'cased')
        for i in range(4): b.ball(p + V((-1) ** i * (6 + i), 4 + i * 2.6 + b.t, 2), .7, 'tk')
        return
    p = c0 + V(0, W * .5, -W * 1.24) if own else V(0, q['back'] + 9, -4 * q['L']) + o; b.up = getattr(b, 'up', 0); s = 6.4; T0 = p + V(0, 20, 0)
    slab(b, p + V(0, 5, 0), s * .82, 11, s * .74, 'casel', 'case', 'case'); slab(b, p + V(0, -6, 0), s * 1.1, 1.8, s * .96, 'cased', 'casel'); slab(b, T0, s * 1.12, s * 1.1, s * .94, 'casel', 'case', 'case'); slab(b, T0 - V(0, s * 1.2, 0), s * 1.26, .9, s * 1.06, 'brass'); slab(b, T0 + V(0, s * 1.2, 0), s * 1.3, .9, s * 1.1, 'brass')
    [dial(T0 + V(x * s * 1.12, 0, 0), 5.6, (x, 0, 0), (0, 0, 1)) for x in (-1, 1)]; dial(T0 + V(0, 0, s * .94), 5.4, (0, 0, 1), (1, 0, 0)); dial(T0 + V(0, 0, -s * .94), 5.4, (0, 0, -1), (1, 0, 0))
    for x in (-1, 1):  # a window with the pendulum going to and fro
        w = p + V(x * s * .84, 5, 0); b.ball(w, (.5, 9, s * .46), 'hand'); a = w + V(x * .5, 7.6, 0); g = [-.32, .32][int(b.t)] + b.tail * .2; e = a + V(0, -np.cos(g) * 12, np.sin(g) * 12); b.limb([a, e], [.45, .45], 'brass'); b.ball(e, (.9, 2.2, 2.2), 'bell')
        t = T0 + V(x * 3.6, s * 1.2 + 3.4, 0); b.ball(t, (3.1, 2.9, 3.1), 'bell'); b.ball(t - V(0, 2, 0), (3.5, .8, 3.5), 'brass'); b.ball(t + V(0, 3, 0), .8, 'brassd'); b.limb([c0 + V(x * W * .8, W * .7, -W * .5), c0 + V(x * W * .8, W * .3, W * .5), c0 + V(x * W * .5, -W * .3, W * .8)], [1, 1, .8], 'cased')
    hm = T0 + V([-1.2, 1.2][int(b.t)], s * 1.2 + 7.4, 0); b.limb([T0 + V(0, s * 1.2, 0), hm], [.6, .5], 'steel'); b.limb([hm - V(1.6, 0, 0), hm + V(1.6, 0, 0)], [1, 1], 'steel')
    for i, (x, y, r) in enumerate([(-1, 1, 3.4), (1, 1, 3.4), (-1, -9, 2.6), (1, -9, 2.6)]):  # wheels turning in the air beside it
        g0 = V(x * (s + 6), T0[1] + y - 6, p[2] - 3 + (i % 2) * 5); m = 'brass' if i < 2 else 'steel'; [b.ball(g0 + V(0, np.sin(k + ang), np.cos(k + ang)) * r * 1.16, (.8, .9, .9), m) for k in np.arange(8) * .785]; loop_ = [b.ball(g0 + V(0, np.sin(k), np.cos(k)) * r * .82, (.7, .8, .8), m) for k in np.arange(14) * .449]; b.ball(g0, (.9, r * .3, r * .3), 'brassd')
    for i in range(10): g = i * 2.4; b.ball(T0 + V(np.cos(g) * 12, -14 + (i * 5 + b.t * 3) % 30, np.sin(g) * 9), .8, 'tk')
BEASTS = {'scrumble': Kind(scrumble_b, scrumble_f, '#7d7a90', '#4a3a6e', 4), 'winklet': Kind(winklet_b, winklet_f, '#3a4f9e', '#b08ae8', 2), 'whifflet': Kind(whifflet_b, whifflet_f, '#3a3148', '#f6efe4', 4), 'windlet': Kind(windlet_b, windlet_f, '#c79a5e', '#b0683f', 3)}
SIZE = {'scrumble': [1.08, 1.16, 1.24], 'winklet': [1.12, 1.18, 1.22], 'whifflet': [1.06, 1.14, 1.2], 'windlet': [1.12, 1.2, 1.12]}
