"""python3 art/spots.py sheets: the things on the maps that a creature, or a second player, can do something with.
spots.png has cells of 72 x 64, 8 across, feet 6 pixels above the bottom. charms.png has cells of 32 x 32, 8 across: finds, eggs and charms"""
import sys
from beast import *
from PIL import Image
W, H = 72, 64; R_ = np.random.RandomState
class B(B):
    def mat(b, /, **k):  # the same as before, but a colour can be called s
        for n, c in k.items(): b.m[b.ns + n] = ramp(c)
        return b
def box(b, c, s, m, top=None):  # an upright block. c is the middle of its foot
    x, y, z = c; w, h, d = s[0] / 2, s[1], s[2] / 2; P = lambda i, j, k: V(x + i * w, y + j * h, z + k * d)
    b.quad(P(-1, 0, 1), P(1, 0, 1), P(1, 1, 1), P(-1, 1, 1), m); b.quad(P(1, 0, 1), P(1, 0, -1), P(1, 1, -1), P(1, 1, 1), m); b.quad(P(-1, 0, -1), P(-1, 0, 1), P(-1, 1, 1), P(-1, 1, -1), m); b.quad(P(-1, 1, 1), P(1, 1, 1), P(1, 1, -1), P(-1, 1, -1), top or m)
def disk(b, y, rx, rz, m, low=None, side=None, n=20):  # a flat round top, with a rim down to low
    P = lambda a, h: V(np.cos(a) * rx, h, np.sin(a) * rz); A = np.linspace(0, 6.2832, n + 1)
    for a, c in zip(A, A[1:]):
        b.tri(V(0, y, 0), P(c, y), P(a, y), m)
        if low is not None: b.quad(P(c, low), P(a, low), P(a, y), P(c, y), side or m)
def thorn(b, dead=0):
    b.mat(v='#6a4050', v2='#8a5a54', t='#f4dcb0', l='#5f8a45', r='#c23a4c'); r = R_(5)
    for i in range(13):
        x = (i - 6) * 3.7 + r.uniform(-1.5, 1.5); h = r.uniform(24, 42) * (1 - abs(i - 6) * .06); z = r.uniform(-6, 6); q = r.uniform(-5, 5); P = [V(x, 0, z), V(x + q * .7, h * .6, z + r.uniform(-3, 3)), V(x + q * 1.4, h, z), V(x + q * 2.2, h * .55, z + 3), V(x + q * 2.9, h * .06, z + 4)]
        b.limb(P, [2.2, 1.8, 1.5, 1.4, 1.1], 'v' if i % 2 else 'v2')
        for k in range(4): p = P[k] + (P[k + 1] - P[k]) * r.uniform(.2, .8); d = V(r.uniform(-1, 1), r.uniform(.1, 1), r.uniform(.2, 1)); b.spike(p, d / np.linalg.norm(d), 5, 1.0, 't')
        if i % 3 == 0: b.ball(P[2] + V(0, 0, 2), (2.2, 2.2, 2.2), 'r')
        else: b.leaf(P[2], V(q * .1, .3, .6), 9, 3, 'l'); b.leaf(P[1], V(-q * .1, .3, .7), 8, 2.8, 'l')
def boulder(b):
    b.mat(s='#8d8494', d='#6c6478', m='#5f8a45', k='#4c4458'); r = R_(3); b.ball(V(0, 18, 0), (21, 19, 15), 's', paint=lambda P, N: [('d', np.sin(P[..., 0] * .5 + P[..., 1] * .4) * np.sin(P[..., 1] * .55 - P[..., 0] * .2) > .5), ('m', N[..., 1] > .72)])
    for i in range(7): g = i * .9; b.ball(V(np.cos(g) * 15, 9 + (i % 3) * 7, 6 + np.sin(g) * 6), (7, 6, 6), 's')
    b.limb([V(-6, 30, 12), V(-2, 24, 15.5), V(-5, 17, 16), V(0, 11, 16)], [.9, .8, .8, .6], 'k')
def hole(b):
    b.mat(e='#7a5a48', d='#1a1020', g='#5f8a45'); [b.ball(V(np.cos(g) * 17, 1.6, np.sin(g) * 9), (4.4, 3, 3.4), 'e' if i % 3 else 'g') for i, g in enumerate(np.linspace(0, 6.1, 15))]; disk(b, 1.2, 16, 8.4, 'd')
