"""Four from the tall trees: a red panda, a sloth, a flying squirrel and a pangolin."""
from beast import *
from beasts2 import ears, ruff, R_
from beasts6 import SZ, loop
# ---------- Cindle, ember red panda ----------
def cindle_b(b, f):
    b.mat(body='#c4552a', belly='#4a2a2c', patt='#f4e4cc', leg='#3c2226', inn='#f8ecd8', nose='#2a1820', tail2='#f0a860'); S = SZ[f]; q = quadruped(b, f, long=[.72, .82, .94][f], fat=[1, 1.04, 1.1][f], neck=[(3.4, 3.6), (4.6, 4), (6, 4.6)][f], head=[1.12, 1.2, 1.36][f], leglen=[-3.4, -2.2, -.8][f], legr=[2.3, 2.5, 2.9][f], snout=(2.9, 2.2, 2.7), tail=(8, 3, 0), claw=None, foot='leg'); h, H, o = q['h'], q['H'], q['o']; fa, lo = [1, 1.04, 1.1][f], [.72, .82, .94][f]
    for i, (x, z) in enumerate([(-4.6, 7 * lo), (4.6, 7 * lo), (-4.6, -6.5 * lo), (4.6, -6.5 * lo)]): b.leg(x * fa, q['y'] - 3.2, z, i, 'leg', [2.45, 2.7, 3.1][f], 'leg')
    for x in (-1, 1): b.ball(h + V(x * H * .56, -H * .16, H * .44), (H * .42, H * .40, H * .40), 'patt'); b.ball(h + V(x * H * .42, H * .62, H * .44), (H * .24, H * .15, H * .2), 'patt'); e = h + V(x * H * .74, H * .82 - b.hurt * 2, -H * .1); b.ball(e, (H * .38, H * .40, H * .18), 'patt'); b.ball(e + V(0, -.2, H * .12), (H * .24, H * .26, H * .12), 'belly'); b.limb([h + V(x * H * .46, 0, H * .78), h + V(x * H * .7, -H * .5, H * .5)], [H * .11, H * .08], 'body')
    b.ball(h + V(0, -H * .22, H * .95), (H * .36, H * .28, H * .30), 'patt'); b.ball(h + V(0, -H * .06, H * 1.26), (H * .17, H * .12, H * .1), 'nose'); b.eyes(h, H * .46, H * .16, H * .78, '#f0a030')
    n = 7; t0 = V(0, q['y'] + 1.5, -9 * q['L']) + o * .7; T = [t0 + V(b.tail * .5 * i, [0, .8, 2.4, 4.8, 7.8, 11, 14.2, 17][i] * S * .72, -[0, 3.4, 6.2, 8.2, 9.2, 9, 7.8, 6][i] * S * .72) for i in range(n + 1)]
    for i in range(n): b.limb([T[i], T[i + 1]], [(2.4 + np.sin((i + .6) / n * 3) * 2.2) * S * .86, (2.4 + np.sin((i + 1.6) / n * 3) * 2.0) * S * .86], 'body' if i % 2 == 0 else 'tail2')
    q['tip'] = T[-1]; q['tail'] = [T[1], T[3], T[5], T[7]]; q['pan'] = 1; q['S'] = S; return q
