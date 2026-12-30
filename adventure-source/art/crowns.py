"""The fourth and last forms, for the families that grow three times. python3 crowns.py <out folder> [names] draws b_<id>5.png (cells of 144).
Each one is the family's third form, with new colours and a great deal more on top."""
import sys
from multiprocessing import Pool
from PIL import Image
import make
from beast import *
from beasts2 import zig, ears, ruff
R = np.random.default_rng
TAU = 6.2832
def ribbon(b, p, r, m, m2, flat=(.35, 1, 1)): b.limb(p, r, m, flat=flat, paint=lambda P, N: [(m2, N[..., 1] > .45)])
def coalkin(b, q, F):  # Calderarch: a dragon that is mostly volcano
    b.mat(body='#4a3340', belly='#e8904a', horn='#2f2836', wing='#c23a1e', bone='#3a2632', rock='#3c303c', rockl='#6a5560').glow('patt', '#ff5a1c', '#ffd84a').glow('lava', '#ff6a1c', '#fff0a0'); F(); h, H, o = q['h'], q['H'], q['o']; r = R(3)
    for x in (-1, 1):
        for i, (z, L_) in enumerate(((5, 9), (0, 12), (-6, 9))): a = V(x * 5.4, q['back'] - 3, z) + o; b.limb([a, a + V(x * 3.4, L_ * .5, -1), a + V(x * 5.2, L_, -2.6)], [3, 2, .5], 'rock', paint=lambda P, N: [('rockl', N[..., 1] > .5)]); b.ball(a + V(x * 1.6, 2.4, .8), 1.5, 'lava')
        b.wing(5, q['back'] + 1, -4, 17, 'wing', 'bone', .75, x, 4)
        for g in (.2, .8): a = h + V(x * H * .5, H * .7, -2 + g * 3); b.spike(a, (x * (.3 + g * .5), 1, -.2), 8 - g * 3, 1.5, 'rockl')
        b.limb([h + V(x * H * .8, -H * .5, 0), h + V(x * H * 1.05, -H * 1.1, 1.6)], [1.6, .3], 'rock')
    for i in range(4): t = i / 3; p = V(0, q['back'] + 1 - t * 1.4, -7 - t * 7) + o; b.limb([p, p + V(0, 5.4 - t * 2, -2)], [2.6 - t, .4], 'rock'); b.ball(p + V(0, .6, .6), 1.2, 'lava')
    for g in range(9): a = g * .7 + b.t * .3; b.ball(V(np.cos(a) * (15 + g % 3 * 2), q['back'] + 4 + (g * 5 + b.t * 3) % 17, np.sin(a) * 10) + o, .8, 'lava')
def brinelet(b, q, F):  # Tidesovereign: the sea, walking
    b.mat(body='#2a3f86', belly='#dff2f0', claw='#ffe9b8').glow('patt', '#39c8e8', '#e8ffff'); F(); b.mat(fin='#ff7a8a', wave='#1f9fd0', horn='#ffd9a0', coral='#ff8a78', pearl='#fff4ea', bone='#a83a6a'); h, H, o = q['h'], q['H'], q['o']
    for x in (-1, 1):  # a crown of coral
        a = h + V(x * H * .42, H * .74, -.6); p = a + V(x * 5, 7, -2); b.limb([a, a + V(x * 2.2, 3.6, -.6), p, p + V(x * 1, 5.6, -.6)], [1.7, 1.5, 1.2, .5], 'coral'); [b.limb([a + V(x * (1.4 + k * 1.6), 2.4 + k * 2.6, -k * .8), a + V(x * (4.4 + k * 2.4), 3 + k * 3.6, .8)], [1.1, .5], 'coral') for k in (0, 1, 2)]; b.ball(p + V(x * 1, 6, -.6), 1.5, 'pearl')
        for k in range(2):  # long fins that trail in a current of their own
            s = V(x * 5.4, q['back'] - 2 - k * 3, 5 - k * 9) + o; wv = np.sin(b.t * 2 + k) * 1.4; P = [s, s + V(x * 7, 4 + wv, -3), s + V(x * 12, 1 - wv, -9), s + V(x * 15, 5 + wv, -16)]; b.limb(P, [1.4, 2.8, 2.4, .5], 'fin', flat=(1, .4, 1)); b.limb([P[0], P[1], P[2]], [.8, .7, .4], 'bone')
    T = q['tail'][2]
    for i in range(8): t = i / 7; b.limb([T + V(0, 1, 6 - t * 12), T + V(0, 9 * np.sin((t * .8 + .2) * 3.14), 6 - t * 12 - 2), T + V(0, 9.4 * np.sin((t * .8 + .2) * 3.14), 9 - t * 12)], [1.4, 1.2, .8], 'wave'); b.ball(T + V(0, 9.6 * np.sin((t * .8 + .2) * 3.14), 8.4 - t * 12), 1.1, 'foam')
    for i in range(7): g = i * .9 + b.t * .3; b.ball(V(np.cos(g) * 15, 6 + (i * 5) % 20 + b.t, np.sin(g) * 12) + o, 1 + (i % 3) * .3, 'pearl' if i % 2 else 'patt')