def gate(b, on, two=0):
    b.mat(i='#565068' if not two else '#8a6a3a', p='#75708c' if not two else '#4a6a94', w='#3a3448' if not two else '#6a4c2c', c='#c99a4a'); b.glow('g', '#ffe45a' if on else '#6a7890', '#ffffff' if on else '#a8b4c4')
    for x in (-24, 24): box(b, (x, 0, 0), (9, 40, 9), 'p'); box(b, (x, 40, 0), (12, 4, 12), 'i'); b.ball(V(x, 48, 0), (4.4, 5, 4.4), 'g'); b.limb([V(x, 43, 0), V(x, 45, 0)], [3, 2], 'c')
    for i in range(7): x = -16.5 + i * 5.5; lo = 26 if on else 0; b.limb([V(x, lo, 0), V(x, 36, 0)], [1.3, 1.3], 'i'); b.spike(V(x, lo, 0) if on else V(x, 36, 0), V(0, -1 if on else 1, 0), 5, 1.6, 'i')
    for y in ((29, 35) if on else (6, 20, 34)): b.limb([V(-20, y, 0), V(20, y, 0)], [1.5, 1.5], 'w')
    if not on: b.ball(V(0, 20, 3), (5, 5, 2.4), 'c'); (b.limb([V(1.6, 23, 6), V(-1.6, 20.2, 6), V(1.6, 20, 6), V(-1.4, 16.6, 6)], [.8, .9, .9, .5], 'g') if not two else [b.ball(V(x, 20, 6), (1.7, 2.4, 1), 'g') for x in (-2.3, 2.3)])
def rust(b, on):
    b.mat(r='#a85a34', q='#7c4232', s='#7d7888', d='#1a1020', f='#d8854a'); n = 9; [box(b, (np.cos(g) * 21, 20 + np.sin(g) * 19 - 4, -1), (9, 9, 8), 's') for g in np.linspace(.1, 3.04, 9)]; [box(b, (x, 0, -1), (9, 20, 8), 's') for x in (-22, 22)]
    b.ball(V(0, 20, -5), (18, 18, 1), 'd'); box(b, (0, 0, -5), (36, 20, 2), 'd')
    if not on:
        for i in range(6): x = -14 + i * 5.6; b.limb([V(x, 0, 2), V(x, 20 + np.sqrt(max(0, 300 - x * x)), 2)], [1.6, 1.4], 'r' if i % 2 else 'q', paint=lambda P, N: [('f', np.sin(P[..., 1] * .9 + P[..., 0]) > .72)])
        for y in (9, 23): b.limb([V(-18, y, 3), V(18, y, 3)], [1.7, 1.7], 'q')
    else: [b.limb([V(x, 0, 2), V(x + (3 if x < 0 else -3), 4 + abs(x) * .2, 3)], [1.6, .8], 'r') for x in (-14, -8, 8, 14)]
def chest(b, on, two=0):
    b.mat(w='#8a5a38', w2='#6d4430', i='#c99a4a', d='#1a1020', c='#4f6fa8'); m = 'c' if two else 'w'; b.glow('g', '#ffd86a', '#ffffff'); k = 15 if not two else 19
    box(b, (0, 0, 0), (k * 2, 13, 18), m); [box(b, (x, 0, .6), (3, 13.4, 18.4), 'i') for x in (-k + 2, k - 2)]; box(b, (0, 11.4, .5), (k * 2 + 1, 2.4, 18.6), 'i')
    if on: box(b, (0, 12.4, 0), (k * 2 - 4, 1.6, 14), 'g'); b.quad(V(-k, 13.6, -8), V(k, 13.6, -8), V(k, 28, -13), V(-k, 28, -13), 'w2'); b.quad(V(-k, 27, -13), V(k, 27, -13), V(k, 29.6, -13), V(-k, 29.6, -13), 'i')
    else:
        b.limb([V(-k, 13, 0), V(k, 13, 0)], [9.4, 9.4], m, flat=(1, .9, 1)); [b.limb([V(x - 1.4, 13, 0), V(x + 1.4, 13, 0)], [9.9, 9.9], 'i', flat=(1, .9, 1)) for x in (-k + 2, k - 2)]
        for x in ((-8, 8) if two else (0,)): box(b, (x, 8, 9.6), (6, 7, 1.6), 'i'); b.ball(V(x, 11, 11), (1.6, 1.9, 1), 'g' if two else 'd')
