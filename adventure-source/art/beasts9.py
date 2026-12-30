"""One-off creatures in the story. Drawn once, at the largest size."""
from beast import *
def ivory(b, f):  # Vesper's companion: very old, pale, carrying the lights of all it has joined with
    b.mat(body='#dfe0ea', belly='#fff6e6', patt='#b9bfd6', horn='#c9b48f', claw='#a9a3b4', mane='#f4f2fa', hoof='#8f8aa0').glow('star', '#9fc4ff', '#ffffff').glow('starw', '#ffd98a', '#fffbe8')
    q = quadruped(b, f, long=1.08, fat=.92, neck=(12, 6), head=.82, leglen=6, legr=2.4, snout=(3.1, 2.6, 5.2), tail=(20, 5, 0), claw=None, foot='hoof', paint=spots('patt', .5, .4)); h, H, o = q['h'], q['H'], q['o']; b.eyes(h, H * .66, H * .3, H * .66, '#7fa8f0', glowing=True)
    for x in (-1, 1):
        a = h + V(x * 2.4, H * .8, -1); p1 = a + V(x * 6, 8, -3); p2 = p1 + V(x * 3, 9, 2); b.limb([a, a + V(x * 4, 3, -2), p1, p2], [1.7, 1.4, 1.1, .4], 'horn')
        for i, (t, d) in enumerate([(a + V(x * 4, 3, -2), V(x * 6, 2, 2)), (p1, V(x * 6, 3, -1)), (p1 + V(x * 1.4, 4, 1), V(-x * 3, 5, 1))]): b.limb([t, t + d * .6, t + d], [1.1, .8, .35], 'horn'); b.ball(t + d + V(0, 1 + b.t * .4, 0), 1.35, 'star' if i % 2 else 'starw')
        b.ball(p2 + V(0, 1.2, 0), 1.5, 'starw'); b.leaf(h + V(x * H * .8, 1.6, -1), (x, .25, -.5), 6, 2, 'body')
    r = np.random.default_rng(9)
    for i in range(46): t = r.random(); p = h * (1 - t) + (V(0, q['back'], -2) + o) * t + V((r.random() - .5) * 5, -1.5 * t - r.random() * 3, -2.4); b.limb([p, p + V((r.random() - .5) * 4, -5 - r.random() * 4, -2 + b.t)], [1.5, .4], 'mane')
    for i in range(14): g = r.random() * 6.283; b.limb([q['tail'][2] + V(0, 0, 0), q['tip'] + V(np.cos(g) * 3, -4 - r.random() * 5, np.sin(g) * 3 - 2)], [1.8, .4], 'mane')
    for i in range(12): p = V((r.random() - .5) * 12, 14 + r.random() * 8, (r.random() - .5) * 20) + o; b.f.mark(p * b.k, (np.sign(p[0]) or 1, .4, .3), ['S'], {'S': '*#cfe4ff' if i % 2 else '*#ffe9b0'}, 9)
def cub(b, f):  # the first thing out of the sky
    b.mat(body='#f6f4fb', belly='#ffffff', patt='#d6dcf2', horn='#e8cf9a', claw='#d8d2e2', mane='#ffffff', inn='#f6c4cc').glow('starw', '#ffd98a', '#fffbe8'); q = quadruped(b, 0, long=.74, fat=1.02, neck=(2.6, 3.8), head=1.22, leglen=-2.6, legr=2.1, snout=(2.6, 2.1, 3.4), tail=(8, 3, 0), claw=None, foot='patt', paint=spots('patt', .7, .5, .2)); h, H, o = q['h'], q['H'], q['o']; b.eyes(h, H * .6, H * .16, H * .7, '#6a9cf0')
    for x in (-1, 1): a = h + V(x * H * .5, H * .7, -.6); b.limb([a, a + V(x * 1.2, 2.6, -.8)], [1.1, .35], 'horn'); b.ball(a + V(x * 1.3, 3.2, -.8), .9, 'starw'); b.leaf(h + V(x * H * .72, H * .3, -.6), (x, .3 - b.hurt * .5, -.4), 5, 1.9, 'body'); b.leaf(h + V(x * H * .74, H * .28, -.2), (x, .28 - b.hurt * .5, -.3), 3.6, 1.1, 'inn')
    r = np.random.default_rng(3)
    for i in range(16): t = r.random(); p = h * (1 - t) + (V(0, q['back'], 0) + o) * t + V((r.random() - .5) * 3, H * .5 * (1 - t), -2); b.limb([p, p + V((r.random() - .5) * 3, 1.4 - t * 3, -2.4 + b.t * .6)], [1.4, .4], 'mane')
    for i in range(9): g = r.random() * 6.283; b.limb([q['tail'][2], q['tip'] + V(np.cos(g) * 2, np.sin(g) * 2 + 1, -1.6)], [1.4, .4], 'mane')
BEASTS = {'ivory': lambda b, f: (cub if f == 0 else ivory)(b, f)}; SIZE = {'ivory': [1.1, .85, 1.42]}