def cindle_f(b, f, q):  # its own campfire, and something always on the boil
    b.mat(pot='#4a4c60', potl='#7c8098', soup='#f0b84a', stick='#8a5a3a', stone='#9a93a6', bun='#e8a858', clay='#e07a4a').glow('fire', '#ff8a2a', '#ffe08a').glow('core', '#ffe9a0', '#ffffff').glow('spk', '#ffb84a', '#fff0b0'); h, H, o = q['h'], q['H'], q['o']; own = 'pan' in q; S = q.get('S', 1.65)
    if own: b.flame(q['tip'], [1.5, 2.2, 3][f], [6, 9, 13][f]); b.ball(q['tip'], [1.8, 2.5, 3.4][f], 'fire')
    for x in (-1, 1): b.flame(h + V(x * H * .8, H * 1.12, -H * .1), .8 + f * .4, 2.6 + f * 1.8, (x * 1, 0, 0))
    c = V(0, q['back'] + [.6, 1, 1.4][f], -1.6 * q['L']) + o; R0 = [2.6, 4.6, 6.4][f]
    if f == 0: b.ball(c + V(0, .2, 0), (2.4, 1.3, 2.2), 'clay'); b.flame(c + V(0, .8, 0), 1.2, 4); return
    for i in range(7 + f * 2): g = i / (7 + f * 2) * 6.283; b.ball(c + V(np.cos(g) * R0, -abs(np.cos(g)) * 1.4, np.sin(g) * R0 * .9), 1.35 + f * .3, 'stone')
    for i in range(5): g = i / 5 * 6.283 + .4; b.limb([c + V(np.cos(g) * R0 * .85, .2, np.sin(g) * R0 * .7), c + V(0, 3.4 + f, 0)], [.9 + f * .2, .6], 'stick')
    for i in range(3 + f): g = i / (3 + f) * 6.283; b.flame(c + V(np.cos(g) * R0 * .4, .6, np.sin(g) * R0 * .4), 1.5 + f * .4, 5 + f * 1.6 + (i % 2) * 1.6)
    py = [0, 9.4, 13.2][f]; r = [0, 4, 6.4][f]; p = c + V(0, py + b.t * .4, 0)
    if f == 2: [b.limb([c + V(x * 7.6, -2, z * 3), c + V(x * 6.6, py + 9, 0)], [.9, .75], 'stick') for x in (-1, 1) for z in (-1, 1)]; b.limb([c + V(-8, py + 8.6, 0), c + V(8, py + 8.6, 0)], [.8, .8], 'stick'); b.limb([p + V(-r * .9, r * .5, 0), p + V(0, py * .0 + 8.2, 0), p + V(r * .9, r * .5, 0)], [.5, .6, .5], 'potl')
    b.ball(p, (r, r * .86, r * .92), 'pot'); loop(b, p + V(0, r * .52, 0), r * .92, r * .86, .7 + f * .2, 'potl', 0, 20); b.ball(p + V(0, r * .6, 0), (r * .8, r * .2, r * .74), 'soup')
    for i in range(3): b.ball(p + V(np.sin(i * 2.1) * r * .45, r * .78, np.cos(i * 2.1) * r * .4), (r * .26, r * .2, r * .26), 'bun')
    for i in range(4 + f * 5): g = i * 2.4; b.ball(c + V(np.cos(g) * (R0 + 2 + i % 3), 5 + (i * 3.7 + b.t * 3) % (12 + f * 9), np.sin(g) * R0), .5 + f * .14, 'spk')