def nest(b, egg):
    b.mat(s='#c9a25a', s2='#a67f42', e='#fbf0dc', o='#7ab0c8', f='#fff8f0'); r = R_(8)
    for k in range(3): [b.limb([V(np.cos(g) * (17 + k), 2 + k * 3, np.sin(g) * (10 + k)), V(np.cos(g + .5) * (18 + k), 3.4 + k * 3, np.sin(g + .5) * (11 + k))], [2.2, 1.8], 's' if (i + k) % 2 else 's2') for i, g in enumerate(np.linspace(0, 6.28, 17))]
    for i in range(12): g = r.uniform(0, 6.28); p = V(np.cos(g) * 19, 6, np.sin(g) * 11); b.spike(p, V(np.cos(g), .5, np.sin(g) * .6), 6, .8, 's')
    if egg: b.ball(V(0, 14, 0), (8, 11, 8), 'e', paint=lambda P, N: [('o', np.sin(P[..., 0] * .8 + 1) * np.sin(P[..., 1] * .7) > .5)])
    else: b.leaf(V(-3, 6, 3), V(.5, .4, .4), 9, 2, 'f')
def plate(b, on):
    b.mat(s='#8a84a0', t='#aaa4bc', d='#5a5470'); b.glow('g', '#ffd05a' if on else '#6a6486', '#fff4c8' if on else '#8a84a4'); y = 1.6 if on else 4; disk(b, 1.4, 22, 13.6, 'd', 0, 'd'); disk(b, y + .6, 17, 10.4, 't', 0, 's')
    b.limb([V(np.cos(g) * 9, y + 1, np.sin(g) * 5.4) for g in np.linspace(0, 6.3, 18)], [1.2] * 18, 'g'); b.ball(V(0, y + 1.2, 0), (3.6, 1.4, 2.6), 'g')
def bush(b, full, leaf, dark, fruit, hi, shape=0):
    b.mat(l=leaf, d=dark, t='#6a4a38', f=fruit, h=hi, v=blend(leaf, '#ffffff', .22)); r = R_(shape + 4)
    for i in range(11): g = r.uniform(0, 6.28); q = r.uniform(3, 14); b.ball(V(np.cos(g) * q, 10 + r.uniform(-3, 8), np.sin(g) * q * .6), (7, 6, 6), 'l' if i % 3 else 'd', paint=lambda P, N: [('v', np.sin(P[..., 0] * 1.4 + P[..., 1]) * np.sin(P[..., 1] * 1.7) > .72)])
    for i in range(14): g = r.uniform(0, 6.28); b.leaf(V(np.cos(g) * 12, 12 + r.uniform(-4, 9), 6 + np.sin(g) * 4), V(np.cos(g), .4, .6), 6, 2.2, 'v' if i % 2 else 'l')
    if full:
        for i in range(13): x = r.uniform(-15, 15); y = r.uniform(6, 23) - abs(x) * .28; p = V(x, y, 13.5 - abs(x) * .3); b.ball(p, (2.7, 2.7, 2.4) if shape < 2 else (3.3, 3.8, 3), 'f'); b.ball(p + V(-.9, 1, 2), (.8, .8, .6), 'h')
def ore(b, full, rock, gem, core, sharp=0):
    b.mat(s=rock, d=blend(rock, '#241830', .4)); b.glow('g', gem, core); r = R_(6 + sharp); b.ball(V(0, 7, 0), (17, 9, 11), 's', paint=lambda P, N: [('d', np.sin(P[..., 0] * .6) * np.sin(P[..., 1] * .8 + 1) > .45)]); [b.ball(V(x, 6, 5), (7, 6, 6), 's') for x in (-10, 9)]
    if full:
        for i in range(8): x = (i - 3.5) * 4; a = V(x * .06, 1, .25 + r.uniform(-.2, .3)); L_ = r.uniform(9, 17) - abs(x) * .3; (b.shard(V(x, 9 - abs(x) * .16, 5), a / np.linalg.norm(a), L_, 2.9, 'g') if sharp != 1 else b.ball(V(x, 13 - abs(x) * .3 + (i % 2) * 4, 7), (3.4, 3, 3), 'g'))
    else: [b.ball(V(x, 13, 6), (1.8, 1.3, 1.4), 'd') for x in (-8, -1, 6)]
