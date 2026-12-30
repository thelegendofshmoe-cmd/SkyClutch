"""Creatures of the deep and of the high air."""
from beast import *
from beasts2 import ears, ruff, zig, R_
SZ = [1, 1.3, 1.65]
# ---------- Grubble, stone mole ----------
def grubble_b(b, f):
    b.mat(body='#6d5a66', belly='#c9aeb0', patt='#4c3d4c', hand='#eab0a6', claw='#f6ead2', nose='#f08a9a', whisk='#d8c8d0'); q = quadruped(b, f, long=[.8, .88, .96][f], fat=[1.2, 1.26, 1.34][f], neck=[(.2, 3.4), (.6, 4.4), (1, 5.4)][f], head=[1.02, .94, .88][f], leglen=[-3.4, -2.6, -1.8][f], legr=[1.9, 2.3, 2.7][f], snout=(2.4, 2.1, 6), foot='hand', claw=None, tail=(5, 1.6, 0), paint=both(belly('belly', -.5), lambda P, N: [('patt', N[..., 1] > .7)])); h, H, o = q['h'], q['H'], q['o']; s = q['snout'] + V(0, .5, H * .72)
    b.ball(s, 1.4, 'nose'); [b.limb([s, s + V(np.cos(g) * 2.3, np.sin(g) * 2.3, .7)], [.75, .5], 'nose') for g in np.arange(8) * .785 + .2 + b.t * .1]; b.eyes(h, H * .62, H * .42, H * .62, '#7ad0ff')
    k = [1, 1.35, 1.8][f]; up = b.a.get('lunge', 0) * 4 + b.a.get('back', 0) * 3
    for x in (-1, 1):  # hands like shovels
        p = V(x * (6.6 + f * 1.3), 2.6 * k + up, 8.4 * q['L'] + b.sw * x * 2) + o * .6; b.limb([V(x * 5, q['y'] - 1, 5.4 * q['L']) + o, p], [2.6 * k ** .6, 2.2 * k ** .7], 'body'); b.ball(p, V(2.7, 2, 2.6) * k, 'hand'); [b.limb([p + V(c * 1.2, .2, 1.8) * k, p + V(c * 1.7, -.7, 4.6) * k], [.85 * k, .25], 'claw') for c in (-1, -.35, .35, 1)]
    return q
def grubble_f(b, f, q):  # a geode for a back, and it's open
    b.mat(rock='#7d7482', rockl='#aba2ae', rockd='#574f60', gem='#a86ae0', geml='#e0b8ff', gem2='#5ac0e8').glow('gl', '#d89aff', '#ffffff'); o = q['o']; r = R_(4); c = V(0, q['back'] - 1.4, -1) + o; rx, rz = [5.4, 6.6, 8][f], [6.2, 8, 10][f] * q['L'] ** .5
    n = [10, 14, 18][f]
    for i in range(n): g = i / n * 6.283; w = [1.9, 2.5, 3.2][f] * (.85 + r.random() * .35); b.ball(c + V(np.cos(g) * rx, .4 + r.random(), np.sin(g) * rz), (w, w * 1.05, w), ['rock', 'rockl', 'rockd'][i % 3])
    b.ball(c + V(0, -.2, 0), (rx, 1.6, rz), 'rockd')
    for i in range(6 + f * 7): t = np.sqrt((i + .5) / (6 + f * 7)); g = i * 2.4; p = c + V(np.cos(g) * rx * .78 * t, .4, np.sin(g) * rz * .78 * t); b.shard(p, (np.cos(g) * t * .7, 1, np.sin(g) * t * .7 - .1), [4.6, 7.6, 11.4][f] * (1.15 - t * .6) * (.85 + r.random() * .3), [1, 1.4, 1.9][f], ['gem', 'geml', 'gem2'][i % 3])
    [b.ball(c + V(np.cos(g) * rx * .6, 5 + f * 3 + np.sin(g * 3 + b.t * 2) * 1.6, np.sin(g) * rz * .6), .7 + f * .1, 'gl') for g in np.linspace(0, 5.4, 3 + f * 2)]
    if f: [b.shard(q['tail'][min(3, 1 + i)], (0, 1, -.5), 2.4 + f * 1.4, .9 + f * .2, 'gem') for i in range(3)]
