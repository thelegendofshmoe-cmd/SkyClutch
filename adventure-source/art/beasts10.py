"""Four more: a swan, a snail with a fountain for a house, a beetle that is also a stove, and a toucan."""
from beast import *
from beasts2 import R_
from beasts6 import SZ, loop
def birdlegs(b, L_, f, m, web=0):
    o = b.off
    for x in (-1, 1): s = b.sw * x; b.limb([V(x * 2.2, L_ + 1, 0) + o, V(x * 2.3, L_ * .52, -1 - s) + o * .5, V(x * 2.3, 1, 1 + s * 3.4)], [1.4, 1.1, .95], m); [b.limb([V(x * 2.3, 1, 1 + s * 3.4), V(x * 2.3 + c * (1.9 + web), .7, 4.2 + s * 3.4 - abs(c))], [.9, .5 + web * .4], m) for c in (-1, 0, 1)]
# ---------- Flurret, frost swan ----------
def flurret_b(b, f):
    b.mat(body='#eef4fb', belly='#ffffff', patt='#b8cfe6', leg='#5a6a8a', beak='#f0a04a', mask='#2a3050', wing='#f6faff', wing2='#c6dcf2', cheek='#f4c8d4'); o = b.off; L_ = [3.4, 4, 4.8][f]; S = [1, 1.16, 1.44][f]; birdlegs(b, L_, f, 'leg', .8)
    c = V(0, L_ + 4.4 * S, -.6) + o; b.ball(c, V(5.2, 4.2, 8) * S, 'body', paint=belly('belly', -.3)); b.ball(c + V(0, 1.2, 4.6) * S, V(3.9, 3.9, 3.4) * S, 'body'); nk = [2.4, 11.5, 18.5][f]; h = c + V(0, 4.4 * S + nk, 5.4 * S) + b.head * 1.1; k = [1.28, 1.16, 1.24][f]
    b.limb([c + V(0, 2, 4.6) * S, c + V(0, 2.4 * S + nk * .3, 9.6 * S), c + V(0, 3 * S + nk * .74, 3 * S), h - V(0, -.6, 1.4)], [3 * S, 1.75 * S, 1.35 * S, 1.8], 'body'); b.ball(h, V(3.6, 3.4, 3.9) * k, 'body'); bl = [3.2, 4.4, 5.4][f]; op = b.mouth * 1.5
    b.ball(h + V(0, .2, 2.6 * k), V(2.1, 1.7, 1.6) * k, 'mask'); b.limb([h + V(0, -.1, 3 * k), h + V(0, -.8 + op * .4, 2.6 * k + bl)], [1.5 * k, .8], 'beak'); b.limb([h + V(0, -1.1, 2.6 * k), h + V(0, -1.6 - op, 2.2 * k + bl * .86)], [1.1 * k, .5], 'beak'); b.ball(h + V(0, 1.3 * k, 3.2 * k), .9 * k, 'mask'); b.eyes(h, 2.6 * k, .7, 2.3 * k, '#5ab8f0'); [b.ball(h + V(x * 2.7 * k, -.9 * k, 1.2 * k), 1 * k, 'cheek') for x in (-1, 1)]
    for x in (-1, 1):  # wings held up over the back, like two hands round something
        up = b.flap * .4; s0 = c + V(x * 3.8, 1.8, 2.4) * S
        for i in range(6): t = i / 5; d = V(x * (.30 + up * .8 - t * .1), 1.15 + up * .3 - t * .62, -.35 - t * .55); [b.leaf(s0 + V(x * .3, t * 1.4, -t * 3) * S, d, (8.2 + 2.4 * np.sin(t * 2.6)) * S * [.62, .86, 1][f], u * S, 'wing' if i % 2 else 'wing2', .05) for u in (2, -2)]
        b.ball(s0 + V(x * .3, .6, -2.2) * S, V(1.9, 3, 4.4) * S, 'wing')
    for i in range(3): b.leaf(c + V(0, 1, -6) * S, V((i - 1) * .35, .5 + b.tail * .1, -1), 4.6 * S, 1.6 * S, 'wing2' if i % 2 else 'wing', .03)
    return anchors(h, 3.8 * k, L_ + 2, o, c[1] - o[1] + 4.4 * S, c + V(0, 3 + b.tail, -10) * S, .86, c=c, S=S, swan=1)