SIGNS = dict(sun=lambda b, y: [b.ball(V(0, y, 9), (4, 4, 1.2), 'g')] + [b.limb([V(np.cos(a) * 5.4, y + np.sin(a) * 5.4, 9), V(np.cos(a) * 7.6, y + np.sin(a) * 7.6, 9)], [1, .8], 'g') for a in np.linspace(0, 5.5, 8)],
  moon=lambda b, y: b.limb([V(np.cos(a) * 5.2 + 1, y + np.sin(a) * 6, 9) for a in np.linspace(1.1, 5.2, 12)], [.6, 1.2, 1.8, 2.3, 2.6, 2.8, 2.8, 2.6, 2.3, 1.8, 1.2, .6], 'g'),
  leaf=lambda b, y: [b.limb([V(-4, y - 5, 9), V(0, y, 9), V(3.4, y + 5, 9)], [1.2, 3.6, .8], 'g'), b.limb([V(-6, y - 7, 9), V(-3, y - 4, 9)], [.8, .8], 'g')],
  drop=lambda b, y: b.limb([V(0, y + 7, 9), V(0, y + 2, 9), V(0, y - 2.4, 9)], [.5, 2.4, 4.4], 'g'))
def stone(b, name, on):
    b.mat(s='#8a84a0', d='#6a6484', m='#5f8a45'); b.glow('g', '#ffd05a' if on else '#4c4668', '#fff4c8' if on else '#5c567a'); b.limb([V(0, 0, 0), V(0, 14, 0), V(0, 27, 0)], [12.5, 11.6, 8.4], 's', flat=(1, 1, .66), paint=lambda P, N: [('m', N[..., 1] > .8), ('d', np.sin(P[..., 0] * .7) * np.sin(P[..., 1] * .5) > .62)]); SIGNS[name](b, 16)
def fire(b, on):
    b.mat(s='#8d8494', d='#6c6478', w='#6a4a38', w2='#8a6248', c='#2a2028'); [b.ball(V(np.cos(g) * 15, 2.4, np.sin(g) * 9), (4.2, 3.4, 3.2), 's' if i % 2 else 'd') for i, g in enumerate(np.linspace(0, 5.7, 11))]; b.ball(V(0, .6, 0), (11, 1.4, 6), 'c')
    for g in (.3, 1.4, 2.5): b.limb([V(np.cos(g) * 10, 3, np.sin(g) * 6), V(-np.cos(g) * 10, 4.4, -np.sin(g) * 6)], [2.2, 2], 'w' if g < 2 else 'w2')
    if on: b.glow('fire', '#ff8a2a', '#ffd86a'); b.glow('core', '#ffe89a', '#ffffff'); [b.flame(V(x, 4, z), r, h) for x, z, r, h in ((-5, 0, 3.4, 13), (4, 1, 3.8, 16), (0, 3, 4.4, 22))]
def log_(b): b.mat(w='#7a5642', e='#c99a68', m='#5f8a45'); b.limb([V(-17, 5.6, 0), V(17, 5.6, 0)], [5.6, 5.4], 'w', paint=lambda P, N: [('m', N[..., 1] > .8), ('e', np.abs(P[..., 0]) > 18.4)]); [b.ball(V(x, 5.6, 0), (1.4, 4.6, 4.6), 'e') for x in (-20.6, 20.4)]
def paw(b):  # a post with a paw on it: a friend can cross here
    b.mat(w='#8a6248', p='#a87a52', i='#fff0cc'); b.limb([V(0, 0, 0), V(0, 20, 0)], [1.8, 1.6], 'w'); box(b, (0, 15, 0), (21, 15, 3), 'p'); b.ball(V(0, 20, 2.4), (3.4, 2.8, 1), 'i'); [b.ball(V(x, y, 2.4), (1.4, 1.7, 1), 'i') for x, y in ((-4.6, 23), (-1.7, 25.6), (1.7, 25.6), (4.6, 23))]