# ---------- Dinglet, iron bat ----------
def dinglet_b(b, f):
    b.mat(body='#5c6478', belly='#c8c2d0', patt='#3f4558', skin='#8a5a5f', bone='#4a5064', ear='#c88a8a', foot='#3a3f50'); S = SZ[f]; o = b.off; y = [10, 15, 21][f] + b.t * 1.2 - b.flap * 1.4; c = V(0, y, 0) + o; b.ball(c, V(4.6, 5.2, 4.4) * S, 'body', paint=lambda P, N: [('belly', (N[..., 2] > .5) & (N[..., 1] < .5))]); h = c + V(0, 6.6, 1.6) * S + b.head; H = 4.7 * S; b.ball(h, V(4.7, 4.3, 4.3) * S, 'body', paint=lambda P, N: [('belly', (N[..., 2] > .72) & (N[..., 1] < .1))]); ruff(b, c + V(0, 4, 1) * S, 3.4 * S, 16 + f * 4, 2.4 * S, 'belly', 1, .8)
    b.eyes(h, 2.5 * S, .5 * S, 3.4 * S, '#ffb84a', glowing=f == 2); s = h + V(0, -1.2, 4) * S; b.ball(s, V(1.7, 1.3, 1.2) * S, 'ear'); b.mark(s + V(0, .3, 1.2) * S, (0, .1, 1), ['n.n'], {'n': '#2a1830'}, 4)
    if b.mouth: b.mat(gum='#8a2438'); b.ball(h + V(0, -2.7, 3.4) * S, V(1.6, 1.2, 1) * S, 'gum')
    b.mat(tooth='#ffffff'); [b.limb([h + V(x * .9, -2, 4) * S, h + V(x * .9, -3.4, 4.2) * S], [.5 * S, .15], 'tooth') for x in (-1, 1)]
    for x in (-1, 1): a = h + V(x * 2.6, 2.6, -.4) * S; e = a + V(x * (2.6 + b.hurt), 6.6 - b.hurt * 3 + b.t * .3, -.6) * S; b.limb([a, (a + e) / 2 + V(x * .6, 0, 0), e], [2.5 * S, 2.3 * S, .5], 'body', flat=(1, 1, .5)); b.limb([a + V(0, .6, 1.1 * S), (a + e) / 2 + V(x * .5, 0, 1.2 * S), e + V(0, -1.2, .4)], [1.6 * S, 1.4 * S, .3], 'ear', flat=(1, 1, .5))
    off, b.off = b.off, V(0, 0, 0)
    for x in (-1, 1): sh = c + V(x * 3.4, 2, -1) * S; b.wing(3.4 * S, sh[1], sh[2], [14, 21, 28][f], 'skin', 'bone', .2, x, 3 + (f > 0), notch=.84); b.limb([c + V(x * 1.6, -4.4, 0) * S, c + V(x * 1.9, -6.6, .8) * S], [1.1 * S, .8 * S], 'foot')
    b.off = off; return anchors(h, H, y - 4 * S, o, y + 5 * S, c + V(0, -5, -3) * S, .5, tail=[c + V(0, -2, -3) * S, c + V(0, -3, -4) * S, c + V(0, -4, -5) * S, c + V(0, -5, -5) * S], bat=1, S=S, c=c)