def mosskit(b, q, F):  # Weftwood: there are birds in it now
    b.mat(body='#4f6a3a', belly='#e8d6a0', patt='#a8c04a', claw='#c8b088'); F(); b.mat(leaf='#d86a96', leaf2='#ffc0d4', bloom='#fff4f8', horn='#7a5638', pine='#3f7a4a', pinel='#7ab85a', cap='#d8503e', capw='#fff0dc'); h, H, o = q['h'], q['H'], q['o']; r = R(8)
    for x, z, k in ((-1, 4, 1), (1, 5, .9), (-1, -8, 1.1), (1, -7, 1)):  # small pines on the shoulders and hips
        a = V(x * 6.4, q['back'] - 3.4, z) + o; b.limb([a, a + V(x * 1.4, 7 * k, 0)], [1.3, .8], 'bark'); [b.limb([a + V(x * 1.2, (2.6 + j * 2.5) * k, 0), a + V(x * 1.6, (6.2 + j * 2.5) * k, 0)], [(3.4 - j * .8) * k, .3], 'pine' if j % 2 else 'pinel') for j in range(3)]
    for i in range(9): x = 1 if i % 2 else -1; z = 7 - i * 2; a = V(x * 7.6, q['back'] - 4, z) + o; b.limb([a, a + V(x * .8, -3.6 - i % 3, 0), a + V(x * .4, -7 - i % 3 * 1.6 + b.t * .4, 0)], [.7, .6, .4], 'pinel'); b.leaf(a + V(x * .4, -7 - i % 3 * 1.6, 0), (x * .4, -1, .2), 2.6, 1.2, 'leaf2')
    T = q['tail']
    for i in range(3): p = T[1] + (T[2] - T[1]) * (i / 2) + V((i % 2 - .5) * 2, 3, 0); b.limb([p, p + V(0, 2.6, 0)], [.8, .7], 'capw'); b.ball(p + V(0, 3.2, 0), (2.4 - i * .3, 1.4, 2.4 - i * .3), 'cap')
    for x in (-1, 1): a = h + V(x * H * .5, H * .72, -1); [b.limb([a + V(x * k * 3.4, k * 2.4, 0), a + V(x * (k * 3.4 + 1.6), k * 2.4 + 6, 1)], [1.2, .4], 'horn') for k in (1, 2, 3)]; [b.ball(a + V(x * (k * 3.4 + 1.6), k * 2.4 + 6.4, 1), 1.5, 'leaf2') for k in (1, 2, 3)]
    b.mat(bird='#4aa0d8', birdl='#fff0c0'); p = V(3.6, q['back'] + 1.4, 6) + o; b.ball(p, (1.5, 1.5, 2), 'bird'); b.ball(p + V(0, 1.6, 1.4), 1.2, 'bird'); b.limb([p + V(0, 1.5, 2.4), p + V(0, 1.4, 3.4)], [.5, .2], 'birdl'); p = V(0, q['back'] + 24, 0) + o; b.ball(p, (1.5, 1.4, 1.9), 'bird'); b.ball(p + V(0, 1.4, 1.3), 1.1, 'bird')