def lever(b, on): b.mat(s='#8a84a0', w='#8a6248', i='#c9484a' if not on else '#5fa04a'); box(b, (0, 0, 0), (17, 8, 11), 's'); t = V(-8 if on else 8, 26, 2); b.limb([V(0, 7, 1), t], [1.9, 1.6], 'w'); b.ball(t, (3.6, 3.6, 3.6), 'i')
def mist(b):
    b.mat(s='#5a5074', d='#3c3454'); b.glow('g', '#5a4490', '#8a6ac8'); [b.ball(V(np.cos(g) * 24, 4 + np.sin(g) * 32, -2), (6, 6, 5), 's' if i % 2 else 'd') for i, g in enumerate(np.linspace(0, 3.14, 13))]; [b.ball(V(np.cos(g) * 11, 12 + np.sin(g) * 9, -4), (8, 7, 1), 'g') for g in np.linspace(0, 5.4, 7)]; b.ball(V(0, 7, -4), (16, 9, 1), 'g')
BERRY = [('#4f8a3a', '#33602e', '#e0405a', '#ffd0d0'), ('#3f7a6a', '#2a5550', '#5a78e8', '#d8e4ff'), ('#a08a3a', '#6a602c', '#ffc23a', '#fff8d0')]; ORE = [('#8a7a6c', '#ff9a4a', '#ffe6b0'), ('#77809a', '#6ad0ff', '#f0fcff'), ('#5a5478', '#e8a0ff', '#ffffff')]
SPOTS = [thorn, boulder, hole, mist, lambda b: gate(b, 0), lambda b: gate(b, 1), lambda b: rust(b, 0), lambda b: rust(b, 1), lambda b: chest(b, 0), lambda b: chest(b, 1), lambda b: chest(b, 0, 1), lambda b: chest(b, 1, 1), lambda b: nest(b, 0), lambda b: nest(b, 1), lambda b: plate(b, 0), lambda b: plate(b, 1)] \
  + [(lambda b, i=i, f=f: bush(b, f, *BERRY[i], shape=i)) for i in range(3) for f in (0, 1)] + [(lambda b, i=i, f=f: ore(b, f, *ORE[i], sharp=i)) for i in range(3) for f in (0, 1)] + [paw, log_, lambda b: fire(b, 0), lambda b: fire(b, 1)] + [(lambda b, n=n, f=f: stone(b, n, f)) for f in (0, 1) for n in SIGNS] + [lambda b: lever(b, 0), lambda b: lever(b, 1), lambda b: gate(b, 0, 1), lambda b: gate(b, 1, 1)]