def dinglet_f(b, f, q):  # bells, each with its own note
    b.mat(bell='#d8a040', belll='#ffdf8a', belld='#9a6428', iron='#4a5060').glow('note', '#ffe48a', '#ffffff'); h, H, o = q['h'], q['H'], q['o']
    def bell(p, r, sw=0): d = V(sw, -1, 0); d /= np.linalg.norm(d); b.limb([p, p + d * r * .7, p + d * r * 1.7, p + d * r * 2.2], [r * .5, r * .82, r * .9, r * 1.5], 'bell', paint=lambda P, N: [('belll', N[..., 0] < -.45), ('belld', N[..., 0] > .6)]); b.limb([p + d * r * 2.3, p + d * r * 2.75], [r * 1.25, r * .3], 'belld'); b.ball(p + d * r * 3.1, r * .5, 'belll'); b.ball(p, r * .36, 'iron')
    w = b.t * .3 - .15 + b.tail * .25; k = [1, 1.5, 2.1][f]; bell(h + V(0, -H * .82, H * .72), 1.35 * k, w)
    if 'bat' in q: T = q['c'] + V(0, -4.6, -1.6) * q['S']; b.limb([T, T - V(0, 1.6 * k, 0)], [.5, .5], 'iron'); bell(T - V(0, 1.4 * k, 0), 1.5 * k, -w)
    else: bell(q['tip'] + V(0, 1, 0), 1.3 * k, -w)
    if f:  # a belfry
        B0 = V(0, q['back'] - 1, -3.4 if 'bat' in q else -1) + o; W = [0, 7, 11][f]; Y = [0, 11, 18][f]; A = [B0 + V(np.cos(g) * W, 0 + np.sin(g) * Y, 0) for g in np.linspace(0, np.pi, 14)]; b.limb(A, [.9 + f * .25] * 14, 'iron', n=50); [b.ball(A[i], 1.3 + f * .3, 'bell') for i in (0, 4, 7, 9, 13)]
        for i, u in enumerate([0] if f == 1 else [-.52, 0, .52]): g = np.pi / 2 - u * 1.2; p = B0 + V(np.cos(g) * W, np.sin(g) * Y, 0); bell(p - V(0, .8, 0), [0, 2, 2.5 if u == 0 else 1.9][f], w * (1 if i % 2 else -1))
    [b.limb([h + V(np.cos(g) * R0, H * .6 + np.sin(g) * R0 * .8, 0), h + V(np.cos(g + .24) * R0, H * .6 + np.sin(g + .24) * R0 * .8, 0)], [.4, .4], 'note') for R0 in ([H * 2.4] if f < 2 else [H * 2.3, H * 2.75]) for g in ((.1 + b.t * .2, 2.7 - b.t * .2))]
# ---------- Puddlet, tide turtle ----------
def puddlet_b(b, f):
    b.mat(body='#5fa08a', belly='#f0e2b4', patt='#3d7470', shell='#6a7f8f', shelll='#9ab0ba', shelld='#465a6e', claw='#f0e2b4'); q = quadruped(b, f, long=[.84, .96, 1.06][f], fat=[1.06, 1.1, 1.16][f], neck=[(1.8, 5.6), (3.4, 7.6), (5, 9.4)][f], head=[1.1, .9, .8][f], leglen=[-3, -1.6, -.4][f], legr=[2.8, 3.3, 3.9][f], snout=(3.4, 2.7, 3.6), tail=(6, 1.8, 0), paint=both(belly('belly', -.4), spots('patt', .9, .55, .2))); h, H, o = q['h'], q['H'], q['o']; b.eyes(h, H * .7, H * .28, H * .66, '#f0b040'); W = [8, 9.4, 11.4][f]; Z = [9.6, 12, 14.6][f]; c = V(0, q['y'] + 1.4, -1) + o
    b.ball(c, (W, [6.6, 7.6, 9][f], Z), 'shell', paint=lambda P, N: [('shelld', (np.abs(np.sin(np.arctan2(N[..., 0], N[..., 2]) * 4)) < .16) & (N[..., 1] < .8)), ('shelll', (N[..., 1] > .5) & (N[..., 0] < 0))])
    for i in range(16): g = i / 16 * 6.283; b.ball(c + V(np.cos(g) * W * .98, -1.6, np.sin(g) * Z * .98), 1.7 + f * .4, 'shelll' if i % 2 else 'shell')
    q['back'] = c[1] - o[1] + [6.2, 7.2, 8.6][f]; return q