def flurret_f(b, f, q):  # winter, carefully folded
    b.mat(sash='#6a86d8', sashd='#3f56a8').glow('ice', '#8ad4ff', '#f4fcff').glow('icd', '#5aa8f0', '#c8ecff').glow('st', '#ffffff', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; own = 'swan' in q; S = q.get('S', 1.7); r_ = R_(8); c = q['c'] if own else V(0, q['back'] - 4, -1) + o
    def flake(p, r, m='ice'): [b.limb([V(*p), V(*p) + V(np.cos(g) * r, np.sin(g) * r, 0)], [r * .16 + .2, .25], m) for g in np.arange(6) * 1.047]
    n = [3, 5, 7][f]
    for i in range(n): g = (i - (n - 1) / 2) * .36; l = [3.4, 5, 7.4][f] * (1 - abs(g) * .42); b.spike(h + V(np.sin(g) * H * .7, H * .74, -H * .1), (np.sin(g) * .9, 1, -.1), l, .8 + f * .3, 'ice' if i % 2 == 0 else 'icd')
    if f > 0:
        for x in (-1, 1):
            for i in range(3 + f * 2): t = i / (2 + f * 2); s0 = c + V(x * 5.2, 2 + t * 1.4, 1 - t * 4.4) * S; d = V(x * (.52 + b.flap * .6 - t * .1), 1.3 - t * .95 + b.flap * .25, -.42 - t * .6); l = [0, 14, 22][f] * (1 - t * .3); [b.leaf(s0, d, l, u, 'ice' if i % 2 else 'icd', .05) for u in (1.5 + f * .5, -1.5 - f * .5)]
        nk = h + V(0, -H * 1.15, -H * .55); loop(b, nk, H * .56, H * .54, .6 + f * .2, 'sash', .1, 18); b.ball(nk + V(0, -.8, H * .7), 1.2 + f * .4, 'icd'); [b.limb([nk + V(x * .4, -1, H * .7), nk + V(x * 1.8, -5 - f * 2, H * .9 + b.t * .5)], [.9, 1.2], 'sashd') for x in (-1, 1)]
    if f == 2:
        for ring, (n, l) in enumerate([(9, 17), (7, 11)]):  # the train, laid out behind like frost on a window
            for i in range(n): g = (i - (n - 1) / 2) * [.24, .28][ring]; d = V(np.sin(g) * 1.2, .16 + ring * .34 + b.tail * .05, -np.cos(g)); [b.leaf(c + V(0, 1, -5) * S, d, l, u, 'ice' if (i + ring) % 2 else 'icd', .04 + ring * .02) for u in (1.9, -1.9)]; flake(c + V(0, 1, -5) * S + d / np.linalg.norm(d) * l + V(0, .6, 0), 2.1, 'st')
        flake(h + V(0, H * 2.5, -.4), 3.4, 'st')
    for i in range(4 + f * 6): g = i * 2.4; b.ball(c + V(np.cos(g) * (9 + f * 4), (i * 5.3 - b.t * 2) % (14 + f * 13), np.sin(g) * (8 + f * 3)), .5 + r_.random() * .5, 'st')
# ---------- Dribblet, tide snail ----------
def dribblet_b(b, f):
    b.mat(body='#d8b898', belly='#f6e4cc', patt='#b08a70', nose='#8a5a50', shell='#3f8f9c', shelld='#2a6a80', rim='#e8dcc0', cheek='#f0a898'); S = [1, 1.26, 1.62][f]; o = b.off * .6; w = b.sw * .8
    P = [V(0, 1.8, -13), V(w * .6, 2, -7), V(0, 2.4, 0), V(-w * .5, 2.8, 6.4), V(0, 5.4, 9.6)]; P = [p * S + o * (i / 4) for i, p in enumerate(P)]; b.limb(P, [.9 * S, 2.7 * S, 3.7 * S, 3.5 * S, 3.2 * S], 'body', flat=(1.36, 1, 1), paint=lambda P_, N: [('belly', N[..., 1] < -.1)])
    for i in range(9): z = -10 + i * 2; [b.ball(V(x * (3.2 + np.sin(i / 8 * 3) * 1.5), 1.1 + .4 * np.sin(i * 1.4 + b.t * 3 + (b.w or 0) * 12), z) * S + o * .5, V(1.2, .7, 1.4) * S, 'belly') for x in (-1, 1)]  # the frill it walks on
    k = [1.3, 1.24, 1.32][f] * 1.06; h = V(0, 8.4 + f * .8, 11) * S + o + b.head; b.limb([P[-1], h], [3.1 * S, 2.8 * k], 'body', paint=lambda P_, N: [('belly', N[..., 2] > .75)]); b.ball(h, V(3.9, 3.6, 3.7) * k, 'body'); [b.ball(h + V(x * 2.7 * k, -.9 * k, 2 * k), V(1, .7, .8) * k, 'cheek') for x in (-1, 1)]; b.ball(h + V(0, -.7 * k, 3.7 * k), V(.7, .5, .5) * k, 'nose'); b.ball(h + V(0, -2.1 * k, 3 * k), V(1.4, .5 + b.mouth * .9, .8) * k, 'nose'); b.eyes(h, 2 * k, .8 * k, 2.8 * k, '#3fb0c8')
    for x in (-1, 1): e = h + V(x * (2.2 + b.t * .5) * k, (6 - b.hurt * 3) * k, .4 + b.sw * .4); b.limb([h + V(x * 1.3 * k, 2.4 * k, .6), e], [1 * k, .7 * k], 'body'); b.ball(e, 1.35 * k, 'rim'); b.ball(e + V(0, .2, .6 * k), .85 * k, 'shell')
    return anchors(h, 3.9 * k, 3 * S, o, 6 * S, P[0] + V(0, 1, -2), 1.05 * S / 1.62 * 1.1, S=S, sna=1)
def dribblet_f(b, f, q):  # the house: every year it adds a room, and every room has a bath
    b.mat(shell='#3f9aa4', shelld='#2a6a88', rim='#f0e4c4', stone='#c8b8a8', stoned='#8a7a80', roof='#d8604a', win='#ffd88a', wood='#9a6a44', moss='#6aa04a', lily='#f4a8c8').glow('wat', '#4ac8e8', '#e8fcff').glow('fo', '#c8f4ff', '#ffffff').glow('lam', '#ffc05a', '#fff4d0'); h, H, o = q['h'], q['H'], q['o']; own = 'sna' in q; S = q.get('S', 1.3) * (1 if own else .8); r_ = R_(3); by = q['back'] if not own else 4.6 * S; c = V(0, by, -3.2 * S) + o * .8
    R0 = [6, 7.2, 7.6][f] * S * [.92, .92, .88][f]; k0 = c + V(0, R0 * .8, 0)
    b.ball(k0, (R0 * .74, R0, R0), 'shell', paint=lambda P, N: [('shelld', np.sin(np.arctan2(N[..., 1], N[..., 2]) * 7 + 9 * np.hypot(N[..., 1], N[..., 2])) > .35)])
    for x in (-1, 1):  # the spiral, on both sides
        g = np.linspace(0, 11.4, 34); T = [k0 + V(x * (R0 * .34 + R0 * .5 * (1 - t / 11.4) * .0 + R0 * .46 * (1 - (1 - t / 11.4) ** 2) ** .5 * 1), np.sin(t + 2.6) * R0 * (1 - t / 12.6) * .98, np.cos(t + 2.6) * R0 * (1 - t / 12.6) * .98) for t in g]; b.limb(T, np.linspace(R0 * .15, R0 * .07, 34), 'rim', n=80)
    loop(b, c + V(0, 1, R0 * .55), R0 * .62, R0 * .36, R0 * .12, 'rim', .1, 20); t0 = k0 + V(0, R0 * .9, -.4)
    def basin(p, r, m='stone'):  # a stone bowl, full, and running over
        p = V(*p); b.ball(p, (r, r * .42, r), m); b.ball(p + V(0, r * .26, 0), (r * .92, r * .2, r * .92), 'wat'); [b.ball(p + V(np.cos(g) * r * .96, r * .24, np.sin(g) * r * .96), r * .16, 'rim') for g in np.arange(12) * .5236]
    def fall(p, d, l, r=.8):  # water going over the edge
        p = V(*p); b.limb([p, p + V(d[0] * 1.6, -l * .3, d[1] * 1.6), p + V(d[0] * 2.4, -l, d[1] * 2.4)], [r * .62, r * .66, r * .8], 'wat'); [b.ball(p + V(d[0] * 2.4 + (i - 1) * r * 1.1, -l + (b.t + i) % 2 * .5, d[1] * 2.4 + .3), r * .7, 'fo') for i in range(3)]
    def jet(p, l, r=.7):
        p = V(*p); b.limb([p, p + V(0, l, 0)], [r, r * .8], 'wat'); [b.limb([p + V(0, l, 0), p + V(np.cos(g) * l * .3, l * 1.14, np.sin(g) * l * .3), p + V(np.cos(g) * l * .56, l * .5, np.sin(g) * l * .56)], [r * .7, r * .6, r * .4], 'fo') for g in np.arange(6) * 1.047 + b.t * .3]
    if f == 0: basin(t0 + V(0, .6, 0), 3.4); jet(t0 + V(0, 1, 0), 3 + b.t * .8, .7); [fall(t0 + V(x * 3.2, 1, .8), (x, .3), 5, .7) for x in (-1, 1)]; return
    w1 = R0 * [0, .74, .84][f]; basin(t0 + V(0, .4, 0), w1); [fall(t0 + V(x * w1 * .9, 1.4, z), (x, z * .1), R0 * 1.0, .9 + f * .2) for x in (-1, 1) for z in (1.8,)]; fall(t0 + V(0, 1.2, w1 * .9), (0, 1), R0 * .5, .9)
    for i in range(5 + f * 3): g = i * 2.4; b.ball(k0 + V(np.cos(g) * R0 * .5, R0 * .78, np.sin(g) * R0 * .8), (1.4, .8, 1.4), 'moss')
    t1 = t0 + V(0, w1 * .3, 0); s1 = 5.4 + f * 1.8; b.limb([t1, t1 + V(0, s1, 0)], [w1 * .34, w1 * .24], 'stone')
    if f == 1: basin(t1 + V(0, s1, 0), w1 * .55); jet(t1 + V(0, s1 + 1, 0), 4.6 + b.t, .8); [fall(t1 + V(x * w1 * .5, s1 + .8, .8), (x, .3), s1, .7) for x in (-1, 1)]; b.ball(t0 + V(w1 * .5, 1.7, w1 * .5), (1.4, .6, 1.4), 'lily'); return
    w2 = w1 * .62; basin(t1 + V(0, s1, 0), w2); [fall(t1 + V(x * w2 * .9, s1 + 1, z), (x, z * .2), s1, .9) for x in (-1, 1) for z in (.6,)]; fall(t1 + V(0, s1 + .8, w2 * .9), (0, 1), s1 * .9, .9)
    t2 = t1 + V(0, s1 + 1, 0); b.limb([t2, t2 + V(0, 5.4, 0)], [1.7, 1.3], 'stoned'); w3 = w2 * .56; basin(t2 + V(0, 5.6, 0), w3); jet(t2 + V(0, 6.2, 0), 5 + b.t * 1.2, .95); [fall(t2 + V(np.cos(g) * w3 * .9, 6.2, np.sin(g) * w3 * .9), (np.cos(g), np.sin(g)), 4.6, .7) for g in (0.2, 2.9)]
    for x, z, m in ((.62, .5, 'lily'), (-.6, .56, 'lily'), (.1, .78, 'moss'), (-.7, -.4, 'lily')): p = t0 + V(x * w1, 2.1, z * w1); b.ball(p, (1.7, .5, 1.7), 'moss'); b.ball(p + V(0, .8, 0), (1, .9, 1), m)
    for x in (-1, 1):  # windows, and a lamp by each. Somebody small lives in there
        p = k0 + V(x * R0 * .62, R0 * .1, R0 * .62); b.ball(p, (1.6, 1.9, 1.6), 'win'); b.ball(p + V(0, 2.1, 0), (2, .7, 2), 'roof'); g = h + V(x * H * .62, H * 1.0, -H * .2); own and b.ball(g + V(x * 2.6, 4.2, 0), 0.01, 'lam')
    a = k0 + V(0, R0 * .3, R0 * .96); p1 = a + V(0, 7, 5); b.limb([a, p1 - V(0, 2, 2.4), p1], [1, .8, .7], 'wood'); b.limb([p1, p1 - V(0, 2.4, 0)], [.3, .3], 'wood'); b.ball(p1 - V(0, 4 - b.t * .3, 0), (1.9, 2.2, 1.9), 'lam')
    for i in range(12): g = i * 2.4; b.ball(k0 + V(np.cos(g) * (R0 + 4 + i % 3), (i * 4.3 + b.t * 3) % 28 - 4, np.sin(g) * (R0 + 2)), .55 + r_.random() * .5, 'fo')
# ---------- Glowbit, ember beetle ----------
def glowbit_b(b, f):
    b.mat(body='#5a3a44', belly='#c88a5a', patt='#3a2430', leg='#3a2832', horn='#e0b46a', plate='#a83c34', plated='#7a2a30', brass='#d8a04a').glow('fire', '#ff8a2a', '#fff0b0'); S = [1, 1.3, 1.72][f]; o = b.off; H0 = [4.6, 5.2, 5.8][f] * S * .92; c = V(0, H0 + 1.4 * S, -2 * S) + o
    for x in (-1, 1):
        for i, z in enumerate((5, 0, -5.4)): sw = b.sw * (1 if (i + (x > 0)) % 2 else -1); k = c + V(x * 7.4 * S, .6 * S + max(0, sw) * 1.4, (z + sw * 1.4) * S * .9); ft = V(x * 8.8 * S, 1, (z * 1.12 + sw * 2.6) * S) + V(0, max(0, sw) * 2, 0); b.limb([c + V(x * 3.6 * S, -1.6 * S, z * S * .7), k, ft], [1.3 * S, 1.05 * S, .8 * S], 'leg'); b.ball(ft + V(0, .3, .8), V(1.1, .8, 1.4) * S, 'horn')
    b.ball(c, V(6.4, 4.8, 7.6) * S, 'body', paint=lambda P, N: [('belly', N[..., 1] < -.35)]); up = max(0, b.flap) * .3 + b.mouth * .3
    for x in (-1, 1): e = c + V(x * (1.9 + up * 3), 1.7 + up * 2.4, -1) * S; b.ball(e, V(4.7, 4.4, 7.2) * S, 'plate', paint=lambda P, N: [('plated', np.sin(P[..., 2] * .9 / S) > .72)])
    h = c + V(0, .8 * S, 8.4 * S) + b.head; H = [4.2, 4.6, 5.6][f]; b.ball(c + V(0, .4, 5.6) * S, V(4.9, 4, 3) * S, 'patt'); b.ball(h, (H * 1.02, H * .92, H * .92), 'body', paint=lambda P, N: [('belly', (N[..., 1] < -.2) & (N[..., 2] > 0))]); b.eyes(h, H * .56, H * .14, H * .74, '#ffb84a'); b.ball(h + V(0, -H * .52, H * .74), (H * .34, H * (.1 + b.mouth * .2), H * .2), 'fire')
    for x in (-1, 1): e = h + V(x * H * 1.1, H * (1.5 - b.hurt), H * .7 + b.t * .5); b.limb([h + V(x * H * .4, H * .72, H * .3), h + V(x * H * .7, H * 1.3, H * .3), e], [.7, .55, .45], 'leg'); b.ball(e, H * .2 + .3, 'fire')
    q = anchors(h, H, H0, o, c[1] - o[1] + 5.4 * S, c + V(0, 2 + b.tail, -9) * S, S * .62, c=c, S=S, sto=1); return q
def glowbit_f(b, f, q):  # a stove. The chimney is the important part
    b.mat(iron='#4a4a5c', ironl='#7a7a90', brass='#e0a84a', brassd='#a8742e', horn='#f0c878', kett='#c86a48', ketl='#e89a6a', smk='#a89aa8', brick='#b0584a').glow('fire', '#ff7a1a', '#fff2b0').glow('emb', '#ff9a3a', '#ffe8a0'); h, H, o = q['h'], q['H'], q['o']; own = 'sto' in q; S = q.get('S', 1.5); r_ = R_(4); c = q['c'] if own else V(0, q['back'] - 5.4 * 1.5, -2 * q['L']) + o
    l = [3.4, 8, 12.5][f]; a = h + V(0, H * .5, H * .66)  # the horn, forked like a poker
    m = a + V(0, l * .62, l * .5); e = m + V(0, l * .5, l * .02); b.limb([a, m, e], [1.3 + f * .7, 1 + f * .5, .7 + f * .3], 'horn'); [b.limb([e - V(0, .4, 0), e + V(x * l * .34, l * .3, l * .1)], [.7 + f * .35, .3], 'horn') for x in (-1, 1)]; f and b.ball(e + V(0, l * .22, 0), .9 + f * .5, 'fire')
    if f == 2: [b.limb([h + V(x * H * .5, H * .1, H * .8), h + V(x * H * 1.1, H * .3, H * 1.7), h + V(x * H * .4, H * .2, H * 2.3)], [1.7, 1.3, .5], 'horn') for x in (-1, 1)]
    top = c[1] + 5.6 * S; W = [2.4, 3.2, 3.8][f] * S * .8
    if f == 0: p = V(0, top - .6, c[2] - 1); b.limb([p, p + V(0, 4, 0)], [1.5, 1.4], 'iron'); b.ball(p + V(0, 4.4, 0), (2.1, .8, 2.1), 'ironl'); b.ball(p + V(0, 4.8, 0), (1.1, .6, 1.1), 'fire'); [b.ball(p + V(np.sin(i * 2 + b.t), 7 + i * 2.4 + b.t, 0), 1.1 + i * .3, 'smk') for i in range(2)]; [b.ball(c + V(x * 5.4, 2.4, z) * S, V(1, .9, .9) * S, 'fire') for x in (-1, 1) for z in (-3, 1)]; return
    for x in (-1, 1):  # little doors with the fire showing through the bars
        for z in ((-1.6,) if f == 1 else (1.6, -4)):
            p = c + V(x * 6.1, 1.9, z) * S; r = 1.9 * S * (1.1 if f == 1 else 1); b.ball(p, (r * .5, r, r * 1.05), 'brass'); b.ball(p + V(x * r * .28, 0, 0), (r * .4, r * .78, r * .82), 'fire'); [b.limb([p + V(x * r * .7, -r * .7, d * r), p + V(x * r * .7, r * .7, d * r)], [.45, .45], 'iron') for d in (-.42, 0, .42)]
    s0 = V(0, top - 1, c[2] - 1 * S); b.ball(s0, (W * 1.3, 1.6 * S * .7, W * 1.5), 'iron'); loop(b, s0 + V(0, .9, 0), W * 1.3, W * 1.46, .7 + f * .15, 'brass', 0, 28); b.ball(s0 + V(0, 1.2, W * .55), (W * .55, .5, W * .5), 'fire')
    ch = s0 + V(0, 0, -W * .8); L_ = [0, 9, 15][f]; b.limb([ch, ch + V(0, L_ * .55, 0), ch + V(0, L_ * .7, -1.4), ch + V(0, L_, -1.4)], [1.9 + f * .4] * 4, 'iron'); [b.ball(ch + V(0, L_ * t, z), (2.5 + f * .5, .6, 2.5 + f * .5), 'brass') for t, z in ((.25, 0), (.5, 0), (.92, -1.4))]; tp = ch + V(0, L_ + .4, -1.4); b.ball(tp, (3 + f * .7, 1, 3 + f * .7), 'ironl'); b.ball(tp + V(0, .7, 0), (1.9 + f * .4, .7, 1.9 + f * .4), 'fire')
    for i in range(3 + f): b.ball(tp + V(np.sin(i * 1.9 + b.t) * (1 + i * .6), 3 + i * 3 + b.t * 1.2, -i * 1.1), 1.7 + i * .55, 'smk')
    kp = s0 + V(0, 1.4 + b.t * .4, W * .6); r = 2.6 + f * 1.1; b.ball(kp + V(0, r * .8, 0), (r, r * .86, r), 'kett', paint=lambda P, N: [('ketl', N[..., 1] > .5)]); b.ball(kp + V(0, r * 1.75, 0), r * .24, 'brass'); b.limb([kp + V(r * .7, r * .7, r * .3), kp + V(r * 1.4, r * 1.1, r * .6), kp + V(r * 1.7, r * 1.7, r * .7)], [r * .24, r * .2, r * .16], 'kett'); b.limb([kp + V(-r * .8, r * 1.2, 0), kp + V(-r * .5, r * 2.3, 0), kp + V(r * .5, r * 2.3, 0), kp + V(r * .8, r * 1.2, 0)], [.5, .5, .5, .5], 'brassd')
    if f == 2:
        for x in (-1, 1):
            p = V(x * W * 1.0, top - 1.4, c[2] - 3.4 * S); b.limb([p, p + V(x * 1.4, 9, -1)], [1.6, 1.5], 'brassd'); b.ball(p + V(x * 1.4, 9.4, -1), (2.2, .8, 2.2), 'brass'); b.ball(p + V(x * 1.4, 10, -1), 1.4, 'fire'); g0 = c + V(x * 7, 5, 4.4) * S; b.limb([c + V(x * 4, 4.4, 4.4) * S, g0, g0 - V(0, 2.4, 0)], [.6, .5, .3], 'brass'); b.ball(g0 - V(0, 4.4, 0), (1.8, 2.2, 1.8), 'emb')
    for i in range(5 + f * 5): g = i * 2.4; b.ball(tp + V(np.cos(g) * (3 + i % 4 * 2), -8 + (i * 4.7 + b.t * 3) % (13 + f * 6), np.sin(g) * 5), .5 + r_.random() * .4, 'emb')
# ---------- Figlet, grove toucan ----------
def figlet_b(b, f):
    b.mat(body='#2f5a4a', belly='#fff0c0', patt='#1f3a38', leg='#5a7a9a', beak='#f49a2a', beakt='#e0483a', beakd='#2a2a3a', wing='#3f8a5a', wing2='#e8b83a', wing3='#3a8ac0', cheek='#6ad0c0'); o = b.off; L_ = [4, 6, 8][f]; S = [1, 1.26, 1.62][f]; birdlegs(b, L_, f, 'leg')
    c = V(0, L_ + 5 * S, -.4) + o; b.ball(c, V(5.1, 5.7, 5.9) * S, 'body'); b.ball(c + V(0, 1.6, 2.4) * S, V(4.1, 4.3, 4) * S, 'belly'); h = c + V(0, 7.2 * S, 2.6 * S) + b.head * 1.1; k = [1.3, 1.36, 1.6][f]; b.limb([c + V(0, 2, .8) * S, h], [4 * S, 3.4 * k], 'body'); b.ball(h, V(3.9, 3.7, 3.9) * k, 'body'); [b.ball(h + V(x * 2.2 * k, .4 * k, 1.6 * k), V(1.8, 1.8, 1.9) * k, 'cheek') for x in (-1, 1)]; b.ball(h + V(0, -2.2 * k, 1.6 * k), V(2.6, 1.8, 2.2) * k, 'belly')
    bl = [6, 9.6, 14][f]; op = b.mouth * 2.2; r = [2, 2.7, 3.7][f]; z0 = 3 * k; b.limb([h + V(0, .5, z0), h + V(0, 1.2 + op * .4, z0 + bl * .5), h + V(0, .1 + op * .3, z0 + bl * .86), h + V(0, -1.8 + op * .3, z0 + bl)], [r, r * .98, r * .68, .5], 'beak', paint=lambda P, N: [('beakt', N[..., 1] > .55), ('beakd', P[..., 2] > (h[2] + z0 + bl * .8) * b.k)]); b.limb([h + V(0, -.8, z0), h + V(0, -1 - op, z0 + bl * .5), h + V(0, -1.6 - op * 1.3, z0 + bl * .84)], [r * .74, r * .62, .4], 'beakt'); b.ball(h + V(0, .3, z0 - .2), (r * 1.04, r * 1.1, .8), 'patt'); b.eyes(h, 2.5 * k, 1 * k, 2.4 * k, '#3a8ae0')
    for x in (-1, 1):
        up = b.flap * .8; s0 = c + V(x * 4.4, 2.6, .6) * S
        for i in range(5): t = i / 4; d = V(x * (.5 + up * .6 - t * .2), -.2 + up * .9 - t * .8, -.8); [b.leaf(s0 + V(x * .2, -t, -t * 1.4) * S, d, (9.4 - t * 2.6) * S, u * S, ['wing', 'wing3', 'wing', 'wing2', 'wing'][i], .05) for u in (1.7, -1.7)]
        b.ball(s0, V(1.8, 2.8, 3) * S, 'wing')
    t0 = c + V(0, -1.4, -5) * S
    for i in range(3 + f): g = (i - (2 + f) / 2) * .26; [b.leaf(t0, V(g, -.12 + b.tail * .12, -1), (7 + f * 1.4) * S, u * S, ['wing2', 'wing', 'wing3', 'beakt', 'wing'][i], .03) for u in (1.3, -1.3)]
    return anchors(h, 3.9 * k, L_ + 3, o, c[1] - o[1] + 5.4 * S, t0 + V(0, 1, -9 * S), .72, c=c, S=S, tou=1)
def figlet_f(b, f, q):  # an orchard, and a view
    b.mat(bark='#8a5f3e', leaf='#5aa83e', leafl='#8ad04e', leafd='#3a7a3a', fig='#8a3a7a', mang='#ffb03a', cher='#e8384a', bana='#ffe05a', nest='#c89a5a', flo='#ff8ab0').glow('pol', '#fff08a', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; own = 'tou' in q; S = q.get('S', 1.62); r_ = R_(21); by = q['back']; c = q['c'] if own else V(0, by - 6, -2) + o
    n = 3 + f * 2
    for i in range(n): g = (i - (n - 1) / 2) * .42; a = h + V(np.sin(g) * H * .4, H * .82, -H * .2); [b.leaf(a, V(np.sin(g) * 1.1, 1.1, -.5 - .1 * (i % 2)), (4.4 + f * 2.4) * (1 - abs(g) * .2), u, 'leaf' if i % 2 else 'leafl', .05) for u in (1.2 + f * .3, -1.2 - f * .3)]
    fr = lambda p, i, r: b.ball(V(*p), (r, r * (1.1 if i % 4 else 1.25), r), ['fig', 'mang', 'cher', 'bana'][i % 4])
    b.ball(h + V(-H * .5, H * 1.0, -.2), 1 + f * .5, 'flo'); b.ball(h + V(-H * .5, H * 1.0, .5 + f * .4), .6 + f * .2, 'pol')
    if f == 0: a = c + V(0, 4.6, -3.4); b.limb([a, a + V(0, 4, -1.6)], [.7, .5], 'bark'); [b.ball(a + V(x * 1.8, 5 + abs(x) * -.6, -1.8), 2, 'leaf' if x else 'leafl') for x in (-1, 0, 1)]; fr(a + V(1.8, 3.4, -.2), 0, 1.1); return
    p = c + V(0, 4.4 * S * .9, -4.4 * S * .8); T = [0, 11, 18][f]; b.limb([p - V(0, 3, 0), p + V(-1.4, T * .4, -1.4), p + V(.8, T * .75, -1)], [2.2 + f * .6, 1.7 + f * .4, 1.1 + f * .3], 'bark')
    B = [(-1, .62, .4), (1, .8, .2), (-.5, 1, -.4), (.5, 1.06, .5)] + ([(-1.5, .84, -.3), (1.6, .64, -.2), (0, 1.22, 0), (1.1, 1.1, -.6), (-1.1, 1.14, .3)] if f == 2 else [])
    for i, (x, y, z) in enumerate(B):
        e = p + V(x * T * .5, y * T + b.t * .3, z * T * .3 - 1); b.limb([p + V(-.4, T * .5, -1), e], [1 + f * .2, .6], 'bark'); R0 = 2.7 + f * 1.05; b.ball(e, (R0 * 1.12, R0 * .82, R0), 'leafd'); [b.ball(e + V(np.cos(g) * R0 * .56, R0 * .36, np.sin(g) * R0 * .56), (R0 * .62, R0 * .46, R0 * .62), 'leaf' if j % 2 else 'leafl') for j, g in enumerate(np.arange(5) * 1.257 + i)]; [fr(e + V((j - .5) * R0 * 1.1, -R0 * .7 - (j + b.t) * .3, R0 * .6), i + j, 1.05 + f * .3) for j in range(2)]
    for i in range(3 + f * 3): t = i / (2 + f * 3); s = p + V(-2.4 - f, T * (.7 - t * .5) + 1, 1.4); e = c + V((-1) ** i * (5.6 + i % 3) * S * .8, 3 - t * 5, 2 - t * 7); b.limb([p + V(0, 1, 0), e + V(0, 2.4, 0), e], [.5, .5, .4], 'leafd'); b.ball(e, (1.5, 1.1, 1.5), 'leaf' if i % 2 else 'flo')
    if f == 2:
        w = p + V(6.6, T * .62, 2); loop(b, w, 3.1, 2.8, 1.1, 'nest', 0, 18); b.ball(w - V(0, .7, 0), (3, 1.4, 2.8), 'nest'); [b.ball(w + V(x * 1.2, .9, z), (1, 1.3, 1), 'cheek' if own else 'pol') for x, z in ((-1, .4), (1, .5), (0, -.8))]
        [b.limb([p + V(x * T * .5, T * .8, 1), p + V(x * T * .56, T * .3, 2), p + V(x * T * .5 + b.t * .5, -T * .1, 2)], [.5, .45, .35], 'leafd') for x in (-1.5, 1.6)]; [b.ball(p + V(x * T * .54, T * y, 2.4), 1.2, 'flo') for x in (-1.5, 1.6) for y in (.5, .22, -.04)]
    for i in range(4 + f * 5): g = i * 2.4; b.ball(p + V(np.cos(g) * (7 + f * 4), (i * 4.9 + b.t * 2) % (T * 1.4) - 2, np.sin(g) * 7), .45 + r_.random() * .4, 'pol')
BEASTS = {'flurret': Kind(flurret_b, flurret_f, '#eef4fb', '#b8cfe6', 3), 'dribblet': Kind(dribblet_b, dribblet_f, '#d8b898', '#3f9aa4', 3), 'glowbit': Kind(glowbit_b, glowbit_f, '#a83c34', '#5a3a44', 5), 'figlet': Kind(figlet_b, figlet_f, '#2f5a4a', '#e8b83a', 2)}
SIZE = {'flurret': [1.1, 1.16, 1.16], 'dribblet': [1.1, 1.12, 1.02], 'glowbit': [1.06, 1.08, 1.02], 'figlet': [1.1, 1.14, 1.12]}