# ---- small pictures: 0-5 finds, 8-18 an egg for each type, 24 and on the charms
def berries(b, i): c = BERRY[i]; b.mat(f=c[2], h=c[3], l=c[0], t='#6a4a38'); [(b.ball(V(x, y, z), (5, 5, 5), 'f'), b.ball(V(x - 1.6, y + 1.8, z + 3.8), (1.3, 1.3, .8), 'h')) for x, y, z in ((-5, 8, 0), (5.4, 8, 0), (0, 14, 2))]; b.limb([V(0, 18, 1), V(1, 23, 0)], [.9, .8], 't'); b.leaf(V(1, 22, 0), V(1, .2, .3), 9, 3, 'l')
def lump(b, i): c = ORE[i]; b.mat(s=c[0]); b.glow('g', c[1], c[2]); b.ball(V(0, 7, 0), (9, 5.4, 6), 's'); [b.shard(V(x, 8, 2), V(x * .06, 1, .2), h, 3, 'g') for x, h in ((-5, 9), (0, 15), (5, 10))]
EGGS = ['#e0603f', '#a8dcf0', '#7ab05a', '#f0c23a', '#3fa8a4', '#c89ae0', '#a89478', '#8a9ab0', '#8a5aa8', '#a8e8dc', '#5a4a88']
def egg(b, c): b.mat(e='#fff4e0', o=c); b.ball(V(0, 13, 0), (8.6, 11.4, 8), 'e', paint=lambda P, N: [('o', (np.sin(P[..., 0] * .7 + 1.4) * np.sin(P[..., 1] * .62 + .4) > .42) | (P[..., 1] < 5.4))])
def loop(b): b.mat(cord='#8a5a4a'); b.limb([V(np.cos(a) * 6, 23 + np.sin(a) * 4.4, -1) for a in np.linspace(-.6, 3.8, 12)], [.9] * 12, 'cord')
def disc(b, c, r=8.4): b.mat(z=c, y=blend(c, '#fff4cc', .4)); b.ball(V(0, 11, 0), (r, r, 2.4), 'z'); b.limb([V(np.cos(a) * r * .92, 11 + np.sin(a) * r * .92, 1.4) for a in np.linspace(0, 6.3, 22)], [1.1] * 22, 'y')
def heart(b, m, y=11, s=1): b.ball(V(-2.1 * s, y + 1.4 * s, 3), (2.7 * s, 2.7 * s, 1.2), m); b.ball(V(2.1 * s, y + 1.4 * s, 3), (2.7 * s, 2.7 * s, 1.2), m); b.limb([V(0, y - .4 * s, 3), V(0, y - 4.6 * s, 3)], [3.2 * s, .5], m, flat=(1, 1, .4))
def star(b, m, y=11, s=1): [b.limb([V(0, y, 3), V(np.cos(a) * 6.4 * s, y + np.sin(a) * 6.4 * s, 3)], [2.6 * s, .5], m, flat=(1, 1, .5)) for a in np.linspace(np.pi / 2, np.pi / 2 + 5.03, 5)]
def c_(f, base): return lambda b: (loop(b), disc(b, base), b.mat(k='#fff0cc', r='#e0485a', u='#4a78c8', n='#3a2c44', gr='#5f9a45'), b.glow('gl', '#ffd86a', '#ffffff'), f(b))
line = lambda b, P, r, m: b.limb([V(x, y, 3) for x, y in P], [r] * len(P), m)
CHARMS = [c_(lambda b: heart(b, 'r', 11, 1.1), '#f0c8a0'),  # 0 hearty
  c_(lambda b: (line(b, [(-4, 6), (4, 16)], 1.3, 'k'), b.spike(V(4, 16, 3), V(.7, .8, 0), 4, 1.6, 'k'), line(b, [(-4.4, 9.4), (-1, 6.6)], 1, 'r')), '#a8483a'),  # 1 claw
  c_(lambda b: (b.ball(V(0, 11.6, 2.6), (5, 5.6, 1.6), 'k'), line(b, [(0, 6.4), (0, 16)], .9, 'u'), line(b, [(-4, 12.4), (4, 12.4)], .9, 'u')), '#4a6a94'),  # 2 shield
  c_(lambda b: [b.leaf(V(-4, 6 + i * 3, 3), V(1, .5, 0), 10, 2.4, 'k') for i in range(3)], '#4a9a94'),  # 3 feather
  c_(lambda b: star(b, 'gl'), '#4a3d72'),  # 4 kindred
  c_(lambda b: (b.limb([V(0, 5.6, 3), V(-1.6, 10, 3), V(0, 17, 3)], [2.6, 3.4, .5], 'gl')), '#a8482a'),  # 5 last ember
  c_(lambda b: (b.leaf(V(-4, 6, 3), V(.8, 1, 0), 13, 4, 'gr'), line(b, [(-5, 5), (3, 14)], .7, 'k')), '#e8dcb0'),  # 6 moss
  c_(lambda b: (b.limb([V(0, 16, 3), V(0, 12, 3), V(0, 8, 3)], [1.6, 3.6, 5.2], 'k', flat=(1, 1, .5)), b.ball(V(0, 6, 4), (1.6, 1.6, 1.4), 'n')), '#6a8ab0'),  # 7 clear bell
  c_(lambda b: [b.limb([V(0, 11, 3), V(np.cos(a) * 4.6, 11 + np.sin(a) * 4.6, 3)], [1, 3], 'gr', flat=(1, 1, .5)) for a in (.8, 2.35, 3.93, 5.5)], '#f0dca0'),  # 8 clover
  c_(lambda b: (b.limb([V(-3.4, 13, 3), V(-3.4, 9, 3), V(0, 6, 3), V(3.4, 9, 3), V(3.4, 13, 3)], [1.3] * 5, 'k'), b.ball(V(0, 15.6, 3), (2, 2, 1.4), 'gl')), '#5a7a3a'),  # 9 honey: friendlier
  c_(lambda b: (b.ball(V(0, 11, 2.6), (4.6, 5, 1.6), 'gl'), line(b, [(-4, 5.6), (4, 5.6)], 1.2, 'n'), line(b, [(-3, 16.6), (3, 16.6)], 1.2, 'n')), '#5a4a78'),  # 10 lantern
  c_(lambda b: (line(b, [(-5, 7), (0, 9), (5, 7)], .9, 'n'), line(b, [(-5, 14), (0, 16), (5, 14)], 1.4, 'k'), line(b, [(-5, 10.5), (0, 12.5), (5, 10.5)], 1.4, 'k')), '#8a5a9a'),  # 11 book
  c_(lambda b: (b.ball(V(0, 11, 2.6), (5, 5, 1.6), 'u'), [b.ball(V(x, y, 4), (1.2, 1.2, .8), 'k') for x, y in ((-2, 13), (2, 10), (-1, 8))]), '#c8dce8'),  # 12 breath
  c_(lambda b: (heart(b, 'gl', 13.4, .7), heart(b, 'r', 9, .7)), '#3f7a6a')]  # 13 two lights