# ---------- Dawdlet, grove sloth ----------
def dawdlet_b(b, f):
    b.mat(body='#a08a6a', belly='#e8d6b0', patt='#5c4636', moss='#6f9a48', claw='#e8dcc4', nose='#3a2620'); S = SZ[f]; o = b.off; H0 = [6.8, 10.4, 14.4][f]; W = [6, 7.4, 9.4][f]; wd = b.sw * .9; c = V(wd * .5, 2 + H0, 0) + o; fur = lambda P, N: [('belly', (N[..., 2] > .55) & (np.abs(N[..., 0]) < .6)), ('moss', (N[..., 2] < -.1) & (np.sin(P[..., 0] * 1.4) * np.sin(P[..., 1] * 1.2 + 1) > .1))]
    b.ball(c, (W, H0, W * .92), 'body', paint=fur); b.ball(c - V(0, H0 * .42, 0), (W * 1.14, H0 * .58, W * 1.06), 'body', paint=fur)
    for x in (-1, 1): s = b.sw * x; p = V(x * W * .74, 1.6 + max(0, s) * 1.6, 2.2 * S + s * 2) + o * .3; b.ball(p, V(2.6, 1.5, 3.2) * S, 'body'); [b.limb([p + V(k * 1.1, 0, 2.6) * S, p + V(k * 1.2, -.7, 4.8) * S], [.62 * S, .2], 'claw') for k in (-1, 0, 1)]
    h = c + V(-wd * .3, H0 * .92 + [2.6, 3, 3.6][f], 1.6 * S) + b.head * .6; H = 5.6 * S; b.ball(h, V(6, 5.2, 5.2) * S, 'body', paint=lambda P, N: [('moss', (N[..., 1] > .55) & (np.sin(P[..., 0] * 2) > -.2))]); b.ball(h + V(0, -.5, 1.9) * S, V(4.8, 3.9, 3.8) * S, 'belly')
    for x in (-1, 1): b.limb([h + V(x * 1.9, .5, 5.2) * S, h + V(x * 4.6, -1.2, 3.5) * S], [1.35 * S, .7 * S], 'patt')
    b.ball(h + V(0, -.7, 5.7) * S, V(1.3, .85, .7) * S, 'nose'); b.eyes(h, 2.3 * S, .5 * S, 5.3 * S, '#8ad05a', lid='#5c4636')
    if b.mouth: b.mat(gum='#8a2438'); b.ball(h + V(0, -2.6, 5) * S, V(1.6, 1.1, .7) * S, 'gum')
    else: b.limb([h + V(-1.8, -2.1, 5.2) * S, h + V(0, -2.8, 5.3) * S, h + V(1.8, -2.1, 5.2) * S], [.32 * S] * 3, 'patt')
    l, ca = b.a.get('lunge', 0), b.a.get('cast', 0); hd = {}
    for x in (-1, 1):  # very long arms
        a = c + V(x * W * .92, H0 * .5, 0); e = a + V(x * (2.6 - l * 1.4), -6.6 + l * 5 + ca * 13 + (b.flap * .5 if x > 0 else 0), 2.6 + l * 8) * S; m = (a + e) / 2 + V(x * 2.2, .6, .2) * S; b.limb([a, m, e], [2.4 * S, 2.1 * S, 1.8 * S], 'body', paint=lambda P, N: [('moss', (np.sin(P[..., 1] * 1.6 + 1) > .72))]); hd[x] = e
        d = V(0, ca * 2 - 1 + l, .8 + l) ; [b.limb([e + V(k * 1.1, -.2, 1) * S, e + (V(k * 1.2, 0, 1.4) + d * 2.4) * S, e + (V(k * 1.1, 0, .6) + d * 3.8) * S], [.7 * S, .5 * S, .15], 'claw') for k in (-1, 0, 1)]
    T = c + V(0, -H0 * .6, -W); return anchors(h, H, c[1] - o[1] - H0, o, c[1] - o[1] + H0 * .7, T, .7, tail=[T, T - V(0, 0, 1), T - V(0, 0, 2), T - V(0, 0, 3)], slo=hd, S=S, c=c, W=W, H0=H0)
