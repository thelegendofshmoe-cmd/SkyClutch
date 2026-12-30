"""Creatures of the red hills and the snow."""
from beast import *
from beasts2 import ears, ruff, zig, R_
# ---------- Craglet, stone goat ----------
def craglet_b(b, f):
    b.mat(body='#d8cdb8', belly='#fbf4e4', patt='#a4937e', hoof='#4a4250', nose='#6a5a62', beard='#efe6d2'); q = quadruped(b, f, long=[.76, .84, .92][f], fat=[1.02, 1, 1.04][f], neck=[(4.6, 3.4), (7.4, 4), (9.4, 4.8)][f], head=[1.02, .86, .8][f], leglen=[.8, 2.8, 4.4][f], legr=[1.9, 1.9, 2.2][f], snout=(2.8, 2.6, 5), foot='hoof', claw=None, tail=(4, 4, 0)); h, H = q['h'], q['H']; b.eyes(h, H * .66, H * .3, H * .66, '#e0a030')
    for x in (-1, 1): a = h + V(x * H * .8, H * .1, -1); b.limb([a, a + V(x * 4.6, -.6 - b.hurt, -.6)], [1.7, .7], 'body')
    r = R_(3)
    for i in range(18 + f * 12):  # shaggy coat
        z = (r.random() - .5) * 13 * q['L']; s = 1 if i % 2 else -1; b.limb([V(s * 4.6 * [1, 1, 1.15][f], q['back'] - 3.4, z) + q['o'], V(s * 5.4 * [1, 1.05, 1.2][f], q['back'] - 8 - f * 1.4 - r.random() * 2, z - .6) + q['o'] * .8], [1.5, .5], 'body' if r.random() < .6 else 'belly')
    b.limb([q['snout'] + V(0, -1.8, .6), q['snout'] + V(0, -5 - f * 1.6, .4 + b.t * .4)], [1.3, .35], 'beard'); return q
def craglet_f(b, f, q):  # horns like a mountain path, and a ledge of rock across the back
    b.mat(horn='#8a7d74', hornl='#b9ab9c', rock='#77707f', rockl='#a29aa6', moss='#6f9a3f'); h, H, o = q['h'], q['H'], q['o']; r = R_(9)
    for x in (-1, 1):
        n = [5, 9, 14][f]; R0 = [2.6, 4.4, 6.4][f]; a = h + V(x * H * .4, H * .7, -.6)
        for i in range(n): t = i / (n - 1); g = 1.4 + t * [2.4, 3.6, 4.9][f]; p = a + V(x * (1.2 + t * R0 * .95), np.sin(g) * R0 * (1 - t * .3) - .4, np.cos(g) * R0 * (1 - t * .3) - R0 * .6); b.ball(p, (1 + (1 - t) * [.8, 1.3, 1.9][f]), 'hornl' if i % 2 else 'horn')
    for i in range(3 + f * 3): z = (4 - i * (11 / (2 + f * 3))) * q['L']; w = 1.8 + f * .9 + r.random(); p = V((r.random() - .5) * 3, q['back'] - .6 + w * .3, z) + o; b.ball(p, (w * 1.25, w, w * 1.15), 'rock' if i % 2 else 'rockl', paint=lambda P, N: [('moss', N[..., 1] > .84)])
    if f == 2: [b.limb([V(x * 3, q['back'], -2) + o, V(x * 4.4, q['back'] + 7, -4) + o], [2.6, .8], 'rock', paint=lambda P, N: [('rockl', N[..., 0] < -.2)]) for x in (-1, 1)]