def puddlet_f(b, f, q):  # a whole pond, with its own weather
    b.mat(stone='#8a8f96', stonel='#b8bcc0', water='#3f8fc4', waterl='#8fdcf0', foam='#f4fdff', reed='#5f9a44', head='#8a5434', fish='#f08a3a', lily='#7ab84a', lilyf='#ffb0c8').glow('spark', '#c8f4ff', '#ffffff'); o = q['o']; c = V(0, q['back'] - .6, -1) + o; rx, rz = [4.4, 6, 8][f], [5, 7.4, 10][f] * q['L'] ** .5; n = [9, 13, 17][f]; r = R_(8)
    for i in range(n): g = i / n * 6.283; w = [1.4, 1.8, 2.3][f] * (.85 + r.random() * .4); b.ball(c + V(np.cos(g) * rx, .3, np.sin(g) * rz), (w, w * .95, w), 'stone' if i % 2 else 'stonel')
    b.ball(c + V(0, .3, 0), (rx, .9, rz), 'water', paint=lambda P, N: [('waterl', np.sin(P[..., 0] * 1.3 + P[..., 2] * .8 + b.t * 2) > .55)])
    for i in range(3 + f * 4): g = 2.4 + i * .5 + (i % 2) * .3; a = c + V(np.cos(g) * rx * .8, .4, -abs(np.sin(g)) * rz * .82); L_ = [5, 8, 12][f] * (.75 + r.random() * .4); e = a + V(np.cos(g) * 1.6 + b.t * .5, L_, -1); b.limb([a, e], [.6 + f * .1, .4], 'reed'); (i % 2 == 0) and b.limb([a + (e - a) * .72, a + (e - a) * .98], [1 + f * .2, .9 + f * .2], 'head')
    for x in ((1,) if f == 0 else (-1, 1)):  # it spills
        a = c + V(x * rx * 1.02, .4, 1.5); d = min(a[1] - .8, [4, 7.6, 12][f]); b.limb([a, a + V(x * 1.7, -d * .4, .2), a + V(x * (2 + f * .4), -d, .3)], [1.2 + f * .4, 1.1 + f * .4, 1 + f * .3], 'waterl', paint=lambda P, N: [('water', np.sin(P[..., 2] * 3) > .4)]); [b.ball(a + V(x * (2 + f * .4) + k * 1.1, -d + b.t * .5, .4 + k), .9 + f * .2, 'foam') for k in (-1, 0, 1)]
    for i in range(1 + f): g = i * 2.2 + .7; p = c + V(np.cos(g) * rx * .5, 1, np.sin(g) * rz * .5); b.ball(p, (1.6 + f * .4, .35, 1.5 + f * .4), 'lily'); b.ball(p + V(0, .8, 0), .8 + f * .25, 'lilyf')
    if f: p = c + V(b.t * 1.2 - .6, 4 + f * 1.8, 2); b.limb([p + V(-2.4, -1.4, 0), p, p + V(2.2, -.6, 0)], [.5, 1.5 + f * .3, .9], 'fish'); b.leaf(p + V(-2.2, -1.2, 0), (-1, -.5, 0), 2.6, 1.2, 'fish')
    [b.ball(c + V(np.cos(g) * rx * .7, 2.6 + f + ((i * 2.7 + b.t * 2) % 5), np.sin(g) * rz * .6), .5 + f * .1, 'spark') for i, g in enumerate(np.linspace(.4, 5.8, 3 + f * 3))]
