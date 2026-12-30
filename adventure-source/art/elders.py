"""The eleven Elders, one for each type: very old and very large. python3 elders.py <out folder> [names]
They have one form each, on a sheet with 160-pixel cells: b_<id>4.png"""
import sys
from multiprocessing import Pool
from PIL import Image
from beast import *
from beasts2 import zig
R = np.random.default_rng
def puff(b, c, r, n, m, seed=1, flat=.8, top=0):
    q = R(seed)
    for _ in range(n): g, u = q.random() * 6.283, q.random(); d = V(np.cos(g) * r[0] * u ** .5, (q.random() - .5 + top) * r[1] * 2 * flat, np.sin(g) * r[2] * u ** .5); s = (.34 + q.random() * .3) * min(r); b.ball(V(*c) + d, (s, s * .86, s), m)
def old_eyes(b, h, x, y, z, col, s=1):  # small, bright and patient, under a heavy brow
    K, C = '#1c1228', '*' + col
    for q in (-1, 1): r = (['LLLLL.', '.LKKLL', '.KCCK.', '..CC..'] if q < 0 else ['.LLLLL', 'LLKKL.', '.KCCK.', '..CC..']) if not b.hurt else (['LLL...', '..LLL.', 'LLL...'] if q < 0 else ['...LLL', '.LLL..', '...LLL']); b.mark(h + V(q * x, y, z), (q * .8, .1, .7), r, {'K': K, 'C': C, 'L': K}, 6)
def caldera(b, f):  # Ember. A tortoise that a mountain grew on
    b.mat(skin='#8a5a4a', belly='#d8a878', patt='#5a3434', rock='#5a4650', rock2='#7a5f62', claw='#e8d8c0').glow('lava', '#ff5a1c', '#ffd23a').glow('fire', '#ff7a1c', '#ffd23a').glow('core', '#ffe06a', '#ffffff'); o = b.off * .5
    for i, (x, z) in enumerate([(-9, 7.5), (9, 7.5), (-9, -7.5), (9, -7.5)]): b.leg(x, 9.4, z, i, 'skin', 3.9, None, 'claw', bend=.4, low=2.4)
    c = V(0, 11.4, 0) + o; b.ball(c, (12.4, 5.4, 13.4), 'skin', paint=belly('belly', -.35)); b.ball(c + V(0, 1.6, 0), (13.8, 3.2, 14.8), 'rock2')
    for i in range(6): t = i / 5; b.ball(c + V(0, 2.4 + t * 12, -.6), (12.8 * (1 - t * .68), 3.4, 13.4 * (1 - t * .68)), 'rock', paint=lambda P, N: [('lava', np.abs(np.sin(P[..., 0] * .46 + np.sin(P[..., 1] * .42) * 1.5) * np.cos(P[..., 2] * .4 + np.sin(P[..., 1] * .5))) < .075), ('rock2', np.sin(P[..., 1] * 1.4 + np.sin(P[..., 0] * .5)) > .82)])
    top = c + V(0, 17.4, -.6); b.ball(top + V(0, .2, 0), (3.2, 1.1, 3.2), 'lava'); b.flame(top, 2.6, 7 + b.t + b.mouth * 5, a='fire', b='core'); [b.limb([top + V(np.sin(g) * 3, 0, np.cos(g) * 3), top + V(np.sin(g) * 6.4, -6, np.cos(g) * 6.4), top + V(np.sin(g + .2) * 9.6, -12, np.cos(g + .2) * 9.6)], [.9, 1.0, .5], 'lava') for g in (.35, 2.2, 4.0, 5.4)]
    n0 = c + V(0, .6, 10.6); h = n0 + V(0, 3 + b.t * -.3, 9.4) + b.head * .9; b.limb([n0, (n0 + h) / 2 + V(0, -.6, 0), h], [4.4, 3.8, 3.6], 'skin', paint=belly('belly', -.35)); b.ball(h + V(0, .5, .6), (4.7, 4, 5), 'skin', paint=spots('patt', .8, .5, .3)); q = b.mouth; b.ball(h + V(0, -.6, 4.2), (3.3, 2.5, 2.8), 'skin'); b.ball(h + V(0, -2.2 - q * 1.4, 3.6), (3, 1.2, 2.8), 'belly'); b.limb([h + V(0, -.4, 6.4), h + V(0, -1.8, 7.4)], [1.1, .3], 'claw')
    if q: b.ball(h + V(0, -1.9, 4.6), (2.3, 1.2, 2), 'core')
    b.limb([h + V(-3.6, 3, 1.4), h + V(0, 4, 3), h + V(3.6, 3, 1.4)], [1, 1.2, 1], 'patt'); old_eyes(b, h, 3.6, 1.1, 3, '#ffd23a'); b.limb([c + V(0, -1, -12.4), c + V(b.tail * 1.4, -3, -17), c + V(b.tail * 3, -3.4, -20)], [2.6, 1.7, .4], 'skin')