def dawdlet_f(b, f, q):  # it sat still for so long that a garden moved in. By the end there is a swing
    b.mat(bark='#7a5638', barkd='#5a3e2c', lf='#5f9a3a', lf2='#8ac04a', lfd='#3f7436', pet='#f4a0c0', pet2='#ffe08a', rope='#d8c090', seat='#b06a3a', bird='#e8604a', nest='#a87a48').glow('lam', '#ffc45a', '#fff4c0'); h, H, o = q['h'], q['H'], q['o']; own = 'slo' in q; S = q.get('S', 1.65)
    def flower(p, r, m='pet'): [b.ball(p + V(np.cos(g) * r, np.sin(g) * r, .2), r * .62, m) for g in np.arange(5) * 1.2566]; b.ball(p + V(0, 0, .6), r * .6, 'pet2')
    flower(h + V(H * .72, H * .74, H * .3), .9 + f * .35)
    if f == 0: a = h + V(0, H * .8, 0); b.limb([a, a + V(0, 3, 0)], [.7, .4], 'bark'); [b.leaf(a + V(0, 2.8, 0), (x, .7, .2), 5, 1.7, 'lf2' if x > 0 else 'lf') for x in (-1, 1)]; return
    r = q['c'] + V(0, q['H0'] * .5, -q['W'] * .9) if own else V(0, q['back'] - 1, -3 * q['L']) + o; r_ = R_(4); tp = r + V(0, [0, 15, 22][f], -1); P = [r - V(0, 3, 0), r + V(-1.4, 6, -1), r + V(.8, [0, 11, 15][f], -1), tp]; b.limb(P, [2.4 + f * .7, 1.9 + f * .5, 1.6 + f * .4, 1], 'bark')
    B_ = [(-1, .62, 7), (1, .75, 8)] if f == 1 else [(-1, .5, 13), (1, .56, 14.5), (-1, .85, 9), (1, .9, 8)]; tips = [tp]
    for x, k, L_ in B_: s = P[1] + (tp - P[1]) * k; e = s + V(x * L_, L_ * .38, 1 + b.t * .3); b.limb([s, s + V(x * L_ * .5, L_ * .28, 0), e], [1.4, 1.1, .5], 'bark'); tips.append(e)
    for i, e in enumerate(tips):
        for j in range(5 + f * 4): g = r_.random() * 6.283; d = V(np.cos(g), r_.random() * 1.1 - .2, np.sin(g) * .8); rr = (2.6 + f * 1.1) * (1.2 if i == 0 else 1); b.ball(e + d * rr, (1.7 + r_.random() * 1.3) * (1 + f * .22), ['lf', 'lf2', 'lfd'][int(r_.random() * 3)])
        if i: flower(e + V(0, 1.4 + f, 2.6 + f), .8 + f * .3, 'pet')
    e = tips[1]; ly = e + V(-.4, -5.5 - f * 1.4, 1); b.limb([e, ly + V(0, 2, 0)], [.35, .35], 'rope'); b.ball(ly, (1.6 + f * .3, 2 + f * .4, 1.6 + f * .3), 'lam'); b.ball(ly + V(0, 2 + f * .4, 0), (1.5 + f * .3, .5, 1.5 + f * .3), 'barkd')
    if f == 2:
        e = tips[2] - V(2.4, .4, 0); w = b.tail * 1.6; sy = e + V(w, -11.5, 1 + w * .3)
        for x in (-1, 1): b.limb([e + V(x * 2.2, 0, 0), sy + V(x * 2.2, 0, 0)], [.38, .38], 'rope')
        b.ball(sy, (3.2, .7, 1.7), 'seat'); b.ball(sy + V(0, 2.2, 0), (1.5, 1.7, 1.4), 'bird'); b.ball(sy + V(0, 4.1, .3), 1.2, 'bird'); b.limb([sy + V(0, 4, 1.4), sy + V(0, 3.8, 2.5)], [.5, .15], 'pet2')
        n = tips[4] + V(-1, 3.6, 2); b.ball(n, (3, 1.4, 2.6), 'nest'); [b.ball(n + V(k * 1.3, 1.1, .3), .95, 'pet2') for k in (-1, 0, 1)]
