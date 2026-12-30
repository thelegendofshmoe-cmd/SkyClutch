"""One-off creatures in the story. Drawn once, at the largest size."""
from beast import *
from beasts6 import loop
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
def hob(b, f):  # a street lamp that somebody small taught to walk. Form 0 is run down, form 2 is lit
    on = f != 1; b.mat(iron='#5a6a78', ironl='#8496a4', irond='#3a4450', brass='#d8a84a', brassd='#a07434', rust='#b0683f', patch='#c9584a', wood='#8a5a3a', cap='#4a7a72', capl='#6aa294', hand='#2a2038', plate='#e8c878')
    if on: b.glow('gl', '#ffc45a', '#fffbe0').glow('eye', '#fff6d0', '#ffffff').glow('spk', '#ffd888', '#fff8dc')
    else: b.mat(gl='#7f94a8', eye='#4a5a68', spk='#8a98a8')
    o = b.off if on else V(0, -1.4, 0); sw = b.sw if on else 0; K = 1.0 if on else .9
    for x in (-1, 1):  # two jointed legs and big boots
        s = sw * x; hip = V(x * 5, 21, 0) + o; kn = V(x * 7.4, 12 + max(0, s) * 2, 2.6 + s * 2.6); ft = V(x * 6.6, 3.4 + max(0, s) * 2.4, s * 5.4); b.limb([hip, kn], [1.7, 1.5], 'iron'); b.limb([kn, ft], [1.6, 1.9], 'ironl'); b.ball(kn, 2.4, 'brass'); b.ball(ft + V(0, -.6, 1.6), (3.4, 2.4, 5), 'irond'); b.ball(ft + V(0, .8, 4.2), (2.6, 1.5, 2), 'brassd')
    c = V(0, 26, 0) + o; b.ball(c, (8.4, 7.6, 7.2), 'iron', paint=lambda P, N: [('rust', np.sin(P[..., 0] * .8 + 2) * np.sin(P[..., 1] * .7) > .6)]); loop(b, c + V(0, 2, 0), 8.3, 7.2, .8, 'brass', 0, 26); b.ball(c + V(0, -1, 6.6), (3.8, 3.6, 1.2), 'plate'); b.ball(c + V(0, -1, 7.6), (.9, 1.3, .7), 'hand'); b.ball(c + V(4.6, 3.6, 5.4), (1.6, 1.6, 1), 'patch')
    n = c + V(0, 7, 0); h = n + V(0, 17, 1.6) + (b.head * .8 if on else V(0, -5, 5)); b.limb([n, (n + h) / 2 + V(0, .6, -1.6), h - V(0, 6, 0)], [2.6, 2, 1.9], 'ironl'); b.ball(n + V(0, 1, 0), (3.4, 1.4, 3.4), 'brass')
    tilt = V(0, 0, 0) if on else V(0, -1.4, 3); b.ball(h - V(0, 6.6, 0), (5.4, 1.5, 5.4), 'irond'); b.ball(h, (8.6, 8.2, 8.4), 'gl')
    for g in np.arange(6) * 1.047 + .52: d = V(np.cos(g), 0, np.sin(g)); b.limb([h + d * 6 - V(0, 6.8, 0), h + d * 8.8, h + d * 7 + V(0, 6.4, 0)], [.62, .66, .62], 'irond')
    top = h + V(0, 7.4, 0) + tilt * .3; b.limb([top, top + V(0, 2.6, 0), top + V(0, 6.4, 0)], [10.6, 6.4, 1.3], 'cap', flat=(1, .55, 1), paint=lambda P, N: [('capl', np.sin(np.arctan2(N[..., 0], N[..., 2]) * 6) > .55)]); b.ball(top + V(0, 8, 0), 1.6, 'brass'); b.ball(top - V(0, .2, 0), (11.4, 1, 11.4), 'brass')
    for x in (-1, 1):  # a face, of a sort
        b.ball(h + V(x * 3.4, .4, 7.4), (1.7, 2.4 if on else .7, 1.4), 'hand'); on and b.ball(h + V(x * 3.0, 1.4, 8.7), (.8, .9, .5), 'eye')
    b.limb([h + V(-1.8, -3.4, 7.8), h + V(0, -4.3 if on else -3.5, 8), h + V(1.8, -3.4, 7.8)], [.5, .5, .5], 'hand')
    l, ca = b.a.get('lunge', 0), b.a.get('cast', 0)
    for x in (-1, 1):
        a = c + V(x * 8.4, 3.4, 0); e = a + (V(x * 5, -7, 3) if on else V(x * 2.4, -11, 2)) + V(0, ca * 12 + l * 6 + (sw * x) * 1.4, l * 6); b.ball(a, 2.4, 'brass'); m = (a + e) / 2 + V(x * 2.6, -.6, 0); b.limb([a, m, e], [1.4, 1.3, 1.3], 'ironl'); b.ball(e, 2, 'irond'); [b.limb([e, e + V(k * 1.4, -2, 1.4)], [.75, .5], 'irond') for k in (-1, 0, 1)]
        if x > 0:  # it has kept hold of a very small mitten
            p = e + V(0, -3.4, 1); b.ball(p, (1.9, 2.5, 1.5), 'patch'); b.ball(p + V(1.7, .4, 0), (.8, 1.3, .8), 'patch'); b.ball(p + V(0, 2.4, 0), (2, .8, 1.6), 'plate')
    k = c + V(0, 1, -7.4); r = 3.4; g = b.t * .8; b.limb([k, k + V(0, 0, -3)], [.9, .8], 'brassd')
    if on: [b.ball(k + V(np.cos(g + q) * r * .8, np.sin(g + q) * r * .8, -3.4), (2, 2, .9), 'brass') for q in (0, 3.1416)]; [b.ball(h + V(np.cos(i * 2.4) * 12, -4 + (i * 4 + b.t * 3) % 17, np.sin(i * 2.4) * 10), .7, 'spk') for i in range(7)]
BEASTS = {'hob': hob, 'ivory': lambda b, f: (cub if f == 0 else ivory)(b, f)}; SIZE = {'hob': [.7, 1.12, 1.12], 'ivory': [1.1, .85, 1.42]}