CALLS = [c_(lambda b: (heart(b, 'r', 11.4, 1.35), b.limb([V(-3.4, 8.6, 5), V(3.4, 14, 5)], [1.7, 1.7], 'k'), b.ball(V(0, 11.3, 6), (1, 1, .8), 'n')), '#f4d8c8'),  # mender
  c_(lambda b: (b.limb([V(0, 11, 3), V(3.8, 17, 3)], [2.4, .4], 'r', flat=(1, 1, .4)), b.limb([V(0, 11, 3), V(-3.8, 5, 3)], [2.4, .4], 'k', flat=(1, 1, .4)), b.ball(V(0, 11, 4), (1.3, 1.3, 1), 'gl')), '#2f7a68'),  # scout
  c_(lambda b: (b.ball(V(0, 8.4, 3), (3.8, 3.1, 1.4), 'k'), [b.ball(V(x, y, 3), (1.6, 2, 1.2), 'k') for x, y in ((-5, 11.6), (-1.9, 15), (1.9, 15), (5, 11.6))]), '#6a9a3a'),  # beast friend
  c_(lambda b: (b.limb([V(0, 7.6, 3), V(-1.8, 11, 3), V(.6, 15, 3), V(0, 19, 3)], [4, 4, 2, .4], 'gl'), b.limb([V(0, 6.6, 4.6), V(.4, 9.6, 4.6), V(0, 12.6, 4.6)], [2, 1.7, .3], 'r')), '#7a3420'),  # kindler
  c_(lambda b: (b.limb([V(0, 16, 3), V(0, 11.6, 3), V(0, 5, 3)], [5.2, 5, .6], 'k', flat=(1, 1, .4)), b.limb([V(0, 16.6, 5), V(0, 7.6, 5)], [1.1, .9], 'u'), b.limb([V(-3.6, 13, 5), V(3.6, 13, 5)], [1.1, 1.1], 'u')), '#3a5a8a'),  # warden
  c_(lambda b: ([b.ball(V(np.cos(a) * 5.4, 11 + np.sin(a) * 5.4, 3), (1.7, 1.7, 1.2), 'k') for a in np.linspace(0, 5.5, 8)], b.ball(V(0, 11, 3), (4.7, 4.7, 1.4), 'k'), b.ball(V(0, 11, 4.6), (2, 2, .8), 'n')), '#a8702c')]  # tinker
SMALL = {**{40 + i: f for i, f in enumerate(CALLS)}, **{i: (lambda b, i=i: berries(b, i)) for i in range(3)}, **{3 + i: (lambda b, i=i: lump(b, i)) for i in range(3)}, **{8 + i: (lambda b, c=c: egg(b, c)) for i, c in enumerate(EGGS)}, **{24 + i: f for i, f in enumerate(CHARMS)}}
if __name__ == '__main__':
    n = (len(SPOTS) + 7) // 8; im = Image.new('RGBA', (W * 8, H * n))
    for i, f in enumerate(SPOTS): b = B(1, dict(t=0), 1.0); f(b); im.paste(render(b.f, b.m, W, H, yaw=0, pitch=26, foot=6), (W * (i % 8), H * (i // 8)))
    im.save(sys.argv[1] + '/spots.png', optimize=True); n = max(SMALL) // 8 + 1; im = Image.new('RGBA', (256, 32 * n))
    for i, f in SMALL.items(): b = B(1, dict(t=0), 1.0); f(b); im.paste(render(b.f, b.m, 32, 32, yaw=0, pitch=8, foot=3), (32 * (i % 8), 32 * (i // 8)))
    im.save(sys.argv[1] + '/charms.png', optimize=True); print(len(SPOTS), 'spots', len(SMALL), 'small')