# ---------- Skimlet, gale flying squirrel ----------
def skimlet_b(b, f):
    b.mat(body='#8f9cc0', belly='#fdf6ee', patt='#5f6a94', inn='#f4b8b8', nose='#e07a86', web='#c4cce4', paw='#f4c8b8'); S = SZ[f]; o = b.off; y = [13, 18, 25][f] + b.t * 1.2 - b.flap; W = [4.6, 5.6, 6.8][f]; L_ = [6.6, 8.4, 10.8][f]; c = V(0, y, -1) + o; b.up = getattr(b, 'up', 0)
    b.ball(c, (W, W * .86, L_), 'body', paint=lambda P, N: [('belly', N[..., 1] < -.2)]); h = c + V(0, 2.4 * S, L_ * .92) + b.head * .6; H = 5 * S; b.ball(h, V(5.2, 4.7, 4.9) * S, 'body', paint=lambda P, N: [('belly', (N[..., 1] < -.2) & (N[..., 2] > 0)), ('patt', (np.abs(N[..., 0]) < .2) & (N[..., 1] > .3))]); ears(b, h, H, 'body', 'inn', 4.4 * S, 1.6 * S, .45)
    for x in (-1, 1): b.ball(h + V(x * 1.5, -1.5, 3.6) * S, V(1.9, 1.5, 1.5) * S, 'belly')
    b.ball(h + V(0, -.5, 4.9) * S, V(.9, .65, .6) * S, 'nose'); b.eyes(h, 2.7 * S, .8 * S, 3.9 * S, '#4ac0d0', big=1 if f == 0 else 0)
    if b.mouth: b.mat(gum='#8a2438'); b.ball(h + V(0, -2.4, 4) * S, V(1.2, 1, .8) * S, 'gum')
    sp = [10, 14.5, 20][f]; g = b.flap * .5 + .12; tipw = {}
    for x in (-1, 1):  # the skin it glides on
        a0, a1 = c + V(x * W * .6, .6, L_ * .62), c + V(x * W * .6, .2, -L_ * .7); ha, hb = a0 + V(x * sp * .92, sp * g + 1, 1.6 * S), a1 + V(x * sp * .72, sp * g * .8, -3 * S); mid = (ha + hb) / 2 + V(-x * sp * .16, -.4, 0); m2 = c + V(x * sp * .5, sp * g * .5 + .3, 0)
        for p, r, u, k in ((a0, ha, 'web', .05), (ha, mid, 'web', .02), (mid, hb, 'web', -.02), (hb, a1, 'web', -.05), (a1, a0, 'web', 0)): b.tri(m2, p, r, u, k); b.tri(m2, r, p, u, k)
        b.limb([a0, (a0 + ha) / 2 + V(0, .6, 0), ha], [1.7 * S, 1.2 * S, .95 * S], 'body'); b.limb([a1, (a1 + hb) / 2, hb], [1.8 * S, 1.3 * S, .95 * S], 'body'); b.limb([ha, mid, hb], [.55 * S] * 3, 'patt'); b.ball(ha, 1.25 * S, 'paw'); b.ball(hb, 1.3 * S, 'paw'); tipw[x] = ha
    t0 = c + V(0, .4, -L_ * .9); T = [t0, t0 + V(b.tail, 1.5, -4) * S, t0 + V(b.tail * 2, 4.4, -7.6) * S, t0 + V(b.tail * 3, 8.4, -9.6) * S]; b.limb(T, [1.8 * S, 3 * S, 3.4 * S, 1.4 * S], 'body', flat=(1.25, .8, 1), paint=lambda P, N: [('patt', np.abs(N[..., 0]) < .22)])
    return anchors(h, H, y - W, o, y + W * .8, T[-1], .7, tail=T, skim=tipw, S=S, c=c, W=W, SL=L_)