# ---------- Sprigget, grove mantis ----------
def sprigget_b(b, f):
    b.mat(body='#a8c86a', belly='#f4f0c8', patt='#6a9a4a', leg='#8ab45a', arm='#c4dc84', blade='#f4f8d8', wing='#d8ecb0', eyeb='#e8587a'); S = SZ[f]; o = b.off; L_ = [5, 7.6, 10.6][f]
    for i, (z, g) in enumerate([(1.6, .5), (-2.6, -.7)]):
        for x in (-1, 1): s = b.sw * (1 if (i + (x > 0)) % 2 else -1); a = V(x * 1.6 * S, L_ + 1, z * S) + o; kn = V(x * 6.4 * S, L_ + 4.4 * S, (z + g * 4) * S + s * 1.4) + o * .5; ft = V(x * 8.2 * S, .6 + max(0, s) * 1.4, (z + g * 7) * S + s * 3); b.limb([a, kn, ft], [1.2 * S, .95 * S, .5 * S], 'leg')
    ab = [V(0, L_ + 1.4, 0) + o, V(0, L_ + 2.6 * S, -5.4 * S) + o, V(b.tail, L_ + 4.6 * S, -11 * S) + o]; b.limb(ab, [2.4 * S, 3.7 * S, 1 * S], 'body', paint=lambda P, N: [('patt', (np.sin(P[..., 2] * 1.6 / S) > .5) & (N[..., 1] > -.2)), ('belly', N[..., 1] < -.5)])
    for x in (-1, 1): b.leaf(V(x * 1.4 * S, L_ + 3.6 * S, -1.6 * S) + o, (x * (.22 + b.flap * .25), .34 + b.flap * .1, -1), 13 * S, 2.6 * S, 'wing')
    th = V(0, L_ + 9.6 * S, 3 * S) + o + b.head * .5; b.limb([V(0, L_ + 1.4, .6) + o, th], [2.2 * S, 1.6 * S], 'body', paint=lambda P, N: [('belly', N[..., 2] > .55)]); h = th + V(0, 2.8, 1.4) * S + b.head * .5; H = 3.9 * S; b.ball(h, V(3.6, 2.7, 2.9) * S, 'body'); b.limb([h, h + V(0, -3, 1.4) * S], [2.3 * S, .9 * S], 'body')
    for x in (-1, 1):
        e = h + V(x * 3.1, .9, .9) * S; b.ball(e, V(1.75, 2.1, 1.75) * S, 'eyeb'); b.mark(e + V(x * .3, .5, 1.7) * S, (x * .5, .1, 1), ['W.', '.K'] if not b.hurt else ['KK'], {'W': '#ffffff', 'K': '#3a1030'}, 5); a = h + V(x * 1, 2.2, 1) * S; b.limb([a, a + V(x * 2.2, 3.6, 1) * S, a + V(x * 5, 5.6 + b.t * .5, .6) * S], [.5 * S, .4, .25], 'patt')
        rch = b.a.get('lunge', 0); cst = b.a.get('cast', 0); s0 = th + V(x * 1.3, -1.4, .8) * S; el = s0 + V(x * (3.6 - rch), -3.4 + cst * 5, 3.4 + rch * 1) * S; wr = el + V(x * (.8 - rch), 6.8 - rch * 5, 1.6 + rch * 3.4) * S; tip = wr + V(-x * .6, -5.6 + rch * 3 + cst * 8, 2.4 + rch * 3) * S; b.limb([s0, el], [1.4 * S, 1.5 * S], 'arm'); b.limb([el, wr], [1.9 * S, 1.3 * S], 'arm', flat=(.7, 1, 1)); b.limb([wr, (wr + tip) / 2 + V(0, .8, .8) * S, tip], [1.2 * S, .9 * S, .25], 'blade'); [b.limb([el + (wr - el) * t, el + (wr - el) * t + V(0, .2, 1.9) * S], [.5 * S, .1], 'blade') for t in (.35, .6, .85)]
    if b.mouth: b.mat(gum='#8a2438'); b.ball(h + V(0, -2.6, 2) * S, 1.1 * S, 'gum')
    return anchors(h, H, L_, o, L_ + 5 * S, ab[2], .7, tail=[ab[1], ab[1] * .6 + ab[2] * .4, ab[1] * .3 + ab[2] * .7, ab[2]], bug=1, S=S, th=th)