def flickhare(b, q, F):  # Stormsovereign
    b.mat(fur='#4a5578', furl='#ffe9a8', paw='#ffe9a8'); F(); b.mat(cloud='#3a3560', cloud2='#7a74b0', gale='#c8d4ff'); h, o, y = q['h'], q['o'], q['back']
    def zg(a, d, n, s, r0):
        p = V(*a); u = V(d[1], -d[0], 0); L_ = [p]
        for i in range(n): p = p + V(*d) * s + u * s * (.7 if i % 2 else -.7); L_.append(p)
        for i in range(len(L_) - 1): b.limb([L_[i], L_[i + 1]], [r0 * (1 - i / n * .7), r0 * (1 - (i + 1) / n * .7)], 'bolt')
    for x in (-1, 1):
        for k in range(4): g = .15 + k * .42; zg(V(x * 5, y - 1, -2 - k) + o, V(x * np.cos(g), np.sin(g) * 1.1, -.25), 5 - k // 2, 3.5, 1.5 - k * .15)  # wings of lightning
        [b.limb([h + V(x * 3.4, 1, -1), h + V(x * 6.6, .4 - k * 1.6, -3 - k), h + V(x * (9.6 - k), -1 - k * 2.6, -6)], [1.6, 1.3, .3], 'gale') for k in range(2)]
    r = R(5)
    for i in range(46): g = i / 46 * TAU; b.ball(V(np.cos(g) * 14.6, 5.6 + np.sin(g * 3 + b.t * 2) * 1.2, np.sin(g) * 11.4) + o * .4, 1.5 + r.random() * 1.5, 'cloud2' if i % 3 else 'cloud')
    for i in range(5): g = i * 1.26 + b.t; zg(V(np.cos(g) * 14, 4, np.sin(g) * 11) + o * .4, V(0, -.9, 0), 2, 1.7, .7)
def hushowl(b, q, F):  # Strigempest: the wind sleeps in its wings
    b.mat(fur='#dfe8ec', furl='#ffffff', patt='#4a8f9c', beak='#ffb84a', leg='#ffcf70'); keep = b.flap; b.flap = keep * .5 + 1.15; F(); b.flap = keep; b.mat(wing='#3f7f94', wingl='#eaf6f4', wingt='#6ac8c8', plume='#ffd98a', gold='#e8b048'); h, H, o, c = q['h'], q['H'], q['o'], q['c']; S = 1.6
    for k in range(3):
        for i in range(34): g = i / 34 * TAU; R0 = 6.4 + k * 2.6; (i + k * 5 + int(b.t) * 3) % 11 > 1 and b.ball(h + V(np.cos(g) * R0, np.sin(g) * R0 + 1, -5 - k), .62, 'air' if k % 2 == 0 else 'gold')  # the halo
    for i in range(7): g = (i - 3) * .34; d = V(np.sin(g), -.16, -np.cos(g)); a = V(0, 8, -6) + o; b.leaf(a, d, 19 - abs(i - 3) * 2, 2.6, ['wing', 'wingl', 'wingt'][i % 3], .05); b.ball(a + d * 17, 1.4, 'gold')
    b.limb([c + V(-4.6, 3.6, 5) * S, c + V(0, 1.2, 6.2) * S, c + V(4.6, 3.6, 5) * S], [.9, 1, .9], 'gold'); b.ball(c + V(0, .6, 6.6) * S, 1.9, 'air')
def snowlet(b, q, F):  # Glaciermane
    b.mat(body='#5f78b0', belly='#f4faff', patt='#34477e', sock='#f4faff', ear='#ff9ab8'); F(); b.mat(ice='#8fdcf8', icel='#e8fcff', iced='#4a8fd0', snowb='#8ab0f0').glow('au1', '#5affc0', '#f0fff8').glow('au2', '#b07aff', '#ffe0ff'); h, H, o = q['h'], q['H'], q['o']
    P = lambda Q, N: [('icel', N[..., 0] < -.35), ('iced', N[..., 0] > .55)]
    def sh(a, d, L_, w): d = V(*d) / np.linalg.norm(d); b.limb([a, a + d * L_ * .7, a + d * L_], [w, w * .85, .15], 'ice', paint=P)
    for g, L_ in ((-1.05, 7), (-.55, 10), (0, 13), (.55, 10), (1.05, 7)): sh(h + V(np.sin(g) * H * .8, H * .75, -1.6), (np.sin(g) * .8, 1, -.45), L_, 1.7)
    for x in (-1, 1): [sh(V(x * 5, q['back'] - 2.6, 5 - k * 4.4) + o, (x * .9, 1, -.5), 9 - abs(k - 1) * 2, 1.9) for k in range(4)]; b.limb([h + V(x * H * .8, -H * .4, 1), h + V(x * H * 1.3, -H * 1.3, -1), h + V(x * H * 1.2, -H * 2.2 + b.t * .4, -3)], [2, 1.6, .3], 'icel')
    T = q['tail'][1]
    for j, m in enumerate(('au1', 'au2', 'au1', 'au2')):  # the northern lights, for a tail
        for i in range(34): t = i / 33; w = (j - 1.5) * 5.2 * t; p = T + V(w + np.sin(t * 6 + j * 2 + b.t * 1.5) * 1.6, 5 + t * 15 + np.sin(t * 9 + j * 1.7 + b.t * 1.5) * 1.5 - j * 1.1, -3 - t * 11 - w * .5 - j * .8); b.limb([p, p + V(0, 8.5 * (1 - t * .45), -.4)], [1, .35], m)
def hisslet(b, q, F):  # Hydrarch: two of the heads are asleep
    b.mat(body='#3a5f6a', belly='#f4e8a0', patt='#1f2f4a'); F(); b.mat(hood='#a83a86', hoodl='#f07ab0', rim='#ffe066'); o = q['o']; S = 1.62
    for x in (-1, 1):
        lag = b.head * .6; h = V(x * 15.5, 21 + x * 1.6 + b.t * .5, 4.6 * S) + o + lag; b.limb([V(x * 2.4, 6 * S, -1.4 * S) + o * .6, V(x * 8.4, 12, .6 * S) + o * .7, V(x * 13.8, 13.4, 2.6 * S) + o, h - V(0, .6, 2)], [3 * S, 2.6 * S, 2.3 * S, 2.1 * S], 'body', paint=lambda Q, N: [('belly', N[..., 2] > .5), ('patt', np.sin(Q[..., 1] * .9) > .72)])
        H = 4.6; b.ball(h, (H, H * .8, H * 1.15), 'body', paint=belly('belly', -.35)); s = h + V(0, -H * .2, H * .9); b.ball(s, (H * .7, H * .5, H * .7), 'body', paint=belly('belly', -.2)); b.mark(h + V(-H * .7, H * .25, H * .7), (-.75, .1, .7), ['KK.', '.KK'], {'K': '#1c1228'}, 4); b.mark(h + V(H * .7, H * .25, H * .7), (.75, .1, .7), ['.KK', 'KK.'], {'K': '#1c1228'}, 4)
        c = h + V(0, -H * .3, -H * .5); W = 7.6
        for y in (-1, 1):
            for i in range(8): g = 1.35 - i / 7 * 2.5; t = c + V(y * np.cos(g * .72) * W, np.sin(g) * W * .95 + (.5 if i % 2 else 0), -1.2 - abs(np.sin(g)) * 1.4); b.limb([c + V(y * 1.2, 0, 0), t], [1.5, 1.9], 'hoodl' if i % 2 else 'hood', flat=(1, 1, .5)); b.ball(t, 1.1, 'rim')
            b.ball(c + V(y * W * .55, .4, 1.1), (1.9, 2.2, .9), 'rim'); b.ball(c + V(y * W * .55, .4, 1.8), (1.2, 1.4, .7), 'drip')
    for g in (-.8, -.3, .3, .8): b.spike(q['h'] + V(g * 4.4, q['H'] * .7, -1), (g * .7, 1, -.2), 6.6 - abs(g) * 2, 1.3, 'rim')
def tinnip(b, q, F):  # Bastionhorn: with a small castle, and somebody has put flags on it
    b.mat(shell='#46566e', shell2='#c8a24a', leg='#2f3a4e', belly2='#d8b070'); F(); b.mat(steel='#c8d4dc', steeld='#6a7a90', edge='#dfe9ee', flag='#d8404e', flagl='#ffd24a', stone='#9aa6b4', dark='#262c3e').glow('win', '#ffb43a', '#fff2b8'); o = q['o']; y0 = q['back'] - .6
    def tower(x, z, r, hh):
        p = V(x, y0, z) + o; b.limb([p, p + V(0, hh, 0)], [r, r * .92], 'stone', paint=lambda P, N: [('steeld', (np.sin(P[..., 1] * 2.1) > .86))], flat=(1, .5, 1)); top = p + V(0, hh, 0); b.ball(top, (r * 1.2, .9, r * 1.2), 'steeld'); [b.ball(top + V(np.cos(g) * r, 1.4, np.sin(g) * r), (.95, 1.3, .95), 'steel') for g in np.linspace(0, TAU, 8)[:-1]]
        for g in (.9, 2.4, 4, 5.4): b.ball(p + V(np.cos(g) * r * .92, hh * .56, np.sin(g) * r * .92), (.9, 1.5, .9), 'win')
        return top
    t = tower(0, -4, 5.2, 11.5); b.limb([t, t + V(0, 11, 0)], [.55, .4], 'dark'); fl = lambda p, L_, m: [b.tri(p, p + V(0, -4, 0), p + V(b.t * .8, -2.2 + b.t * .6, -L_), m, .1), b.tri(p, p + V(0, -4, 0), p + V(.6, -2.2, -L_ * .96), m, -.06)]; fl(t + V(0, 11, 0), 9, 'flag'); b.ball(t + V(0, 11.4, 0), 1, 'flagl')
    for x in (-1, 1): u = tower(x * 7, 3, 3, 6); b.limb([u, u + V(0, 6.4, 0)], [.45, .35], 'dark'); fl(u + V(0, 6.4, 0), 5.6, 'flagl'); [b.limb([V(x * 8, 7, z) + o, V(x * 15, 9.4, z - 2) + o], [2.2, .4], 'edge') for z in (5, -1, -7, -12)]
def craglet(b, q, F):  # Monolithorn: goats have been seen on it
    b.mat(body='#a8b0c4', belly='#ffffff', patt='#6a7490', hoof='#2f3448', beard='#ffffff'); F(); b.mat(horn='#4f5a78', hornl='#8a96b4', rock='#5a6078', rockl='#8a90a8', moss='#5f9f4a', snow='#ffffff', pine='#2f6a4a', fall='#8fe0ff', foam='#ffffff'); o = q['o']; c = V(0, q['back'] - 2, -3) + o; r = R(2)
    for x, z, hh, w in ((0, -1, 23, 8), (-5, 3.6, 13, 5.4), (5, -5, 15, 5.8)):
        for i in range(9): t = i / 8; b.ball(c + V(x + (r.random() - .5) * 1.4, t * hh, z + (r.random() - .5) * 1.4), (w * (1 - t * .86), 2.4, w * (1 - t * .86)), 'rock' if i % 2 else 'rockl', paint=(lambda t: lambda P, N: [('snow', (N[..., 1] > (.1 if t > .6 else 2)) | (t > .8)), ('moss', (N[..., 1] > .6) & (t < .28))])(t))
    for i in range(9): t = i / 8; b.ball(c + V(4.4 + t * 2.6, 15 - t * 17, 5.6 + t * 1.4), (1.3 + t * .5, 1.8, 1), 'fall' if (i + int(b.t)) % 3 else 'foam')
    [b.ball(c + V(7.4 + np.cos(g) * 1.8, -2.6, 7 + np.sin(g) * 1.6), 1.3, 'foam') for g in (0, 1.6, 3.2, 4.8)]
    for x, y, z in ((-7.6, 4, 6), (-5, 7.6, 7), (-8.6, 6.6, 0), (7.6, 5, -5), (3.4, 8, 6.4)): p = c + V(x, y, z); [b.limb([p + V(0, k * 1.8, 0), p + V(0, 3.2 + k * 1.8, 0)], [1.9 - k * .5, .3], 'pine') for k in range(3)]
def wispkit(b, q, F):  # Phantomane: it carries the moon for people who have lost theirs
    b.mat(body='#2c2850', belly='#e8dcff', patt='#16122e', sock='#16122e', ear='#ff8ad0'); F(); b.mat(smoke='#2f2458', smoke2='#7a5ac0').glow('wisp', '#b05aff', '#ffe8ff').glow('moon', '#ffe9a0', '#ffffff').glow('blue', '#5ad8ff', '#f4ffff'); h, H, o = q['h'], q['H'], q['o']
    n = 11
    for i in range(n): t = i / (n - 1); p = h * (1 - t) + V(0, H * .9, -H * .4) * (1 - t) + (V(0, q['back'] - 1, -6) + o) * t; b.flame(p, 2.5 * (.7 + np.sin(t * 3.14) * .5), 8 * (.6 + np.sin(t * 3.14) * .7), (0, 0, -4), 'wisp', 'blue')
    for x in (-1, 1):
        for i, z in enumerate((6.4, -6.8)): b.flame(V(x * 4.4, 4.2, z) + o * .4, 1.6, 5, (x * 1.6, 0, -2.4), 'wisp', 'blue')
        a = h + V(x * H * .3, H * .9, 1); b.limb([a, a + V(x * 3, 5, 0), a + V(x * 1.4, 10, .6)], [1.1, 1, .3], 'moon')
    c = V(0, q['back'] + 21, -5) + o; R0 = 8
    for i in range(30): g = .75 + i / 29 * (TAU - 2.3); w = np.sin(i / 29 * 3.14); b.ball(c + V(0, np.sin(g) * R0, np.cos(g) * R0) + V(0, 0, 0), .5 + w * 2, 'moon')
def winklet(b, q, F):  # Cosmoplume
    b.mat(body='#2a1f5a', belly='#c89af0', patt='#150f36', wing='#7a5ae0', wing2='#3a2a86', cheek='#ffe0f4', beak='#ffd24a'); F(); b.mat(fan='#1c1444', fanl='#5a3ab8', rim='#ff8ad0', pl1='#ff9a5a', pl2='#5ad0c0', pl3='#f0d080', ring='#fff0c0').glow('com', '#8ae8ff', '#ffffff'); h, H, o, S, c = q['h'], q['H'], q['o'], q['S'], q['c']
    f0 = c + V(0, 1.6, -5) * S
    for i in range(44): g = (i / 43 - .5) * 3.5; b.ball(f0 + V(np.sin(g) * 33, np.cos(g) * 31 + 2, -11), 1 + (i % 4 == 0) * .9, 'st' if i % 4 == 0 else 'rim')
    for g, R0, r, m in ((-1.1, 27, 3.2, 'pl1'), (.15, 30, 3.8, 'pl3'), (1.2, 26, 2.8, 'pl2')):
        p = f0 + V(np.sin(g) * R0, np.cos(g) * R0 * .96 + 2, -9); b.ball(p, r, m, paint=lambda P, N: [('ring', np.sin(P[..., 1] * 1.5) > .8)]); m == 'pl3' and [b.ball(p + V(np.cos(a) * r * 1.9, np.sin(a) * r * .5, np.sin(a) * r * 1.2), .6, 'ring') for a in np.linspace(0, TAU, 26)]
    for x in (-1, 1): b.limb([h + V(x * 2, H * .8, -1), h + V(x * 6, H * 2, -5), h + V(x * 9 + b.t, H * 2.2, -12)], [1.2, 1, .3], 'com')
    b.ball(h + V(0, H * 1.25, .6), 1.8, 'com')
SIZE = dict(coalkin=1.62, brinelet=1.58, mosskit=1.62, flickhare=1.72, hushowl=1.62, snowlet=1.66, hisslet=1.6, tinnip=1.72, craglet=1.62, wispkit=1.6, winklet=1.5)
ALL = dict(coalkin=coalkin, brinelet=brinelet, mosskit=mosskit, flickhare=flickhare, hushowl=hushowl, snowlet=snowlet, hisslet=hisslet, tinnip=tinnip, craglet=craglet, wispkit=wispkit, winklet=winklet)
C5, F5 = 144, 10
def one(a):
    n, out, few = a; K = make.mods()[n][0]; im = Image.new('RGBA', (C5 * 8, C5 * 3)); k = SIZE[n]
    for r, yaw in enumerate([-22, 62, 158]):
        for i, p in enumerate(POSES):
            if few and (r, i) not in ((0, 0), (1, 0), (2, 0), (1, 5)): continue
            b = B(2, p, k); q = K.body(b, 2); late = {}
            def F(): m = dict(b.m); K.feat(b, 2, q); b.m.update(m)  # the new body colours stay; the feature's own come next
            ALL[n](b, q, F); im.paste(render(b.f, b.m, C5, C5, yaw=yaw, pitch=15, foot=F5), (i * C5, r * C5))
    im.save(f'{out}/b_{n}5.png', optimize=True); a = np.array(im)[..., 3] > 0; edge = [(r, i) for r in range(3) for i in range(8) for s in [a[r * C5:r * C5 + C5, i * C5:i * C5 + C5]] if s.any() and (s[0].any() or s[:, 0].any() or s[:, -1].any())]; return n, edge
if __name__ == '__main__':
    out = sys.argv[1]; few = 'few' in sys.argv; L = [n for n in sys.argv[2:] if n in ALL] or list(ALL)
    with Pool(4) as p:
        for r in p.imap_unordered(one, [(n, out, few) for n in L]): print(*r)