# ---------- Hisslet, venom dragon ----------
def hisslet_b(b, f):
    b.mat(body='#5d8f3a', belly='#efe6a4', patt='#3d2a55', gum='#c84a7a'); o = b.off; S = [1, 1.3, 1.62][f]; sw = b.sw * 1.6; n = [16, 22, 30][f]; P = []
    for i in range(n):  # coils on the ground, then the neck rises
        t = i / (n - 1); g = t * [5.6, 7.4, 9.6][f] + 1.0; R0 = (8.6 - t * 5.4) * S * [.95, .92, .9][f]
        P.append(V(np.sin(g) * R0 + sw * (1 - t) * .4, 2.6 * S + t * [1.4, 3.4, 6][f] * S, -np.cos(g) * R0 * .82 - 1) + o * t * .5)
    rad = [(.5 + min(1, i / (n * .42)) * 2.9) * S for i in range(n)]
    for i in range(n - 1): b.limb([P[i], P[i + 1]], [rad[i], rad[i + 1]], 'body', paint=both(belly('belly', -.45), (lambda k: lambda Q, N: [('patt', (N[..., 1] > .2) & (k % 3 == 0))])(i)))
    top = [12, 18, 25][f]; h = V(0, top + 1, 7.4 * S) + o + b.head; b.limb([P[-1], V(0, P[-1][1] + 2.4 * S, 1.4 * S) + o * .7, V(0, top * .74, 3 * S) + o, h - V(0, .6, 2.4)], [3.3 * S, 3.1 * S, 2.8 * S, 2.7 * S], 'body', paint=lambda Q, N: [('belly', N[..., 2] > .5)])
    H = [4.8, 5, 5.6][f]; b.ball(h, (H, H * .8, H * 1.15), 'body', paint=belly('belly', -.35)); s = h + V(0, -H * .2, H * .9); b.ball(s, (H * .72, H * .5, H * .7), 'body', paint=belly('belly', -.2)); b.eyes(h, H * .74, H * .3, H * .7, '#ffd23a', glowing=f > 0)
    if b.mouth: b.ball(s + V(0, -H * .45, 0), (H * .6, H * .36, H * .6), 'gum'); b.mat(tooth='#fffbe8'); [b.limb([s + V(x * 1.6, -H * .3, H * .4), s + V(x * 1.6, -H * .3 - 2.4, H * .4)], [.6, .2], 'tooth') for x in (-1, 1)]
    else: b.limb([s + V(0, -.6, H * .6), s + V(b.t - .5, -.9, H * .6 + 3.4)], [.35, .25], 'gum')
    q = anchors(h, H, 2 * S, o, 6.4 * S, P[0], .75, tail=[P[2], P[1], P[0], P[0]], snout=s, snake=1, neck=V(0, top * .74, 3 * S) + o, S=S); return q
def hisslet_f(b, f, q):  # a hood with two painted eyes, and glands that glow
    b.mat(hood='#6d3a86', hoodl='#a85ab4', rim='#e8d85a').glow('drip', '#b8f03c', '#fbffd0'); h, H = q['h'], q['H']; W = [5, 8.6, 13][f]; c = h + V(0, -H * .3, -H * .5); op = 1 + b.flap * .12
    for x in (-1, 1):
        n = 6 + f * 2
        for i in range(n):
            g = 1.35 - i / (n - 1) * 2.5; t = c + V(x * np.cos(g * .72) * W * op, np.sin(g) * W * .95 + (.6 if i % 2 else 0), -1.4 - abs(np.sin(g)) * 1.6); b.limb([c + V(x * 1.4, 0, 0), t], [1.6, 1.3 + f * .5], 'hood' if i % 2 else 'hoodl', flat=(1, 1, .5)); b.ball(t, 1 + f * .25, 'rim')
        p = c + V(x * W * .56, W * .06, .9 + f * .2); b.ball(p, (1.2 + f * .8, 1.5 + f * 1, .9), 'rim'); b.ball(p + V(0, 0, .7), (.7 + f * .4, .9 + f * .6, .7), 'drip')
    m = 3 + f * 3; a, z = (q['neck'], q['tip']) if 'snake' in q else (V(0, q['back'], 5) + q['o'], q['tip'])
    for i in range(m): t = i / m; p = V(0, q['back'] - .2 + (0 if 'snake' in q else 0), 4 - t * 12) * V(1, 1, q['L']) + q['o'] if 'snake' not in q else q['neck'] * (1 - t) + V(0, q['back'] + 1, -3) * t + V(0, 0, -2.6); b.limb([p, p + V(0, 2.4 + f * 1.3, -1.8)], [1.2, .3], 'hoodl')
    for i in range(1 + f): b.ball(h + V((i - f / 2) * 1.6, -H * .9 - 1.4 - (i % 2) * 2 - b.t * 1.4, H * .9), .7 + f * .12, 'drip')
# ---------- Rimelet, frost dragon ----------
def rimelet_b(b, f):
    b.mat(body='#8fb6d4', belly='#f2f8fb', patt='#5f86b4', claw='#dff2fa', mane='#e4eef6'); q = quadruped(b, f, long=[.9, 1.04, 1.12][f], fat=[1.1, 1.14, 1.22][f], neck=[(3.4, 4), (5.6, 5.4), (7.4, 6.6)][f], head=[1.18, 1, .92][f], leglen=[-1, .6, 1.8][f], legr=[2.5, 2.9, 3.3][f], snout=(3.7, 3, 4.6), tail=[(9, 3, 0), (13, 3, 0), (17, 3.6, 0)][f], paint=both(belly('belly', -.35), spots('patt', .7, .5, .3))); b.eyes(q['h'], q['H'] * .66, q['H'] * .28, q['H'] * .72, '#3a7ac4'); ruff(b, q['h'] - V(0, q['H'] * .8, q['H'] * .7), 3.6 + f, 16 + f * 8, 5 + f * 1.4, 'mane', 4, .8); return q