def skimlet_f(b, f, q):  # maple seeds: the kind that spin all the way down. It has learned to make them spin up
    b.mat(seed='#c8743a', seedd='#9a4f2c', sw='#f0c070', swd='#d89a4a', vein='#a8622f', scf='#e05a4a', gog='#5a4a48').glow('lens', '#8af0ff', '#ffffff').glow('air', '#d8fbff', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; own = 'skim' in q; S = q.get('S', 1.65)
    def samara(a, d, L_, w, u):  # a: the seed; d: which way the wing goes
        d = V(*d); d = d / np.linalg.norm(d); u = V(*u) - d * np.dot(u, d); u = u / np.linalg.norm(u); b.ball(a, (w * .62, w * .5, w * .55), 'seed'); P = [a, a + d * L_ * .3 + u * w * .75, a + d * L_ * .7 + u * w * 1.15, a + d * L_ + u * w * .55, a + d * L_ * .92 - u * w * .28, a + d * L_ * .45 - u * w * .22]
        for i in range(1, 5): b.tri(P[0], P[i], P[i + 1], 'sw' if i % 2 else 'swd', .05); b.tri(P[0], P[i + 1], P[i], 'sw' if i % 2 else 'swd', .05)
        b.limb([a, a + d * L_ * .5 - u * w * .22, P[4], P[3]], [w * .2, w * .15, w * .1, .2], 'seedd'); [b.limb([a + d * L_ * k, a + d * L_ * (k + .18) + u * w * .8], [w * .08, .12], 'vein') for k in (.25, .45, .65)]
    if f or not own: loop(b, h + V(0, -H * .78, -H * .5), H * .72, H * .62, 1 + f * .35, 'scf', .1, 18); a = h + V(0, -H * .5, -H * 1.0); b.limb([a, a + V(2 + b.tail * 2, 1.6 + b.t, -5) * (1 + f * .3), a + V(1 + b.tail * 4, -.6 + b.t * 2, -10) * (1 + f * .3)], [1.3 + f * .3, 1.2 + f * .3, .5], 'scf', flat=(1, .6, 1))
    if f:  # goggles
        for x in (-1, 1): g = h + V(x * H * .42, H * .84, H * .42); b.ball(g, (H * .3, H * .27, H * .2), 'gog'); b.ball(g + V(0, .3, H * .13), (H * .2, H * .18, H * .12), 'lens'); b.limb([g, h + V(x * H * 1.0, H * .4, -H * .2)], [.6, .6], 'gog')
    n, L_, w = [(1, 9, 3), (2, 13, 4), (4, 17.5, 5.2)][f]; hub = h + V(0, H * [1.0, 1.5, 1.7][f], -H * .1) if own else V(0, q['back'] + 5, -2 * q['L']) + o; b.limb([hub - V(0, H * .8, 0), hub], [.6 + f * .15, .5 + f * .1], 'seedd'); sp = b.t * .7 + b.flap * .5
    if f == 0: samara(hub, (.75, .9, 0), L_, w, (0, 1, .4))
    else:
        for i in range(n): g = i / n * 6.283 + sp + .3; samara(hub, (np.cos(g), .2, np.sin(g) * .9), L_, w, (0, .8, .5)); b.ball(hub, 1.4 + f * .5, 'seed')
        loop(b, hub + V(0, -.6, 0), L_ * 1.06, L_ * .95, .28 + f * .06, 'air', .06, 30, 0, .4 + sp, 2.6 + sp); loop(b, hub + V(0, -.6, 0), L_ * 1.06, L_ * .95, .28 + f * .06, 'air', .06, 30, 0, 3.6 + sp, 5.8 + sp)
    if f == 2 and own: [samara(q['skim'][x] + V(0, 1, 0), (x, .5 + b.flap * .4, -.3), 13, 4.2, (0, 1, -.3)) for x in (-1, 1)]
    for i in range(2 + f * 3): g = i * 2.4 + b.t; samara(V(np.cos(g) * (11 + f * 5), 4 + (i * 5 + b.t * 2) % (16 + f * 10), np.sin(g) * 9) + o, (np.cos(g * 2), .5, 0), 3 + f * .6, 1.2 + f * .2, (0, 1, .3))
# ---------- Rollick, stone pangolin ----------
def rollick_b(b, f):
    b.mat(body='#a8988c', belly='#f0dcc0', patt='#7a6c74', claw='#efe4d0', nose='#3a2a30'); S = SZ[f]; q = quadruped(b, f, long=[.76, .9, 1.06][f], fat=[1.0, 1.1, 1.24][f], neck=[(1.6, 5), (2, 5.4), (3, 6)][f], head=[.84, .94, 1.08][f], leglen=[-4, -2.6, -.8][f], legr=[2.4, 2.8, 3.4][f], snout=(2.5, 2.1, 5.4), tail=([12, 17, 23][f], [6, 7.2, 8.6][f], 0), tailcurl=.55); h, H, o = q['h'], q['H'], q['o']; b.eyes(h, H * .66, H * .3, H * .6, '#f0a848'); b.ball(h + V(0, -H * .1, H * 1.45), (1.2 * S, .9 * S, .8 * S), 'nose')
    for x in (-1, 1): b.ball(h + V(x * H * .92, H * .1, -H * .3), (H * .16, H * .3, H * .24), 'belly')
    q['roll'] = 1; q['S'] = S; return q
def rollick_f(b, f, q):  # every scale is a cobble, laid by somebody careful. By the end there is a castle to go with the road
    b.mat(st='#b8b4c4', st2='#94a0b0', st3='#a8a094', std='#6a6a80', ms='#7aa850', flag='#e0563f', pole='#8a5a3a', door='#6a4030').glow('win', '#ffcf6a', '#fff6cc'); h, H, o = q['h'], q['H'], q['o']; own = 'roll' in q; S = q.get('S', 1.65); r_ = R_(7); by, L_ = q['back'], q['L']; W = [6.2, 7.6, 9.2][f] if own else 8
    def cob(p, d, w, l, m):  # one stone scale
        d = V(*d); d = d / np.linalg.norm(d); b.limb([p, p + d * l * .6, p + d * l], [w, w * .92, w * .5], m, flat=(1, .62, 1)); b.limb([p + d * l * .72, p + d * l], [w * .84, w * .44], 'std' if m != 'std' else 'st')
    N, w = [5, 6, 7][f], [1.9, 2.4, 2.9][f]; y0 = by - W * .9
    for j in range(N):
        z = (7 - j * 16.5 / (N - 1)) * L_ + 1; arc = 1 - .18 * abs(j - N * .45) / N * 2
        for i in range(-3, 4): g = i * .42 + (.21 if j % 2 else 0); p = V(np.sin(g) * W * 1.02 * arc, y0 + np.cos(g) * W * .98 * arc, z) + o; cob(p, (np.sin(g) * .55, np.cos(g) * .5, -1), w, w * 2, ['st', 'st2', 'st3'][int(r_.random() * 3)] if r_.random() > .14 else 'ms')
    if own:
        for k in range(1, 4):  # down the tail
            p = q['tail'][k - 1] * .5 + q['tail'][k] * .5; [cob(p + V(x * 1.7 * S * (1.1 - k * .2), 1.6 * S * (1.1 - k * .2), 0), (x * .3, .4, -1), w * (1.05 - k * .16), w * 1.7, ['st', 'st2', 'st3'][(k + int(x)) % 3]) for x in (-1, 0, 1)]
        for i in (-1, 0, 1): cob(h + V(i * H * .5, H * .78 - abs(i) * 1, H * .1), (i * .2, .3, -1), w * .8, w * 1.4, ['st2', 'st', 'st3'][i + 1])
    if f == 0: return
    top = V(0, by + [0, 1.6, 2][f], -1.4 * L_) + o; R0, hh = [0, 3.6, 5][f], [0, 6.5, 11][f]; br = lambda P, N: [('std', (np.sin(P[..., 1] * 2.2) > .9) | ((np.sin(np.arctan2(N[..., 0], N[..., 2]) * 6 + np.floor(P[..., 1] / 2.86) * 1.57) > .96)))]
    def tower(c, r, t, roof=0):
        b.limb([c, c + V(0, t, 0)], [r, r * .92], 'st', paint=br, flat=(1, .3, 1)); [b.ball(c + V(np.cos(g) * r * .98, t + r * .3, np.sin(g) * r * .98), (r * .28, r * .34, r * .28), 'st2') for g in np.arange(7) / 7 * 6.283]; b.ball(c + V(0, t * .62, r * .92), (r * .24, r * .34, .7), 'win'); [b.ball(c + V(x * r * .93, t * .62, r * .1), (.7, r * .32, r * .24), 'win') for x in (-1, 1)]
    if f == 1: tower(top, R0, hh)
    else: tower(top + V(0, 0, -1), R0, hh); [tower(top + V(x * 6.6, -2.2, 3.4), 3, 7.5) for x in (-1, 1)]; b.ball(top + V(0, 2.2, R0 - .6), (1.7, 2.5, .8), 'door')
    p = top + V(0, hh + 1, -1 if f == 2 else 0); e = p + V(0, 5 + f * 2.4, 0); b.limb([p, e], [.45, .35], 'pole'); fl = 3 + f * 2; b.quad(e, e - V(0, fl * .62, 0), e + V(-.6 + b.tail, -fl * .5, -fl * 1.3), e + V(b.tail, .3, -fl * 1.2), 'flag'); b.quad(e + V(0, 0, .02), e + V(b.tail * 1 + fl * .5, .3, -fl * .9), e + V(-.6 + b.tail + fl * .5, -fl * .5, -fl * 1), e - V(0, fl * .62, 0), 'flag')
BEASTS = {'cindle': Kind(cindle_b, cindle_f, '#c4552a', '#f4e4cc', 4), 'dawdlet': Kind(dawdlet_b, dawdlet_f, '#a08a6a', '#6f9a48', 5), 'skimlet': Kind(skimlet_b, skimlet_f, '#8f9cc0', '#5f6a94', 2), 'rollick': Kind(rollick_b, rollick_f, '#a8988c', '#b8b4c4', 5)}
SIZE = {'cindle': [1.06, 1.16, 1.26], 'dawdlet': [1.1, 1.18, 1.26], 'skimlet': [1.12, 1.2, 1.26], 'rollick': [1.12, 1.2, 1.28]}