def fathom(b, f):  # Tide. She was a whirlpool once, and she got tired of going round
    b.mat(body='#2a6a86', belly='#bfe6dc', patt='#174a66', fin='#3f9aa0', kelp='#5a8a3a', kelp2='#8ab04a', shell='#e8c8b0').glow('pearl', '#8ff0e0', '#ffffff'); o = b.off * .6; pt = both(belly('belly', -.35), spots('patt', .5, .45, .1)); c = V(0, 11, -2) + o
    b.ball(c, (10.4, 8, 13.4), 'body', paint=pt); b.ball(c + V(0, .4, 7), (8.4, 7.4, 8), 'body', paint=pt); n0 = c + V(0, 3, 12); h = V(0, 37, 14.5) + o + b.head * 1.3; b.limb([n0, n0 + V(0, 8, 5), n0 + V(0, 17, 2.4), h + V(0, -1, -1)], [6.4, 4.6, 3.6, 3.4], 'body', paint=belly('belly', -.2, .72)); b.ball(h + V(0, .4, .6), (4.6, 4, 5), 'body', paint=spots('patt', .8, .5, .3)); q = b.mouth; b.ball(h + V(0, -.6, 5), (3.2, 2.2, 3.8), 'body'); b.ball(h + V(0, -2 - q * 1.6, 4.4), (2.9, 1.1, 3.6), 'belly')
    if q: b.ball(h + V(0, -1.7, 5), (2.3, 1.1, 2.6), 'pearl')
    old_eyes(b, h, 3.6, 1, 2.8, '#8ff0e0')
    for x in (-1, 1):
        for z, L_, k in ((6, 13, 1), (-9, 9.5, -1)): a = c + V(x * 7.4, -2.6, z); s = b.sw * k * x * 1.6 + b.flap * 1.4; t = a + V(x * L_, -4.8 + s, -4.4); b.limb([a, (a + t) / 2 + V(0, .8, 1.6), t], [3.6, 3.1, .6], 'fin', flat=(1, .42, 1.15))
        for i in range(3): b.leaf(h + V(x * 3.4, 1.4 - i * 1.8, -1 - i * .6), (x, .5 - i * .3, -.8), 8 - i * 1.4, 1.8, 'fin')
    for i in range(7): t = i / 6; p = n0 + (h - n0) * t + V(0, 0, -4.4 - 1.5 * np.sin(t * 3.14)); b.leaf(p, (0, .6, -1), 6.4 - t * 1.6, 2.2, 'fin')
    for i, (x, z, L_) in enumerate([(-6, 5, 9), (6.4, 2, 10), (-7.6, -4, 9), (7, -7, 8), (0, -9, 8)]): p = c + V(x, 5.4, z); P = [p, p + V(np.sign(x) * 3.4, -1.4, 0), p + V(np.sign(x) * 5 + b.t * .8, -L_ * .7, .6), p + V(np.sign(x) * 4.6 - b.t, -L_, 0)]; b.limb(P, [1.1, 1.2, 1, .4], 'kelp' if i % 2 else 'kelp2')
    for i, (x, y, z) in enumerate([(-4, 7.4, 1), (3.4, 7.6, -4), (-2, 7.6, -8), (5.4, 6.4, 4)]): b.ball(c + V(x, y, z), (1.9, 1.5, 1.9), 'shell'); b.ball(c + V(x, y + 1.2, z), .9, 'pearl')
    for i in range(6): b.ball(n0 + V((-1) ** i * 3.8, 1 + i * 3.4, 3.4 - i * .3), .95, 'pearl')
    T = c + V(0, 1, -12); e = T + V(b.tail * 3, 7, -11); b.limb([T, T + V(b.tail, -1, -5.6), e], [5, 3, 1.2], 'body', paint=pt); [b.leaf(e, (x, .5, -.7), 8, 3, 'fin') for x in (-1, 1)]