def rimelet_f(b, f, q):  # ice that grows on it and never melts
    b.mat(ice='#9ad8f0', icel='#dff8ff', iced='#4f9ccc').glow('cold', '#8fe4ff', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; r = R_(6)
    def shard(p, d, L_, w): d = V(*d) / np.linalg.norm(d); b.limb([p, p + d * L_ * .7, p + d * L_], [w, w * .85, .15], 'ice', paint=lambda P, N: [('icel', N[..., 0] < -.35), ('iced', N[..., 0] > .55)])
    n = [5, 7, 9][f]
    for i in range(n):
        t = i / (n - 1); z = (6.5 - t * 13) * q['L']; k = np.sin((t * .85 + .12) * 3.14); L_ = [4.4, 7.4, 11.5][f] * k + 1.6
        for x in ((0,) if f == 0 else (-.6, .6) if i % 2 else (0,)): shard(V(x * 4, q['back'] - 1.2, z) + o, (x * .7 + (r.random() - .5) * .2, 1, -.35), L_ * (1 if not x else .75), 1.3 + f * .55)
    for x in (-1, 1): a = h + V(x * H * .5, H * .6, -.6); shard(a, (x * .5, .9, -.3), [4, 7.4, 11][f], 1.4 + f * .3); f and shard(a + V(x * .8, -.4, -1), (x * 1, .35, -.3), [0, 5, 8][f], 1.2 + f * .2)
    T = q['tip']; [shard(T, (np.cos(g) * .8, .5, np.sin(g) * .6 - .6), 2.6 + f * 1.7, 1 + f * .3) for g in (0, 2.1, 4.2)]; f == 2 and [b.ball(V(np.cos(g) * 12, q['back'] + 3 + np.sin(g * 3 + b.t * 2) * 2.4, np.sin(g) * 9) + o, .8, 'cold') for g in np.linspace(0, 5.6, 7)]
# ---------- Snowlet, frost wolf ----------
def snowlet_b(b, f):
    b.mat(body='#a8b4c8', belly='#ffffff', patt='#6a7894', sock='#eef4fa', ear='#d88a9a', nose='#2a2a3a'); q = quadruped(b, f, long=[.84, .98, 1.08][f], fat=[.96, .9, .94][f], neck=[(3.6, 4), (4.8, 5.4), (6, 6.6)][f], head=[1.1, .94, .86][f], leglen=[.6, 2.8, 4][f], legr=[2, 2.2, 2.5][f], snout=(2.6, 2.3, 5.6), foot='sock', claw=None, tail=(6, 5, 0), paint=both(belly('belly', -.3), lambda P, N: [('patt', N[..., 1] > .62)])); h, H = q['h'], q['H']; b.eyes(h, H * .64, H * .28, H * .68, '#5ac8f0', glowing=f == 2); ears(b, h, H, 'patt', 'ear', [5, 6, 7][f], 2.4, .24, -.1); b.ball(q['snout'] + V(0, .6, q['H'] * .62), (1.2, 1, .8), 'nose'); return q
def snowlet_f(b, f, q):  # a mane and tail made of falling snow
    b.mat(snow='#f4f9ff', snowd='#c4d6ec', snowb='#9ab8dc').glow('flake', '#bff0ff', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; r = R_(5); L_ = [4.4, 7, 10][f]
    for i in range(22 + f * 16): g = i * 2.4; c = h + V(0, -H * .5, -H * .75); t = r.random(); b.limb([c + V(np.cos(g) * H * .55, np.sin(g) * H * .55, -t * 2), c + V(np.cos(g) * (H * .6 + L_ * .75), np.sin(g) * (H * .6 + L_ * .6) - 1.4, -t * 5 - L_ * .35 + b.t * .5)], [1.7 + f * .3, .3], ['snow', 'snowd', 'snow', 'snowb'][i % 4])
    T, k = q['tail'][1], [1, 1.5, 2.2][f]; wv = b.tail * .6 + b.t
    for i in range(10 + f * 8): t = r.random(); g = r.random() * 6.28; p = T + V(np.cos(g) * k + wv * t, 1.5 + t * 5 * k, -t * 5.4 * k); b.limb([T + V(0, 0, 0), p, p + V(np.cos(g) * 1.6, 2.4 * k * .7, -2.4 * k * .6)], [1.6, 1.6 + k * .5, .3], ['snow', 'snowd', 'snowb'][i % 3])
    if f:
        for i in range(5): p = V(0, q['back'] + .2, (4 - i * 3) * q['L']) + o; b.limb([p, p + V((i % 2 - .5) * 2, 3 + f, -2.4 - f)], [1.6 + f * .3, .3], 'snow')
        for i in range(3 + f * 3): g = i * 1.9 + .4; b.ball(V(np.cos(g) * (11 + f * 2), q['back'] - 2 + ((i * 5.3 + b.t * 3) % 12), np.sin(g) * 9) + o, .75, 'flake')
# ---------- Quillet, iron porcupine ----------
def quillet_b(b, f):
    b.mat(body='#6a5a58', belly='#d8c0a4', patt='#4a3e44', nose='#2a2230', foot='#4a3e44'); q = quadruped(b, f, long=[.8, .9, .98][f], fat=[1.16, 1.2, 1.26][f], neck=[(.6, 4), (1, 5), (1.4, 6)][f], head=[1.02, .92, .86][f], leglen=[-2.4, -1.6, -1][f], legr=[2, 2.3, 2.6][f], snout=(2.5, 2.3, 5.6), foot='foot', claw=None, tail=(4, 1, 0)); h, H = q['h'], q['H']; b.eyes(h, H * .62, H * .3, H * .66, '#6ab0d8'); b.ball(q['snout'] + V(0, .7, H * .62), (1.4, 1.2, 1), 'nose'); ears(b, h, H, 'body', 'belly', 2.6, 1.8, .7, 0); return q
def quillet_f(b, f, q):  # a thousand quills of steel
    b.mat(q1='#8fa0b0', q2='#c8d6de', q3='#5a6a7c', tip='#ffffff', band='#c08a4a'); o = q['o']; r = R_(7); n = [46, 74, 116][f]; L_ = [6, 9.6, 14][f]; up = b.a.get('lunge', 0) * .5 + b.hurt * .6 + b.t * .1
    for i in range(n):
        t = (i + .5) / n; z = (6.4 - t * 15) * q['L']; g = ((i * .618) % 1 - .5) * 2.7; a = V(np.sin(g) * 5.4, q['back'] - 1.4 - (1 - np.cos(g)) * 4.4, z) + o; d = V(np.sin(g) * .85, np.cos(g) * (.72 + up * .3) + .1, -.75 + up * .5 - t * .25); d /= np.linalg.norm(d); l = L_ * (.6 + .5 * np.sin((t * .8 + .15) * 3.14)) * (.85 + r.random() * .3); e = a + d * l
        b.limb([a, a + d * l * .75, e], [.75 + f * .14, .6 + f * .12, .12], ['q1', 'q2', 'q3'][i % 3])
        if i % 4 == 0: b.ball(a + d * l * .55, .8 + f * .14, 'band')
# ---------- Duskmote, star dragon ----------
def duskmote_b(b, f):
    b.mat(body='#33426e', belly='#d8dcf0', patt='#202a50', claw='#eef0ff'); q = quadruped(b, f, long=[.88, 1.06, 1.18][f], fat=[.9, .84, .86][f], neck=[(4.6, 4), (8.6, 5.6), (12, 6.8)][f], head=[1.16, .92, .78][f], leglen=[.2, 2.4, 3.8][f], legr=[2.2, 2.2, 2.4][f], snout=(3.1, 2.5, 5), tail=[(14, 4, 1), (19, 5, 2), (25, 7, 2)][f], paint=both(belly('belly', -.5), lambda P, N: [('patt', N[..., 1] > .55)])); b.eyes(q['h'], q['H'] * .64, q['H'] * .28, q['H'] * .72, '#ffe27a', glowing=True); return q
def duskmote_f(b, f, q):  # an evening sky it carries around
    b.mat(sky='#c0587f', skyd='#372d6a', gold='#d4d6ea').glow('star', '#ffe27a', '#ffffff').glow('dust', '#c8a0ff', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; r = R_(12)
    def star(p, s): [b.limb([p, p + V(np.cos(g) * s, np.sin(g) * s, 0)], [s * .3, .15], 'star') for g in np.arange(5) * 1.2566 + 1.5708]; b.ball(p, s * .34, 'star')
    for x in (-1, 1): a = h + V(x * H * .55, H * .6, -1); b.limb([a, a + V(x * 1.6, 3 + f * 2, -1.6 - f), a + V(x * .6, 6 + f * 4, -2.4 - f)], [1.3 + f * .2, 1 + f * .2, .3], 'gold')
    star(h + V(0, H * .9 + 5 + f * 3.4 + b.t * .5, -1), 2.2 + f * 1.1); star(q['tip'] + V(0, 1.4, -.6), 2 + f * 1)
    if f:
        for x in (-1, 1): b.wing(3.8, q['back'] - .6, 3, [0, 14, 25][f], 'sky', 'gold', .34, x, 3 + (f > 1), notch=.86, tip='star')
    for i in range(8 + f * 14): t = r.random(); g = (r.random() - .5) * 2.6; b.ball(V(np.sin(g) * 5.6, q['back'] - .6 - (1 - np.cos(g)) * 4.4, (6 - t * 14) * q['L']) + o, .5 + r.random() * .3, 'star' if i % 3 else 'dust')
    if f == 2: [b.ball(V(np.cos(g) * 15, q['back'] + 3 + np.sin(g) * 3.4, np.sin(g) * 11) + o, .5 + .5 * (i % 3 == 0), 'dust' if i % 2 else 'star') for i, g in enumerate(np.linspace(0, 6.1, 26) + b.t * .2)]
# ---------- Glimjel, star jelly ----------
def glimjel_b(b, f):
    b.mat(bell='#a88ad8', belll='#e4ccff', rim='#f6b8dc', arm='#c8a0e8', inn='#6a4fae'); S = [1, 1.35, 1.75][f]; o = b.off; y = [9, 13, 17][f] + b.t * 1.2 + b.sw * .8; sq = 1 + b.t * .06; c = V(0, y + 3 * S, 0) + o + b.head * .5
    b.ball(c, V(6.6 * sq, 5.2 / sq, 6.6 * sq) * S, 'bell', paint=lambda P, N: [('belll', N[..., 1] > .55), ('inn', (np.sin(np.arctan2(N[..., 0], N[..., 2]) * 5) > .88) & (N[..., 1] < .7))]); b.ball(c - V(0, 2.6 * S, 0), V(6 * sq, 1.7, 6 * sq) * S, 'rim')
    for i in range(12): g = i / 12 * 6.283; b.ball(c + V(np.cos(g) * 6.3 * S * sq, -2.5 * S, np.sin(g) * 6.3 * S * sq), 1.15 * S, 'rim')
    for i in range(7): g = i / 7 * 6.283 + .4; wv = np.sin(i * 2 + b.t * 3 + b.sw * 2) * 1.6; a = c + V(np.cos(g) * 4.4 * S, -3 * S, np.sin(g) * 4.4 * S); L_ = min(y - .6 - .4 * S, (6 + (i % 3) * 2) * S); b.limb([a, a + V(wv, -L_ * .5, -1), a + V(-wv * .8, -L_, -2)], [1.1 * S, .9 * S, .3], 'arm')
    for i in range(3): g = i * 2.09; b.limb([c - V(0, 3 * S, 0), c + V(np.cos(g) * 1.4, -5.6 * S, np.sin(g) * 1.4 - 1), c + V(np.cos(g) * 2.2 + b.t, -7.6 * S, np.sin(g) * 2 - 2)], [1.7 * S, 1.5 * S, .5], 'belll')
    for x in (-1, 1): b.mark(c + V(x * 2.7, -.5, 5.9) * S, (x * .4, .05, 1), ['WK', 'KK', 'KK'] if not b.hurt else ['KKK'], {'K': '#241530', 'W': '#ffffff'}, 5)
    b.mark(c + V(0, -1.6, 6.3) * S, (0, -.1, 1), ['mm'] if not b.mouth else ['mm', 'mm'], {'m': '#6a2f5a'}, 5); return anchors(c, 5.4 * S, y - 4 * S, o, y + 7 * S, c + V(0, -6 * S, -5 * S), .6, jelly=1, S=S)
def glimjel_f(b, f, q):  # constellations that hang in the air around it
    b.mat(veil='#8a6ad0', veil2='#d8a8ec').glow('star', '#fff0a0', '#ffffff').glow('line', '#a8c8ff', '#e8f4ff'); h, H, o = q['h'], q['H'], q['o']; n = [4, 6, 8][f]; R0 = [9, 13, 18][f]; P = []
    for i in range(n): g = i / n * 6.283 + b.t * .25; P.append((V(0, q['back'] - 2, 0) if 'jelly' not in q else h + V(0, -1, 0)) + V(np.cos(g) * R0, np.sin(g * 2 + 1) * R0 * .3 + (i % 2) * 2.4, np.sin(g) * R0 * .72))
    for i in range(n): b.limb([P[i], P[(i + 1) % n]], [.32, .32], 'line'); b.ball(P[i], 1.15 + f * .25 + .3 * (i % 2), 'star')
    b.ball(h + V(0, H * .72, 0), 1.6 + f * .5, 'star'); [b.limb([h + V(0, H * .72, 0), h + V(np.cos(g) * (3 + f * 1.2), H * .72 + np.sin(g) * (3 + f * 1.2), 0)], [.7, .15], 'star') for g in np.arange(4) * 1.5708]
    if f or 'jelly' not in q:
        for i in range(4 + f * 2): g = 3.6 + i / (3 + f * 2) * 2.2; a = V(np.cos(g) * 4, (q['back'] if 'jelly' not in q else h[1] - H * .6), np.sin(g) * 5) + o; L_ = [6, 10, 15][f]; wv = np.sin(i + b.t * 3) * 2; b.limb([a, a + V(np.cos(g) * 3 + wv, -L_ * .3, np.sin(g) * L_ * .5), a + V(np.cos(g) * 4 - wv, -L_ * .15, np.sin(g) * L_)], [1.6 + f * .4, 1.7 + f * .4, .3], 'veil' if i % 2 else 'veil2', flat=(1, 1, .5))
# ---------- Cluckle, ember rooster ----------
def cluckle_b(b, f):
    b.mat(body='#c8502e', belly='#f6d8a0', patt='#8f2f2a', beak='#f0b03a', leg='#e0a040', wing='#a83c2a', wing2='#6a2a3a', ruffc='#f0a83c'); o = b.off; S = [1, 1.3, 1.62][f]; L_ = [4, 6, 8][f]
    for x in (-1, 1): s = b.sw * x; b.limb([V(x * 2.4 * S, L_ + 1.4, -.4) + o * .7, V(x * 2.7 * S, L_ * .5, -1 - s), V(x * 2.7 * S, 1, .8 + s * 3)], [1.7 * S, 1 * S, .9 * S], 'leg'); [b.limb([V(x * 2.7 * S, 1, .8 + s * 3), V(x * 2.7 * S + c * 2 * S, .6, (3.6 - abs(c)) * S + s * 3)], [.8 * S, .3], 'leg') for c in (-1, 0, 1)]
    c = V(0, L_ + 5 * S, -.6) + o; b.ball(c, V(5, 5, 6.4) * S, 'body', paint=lambda P, N: [('belly', N[..., 2] > .62), ('patt', N[..., 1] < -.5)]); h = c + V(0, 8.6 * S, 5.4 * S) + b.head; b.limb([c + V(0, 1.4, 3) * S, h], [4.2 * S, 2.7 * S], 'ruffc'); r = R_(2)
    for i in range(20): g = i * 2.4; p = c + V(np.cos(g) * 2.6, 6, 4 + np.sin(g) * 2.2) * S; b.limb([p, p + V(np.cos(g) * 2.2, -5.4 - r.random() * 1.6, np.sin(g) * 2) * S], [1.3 * S, .3], 'ruffc' if i % 3 else 'belly')
    b.ball(h, 3.5 * S, 'body'); op = b.mouth * 1.4; b.limb([h + V(0, -.2, 2.6) * S, h + V(0, -.9, 5.8) * S], [1.3 * S, .3], 'beak'); b.limb([h + V(0, -1.3 - op * .3, 2.4) * S, h + V(0, -1.8 - op, 4.6) * S], [.9 * S, .3], 'beak'); b.eyes(h, 2.7 * S, .7 * S, 1.9 * S, '#ffd23a')
    for x in (-1, 1): b.limb([h + V(x * .9, -2.4, 2.4) * S, h + V(x * 1, -4.8, 2.4 + b.t * .3) * S], [.9 * S, 1.1 * S], 'patt')
    up = b.flap * .9
    for x in (-1, 1):
        for i in range(6): t = i / 5; b.leaf(c + V(x * 4.6, 1.6 - t * 1.6, 1.6 - t * 2) * S, (x * (.25 + up), -.25 + up * 1.1 - t * .3, -.9), (8 - t * 1.6) * S, 1.8 * S, 'wing' if i % 2 else 'wing2')
    return anchors(h, 3.9 * S, L_ + 2, o, L_ + 9.6 * S, c + V(0, 2, -8) * S, .7, tail=[c + V(0, 1.4, -5) * S, c + V(0, 2, -6) * S, c + V(0, 2.4, -7) * S, c + V(0, 2, -8) * S], bird=1, S=S, c=c)
def cluckle_f(b, f, q):  # a comb that is the first light of the morning, and a tail of flame feathers
    b.mat(red='#e0483a', plume='#d8541f', plume2='#f0902a').glow('fire', '#f07a22', '#ffe27a').glow('core', '#ffd24a', '#fffdf0'); h, H = q['h'], q['H']; n = [3, 5, 7][f]
    for i in range(n): t = i / (n - 1); g = 1.15 + t * 1.5; p = h + V(0, np.sin(g) * H * .82, np.cos(g) * H * .82); b.flame(p, .9 + f * .28, [3.4, 5, 7][f] * (1 - abs(t - .4) * .6), (0, 0, -.7))
    T = q['tail'][1]; m = [4, 7, 11][f]; L_ = [8, 13, 20][f]
    for i in range(m):
        u = (i - (m - 1) / 2) / max(1, (m - 1) / 2); w = b.tail * .3 + b.t * .5; p = [T, T + V(u * L_ * .3, L_ * .62, -L_ * .3), T + V(u * L_ * .55 + w, L_ * (.92 - abs(u) * .1), -L_ * .72), T + V(u * L_ * .68 + w, L_ * (.56 - abs(u) * .1), -L_ * 1.02)]; b.limb(p, [1.5, 1.7 + f * .3, 1.6 + f * .3, .5], 'plume' if i % 2 else 'plume2', flat=(.8, 1, 1)); (f and i % 2 == 0) and b.flame(p[2], 1 + f * .3, 3 + f * 1.4, (0, 0, -.6))
    if f == 2: ctr = h + V(0, 1, -4); [b.limb([ctr + V(np.cos(g), np.sin(g), 0) * 9, ctr + V(np.cos(g), np.sin(g), 0) * (12.4 if i % 2 else 11)], [.8, .2], 'core') for i, g in enumerate(np.linspace(-.2, 3.34, 11))]
# ---------- Strawling, shade scarecrow ----------
def strawling_b(b, f):
    b.mat(straw='#d8ac52', strawl='#f4d888', cloth='#5a4470', cloth2='#8a5a6a', sack='#d8bc88', wood='#5f4438'); S = [1, 1.35, 1.75][f]; o = b.off; hop = abs(b.sw) * 1.8 + b.t * .4; o = o + V(0, hop, 0); r = R_(3); b.limb([V(0, .4 + hop * .7, 0), V(0, 7 * S, 0) + o], [.8 * S, 1 * S], 'wood')
    for i in range(16): g = i / 16 * 6.283; b.limb([V(np.cos(g) * 1.8, 9.6, np.sin(g) * 1.6) * S + o, V(np.cos(g) * 4.6, 3.4 + r.random() * 1.2, np.sin(g) * 4) * S + o * .7], [1.6 * S, 1.3 * S], 'cloth' if i % 4 else 'cloth2'); g += .2; b.limb([V(np.cos(g) * 4.2, 3.8, np.sin(g) * 3.7) * S + o * .7, V(np.cos(g) * 5.2, 1.8 + r.random(), np.sin(g) * 4.6) * S + o * .7], [.6, .2], 'strawl')
    b.ball(V(0, 11, 0) * S + o, V(3.6, 3.6, 3) * S, 'cloth')
    for x in (-1, 1):
        up = b.a.get('cast', 0) * .8 + b.a.get('lunge', 0) * .5; a = V(x * 2.6, 12.4, 0) * S + o; e = a + V(x * 5, -1.6 + up * 4, 1 + b.a.get('lunge', 0) * 4) * S; t = e + V(x * 3.4, -2.4 + up * 5, 1.6 + b.a.get('lunge', 0) * 4) * S; b.limb([a, e, t], [2 * S, 1.8 * S, 1.6 * S], 'cloth'); [b.limb([t, t + V(x * (1.4 + k * .3), -2 + k * 1.1 + up, 1) * S], [.7, .2], 'strawl') for k in range(-1, 3)]
    h = V(0, 17.4, .8) * S + o + b.head; b.ball(h, V(4.7, 4.4, 4.3) * S, 'sack'); b.ball(h - V(0, 4, .4) * S, V(3.6, 1.2, 3.2) * S, 'cloth2'); [b.limb([h - V(0, 3.8, 0) * S, h + V(np.cos(g) * 4.4, -6, np.sin(g) * 4) * S], [.7, .2], 'strawl') for g in np.arange(12) * .52]
    for x in (-1, 1): b.mark(h + V(x * 1.8, .5, 4) * S, (x * .35, .1, 1), ['Y.Y', '.Y.', 'Y.Y'] if b.hurt else ['.YY', 'YYY', 'YY.'], {'Y': '*#ffd766'}, 5)
    b.mark(h + V(0, -1.9, 4) * S, (0, -.1, 1), ['Y.Y.Y', '.Y.Y.'], {'Y': '*#ffb43c'} if b.mouth else {'Y': '#4a3038'}, 5); return anchors(h, 4.6 * S, 8 * S, o, 13.6 * S, V(0, 7, -4) * S + o, .5, crow=1, S=S)
def strawling_f(b, f, q):  # a hat full of crows, and a shadow with a longer reach than it should have
    b.mat(hat='#3a2c50', hatl='#5a4678', band='#c8583a', crow='#241c38', crowl='#4a3e6a', beak='#e8a83a').glow('dusk', '#a86ae0', '#f4dcff'); h, H, o = q['h'], q['H'], q['o']; k = H / 4.6; b.ball(h + V(0, H * .66, -.2), (H * 1.75, .9 * k, H * 1.6), 'hat'); b.limb([h + V(0, H * .7, -.4), h + V(.6, H * 1.5, -1.4), h + V(2.6 + b.t, H * (1.9 + f * .3), -3 - f)], [H * .92, H * .6, .6], 'hat', paint=lambda P, N: [('hatl', N[..., 0] < -.4)]); [b.ball(h + V(np.cos(g) * H * .93, H * .86, np.sin(g) * H * .9 - .3), .9 * k, 'band') for g in np.linspace(0, 6.1, 18)]
    def crow(p, s, fl): b.ball(p, V(1.5, 1.4, 2.1) * s, 'crow'); b.ball(p + V(0, 1.5, 1.7) * s, 1.1 * s, 'crow'); b.limb([p + V(0, 1.4, 2.6) * s, p + V(0, 1.1, 4) * s], [.5 * s, .1], 'beak'); [b.leaf(p + V(x * 1, .6, 0) * s, (x * .8, .5 * fl, -.6), 4.2 * s, 1.3 * s, 'crowl') for x in (-1, 1)]; b.leaf(p + V(0, 0, -1.4) * s, (0, .1, -1), 2.8 * s, 1 * s, 'crow')
    base = V(0, q['back'], 0) + o
    if f: crow(base + V(-7 - f * 2, 3 + f, -1), 1 + f * .2, .4 + b.t * .8)
    if f == 2: crow(base + V(9.4, 8.6, -2), 1.4, 1 - b.t * .8); crow(h + V(-1, H * 2.2, -1), 1.2, .5 + b.t)
    n = [4, 7, 10][f]; L_ = [6, 10, 15][f]
    for i in range(n): g = 3.5 + i / (n - 1) * 2.4; a = V(np.cos(g) * 2.6, q['back'] - 2, np.sin(g) * 2) + o; w = np.sin(i * 2 + b.t * 3) * 1.4; b.limb([a, a + V(np.cos(g) * L_ * .5 + w, -L_ * .1, np.sin(g) * L_ * .45), a + V(np.cos(g) * L_ * .85 - w, L_ * .16 * (i % 3), np.sin(g) * L_ * .8)], [1.8 + f * .4, 1.5 + f * .4, .2], 'hatl' if i % 2 else 'hat')
    for i in range(2 + f * 2): g = i * 2.1 + .5; b.ball(base + V(np.cos(g) * (9 + f * 2), -1 + np.sin(i + b.t * 3) * 2, np.sin(g) * 7), .8, 'dusk')
BEASTS = {'craglet': Kind(craglet_b, craglet_f, '#d8cdb8', '#77707f', 6), 'hisslet': Kind(hisslet_b, hisslet_f, '#5d8f3a', '#6d3a86', 5), 'rimelet': Kind(rimelet_b, rimelet_f, '#8fb6d4', '#5f86b4', 8), 'snowlet': Kind(snowlet_b, snowlet_f, '#a8b4c8', '#f4f9ff', 6), 'quillet': Kind(quillet_b, quillet_f, '#6a5a58', '#8fa0b0', 5), 'duskmote': Kind(duskmote_b, duskmote_f, '#33426e', '#c0587f', 7), 'glimjel': Kind(glimjel_b, glimjel_f, '#a88ad8', '#8a6ad0', 2), 'cluckle': Kind(cluckle_b, cluckle_f, '#c8502e', '#f0902a', 4), 'strawling': Kind(strawling_b, strawling_f, '#5a4470', '#3a2c50', 1)}
SIZE = {'craglet': [1.12, 1.34, 1.5], 'hisslet': [1.0, 1.2, 1.4], 'rimelet': [1.08, 1.28, 1.45], 'snowlet': [1.12, 1.34, 1.52], 'quillet': [1.12, 1.32, 1.5], 'duskmote': [1.04, 1.24, 1.36], 'glimjel': [1.12, 1.24, 1.36], 'cluckle': [1.12, 1.14, 1.16], 'strawling': [1.2, 1.24, 1.26]}