def sprigget_f(b, f, q):  # it's a flower, until it isn't
    b.mat(pet='#f07aa8', petl='#ffc4dc', petd='#c04a86', heart='#ffd86a', vine='#5f8f4a').glow('pollen', '#ffe88a', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; c = (q['th'] + V(0, -1, -2.4 - f * .6) * q['S'] ** .5) if 'th' in q else h + V(0, -H * .5, -H * .95); n = [5, 7, 9][f]; L_ = [8, 12.5, 18][f]; op = 1 + b.flap * .08
    for lay in range(1 + (f > 0)):
        for i in range(n):
            g = 1.5708 + (i - (n - 1) / 2) / n * 6.283 + (lay * .35); l = L_ * op * (1 - lay * .36); d = V(np.cos(g), np.sin(g), -.18 + lay * .3); m = ['pet', 'petl'][(i + lay) % 2] if lay == 0 else 'petl'; e = c + d * l
            if e[1] < 1: continue
            b.limb([c + V(0, 0, lay * .8), c + d * l * .55 + V(0, 0, lay * .8), e], [1.2, 2.2 + f * .95 - lay * .5, .5], m, flat=(1, 1, .32)); b.limb([c + d * 1.2 + V(0, 0, .5 + lay), c + d * l * .74 + V(0, 0, .7 + lay)], [.5 + f * .1, .2], 'petd')
    for i in range(1 + f): p = q['tail'][min(3, 1 + i)] + V(0, 1.6 + f * .6, 0); [b.leaf(p, (np.cos(g) * .9, .5, np.sin(g) * .9), 3 + f * 1.3, 1.2 + f * .4, 'petl' if k % 2 else 'pet') for k, g in enumerate(np.arange(5) * 1.2566)]; b.ball(p + V(0, .6, 0), .9 + f * .2, 'heart')
    t = h + V(0, H * .72, 0); [b.leaf(t, (np.cos(g) * .8, .7, np.sin(g) * .8), 2.8 + f * 1.4, 1.1 + f * .4, 'pet') for g in np.arange(5) * 1.2566 + .3]; b.ball(t + V(0, .7, 0), .9 + f * .25, 'heart')
    [b.ball(c + V(np.cos(g) * L_ * .95, np.sin(g * 2) * L_ * .4 + 2 + b.t * 1.4, 4 + np.sin(g) * 5), .6 + f * .1, 'pollen') for g in np.linspace(.3, 5.9, 4 + f * 3)]
# ---------- Nimbud, gale whale ----------
def nimbud_b(b, f):
    b.mat(body='#6f9fd0', belly='#f6f4ea', patt='#4a78ac', groove='#c8d4dc', spot='#a4cbe8'); S = [1, 1.35, 1.7][f]; o = b.off; y = [10, 14, 19][f] + b.t * 1.3 + b.sw * .8; c = V(0, y, 0) + o; Lz = [8.4, 9.6, 10.6][f] * S
    pt = lambda P, N: [('belly', N[..., 1] < -.05), ('groove', (N[..., 1] < -.12) & (np.sin(P[..., 0] * 2.3 / S) > .55)), ('spot', (N[..., 1] > .5) & (np.sin(P[..., 2] * 1.1) * np.sin(P[..., 0] * 1.4 + 1) > .55))]
    b.ball(c + V(0, .3, 1.6) * S, V(6.9, 6, 8.2) * S, 'body', paint=pt); b.limb([c + V(0, .2, -2) * S, c + V(b.tail * .5, 1.4, -9) * S, c + V(b.tail, 4, -13.4 - f) * S], [5.4 * S, 3 * S, 1.3 * S], 'body', paint=lambda P, N: [('belly', N[..., 1] < -.35)]); T = c + V(b.tail, 4, -13.4 - f) * S
    for x in (-1, 1): b.leaf(T, (x * 1, .55 + b.t * .1, -.5), 6.6 * S, 2 * S, 'body'); g = b.flap * .6; a = c + V(x * 6, -1.6, 2.4) * S; b.limb([a, a + V(x * 4, -1.4 + g * 3, -1.6) * S, a + V(x * 7.6, -2 + g * 6, -4.4) * S], [2.4 * S, 2 * S, .4], 'patt', flat=(1, .4, 1))
    h = c + V(0, .4, 6.4) * S + b.head * .4; H = 6 * S; b.eyes(h, 5.4 * S, .2 * S, .4 * S, '#ffcf5a', face=1.2)
    if b.mouth: b.mat(gum='#8a4a6a'); b.ball(c + V(0, -2.2, 8.2) * S, V(4.6, 1.6, 2) * S, 'gum')
    else: [b.ball(c + V(np.sin(g) * 6.5, -.9 + abs(np.sin(g)) * .5, 1.6 + np.cos(g) * 7.9) * S, .55 * S, 'patt') for g in np.linspace(-1.15, 1.15, 17)]
    return anchors(h, H * .8, y - 4 * S, o, y + 6 * S, T, .8, tail=[c + V(0, 1, -7) * S, c + V(0, 1.6, -9) * S, c + V(0, 2.8, -11) * S, T], whale=1, S=S, c=c)
def nimbud_f(b, f, q):  # it carries the weather
    b.mat(cloud='#ffffff', cloudd='#c4d2ea', cloudp='#f4c8d8', kite='#f08a5a').glow('wind', '#dff6ff', '#ffffff'); o = q['o']; r = R_(11); L0 = q['L']; n = [9, 16, 26][f]; R0 = [2.7, 3.6, 4.7][f]
    for i in range(n):
        t = (i + .5) / n; g = (r.random() - .5) * 1.9; z = (6.6 - t * 15) * L0 * (q.get('S', 1) ** .6); w = R0 * (.65 + .5 * np.sin((t * .9 + .05) * 3.14)) * (.8 + r.random() * .4); p = V(np.sin(g) * (4.4 + f * 1.4), q['back'] - 1 + np.cos(g) * (1 + f * 1.1) + (b.t * .5 if i % 2 else 0), z) + o; b.ball(p, (w * 1.15, w, w * 1.1), 'cloud', paint=lambda P, N: [('cloudd', N[..., 1] < -.15), ('cloudp', (N[..., 1] < .15) & (N[..., 0] > .3))])
    if f: k = 9 + f * 3; [b.ball(V(np.cos(g) * [0, 13, 18][f], q['back'] - [0, 6, 9][f] + np.sin(g * 2) * 1.6 + b.t * .6, np.sin(g) * [0, 11, 15][f] - 1) + o, (2.1 + f * .6) * (.7 + .3 * np.sin(g * 3)), 'cloud', paint=lambda P, N: [('cloudd', N[..., 1] < -.1)]) for g in np.linspace(3.4, 6.0 + f * .1, k)]
    for x in (-1, 1): a = V(x * (6 + f * 2), q['back'] - 3, 2) + o; b.curl(a, 2.2 + f * 1.3, .85, 'wind', x, .7 + f * .15, .7, .6)
    if f == 2: [b.limb([V(np.cos(g) * 15, q['back'] + 2 + np.sin(g) * 11, -4) + o, V(np.cos(g + .16) * 15, q['back'] + 2 + np.sin(g + .16) * 11, -4) + o], [.55, .55], 'wind') for g in np.arange(.5, 2.7, .3)]
# ---------- Stinglet, venom scorpion ----------
def barbet_b(b, f):
    b.mat(body='#7a3f6a', belly='#e0a8b0', patt='#4f2650', leg='#94507a', claw_='#a85a84', clawl='#d88aa8'); S = [1, 1.3, 1.6][f]; o = b.off; L_ = [3.4, 4.8, 6.4][f]
    for i in range(4):
        for x in (-1, 1): z = (2.4 - i * 2.3) * S; s = b.sw * (1 if (i + (x > 0)) % 2 else -1); a = V(x * 3 * S, L_ + 1, z) + o; b.limb([a, V(x * 7.4 * S, L_ + 3.8 * S, z * 1.3 + s) + o * .5, V(x * 10.4 * S, .6 + max(0, s) * 1.2, z * 1.7 + s * 2.6)], [1.3 * S, 1.1 * S, .4 * S], 'leg')
    for i in range(5): t = i / 4; b.ball(V(0, L_ + (2.2 + t * .5) * S, (3.4 - i * 2.6) * S) + o, V(4.9 - t * 1.4, 3.1 - t * .5, 2.6) * S, 'body', paint=lambda P, N: [('patt', N[..., 2] < -.35), ('belly', N[..., 1] < -.45)])
    h = V(0, L_ + 3.4 * S, 6.6 * S) + o + b.head * .6; H = 4 * S; b.ball(h, V(4.2, 3.3, 3.7) * S, 'body', paint=lambda P, N: [('belly', N[..., 1] < -.4)]); b.eyes(h, 2.5 * S, .9 * S, 2.9 * S, '#c8f04a', glowing=True); [b.ball(h + V(x * 1, 2.4, 2.4) * S, .5 * S, 'claw_') for x in (-1, 1)]
    if b.mouth: b.mat(gum='#8a2438'); b.ball(h + V(0, -1.6, 3) * S, V(1.7, 1, 1) * S, 'gum')
    lu, up, op = b.a.get('lunge', 0), b.a.get('cast', 0) + b.a.get('back', 0) * .7, .35 + b.mouth * .5 + b.t * .1
    for x in (-1, 1):
        a = V(x * 3.4, 0, 5) * S + V(0, L_ + 2 * S, 0) + o; e = a + V(x * 5.4, 1.6 + up * 4, 2) * S; p = e + V(-x * .6, .6 + up * 4, 4.4 + lu * .8) * S; b.limb([a, e, p], [1.7 * S, 1.5 * S, 1.6 * S], 'leg'); b.ball(p, V(2.7, 2.3, 3) * S, 'claw_', paint=lambda P, N: [('clawl', N[..., 1] > .5)]); [b.limb([p + V(k * 1.3, .2, 1.8) * S, p + V(k * (1.6 + op * 2), .3, 4) * S, p + V(k * (.4 + op), .3, 6) * S], [1.4 * S, 1.1 * S, .25], 'claw_' if k > 0 else 'clawl') for k in (-1, 1)]
    T = V(0, L_ + 2.8 * S, -8 * S) + o; return anchors(h, H, L_, o, L_ + 5 * S, T, .85, tail=[T + V(0, 0, 2 * S), T + V(0, 0, S), T, T], scorp=1, S=S)
def barbet_f(b, f, q):  # a lantern full of something you shouldn't drink
    b.mat(seg='#8a4678', segl='#c87aa4', thorn='#f4e0b0', cap='#4f2650').glow('ven', '#9af04a', '#fdffd8'); h, H, o = q['h'], q['H'], q['o']; n = [6, 8, 10][f]; R0 = [7, 11, 15.4][f]; a = q['tail'][2] if 'scorp' in q else V(0, q['back'] - 1, -6 * q['L']) + o; st = b.a.get('lunge', 0) * 3 + b.a.get('cast', 0) * -1; P = []
    for i in range(n): t = i / (n - 1); g = -1.9 + t * 3.5; P.append(a + V(b.tail * t * .8, R0 * (1 - np.cos(t * 2.5)) * .72 + t * 2, -np.sin(t * 2.7) * R0 * .72 + t * t * (R0 * .55 + st)))
    for i, p in enumerate(P): t = i / (n - 1); w = [2, 2.7, 3.5][f] * (1 - t * .38); b.ball(p, (w, w * .92, w), 'seg' if i % 2 else 'segl'); (f and i % 2 == 0 and i) and b.limb([p, p + V(0, .5, -1.6 - f * .8) * 1.5], [w * .5, .2], 'thorn')
    e = P[-1] + V(0, 1 + f * .4, 2.2 + f); w = [2.7, 3.8, 5.2][f]; b.ball(e, (w, w * 1.05, w), 'ven', ); b.ball(e + V(0, w * .72, -.6), (w * .8, w * .55, w * .8), 'cap'); [b.limb([e + V(np.cos(g) * w * .72, w * .72, np.sin(g) * w * .72), e + V(np.cos(g) * w * 1.04, 0, np.sin(g) * w * 1.04), e + V(np.cos(g) * w * .5, -w * .86, np.sin(g) * w * .5)], [.55 + f * .1] * 3, 'cap') for g in np.arange(4) * 1.5708 + .5]; b.limb([e - V(0, w * .8, 0), e + V(0, -w * 1.5, 1), e + V(0, -w * 1.7, 2.6 + f)], [1 + f * .25, .8 + f * .1, .15], 'thorn')
    if 'scorp' not in q:
        for i in range(2 + f): z = (4 - i * 3.4) * q['L']; [b.limb([V(x * 4, q['back'] - 2, z) + o, V(x * 6.6, q['back'] + 1.6 + f, z - 1.6) + o], [1.3 + f * .2, .2], 'thorn') for x in (-1, 1)]
    [b.ball(e + V(np.cos(g) * w * 1.7, -w * .6 - ((i * 1.7 + b.t * 2) % 4), np.sin(g) * w), .55 + f * .1, 'ven') for i, g in enumerate(np.linspace(.4, 5.6, 2 + f * 2))]
BEASTS = {'grubble': Kind(grubble_b, grubble_f, '#6d5a66', '#7d7482', 5), 'dinglet': Kind(dinglet_b, dinglet_f, '#5c6478', '#d8a040', 2), 'puddlet': Kind(puddlet_b, puddlet_f, '#5fa08a', '#3f8fc4', 6), 'sprigget': Kind(sprigget_b, sprigget_f, '#a8c86a', '#f07aa8', 3), 'nimbud': Kind(nimbud_b, nimbud_f, '#6f9fd0', '#ffffff', 4), 'barbet': Kind(barbet_b, barbet_f, '#7a3f6a', '#8a4678', 3)}
SIZE = {'grubble': [1.08, 1.44, 1.66], 'dinglet': [1.0, 1.18, 1.34], 'puddlet': [1.02, 1.4, 1.64], 'sprigget': [1.08, 1.26, 1.4], 'nimbud': [1.12, 1.28, 1.46], 'barbet': [1.04, 1.2, 1.34]}