def hillfather(b, f):  # Grove. People used to live on him. Some of them still do
    b.mat(body='#7a6244', belly='#c8ab7a', patt='#5c4830', claw='#efe0c0', grass='#6a9a3c', grass2='#8ab84a', leaf='#4f8a3c', leaf2='#e88a9a', trunk='#6a4a38', wall='#f0e2c4', roof='#c2543a', door='#5a3a2c').glow('win', '#ffc04a', '#fff3c0'); q = quadruped(b, f, long=1.05, fat=1.42, neck=(1.6, 6), head=1.06, legr=4, leglen=-2.4, legs=(5, 7, -6.6), snout=(4, 3, 4), tail=(6, 5, 1), paint=spots('patt', .5, .45, .1)); h, H, o = q['h'], q['H'], q['o']; old_eyes(b, h, H * .62, H * .26, H * .7, '#ffe08a'); b.ball(h + q['snout'] * 0 + (q['snout'] - h) + V(0, 1.4, 3.6), (1.7, 1.2, 1), 'door')
    for x in (-1, 1): b.ball(h + V(x * 5, 4.4, -1), (2, 2.2, 1.3), 'body'); b.ball(h + V(x * 5, 4.4, -.3), (1.2, 1.4, .9), 'belly')
    c = V(0, q['back'] - 2.4, -1.4) + o; b.ball(c, (9.6, 5.4, 12.4), 'grass', paint=lambda P, N: [('grass2', np.sin(P[..., 0] * 1.1) * np.sin(P[..., 2] * .9 + P[..., 1]) > .3)]); r = R(4)
    for i in range(44): g = r.random() * 6.283; u = .82 + r.random() * .2; p = c + V(np.cos(g) * 9.6 * u, 1.2 + r.random() * 1.6, np.sin(g) * 12.2 * u); b.limb([p, p + V(np.cos(g) * 1.6, -4 - r.random() * 4, np.sin(g) * 1.2)], [1, .3], 'grass' if i % 2 else 'grass2')
    def tree(p, k, m): b.limb([p, p + V(.4, 5 * k, 0)], [1.1 * k, .7 * k], 'trunk'); [b.ball(p + V(x * k, (6.4 + y) * k, z * k), 2.8 * k, m) for x, y, z in ((0, 1.6, 0), (-2, 0, .6), (2.1, .2, -.4), (.2, .1, 1.8), (0, 0, -1.8))]
    tree(c + V(-4.4, 4, -5.6), 1.15, 'leaf'); tree(c + V(4.6, 3.8, -7), .92, 'leaf2'); tree(c + V(-5.4, 3.4, 4.6), .7, 'leaf')
    w = c + V(2.4, 4.4, 2.6); A = [w + V(x * 2.6, y, z * 2.2) for y in (0, 3.6) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; [b.quad(A[i], A[(i + 1) % 4], A[4 + (i + 1) % 4], A[4 + i], 'wall') for i in range(4)]; rg = [w + V(0, 6.6, 2.8), w + V(0, 6.6, -2.8)]; e = [w + V(x * 3.4, 3.2, z * 2.8) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; b.quad(e[0], rg[0], rg[1], e[3], 'roof', .05); b.quad(e[1], e[2], rg[1], rg[0], 'roof', -.05); [b.tri(A[4 + i] * 1, A[4 + j] * 1, w + V(0, 6.2, z), 'wall') for i, j, z in ((0, 1, 2.2), (2, 3, -2.2))]
    for x, z in ((1, 2.3), (-1, -2.3)): b.quad(w + V(x * .4, 1.4, z), w + V(x * 1.7, 1.4, z), w + V(x * 1.7, 2.8, z), w + V(x * .4, 2.8, z), 'win', .1)
    b.quad(w + V(2.7, 1.2, 1), w + V(2.7, 1.2, -.6), w + V(2.7, 2.7, -.6), w + V(2.7, 2.7, 1), 'win', .1); b.quad(w + V(-1.8, 0, 2.3), w + V(-.5, 0, 2.3), w + V(-.5, 2.4, 2.3), w + V(-1.8, 2.4, 2.3), 'door'); b.ball(w + V(1.8, 7.4 + b.t, -1), .8, 'wall'); b.ball(w + V(2.6, 9 + b.t, -1.2), 1.1, 'wall'); b.limb([w + V(1.6, 4.4, -1), w + V(1.6, 6.8, -1)], [.7, .7], 'patt')
def henge(b, f):  # Stone. A ring of stones that stood up one night to see where the road went
    b.mat(rock='#8a8494', rock2='#a8a0a8', dark='#5a5468', moss='#7a9a4a').glow('rune', '#ffc45a', '#fff3c0').glow('heart', '#ff9a3a', '#fff0c0'); o = b.off; pt = lambda P, N: [('dark', np.sin(P[..., 1] * .9 + np.sin(P[..., 0] * .7)) > .86), ('moss', (N[..., 1] > .55) & (np.sin(P[..., 0] * 1.3) * np.sin(P[..., 2] * 1.1 + 1) > -.1))]
    def slab(a, e, w, d, m='rock'): a, e = V(*a), V(*e); b.limb([a, (a + e) / 2, e], [1, 1.04, .94], m, paint=pt, flat=(w, max(w, d) * .5, d), n=16)
    for i, (x, z) in enumerate([(-9.6, 5.4), (9.6, 5.4), (-9.6, -5.4), (9.6, -5.4)]): s = b.sw * (1 if i in (0, 3) else -1); up = max(0, s) * 1.6; slab((x, 2.6 + up, z + s * 2.6), (x * .96, 15 + up * .6, z * .92 + s) + o * .5, 3.5, 2.7); b.mark(V(x * 1.02, 9 + up, z + (2.8 if z > 0 else -2.8) + s * 1.8), (0, .1, 1 if z > 0 else -1), ['..R..', '.R.R.', 'R...R', '.RRR.', '..R..'], {'R': '*#ffc45a'}, 5)
    y = 19 + b.t * .8; 
    for z in (5, -5): slab(V(-12.4, y, z) + o * .8, V(12.4, y, z) + o * .8, 2.9, 2.9, 'rock2')
    for x in (-10, 10): slab(V(x, y + .4, -5) + o * .8, V(x, y + .4, 5) + o * .8, 2.4, 2.4)
    c = V(0, y - 6.6 + b.t * .5, 0) + o; b.ball(c, 4.2 + b.mouth, 'heart'); [b.ball(c + V(np.cos(g) * 6.6, np.sin(g * 2) * 2.4, np.sin(g) * 5), (1.5, 1.2, 1.4), 'rock', paint=pt) for g in np.linspace(0, 5.5, 7) + b.t * .22]
    h = V(0, y + 9.4 - b.t * .6, 3.6) + o * 1.3 + b.head * 1.1; b.ball(h, (7, 6.2, 5.6), 'rock', paint=pt); b.ball(h + V(0, 4.4, -.6), (8.6, 2, 6.2), 'rock2', paint=pt); b.ball(h + V(0, -4.4 - b.mouth * 2, 1.6), (5.2, 2, 4.2), 'rock2', paint=pt); [b.limb([h + V(x * 6.4, 5, -1), h + V(x * 9.4, 9.4, -2), h + V(x * 8.4, 14.4, -2.4)], [2.4, 1.9, .9], 'rock', paint=pt) for x in (-1, 1)]
    if b.mouth: b.ball(h + V(0, -3.6, 3.4), (3.8, 1.6, 2.4), 'heart')
    for x in (-1, 1): b.mark(h + V(x * 2.8, .8, 5.4), (x * .4, .1, 1), ['RRR.', 'RHHR', '.RR.'] if not b.hurt else ['RR..', '.RRR'], {'R': '*#ffc45a', 'H': '*#fffbe0'}, 6)
    b.mark(h + V(0, 3, 6), (0, .1, 1), ['..R..', '.R.R.', 'R.R.R', '.R.R.', '..R..'], {'R': '*#ffc45a'}, 6)
def nightmother(b, f):  # Shade. The dark under every bed is a feather of hers. She's sorry about that
    b.mat(body='#33284e', belly='#8a78a8', patt='#241a3c', beak='#d8b878', leg='#5a4a6a', edge='#5a4a86').glow('star', '#cfb4ff', '#ffffff').glow('moon', '#ffe9b0', '#ffffff'); o = b.off; c = V(0, 21, -2) + o; st = lambda P, N: [('belly', (N[..., 2] > .55) & (N[..., 1] < .5) & (np.sin(P[..., 1] * 1.6 + np.abs(P[..., 0]) * .9) > .1))]
    b.limb([c + V(0, -7, -3), c, c + V(0, 8, 2.4)], [7.4, 9, 6], 'body', paint=st); h = c + V(0, 15, 5) + b.head * 1.2; b.ball(h, (6, 5.6, 6), 'body'); q = b.mouth
    b.limb([h + V(0, .2, 4.6), h + V(0, -.4 + q * .8, 9), h + V(0, -2.6 + q, 12.6)], [2.6, 1.8, .4], 'beak', flat=(.8, 1, 1)); b.limb([h + V(0, -1.8, 4.4), h + V(0, -2.6 - q * 2, 9)], [1.7, .5], 'beak', flat=(.8, .7, 1)); old_eyes(b, h, 4, 1.4, 4, '#ffe9b0')
    for i in range(5): b.leaf(h + V((i - 2) * 1.5, 4.6, -1), ((i - 2) * .3, 1, -1.1), 8 - abs(i - 2) * 1.2, 1.6, 'edge' if i % 2 else 'body')
    for x in (-1, 1):
        s = b.sw * x; g = .5 + b.flap * .5; sh = c + V(x * 6, 7, 0); wr = sh + V(x * (12 + g * 3), 4 + g * 8, -2); b.limb([sh, (sh + wr) / 2 + V(0, 2, 0), wr], [4, 3, 2], 'body')
        for i in range(8): t = i / 7; a = sh * (1 - t) + wr * t; an = -1.5 + t * (1.15 + g * .5); d = V(x * np.cos(an), np.sin(an), -.3); L_ = 17 + 5 * np.sin(t * 3.1); b.leaf(a, d, L_, 3, 'body' if i % 2 else 'edge', -.04 * i); b.f.mark((a + d * L_ * .72 / np.linalg.norm(d)) * b.k, (0, .1, 1), ['S'], {'S': '*#cfb4ff'}, 9); b.f.mark((a + d * L_ * .5) * b.k, (0, .1, 1), ['.S.', 'SSS', '.S.'] if i % 3 == 1 else ['S'], {'S': '*#e8dcff'}, 9)
        b.limb([V(x * 4, 13, -1) + o, V(x * 4.4, 6 + max(0, s) * 2, s * 3), V(x * 4.4, 1.6 + max(0, s) * 2, s * 3.4 + 1)], [2.4, 1.2, 1.1], 'leg'); [b.limb([V(x * 4.4, 1.4 + max(0, s) * 2, s * 3.4 + 1), V(x * 4.4 + k * 2.6, .8 + max(0, s) * 2, s * 3.4 + (5 if k else 6))], [1, .4], 'leg') for k in (-1, 0, 1)]
    for i in range(5): b.leaf(c + V((i - 2) * 1.4, -8, -6), ((i - 2) * .3 + b.tail * .15, -.62, -1), 15, 2.6, 'body' if i % 2 else 'edge')
    m = h + V(0, 11.4 + b.t * .6, -3); b.limb([m + V(np.cos(g) * 5, np.sin(g) * 5, 0) for g in np.linspace(3.6, 7.9, 9)], [.3, .9, 1.3, 1.6, 1.7, 1.6, 1.3, .9, .3], 'moon', n=50)
def thunderhead(b, f):  # Storm. A cloud that decided to have a face
    b.mat(cloud='#7a86ac', dark='#4a5480', lite='#c8d4ec', horn='#f0dca0', belly='#dfe8f6').glow('bolt', '#ffe45a', '#ffffff'); o = b.off; w = b.t * .8 + b.sw * 1.4; S_ = [V(9, 6, -17), V(-7, 7.4, -13), V(-11, 9, -3), V(2, 11, 3), V(12, 15, -3), V(8, 24, -8), V(-2, 30, -2), V(0, 34, 8)]; P = [p + o * (i / 7) + V(np.sin(i * 1.3 + w) * 1.2, np.sin(i + b.t * 1.4) * .9, 0) for i, p in enumerate(S_)]; P[-1] = P[-1] + b.head; b.limb(P, [1.6, 3.8, 5.2, 6, 5.8, 5.2, 4.8, 4.6], 'cloud', paint=belly('belly', -.4), n=70); r = R(7)
    for i in range(54): u = r.random() ** .8 * 6.6; j = int(u); t = u - j; p = P[j] * (1 - t) + P[j + 1] * t; g = r.random() * 6.283; s = 2 + r.random() * 1.9; b.ball(p + V(np.cos(g) * 4, abs(np.sin(g)) * 3.8 + .6, (r.random() - .5) * 4), (s * 1.2, s, s * 1.1), 'lite' if r.random() < .3 else 'cloud' if r.random() < .7 else 'dark')
    h = P[-1] + V(0, 1, 2); b.ball(h, (6.2, 5.2, 6), 'cloud'); q = b.mouth; b.ball(h + V(0, -1, 6), (4.4, 3, 4.6), 'cloud', paint=belly('belly', -.1)); b.ball(h + V(0, -3.2 - q * 2, 5.2), (3.8, 1.4, 4.2), 'belly'); old_eyes(b, h, 4.4, 1.4, 4, '#ffe45a')
    if q: b.ball(h + V(0, -2.6, 6), (3, 1.5, 3), 'bolt')
    for x in (-1, 1):
        a = h + V(x * 3.4, 4, -1); b.limb([a, a + V(x * 4, 5, -4), a + V(x * 3.4, 10, -8), a + V(x * 7, 14, -9)], [1.7, 1.4, 1, .3], 'horn'); b.limb([a + V(x * 3.8, 6, -5), a + V(x * 8, 8, -4)], [1, .3], 'horn'); b.limb([h + V(x * 3.6, -1.6, 8), h + V(x * 8, -1 + b.t, 9), h + V(x * 11, -5 + b.t * 1.6, 7)], [.8, .6, .25], 'horn'); [b.ball(h + V(x * (5 + i * .8), 1 - i * 2.4, -1 - i), (2.6, 2.2, 2.4), 'lite' if i % 2 else 'cloud') for i in range(3)]
    for p, d in ((P[2], (-.3, -1, .4)), (P[4], (.6, -1, .3)), (P[5], (.9, -.6, 0)), (P[1], (-.4, -.7, -.3))): zig(b, p + V(d[0] * 4, -3, d[2] * 4), d, 4, 2.6 + b.t * .6, 1)
def swanmother(b, f):  # Gale. When she turns over in her sleep, somebody's washing goes missing
    b.mat(body='#eef4f6', belly='#ffffff', patt='#bcd4dc', wing='#dcecf0', edge='#8ac0c8', beak='#e8a04a', leg='#5a6a78', rib='#e8705a', rib2='#f4c860').glow('wind', '#c8fff0', '#ffffff'); o = b.off; c = V(0, 16, -3) + o; b.ball(c, (9, 8, 13), 'body', paint=belly('belly', -.2)); b.ball(c + V(0, .6, 7), (7.4, 7, 6.6), 'body'); n0 = c + V(0, 3, 11); h = V(0, 43, 12) + o + b.head * 1.3; b.limb([n0, n0 + V(0, 7, 6), n0 + V(0, 15, 3), n0 + V(0, 21, -.6), h + V(0, 0, -1.6)], [5, 3.6, 2.8, 2.6, 2.8], 'body', n=60); b.ball(h, (3.8, 3.5, 4.4), 'body'); q = b.mouth; b.limb([h + V(0, -.2, 3.4), h + V(0, -1 + q * .4, 9)], [2, .7], 'beak', flat=(1.1, .8, 1)); b.limb([h + V(0, -1.4, 3.2), h + V(0, -2.2 - q * 1.8, 7.6)], [1.5, .5], 'beak', flat=(1, .6, 1)); b.ball(h + V(0, 1.4, 3.8), 1.4, 'leg'); old_eyes(b, h, 2.9, 1, 2.6, '#7ae0d0')
    for x in (-1, 1):
        g = .55 + b.flap * .55; sh = c + V(x * 6.6, 5, 3); wr = sh + V(x * (9 + g * 3), 8 + g * 9, -5); b.limb([sh, (sh + wr) / 2 + V(0, 2.4, 0), wr], [4.4, 3.4, 2.2], 'body')
        for lay, (n, L0, m1) in enumerate(((9, 21, 'wing'), (8, 13, 'body'), (6, 7, 'belly'))):
            for i in range(n): t = i / (n - 1); a = sh * (1 - t) + wr * t + V(0, 0, lay * .9); an = -1.05 + t * (1.5 + g * .7); d = V(x * np.cos(an), np.sin(an), -.55); b.leaf(a, d, L0 * (.8 + .3 * np.sin(t * 2.6)), 2.7 - lay * .3, 'edge' if lay == 0 and i % 2 else m1, lay * .06)
        P = [h * .3 + n0 * .7 + V(x * 3, 0, 0)]; 
        for i in range(1, 6): P.append(P[0] + V(x * (i * 2.6), 1.4 * np.sin(i * 1.2 + b.t * 1.4) - i * .9, -i * 3.6))
        b.limb(P, [.7, 1, 1, .9, .8, .4], 'rib' if x < 0 else 'rib2', flat=(.5, 1.5, 1)); s = b.sw * x; b.limb([V(x * 4, 9, -2) + o, V(x * 4.2, 5 + max(0, s) * 2, s * 3), V(x * 4.2, 1.4 + max(0, s) * 2, s * 3 + .6)], [1.6, 1.1, 1.1], 'leg'); b.ball(V(x * 4.2, .9 + max(0, s) * 2, s * 3 + 2.6), (2.6, .8, 3.2), 'leg')
    for i in range(5): b.leaf(c + V((i - 2) * 1.6, 2, -11), ((i - 2) * .32, .55 + b.tail * .1, -1), 11, 2.6, 'wing' if i % 2 else 'edge')
    for i in range(3): g0 = i * 2.1 + b.t * .5; b.limb([c + V(np.cos(g0 + u) * (17 + i), 4 + i * 7 + u * 1.6, np.sin(g0 + u) * 13) for u in np.linspace(0, 1.3, 7)], [.2, .5, .7, .8, .7, .5, .2], 'wind', n=40)
def threeways(b, f):  # Venom. Three heads, and they've never once agreed about lunch
    b.mat(body='#6a4a8e', belly='#d8e08a', patt='#43295f', hood='#8a5ab0', fang='#fff6e0', tongue='#e0506a').glow('acid', '#b8f03a', '#ffffff'); o = b.off * .5; pt = both(belly('belly', -.3), stripes('patt', .7, .3, 2, .1))
    for i, (r0, y, w) in enumerate(((15, 4, 5), (11.4, 10.4, 4.8), (7.4, 16, 4.6))): b.limb([V(np.cos(g) * r0, y + (g + i) * .34, np.sin(g) * r0 * .82 - 2) + o * (i * .4) for g in np.linspace(0, 6.4, 16) + i * 1.9], [w] * 16, 'body', paint=pt, n=70)
    T = V(17, 3, -6); b.limb([V(13, 3.4, 5), V(20, 3, 3), V(23 + b.tail, 4, -4), V(21 + b.tail * 2, 8, -9)], [4, 3, 1.8, .4], 'body', paint=pt); eye = ['#b8f03a', '#ffd23a', '#ff8ab0']
    for k, (x, y, z) in enumerate(((-15, 35, 7), (0, 44, 6), (15, 33, 8))):
        hd = b.head * [.6, 1.3, .8][k]; w = np.sin(b.t * 2 + k * 2) * .8; h = V(x + w, y, z) + o + hd; b.limb([V(x * .16, 17, -2) + o, V(x * .7, 21, -4) + o, V(x * 1.06, y * .8, -1.6) + o, h + V(0, -.6, -1.6)], [4.8, 4.2, 3.4, 3], 'body', paint=belly('belly', -.2, .5), n=50)
        for s in (-1, 1): [b.tri(h + V(s * 1.4, 2.4, -1.6), h + V(s * (6.6 - j * .8), .6 - j * 4, -2.2), h + V(s * (5.4 - j * 1.2), -4 - j * 4, -2.2), 'hood', -.04 * j) for j in range(2)]; b.tri(h + V(s * 1.4, 2.4, -1.6), h + V(s * 5.4, -4, -2.2), h + V(0, -9, -2.4), 'hood'); b.mark(h + V(s * 4.2, -2.6, -1.4), (0, 0, -1), ['.A.', 'AKA', '.A.'], {'A': '*#b8f03a', 'K': '#1c1228'}, 5)
        m = b.mouth; b.ball(h, (4, 3.2, 4.4), 'body'); b.ball(h + V(0, -.6, 4), (3, 1.9, 3.2), 'body'); b.ball(h + V(0, -2 - m * 1.8, 3.4), (2.6, .9, 3), 'belly'); old_eyes(b, h, 2.8, .9, 2.4, eye[k])
        if m: b.ball(h + V(0, -1.8, 4.4), (2, 1.1, 2), 'acid'); [b.limb([h + V(s * 1.6, -1.2, 6), h + V(s * 1.6, -3.4, 6.4)], [.6, .2], 'fang') for s in (-1, 1)]
        elif k == 1 or b.t: b.limb([h + V(0, -1.8, 6.6), h + V(0, -2.4, 9.4)], [.4, .3], 'tongue')
        b.limb([h + V(0, 3, -1), h + V(0, 5.4, -3.4)], [1.1, .3], 'acid')
def ironmonger(b, f):  # Iron. He wears every plough that ever broke, because nobody else wanted them
    b.mat(body='#4a4a5a', belly='#8a8490', patt='#33333f', plate='#8f9cac', plate2='#b8c4cc', rust='#a86a48', horn='#dfe6ea', hoof='#2c2a34', ring='#e8b84a', mane='#5a3a34').glow('spark', '#ffb04a', '#fff3c0'); q = quadruped(b, f, long=1.02, fat=1.32, neck=(1, 5.4), head=1.16, legr=3.3, leglen=1.4, legs=(4.8, 7.4, -6.6), snout=(4.1, 3.5, 4.6), tail=(13, 2.6, -2), foot='hoof', claw=None); h, H, o = q['h'], q['H'], q['o']; old_eyes(b, h, H * .7, H * .2, H * .6, '#ffb04a'); s = q['snout']; b.limb([s + V(np.cos(g) * 1.9, -2 + np.sin(g) * 1.9 - 1, 4.6) for g in np.linspace(0, 6.283, 13)], [.55] * 13, 'ring', n=40)
    for x in (-1, 1): a = h + V(x * 4.6, 4.4, -.4); b.limb([a, a + V(x * 8, .4, 1), a + V(x * 13, 4, 5), a + V(x * 12.4, 10, 9)], [2.8, 2.5, 1.7, .3], 'horn', n=50); b.limb([a + V(x * 1.4, 0, 0), a + V(x * 2.8, 0, .2)], [3.1, 3.1], 'ring'); b.leaf(h + V(x * 4.6, 1.8, -1.6), (x, -.3, -.5), 6, 2, 'body')
    y = q['y']; pr = lambda P, N: [('rust', np.sin(P[..., 0] * .8 + 1) * np.sin(P[..., 1] * .9) * np.sin(P[..., 2] * .7) > .42)]
    for i, z in enumerate((8, 3, -2, -7)): w = [9, 9.6, 9.4, 8.6][i]; b.ball(V(0, y + 2.6, z) + o, (w, 7.6 + (i == 0) * 1.4, 3.6), 'plate' if i % 2 else 'plate2', paint=pr); [b.ball(V(x * w * .8, y + 6.4, z + .6) + o, .8, 'ring') for x in (-1, 1)]
    for i in range(5): p = V(0, y + 10 + (i == 0) * 1.6 - i * .3, 8 - i * 4) + o; b.shard(p, (0, 1, -.5), 6.4 - i * .6, 1.5, 'plate2')
    b.ball(h + V(0, 4.6, 1.6), (4.6, 2.4, 4.6), 'plate', paint=pr); b.limb([h + V(0, 5.6, 4.4), h + V(0, 1.4, 7)], [1.6, .8], 'plate2'); r = R(2)
    for i in range(26): t = r.random(); p = h * (1 - t) + (V(0, y + 7, 6) + o) * t + V((r.random() - .5) * 8, 1.6, -2); b.limb([p, p + V((r.random() - .5) * 4, -6 - r.random() * 4, 1)], [1.2, .3], 'mane')
    for i in range(12): g = r.random() * 6.283; b.limb([q['tail'][3], q['tip'] + V(np.cos(g) * 2, -5 - r.random() * 3, np.sin(g) * 2)], [1, .3], 'mane')
    if b.mouth: [b.ball(s + V(x * 3, .6, 6 + i * 2.4), 1.5 - i * .3, 'spark') for x in (-1, 1) for i in range(3)]
def winterback(b, f):  # Frost. She remembers the first snow. She thought it was a bit much
    b.mat(body='#8aa4c4', belly='#c8dcf0', patt='#6a84a8', fur='#a8c0dc', fur2='#d8e8f6', hoof='#5a6a88', snow='#ffffff').glow('ice', '#8fe0ff', '#ffffff').glow('lamp', '#ffd98a', '#fffbe8'); o = b.off; y = 18
    for i, (x, z) in enumerate([(-7, 7.4), (7, 7.4), (-7, -8), (7, -8)]): b.leg(x, y, z, i, 'body', 4, 'hoof', 'snow', bend=.4, low=2.2)
    c = V(0, y + 4, -1) + o; b.ball(c, (11, 9.6, 13.4), 'body'); b.ball(c + V(0, 4, 5), (9.6, 8.4, 8), 'body'); h = c + V(0, 5.4, 14.6) + b.head; b.ball(h, (7, 7.6, 6.4), 'body', paint=spots('patt', .6, .5, .2)); b.ball(h + V(0, 5.6, -1), (5.2, 4, 4.6), 'fur'); q = b.mouth; tk = [h + V(0, -1, 5), h + V(0, -7, 8.6), h + V(b.t * .8, -13 + q * 9, 8.4 + q * 5), h + V(b.t * 1.4, -16 + q * 19, 11 + q * 4)]; b.limb(tk, [3.4, 2.8, 2.1, 1.6], 'body', paint=stripes('patt', .1, .3), n=44); old_eyes(b, h, 5, .8, 4.2, '#8fe0ff')
    for x in (-1, 1): a = h + V(x * 3.6, -3.4, 4.6); b.limb([a, a + V(x * 4.6, -6, 5), a + V(x * 5.6, -6, 12), a + V(x * 2.6, 0, 17)], [1.9, 1.8, 1.4, .3], 'ice', n=54); b.ball(h + V(x * 7, 1, -2), (2, 6, 4.6), 'body'); b.ball(h + V(x * 7.6, .6, -1.6), (1.2, 4.4, 3.2), 'patt')
    r = R(5)
    for i in range(150): g = r.random() * 6.283; u = r.random(); p = c + V(np.cos(g) * 11.2, -1.6 - u * 5 + 3, np.sin(g) * 13.4); b.limb([p, p + V(np.cos(g) * 1, -5.4 - r.random() * 3, np.sin(g) + b.t * .4)], [1.4, .3], 'fur2' if r.random() < .34 else 'fur')
    for i in range(30): x = (r.random() - .5) * 9; b.limb([h + V(x, 6.4, 1 + r.random() * 3), h + V(x * 1.15, 1.4 - r.random() * 2, 5.4)], [1.2, .3], 'fur2' if i % 3 == 0 else 'fur')
    for x, yy, z, s in ((0, 9.6, 2, 5), (-4, 8.4, -4, 4), (4, 8.2, -5, 4), (0, 8.4, -9, 4.2), (0, 12, 7, 4)): b.ball(c + V(x, yy, z), (s * 1.3, s * .5, s), 'snow')
    for x, z, L_ in ((-5, -2, 8), (5, 0, 7), (-3, -9, 6.4), (3.6, -8, 8), (0, 3, 6)): b.shard(c + V(x, 8, z), (x * .06, 1, -.2), L_, 1.5, 'ice')
    p = tk[-1] + V(0, -1.4, .4); b.ball(p + V(0, -1.6, 0), 1.7, 'lamp'); b.limb([c + V(0, 2, -13), c + V(b.tail, -3, -16), c + V(b.tail * 2, -8, -16)], [1.6, 1, .6], 'body'); [b.limb([c + V(b.tail * 2, -8, -16), c + V(b.tail * 2 + k, -12, -16.4)], [1, .3], 'fur2') for k in (-1, 0, 1)]
def everlion(b, f):  # Star. If you count his mane you'll fall asleep, and that's what he's for
    b.mat(body='#4a4a8e', belly='#c8b8ec', patt='#33336e', claw='#ffe9b0', m1='#2c2860', m2='#6a4aa0', m3='#c86aa8', nose='#2a1840').glow('star', '#ffe9b0', '#ffffff').glow('blue', '#9fd0ff', '#ffffff'); q = quadruped(b, f, long=1.12, fat=1.08, neck=(6.4, 5), head=1.1, legr=2.9, leglen=2.4, snout=(4, 3.2, 4), tail=(18, 2.6, 8), paint=spots('patt', .5, .45, .1)); h, H, o = q['h'], q['H'], q['o']; r = R(8); old_eyes(b, h, H * .58, H * .2, H * .72, '#ffe9b0'); b.ball(q['snout'] + V(0, 1.3, 4), (1.6, 1.1, .9), 'nose')
    for ring, (R0, n, m, z) in enumerate(((8.4, 13, 'm3', -1.6), (11.4, 16, 'm2', -3.6), (14.4, 19, 'm1', -5.8))):
        for i in range(n): g = i / n * 6.283 + ring * .2; k = V(np.cos(g), np.sin(g), 0); p = h + V(0, .6, z) + k * R0 * .62; tw = V(-np.sin(g), np.cos(g), 0) * (2.4 + b.t * .8); b.limb([p, p + k * R0 * .3 + tw * .5 + V(0, 0, -1), p + k * R0 * .52 + tw * 1.6 + V(0, 0, -2.4)], [3.1, 2.4, .4], m)
    for i in range(34): g = r.random() * 6.283; R1 = 7 + r.random() * 8; p = h + V(np.cos(g) * R1, np.sin(g) * R1 + .6, .6 - R1 * .34); big = r.random() < .3; [b.mark(p, (0, .1, e), ['.S.', 'SWS', '.S.'] if big else ['S'], {'S': '*#ffe9b0' if i % 3 else '*#9fd0ff', 'W': '*#ffffff'}, 9) for e in (1, -1)]
    for x in (-1, 1): b.ball(h + V(x * 4.8, 5.6, -.4), (2, 2.2, 1.2), 'body'); b.ball(h + V(x * 4.8, 5.5, .3), (1.2, 1.4, .8), 'belly')
    e = q['tip']; b.ball(e, 2.6, 'star'); [b.limb([e, e + V(np.cos(g) * 3, 2 + np.sin(g) * 3, -5 - i % 3)], [1.7, .3], 'blue' if i % 2 else 'star') for i, g in enumerate(np.linspace(0, 6, 9))]
    for i in range(16): p = V((r.random() - .5) * 13, q['y'] + 2 + r.random() * 5, (r.random() - .5) * 22) + o; b.mark(p + V(np.sign(p[0]) * 1.4, 0, 0), (np.sign(p[0]) or 1, .4, 0), ['S'], {'S': '*#ffe9b0'}, 9)
ELDERS = dict(caldera=(caldera, 3.15), fathom=(fathom, 2.4), hillfather=(hillfather, 3.15), henge=(henge, 2.85), nightmother=(nightmother, 2.14), thunderhead=(thunderhead, 2.5), swanmother=(swanmother, 2.1), threeways=(threeways, 2.6), ironmonger=(ironmonger, 2.7), winterback=(winterback, 2.62), everlion=(everlion, 2.6)); C = 160
def one(q):
    n, out, quick = q; fn, s = ELDERS[n]; im = Image.new('RGBA', (C * 8, C * 3))
    for r, yaw in enumerate([-22, 62, 158]):
        for i, a in enumerate(POSES):
            if quick and (r, i) not in ((0, 0), (1, 0), (1, 6), (2, 0)): continue
            b = B(2, a, s); fn(b, 2); im.paste(render(b.f, b.m, C, C, yaw=yaw, pitch=15, foot=16), (i * C, r * C))
    im.quantize(160, method=2, dither=0).save(f'{out}/b_{n}4.png', optimize=True); return n
if __name__ == '__main__':
    out, only = sys.argv[1], [a for a in sys.argv[2:] if a != 'quick']
    with Pool(4) as p:
        for n in p.imap_unordered(one, [(n, out, 'quick' in sys.argv) for n in ELDERS if not only or n in only]): print(n, flush=True)
