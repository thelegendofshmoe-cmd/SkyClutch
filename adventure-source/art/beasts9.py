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
BEASTS = {'ivory': ivory}; SIZE = {'ivory': [.55, .85, 1.42]}
