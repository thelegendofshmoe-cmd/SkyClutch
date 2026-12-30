"""Creatures of the marsh and the harvest hills."""
from beast import *
R_ = lambda s: np.random.default_rng(s)
def ears(b, h, H, m, inner, L_, w, tilt=.5, back=-.3):
    for x in (-1, 1): a = h + V(x * H * .55, H * .72, -H * .1); t = a + V(x * L_ * tilt, L_ - b.hurt * L_ * .5, L_ * back); b.limb([a, (a + t) / 2, t], [w, w * .8, .3], m, flat=(1, 1, .6)); b.limb([a + V(0, .4, w * .5), (a + t) / 2 + V(0, 0, w * .55), a * .25 + t * .75], [w * .5, w * .42, .2], inner)
def ruff(b, c, r, n, L_, m, seed=2, down=1.0, w=1.5):
    r_ = R_(seed)
    for i in range(n): g = i * 2.4; q = r_.random(); b.limb([c + V(np.cos(g) * r * .6, 1.2, np.sin(g) * r * .6), c + V(np.cos(g) * (r + L_ * .4), -L_ * (.3 + q * .7) * down, np.sin(g) * (r + L_ * .4))], [w, .4], m)
# ---------- Stiltern, gale ----------
def stiltern_b(b, f):
    b.mat(fur='#cfe0da', furl='#fff8ea', patt='#5f8f96', leg='#c8864a', beak='#e8a04a', wing='#8fb8b8', wing2='#3f7480'); o = b.off; L_ = [9, 15, 22][f]; S = [1, 1.15, 1.35][f]
    for x in (-1, 1): s = b.sw * x; b.limb([V(x * 1.9, L_ + 1, 0) + o, V(x * 2, L_ * .52, -1.6 - s) + o * .5, V(x * 2, 1, 1 + s * 4)], [1.1, .95, .8], 'leg'); [b.limb([V(x * 2, 1, 1 + s * 4), V(x * 2 + c * 1.8, .7, 4 + s * 4 - abs(c))], [.75, .35], 'leg') for c in (-1, 0, 1)]
    c = V(0, L_ + 4.4 * S, -.6) + o; b.ball(c, V(4.4, 4.5, 6.6) * S, 'fur', paint=belly('furl', -.3)); b.limb([c + V(0, .6, -5) * S, c + V(0, 1.4 + b.tail, -10.5) * S], [2.8 * S, .7], 'patt')
    nk = [4, 8, 12][f]; h = c + V(0, 4 * S + nk, 5.4 * S) + b.head * 1.2; b.limb([c + V(0, 1.4, 4) * S, c + V(0, 2.4 * S + nk * .4, 7.4 * S), h - V(0, 2, .6), h], [3.1 * S, 2.1 * S, 1.8 * S, 2], 'fur', paint=belly('furl', -.5)); k = [1.15, 1, 1][f]; b.ball(h, V(3.5, 3.2, 3.7) * k, 'fur'); bl = [5, 9, 12][f]; op = b.mouth * 1.4
    b.limb([h + V(0, -.2, 2.6), h + V(0, -.6 + op * .5, 3 + bl)], [1.5, .4], 'beak'); b.limb([h + V(0, -1.1, 2.4), h + V(0, -1.4 - op, 2.4 + bl * .9)], [1.1, .35], 'beak'); b.eyes(h, 2.7 * k, .7, 1.9, '#e8963a')
    return anchors(h, 3.8 * k, L_ + 2, o, L_ + 8 * S, c + V(0, 1.4 + b.tail, -10.5) * S, .7, c=c, S=S, bird=1)
def stiltern_f(b, f, q):  # streamers that the wind never lets go of
    b.mat(wing='#8fb8b8', wing2='#3f7480', rib='#f0a48c', rib2='#f7f3dc').glow('air', '#a8e8e0', '#ffffff'); h, H = q['h'], q['H']; S = [1, 1.15, 1.35][f]; c = q['c'] if 'bird' in q else V(0, q['back'] - 3, -1) + q['o']; wv = b.t * 1.6
    for i, m in enumerate(['rib', 'rib2', 'rib'][:2 + (f > 0)]): L_ = [8, 13, 19][f] * (1 - i * .16); a = h + V((i - 1) * 1.2, H * .7, -1.4); b.limb([a, a + V((i - 1) * 2, 2.6 + wv, -L_ * .35), a + V((i - 1) * 3, .6 - wv, -L_ * .7), a + V((i - 1) * 3.6, 2.4 + wv, -L_)], [1.1, 1.2, 1, .3], m)
    for x in (-1, 1):
        up = b.flap * .5 + .12; s0 = c + V(x * 3.4, 1.6, 1.6) * S; n = 5 + f * 2; sp = [8.5, 12, 17][f]
        for i in range(n): t = i / (n - 1); d = V(x * (.42 + up * .6), .22 + up - t * .75, -.85 - t * .1); b.leaf(s0 + V(0, -t * 1.4, -t * 2.6) * S, d, sp * (1 - t * .3), 1.9 * S, 'wing' if i % 2 else 'wing2', .04)
        if f == 2: b.limb([s0 + V(x * 6, 2, -8), s0 + V(x * 12, 1 + wv * 2, -15), s0 + V(x * 13, -4, -20)], [1, 1.1, .3], 'rib')
    if f:
        R0 = [0, 8, 12][f]; ctr = c + V(0, -1, -1)
        for i in range(40): g = i / 40 * 5.2 + b.t * .5; b.ball(ctr + V(np.cos(g) * R0, np.sin(g * 2) * 1.2 - 2, np.sin(g) * R0 * .8), .55 + .3 * (i / 40), 'air')
# ---------- Bogcap, venom ----------
def bogcap_b(b, f):
    b.mat(body='#6f7a4a', belly='#ecdca0', patt='#4b3a5c', lid='#8f9a5a'); o = b.off; S = [1, 1.18, 1.4][f]; hop = max(0, b.sw) * 2.4; o = o + V(0, hop, 0)
    for x in (-1, 1): b.ball(V(x * 6.2, 4.6, -3) * S + o, V(3.4, 4, 4.8) * S, 'body', paint=spots('patt', .9, .45)); b.limb([V(x * 7.6, 2.4, -1) * S + o, V(x * 8.4, .9 + hop * .3, 4 + b.sw) * S], [1.9 * S, 1.3 * S], 'body'); b.limb([V(x * 5, 5.6, 4) * S + o, V(x * 6.6, 3, 6) * S + o * .6, V(x * 6.4, 1.1 + hop * .4, 7.6 + b.a.get('lunge', 0) * 2) * S], [2, 1.6, 1.3], 'body'); [b.ball(V(x * 6.4 + c * 1.7, .9 + hop * .4, 9 + b.a.get('lunge', 0) * 2) * S, .95 * S, 'lid') for c in (-1, 0, 1)]
    b.ball(V(0, 6.6, 0) * S + o, V(7.6, 5.8, 7.8) * S, 'body', paint=both(belly('belly', -.28), spots('patt', .7, .45, .2))); h = V(0, 8.6, 5) * S + o + b.head * .6; b.ball(h, V(7.2, 4.6, 5) * S, 'body', paint=belly('belly', -.15)); m = b.mouth
    if m: b.mat(gum='#a8385a'); b.ball(h + V(0, -1.6, 2.4) * S, V(5.6, 2.2, 3) * S, 'gum'); b.ball(h + V(0, -3.4, 1.4) * S, V(6.2, 1.7, 4) * S, 'belly')
    else: b.limb([h + V(-6, -.6, 2.6) * S, h + V(0, -1.6, 5) * S, h + V(6, -.6, 2.6) * S], [.5, .5, .5], 'patt')
    for x in (-1, 1): e = h + V(x * 4.2, 4.2, 1.4) * S; b.ball(e, 2.6 * S, 'lid'); b.eyes(e - V(x * 0, 0, 0), 0, .3, 2.2 * S, '#ffd23a', face=.4) if x > 0 and False else b.mark(e + V(x * .5, .2, 2.4 * S), (x * .4, .1, 1), ['yKy', 'yKy', 'yyy'] if not b.hurt else ['KKK'], {'y': '#ffd23a', 'K': '#1c1228'}, 4)
    b.ball(h + V(0, -4, 1) * S + V(0, b.t * -.4, 0), V(5, 2.4 + b.a.get('cast', 0) * 2.4, 4) * S, 'belly')
    return anchors(h + V(0, .4, -1), 5.4 * S, 6 * S, o, 11.4 * S + hop * 0, V(0, 6, -8) * S + o, .8, toad=1)
def bogcap_f(b, f, q):  # a garden of mushrooms that glows when it is about to be rude
    b.mat(stem='#efe2c8', cap='#8f3a7a', capl='#c86aa8', gill='#e8c9a8', moss='#7d8f3a').glow('spot', '#c8ea4c', '#fbffd8'); o = q['o']; r = R_(4); S = [1, 1.15, 1.35][f] * (1 if 'toad' in q else .95); base = q['back'] - 1.4
    L_ = [[(0, -1.5, 7, 4.2), (-3.4, 1, 4, 2.6), (3.2, -3, 3.6, 2.4)], [(0, -2, 10, 5.4), (-4.6, 0, 6, 3.4), (4.4, -1, 5, 3), (2, -5.6, 4, 2.6)], [(0, -2, 14, 7.2), (-6, .4, 9, 4.4), (5.6, -1, 7.6, 4), (3, -7, 5.6, 3.2), (-3.6, -6.6, 6, 3.4), (6.6, 3, 4, 2.4)]][f]
    for i, (x, z, hh, w) in enumerate(L_):
        z = z * q['L']; a = V(x, base - abs(x) * .28, z) + o; t = a + V(x * .12, hh, -.6 + b.t * .3); b.limb([a, (a + t) / 2 + V(.4, 0, 0), t], [w * .34, w * .27, w * .24], 'stem'); b.ball(t + V(0, -.2, 0), (w * .92, w * .22, w * .92), 'gill'); b.ball(t + V(0, w * .24, 0), (w, w * .62, w), 'cap', paint=lambda P, N: [('capl', N[..., 1] > .86)])
        for _ in range(3 + int(w)): g = r.random() * 6.28; d = V(np.cos(g) * .8, .35 + r.random() * .5, np.sin(g) * .8); d /= np.linalg.norm(d); b.ball(t + V(0, w * .24, 0) + d * V(w, w * .62, w) * .96, w * .13 + .2, 'spot')
    for _ in range(9 + f * 6): b.ball(V((r.random() - .5) * 9 * S, base - .2 - r.random() * 1.4, (r.random() - .6) * 11 * q['L']) + o, (1.3, .8, 1.3), 'moss')
# ---------- Frillkin, tide ----------
def frillkin_b(b, f):
    b.mat(body='#e8a0a8', belly='#fff0e0', patt='#c86a86', foot='#d8808f'); S = [1, 1.06, 1.12][f]; o = b.off; L_ = [1, 1.35, 1.7][f]; y = [5.4, 6.4, 7.6][f]
    for i, (x, z) in enumerate([(-4.4, 5 * L_), (4.4, 5 * L_), (-4.4, -5 * L_), (4.4, -5 * L_)]): b.leg(x, y - .6, z, i, 'body', 1.7 * S, 'foot', bend=.6, out=1.45, low=1.2)
    sw = b.sw * 1.6 + b.tail * .8; b.limb([V(0, y + 1, 7 * L_) + o, V(sw * .4, y + 1.2, 0) + o, V(-sw * .5, y + 1, -7 * L_) + o], [4.6 * S, 5 * S, 3.9 * S], 'body', paint=both(belly('belly', -.35), spots('patt', .8, .5, .3))); T = V(0, y + 1, -7 * L_) + o; tip = T + V(sw * 2.4, 1.4, -11 * L_); b.limb([T, T + V(sw, .4, -5 * L_), tip], [3.6 * S, 2.4 * S, .5], 'body', paint=belly('belly', -.5))
    h = V(0, y + 4 + f, 10.6 * L_ + 1) + o + b.head; b.limb([V(0, y + 1.4, 7 * L_) + o, h], [4.4 * S, 4.4 * S], 'body', paint=belly('belly', -.35)); H = [6.4, 6.2, 6.6][f]; b.ball(h, (H * 1.12, H * .82, H * .95), 'body', paint=belly('belly', -.2)); b.limb([h + V(-3.4, -1.7, H * .72), h + V(0, -2.4, H * .88), h + V(3.4, -1.7, H * .72)], [.45] * 3, 'patt') if not b.mouth else (b.mat(gum='#a8385a'), b.ball(h + V(0, -2.4, H * .55), (3, 1.8, 2.8), 'gum'))
    b.eyes(h, H * .82, .9, H * .5, '#3a2a5a'); return anchors(h, H, y, o, y + 5.6 * S, tip, L_ * 1.1, tail=[T, T, tip, tip], axo=1)
def frillkin_f(b, f, q):  # feathery gills like a coral crown
    b.mat(frond='#e0486a', frondl='#ff94a0', fin='#7fd0d8', finl='#c8f4f0').glow('pearl', '#bff4ff', '#ffffff'); h, H = q['h'], q['H']; n = [3, 3, 4][f]; L_ = [6.5, 10, 14][f]
    for x in (-1, 1):
        for i in range(n):
            g = 1.15 - i * .62; a = h + V(x * H * .92, H * .2 - i * .7, -H * .3); d = V(x * np.cos(g), np.sin(g) + b.flap * .12, -.32); t = a + d * L_ * (1 - i * .1) + V(0, b.t * .7, 0); b.limb([a, (a + t) / 2 + V(0, .8, 0), t], [1.3, .95, .4], 'frond')
            for k in np.linspace(.25, .95, 5 + f * 2): p = a + (t - a) * k; [b.limb([p, p + V(x * .4 * s, s * (2.6 + f * .8) * (1.1 - k * .6), -.7)], [.75, .3], 'frondl') for s in (-1, 1)]
            if f == 2: b.ball(t, 1.2, 'pearl')
    T0, T1 = q['tail'][0], q['tip']; hh = [3.4, 5.4, 7.6][f]
    for i in range(12):  # a clear fin along the back and tail
        t = i / 11; p = (V(0, q['back'] - .6, 2) + q['o']) * (1 - t) + T1 * t if 'axo' in q else V(0, q['back'] - .8, 6 - t * 14) + q['o']; b.limb([p, p + V(0, hh * np.sin((t * .8 + .15) * 3.14), -1.6)], [1.2, .5], 'fin' if i % 2 else 'finl')
# ---------- Wispkit, shade ----------
def wispkit_b(b, f):
    b.mat(body='#4a4a6e', belly='#c9c4dc', patt='#2b2a48', sock='#23223c', ear='#e8a8c8'); q = quadruped(b, f, long=[.82, .95, 1.02][f], fat=[.82, .78, .8][f], neck=[(5, 4), (7.4, 4.6), (9.6, 5.4)][f], head=[1.05, .84, .74][f], leglen=[.6, 2.8, 4.6][f], legr=[1.9, 1.9, 2.1][f], snout=(2.6, 2.2, 5.4), foot='sock', claw=None, tail=(7, 5, 0)); h, H = q['h'], q['H']; b.eyes(h, H * .62, H * .25, H * .7, '#8ff0ff', glowing=True); ears(b, h, H, 'body', 'ear', [7, 8.5, 10][f], 2.4, .32, -.1); ruff(b, h - V(0, H * .9, H * .7), 3.2, 14 + f * 6, 5 + f, 'belly', 3); return q
def wispkit_f(b, f, q):  # tails made of smoke, each with a small cold flame
    b.mat(smoke='#3a3560', smoke2='#6a62a0').glow('wisp', '#4fc3ff', '#f2ffff'); n = [1, 3, 5][f]; T = q['tail'][1] if not q.get('fused') else V(0, q['back'] - 2, -8 * q['L']) + q['o']; L_ = [13, 17, 23][f]
    for i in range(n):
        u = (i - (n - 1) / 2) / max(1, (n - 1) / 2); g = 1.0 - abs(u) * .35; wv = np.sin(i * 2 + b.t * 3) * 1.6; p = [T, T + V(u * L_ * .28, L_ * .2, -L_ * .32), T + V(u * L_ * .5 + wv, L_ * .58 * g, -L_ * .52), T + V(u * L_ * .46 - wv, L_ * .95 * g, -L_ * .42)]; b.limb(p, [1.6, 3 + f * .5, 2.7 + f * .4, .7], 'smoke', paint=lambda P, N: [('smoke2', N[..., 1] > .55)]); b.flame(p[-1] + V(0, .2, 0), 1.5 + f * .35, 4 + f * 1.4, (0, 0, 0), 'wisp', 'wisp')
    for i in range(f * 2): g = i / max(1, f * 2) * 6.28 + .6; p = V(np.cos(g) * (11 + f * 3), q['back'] + 1 + np.sin(i * 2 + b.t * 2) * 3, np.sin(g) * 9) + q['o']; b.ball(p, 1.3, 'wisp')
# ---------- Fizzlet, storm dragon ----------
def fizzlet_b(b, f):
    b.mat(body='#5b5580', belly='#f1e6cf', patt='#3b3560', claw='#ffe58a'); q = quadruped(b, f, long=[.88, 1.05, 1.14][f], fat=[.92, .9, .94][f], neck=[(5, 4), (8, 5.4), (11, 6.4)][f], head=[1.14, .92, .8][f], leglen=[.2, 2, 3.2][f], legr=[2.3, 2.4, 2.6][f], snout=(3.3, 2.7, 4.9), tail=[(14, 5.4, 0), (18, 6, 0), (22, 6.6, 0)][f], paint=stripes('patt', 1.05, .24)); b.eyes(q['h'], q['H'] * .64, q['H'] * .3, q['H'] * .7, '#7ff0ff', glowing=f > 0); return q
def zig(b, a, d, n, s, r0, m='bolt'):
    p = V(*a); d = V(*d); u = np.cross(d, V(0, 0, 1)); u = u / (np.linalg.norm(u) + 1e-6); L = [p]
    for i in range(n): p = p + d * s + u * s * (.6 if i % 2 else -.6); L.append(p)
    for i in range(len(L) - 1): b.limb([L[i], L[i + 1]], [r0 * (1 - i / n * .7), r0 * (1 - (i + 1) / n * .7)], m)
    return L[-1]
def fizzlet_f(b, f, q):  # forked horns, wings like torn sky, a tail that is still falling
    b.mat(skin='#7d6aa8', bone='#ffd545').glow('bolt', '#ffc82a', '#fffbe0'); h, H, o = q['h'], q['H'], q['o']
    for x in (-1, 1): e = zig(b, h + V(x * H * .5, H * .7, -1), V(x * .5, .8, -.35), 2 + f, [3, 3.6, 4.4][f], [1.3, 1.6, 1.9][f]); f and zig(b, h + V(x * H * .7, H * .9 + 2, -2), V(x * .9, .35, -.2), 2, 2.4 + f * .4, 1.1)
    zig(b, q['tip'], V(b.tail * .1, .55, -.8), 3 + f, [2.4, 3, 3.8][f], [1.5, 1.9, 2.3][f]); n = 5 + f * 2
    for i in range(n): t = i / (n - 1); p = V(0, q['back'] - .8 - abs(t - .4) * 1.6, 5 - t * 12) * V(1, 1, q['L']) + o; b.limb([p, p + V((i % 2 - .5) * 1.6, 2.4 + f * 1.2, -1.4)], [1.1 + f * .2, .25], 'bolt')
    if f: 
        for x in (-1, 1): b.wing(4, q['back'] - 1, 3, [0, 13, 23][f], 'skin', 'bone', .3, x, 3 + (f > 1), notch=.55, tip='bolt')
# ---------- Gourdling, grove boar ----------
def gourdling_b(b, f):
    b.mat(body='#7a5236', belly='#d8b488', patt='#5a3a28', hoof='#3a2a28', tusk='#f8ecd0', nose='#c8866a'); q = quadruped(b, f, long=[.8, .92, 1.02][f], fat=[1.12, 1.2, 1.3][f], neck=[(1, 4), (1.6, 5), (2.4, 6)][f], head=[1.12, 1.02, .98][f], leglen=[-2, -.8, .4][f], legr=[2.2, 2.6, 3][f], snout=(3.3, 3.1, 5), foot='hoof', claw=None, tail=(5, 2.4, 0), paint=stripes('patt', .9, .2)); h, H = q['h'], q['H']; b.eyes(h, H * .62, H * .35, H * .66, '#e8a23a'); s = q['snout']; b.ball(s + V(0, 0, 3.6 * H / 6.2), V(2.9, 2.6, 1) * H / 6.2, 'nose')
    for x in (-1, 1): b.limb([s + V(x * 2.6, -1.4, 1.6), s + V(x * (4.4 + f), -.4, 3), s + V(x * (4.8 + f), 2.2 + f * 1.6, 3.2)], [1, .9 + f * .2, .3], 'tusk')
    ears(b, h, H, 'body', 'nose', 4.4, 2, .7, -.2); return q
def gourdling_f(b, f, q):  # vines and pumpkins along the back
    b.mat(vine='#4f7a34', leaf='#6fa043', leafl='#a6c44c', gourd='#d9741f', gourdl='#f2a63a', stem='#5a6a2e').glow('seed', '#ffb43c', '#fff2b0'); o = q['o']; r = R_(8); L_ = q['L']
    G = [[(0, 0, 3.6)], [(0, 1, 4.6), (-3, -5, 3), (3.4, -4, 2.6)], [(0, 1.6, 6.4), (-4.6, -4, 4.2), (4.6, -5, 4), (0, -9, 3.2)]][f]; pts = [V(0, q['back'] - 1, 7 - i * 2.6) * V(1, 1, L_) + V(np.sin(i * 1.7) * 3, -abs(np.sin(i * 1.7)) * .8, 0) + o for i in range(7)]; b.limb(pts, [1] * 7, 'vine')
    for x, z, R0 in G:
        c = V(x, q['back'] - 1 + R0 * .55 - abs(x) * .2, z * L_) + o
        for i in range(8): g = i / 8 * 6.283; b.ball(c + V(np.cos(g) * R0 * .45, 0, np.sin(g) * R0 * .45), (R0 * .62, R0 * .78, R0 * .62), 'gourdl' if i % 2 else 'gourd')
        b.limb([c + V(0, R0 * .7, 0), c + V(.6, R0 * 1.15, -.4)], [R0 * .2, R0 * .14], 'stem')
        if f == 2 and R0 > 6: [b.mark(c + V(x2 * R0 * .55, .6, R0 * .8), (x2 * .5, 0, 1), ['ss', 'sss'], {'s': '*#ffd766'}, 9) for x2 in (-1, 1)]; [b.mark(c + V(R0 * .95, y2, z2 * R0 * .4), (1, 0, .3), ['ss', 'ss'], {'s': '*#ffd766'}, 9) for y2, z2 in ((1, .6), (1, -.4))]
    for p in pts: [b.leaf(p, (r.normal(), .8, r.normal()), 3.4 + f, 1.7 + f * .3, 'leaf' if r.random() < .6 else 'leafl') for _ in range(1 + f)]
    b.limb([q['h'] + V(0, q['H'] * .8, 0), q['h'] + V(0, q['H'] * .9 + 2 + f, 1.4), q['h'] + V(1.4, q['H'] * .9 + 3 + f, 2.6)], [.8, .6, .3], 'vine'); b.leaf(q['h'] + V(0, q['H'] * .9, 0), (-.6, .8, .2), 4 + f, 2, 'leafl')
# ---------- Tinnip, iron beetle ----------
def tinnip_b(b, f):
    b.mat(shell='#5f7285', shell2='#8fa3b3', leg='#3f4c5e', belly2='#c9a36a', eye='#1c1228'); o = b.off; S = [1, 1.2, 1.46][f]; y = 5.4 * S
    for x in (-1, 1):
        for i in range(3): st = b.sw * (1 if (i + (x > 0)) % 2 else -1) * 1.8; z = (4 - i * 4.4) * S; k = V(x * 9, 6.4, z / S - (i - 1) * 1.6) * S + V(0, 0, st * .5) + o * .7; b.limb([V(x * 4, 4.6, z / S) * S + o, k, V(x * 10.6 * S, .8 + max(0, st) * .6, z - (i - 1) * 3 * S + st)], [1.5 * S, 1.2 * S, .5], 'leg')
    b.ball(V(0, y + .6, -3 * S) + o, V(7, 5.6, 8.4) * S, 'shell', paint=both(belly('belly2', -.4), lambda P, N: [('shell2', np.abs(P[..., 0]) < .7)])); b.ball(V(0, y + .4, 5 * S) + o, V(5.8, 4.6, 4.4) * S, 'shell2', paint=belly('belly2', -.4)); h = V(0, y - .4, 9.6 * S) + o + b.head * .6; b.ball(h, V(4.2, 3.4, 3.4) * S, 'shell')
    for x in (-1, 1): b.mark(h + V(x * 3.2, .8, 2) * S, (x * .7, .2, .7), ['aK', 'KK', 'KK'] if not b.hurt else ['KK'], {'a': '#ffc25a', 'K': '#1c1228'}, 4); b.limb([h + V(x * 1.6, 2, 1.6) * S, h + V(x * 4, 5 + b.t, 5) * S, h + V(x * 7, 5.4, 7) * S], [.6, .5, .7], 'belly2')
    return anchors(h + V(0, .4, 0), 4 * S, y, o, y + 5.6 * S, V(0, y, -11 * S) + o, .9, bug=1, S=S)
def tinnip_f(b, f, q):  # riveted plates and a plough for a horn
    b.mat(steel='#aebcc6', steeld='#5a6878', edge='#eef4f6', brass='#d8a24a', wood='#7d5338'); h, H, o = q['h'], q['H'], q['o']; S = [1, 1.2, 1.46][f]; L_ = [7, 12, 18][f]
    a = h + V(0, H * .8, H * .3); m = a + V(0, L_ * .42, L_ * .42); t = a + V(0, L_ * .9, L_ * .55); b.limb([a, m, t], [1.7 * S, 1.5 * S, 1.1 * S], 'steeld')
    for x in (-1, 1): b.tri(t + V(0, 2.4, -1), m + V(x * .4, 0, 1.6), m + V(x * (3.4 + f * 1.4), 1.4, .6), 'steel', .1); b.tri(t + V(0, 2.4, -1), m + V(x * (3.4 + f * 1.4), 1.4, .6), t + V(x * (3.6 + f * 1.6), 3.4 + f, -.4), 'edge', .06)
    n = [2, 3, 4][f]; 
    for i in range(n):
        z = (3 - i * 4.2) * q['L'] * (S if 'bug' in q else 1); w = [6.4, 7.2, 6.6, 5][i] * (S if 'bug' in q else 1.05); yy = q['back'] - [1.2, .4, .7, 1.8][i]
        for g in np.linspace(-1.15, 1.15, 9): p = V(np.sin(g) * w, yy - (1 - np.cos(g)) * w * .85, z) + o; b.ball(p, (1.5 * S, 1.1 * S, 2.1 * S), 'steel' if i % 2 else 'steeld'); (abs(g) > .5 and int(g * 10) % 3 == 0) and b.ball(p + V(np.sin(g), np.cos(g), .6) * 1.1, .7, 'brass')
        if f: b.limb([V(0, yy + .4, z) + o, V(0, yy + 3 + f * 1.6, z - 2.4 - f) + o], [1.7 * S, .3], 'edge')
# ---------- Waxel, ember candle snail ----------
def waxel_b(b, f):
    b.mat(body='#d9a878', belly='#ffe9c4', patt='#b87a50'); o = b.off; S = [1, 1.2, 1.44][f]; rp = b.t * .6 + b.sw; b.limb([V(0, 2.2, -11) * S, V(0, 2.8 + rp * .2, -4) * S + o * .3, V(0, 3, 4) * S + o * .6, V(0, 2.6, 9) * S + o], [1.2, 3.6 * S, 3.9 * S, 3 * S], 'body', flat=(1.25, .8, 1), paint=belly('belly', -.2))
    h = V(0, 11 + f, 9) * S + o + b.head; b.limb([V(0, 3, 6.6) * S + o * .8, V(0, 7, 9.4) * S + o, h], [3.6 * S, 3 * S, 3.1 * S], 'body', paint=lambda P, N: [('belly', N[..., 2] > .45)]); b.ball(h, V(3.8, 3.5, 3.7) * S, 'body', paint=belly('belly', -.1))
    for x in (-1, 1): t = h + V(x * 3, 6 + b.t * .5 - b.hurt * 3, 1.8) * S; b.limb([h + V(x * 1.6, 2.4, 1) * S, t], [1.1, .95], 'body'); b.ball(t, 1.9 * S, 'belly'); b.mark(t + V(x * .3, .2, 1.8 * S), (x * .4, .1, 1), ['WK', 'KK', 'KK'] if x > 0 else ['KW', 'KK', 'KK'], {'K': '#241530', 'W': '#ffffff'}, 4)
    b.limb([h + V(-1.4, -1.4, 3.4) * S, h + V(0, -1.9, 3.7) * S, h + V(1.4, -1.4, 3.4) * S], [.4] * 3, 'patt') if not b.mouth else (b.mat(gum='#a8385a'), b.ball(h + V(0, -1.6, 2.6) * S, V(1.7, 1.4, 1.4) * S, 'gum')); return anchors(h - V(0, .4, 0), 3.9 * S, 4 * S, o * .5, 6.4 * S, V(0, 2.4, -11) * S, .6, snail=1)
def waxel_f(b, f, q):  # a shell of melted candles, all lit
    b.mat(wax='#f3e0b8', waxd='#d9b07a', waxr='#c8563a', wick='#4a2f2a').glow('fire', '#f07a22', '#ffe27a').glow('core', '#ffd24a', '#fffdf0'); o = q['o']; own = 'snail' in q; S = [1, 1.2, 1.44][f] * (1 if own else .82); c = V(0, q['back'] + 2.6 * S, -3.4 * S if own else -2) + o; r = R_(5)
    if own:
        for i in range(26): t = i / 25; g = t * 9.6 + .6; R0 = (1 - t) * 6.2 * S; b.ball(c + V(0, np.sin(g) * R0 * .55, np.cos(g) * R0 * .55), V(4.6 - t * 1.4, 3.6 - t * 1.8, 3.6 - t * 1.8) * S, 'waxr' if i % 5 == 4 else 'wax')
    n = [3, 5, 9][f]
    for i in range(n):
        g = i * 2.4; d = 0 if i == 0 else (2.6 + (i % 3) * 1.1) * S; p = c + V(np.cos(g) * d, 3.4 * S - d * .35, np.sin(g) * d * 1.1); hh = ([4, 5.6, 8][f] * (1.25 if i == 0 else .55 + r.random() * .5)) * (1 if own else .9); w = (1.7 if i == 0 else 1.25) * S; b.limb([p - V(0, 1.6, 0), p + V(0, hh, 0)], [w * 1.2, w], 'wax' if i % 3 else 'waxr'); b.ball(p + V(0, hh, 0), (w * 1.12, w * .5, w * 1.12), 'waxd'); b.flame(p + V(0, hh + w * .7, 0), w * .72, w * 3.1)
        for k in range(3): a = g + k * 2.1; b.limb([p + V(np.cos(a) * w, hh, np.sin(a) * w), p + V(np.cos(a) * w * 1.25, hh * (.2 + r.random() * .5), np.sin(a) * w * 1.25)], [.7, .85], 'wax')
# ---------- Hushowl, gale ----------
def hushowl_b(b, f):
    b.mat(fur='#8a6a4e', furl='#f3e3c4', patt='#5c4236', beak='#e0a03a', leg='#e0b060'); o = b.off; S = [1, 1.28, 1.6][f]; y = 8.6 * S
    for x in (-1, 1): s = b.sw * x; b.limb([V(x * 2.6, 4, 0) * S + o, V(x * 2.8 * S, 1.2 + max(0, s), 1 + s * 2.6)], [1.5 * S, 1.1 * S], 'fur'); [b.limb([V(x * 2.8 * S, 1 + max(0, s), 1.4 + s * 2.6), V(x * 2.8 * S + c * 1.7, .6 + max(0, s), 4 * S + s * 2.6)], [.8, .4], 'leg') for c in (-1, 0, 1)]
    b.ball(V(0, y, -.4) + o, V(6.2, 7.4, 5.6) * S, 'fur', paint=lambda P, N: [('furl', N[..., 2] > .42), ('patt', (N[..., 2] > .42) & (np.sin(P[..., 1] * 1.6) * np.cos(P[..., 0] * 1.5) > .62))]); b.limb([V(0, y - 3 * S, -4 * S) + o, V(b.tail * .4, 2.6 * S, -9 * S) + o * .6], [2.8 * S, 1.6 * S], 'patt', flat=(1.4, .6, 1))
    h = V(0, y + 9 * S, 1.2 * S) + o + b.head * .8; b.ball(h, V(6.6, 5.6, 5.6) * S, 'fur')
    for x in (-1, 1): b.ball(h + V(x * 2.7, -.3, 3.2) * S, V(3.2, 3.3, 2.2) * S, 'furl'); r = ['.yy.', 'yKWy', 'yKKy', '.yy.'] if x < 0 else ['.yy.', 'yWKy', 'yKKy', '.yy.']; b.mark(h + V(x * 2.7, .1, 5.2) * S, (x * .35, .05, 1), r if not b.hurt and not (b.t and f == 0 and False) else ['KKKK'], {'y': '#ffc93a', 'K': '#1c1228', 'W': '#ffffff'}, 5)
    b.limb([h + V(0, -.6, 5) * S, h + V(0, -2.6, 5.8) * S], [1 * S, .4], 'beak'); return anchors(h, 5.8 * S, y - 3 * S, o, y + 5 * S, V(0, 3 * S, -9 * S) + o, .55, c=V(0, y, 0) + o, S=S, owl=1)
def hushowl_f(b, f, q):  # brow plumes and wings with the wind drawn on them
    b.mat(wing='#6e5140', wingl='#c9a878', wingt='#3f8f9c', plume='#dff2ea').glow('air', '#9fe8e0', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; S = [1, 1.28, 1.6][f]; c = q['c'] if 'owl' in q else V(0, q['back'] - 2, 1) + o
    for x in (-1, 1):
        L_ = [6, 10, 15][f]; a = h + V(x * H * .4, H * .7, H * .3); b.limb([a, a + V(x * L_ * .5, L_ * .34 + b.t * .5, -L_ * .2), a + V(x * L_, L_ * .52, -L_ * .5)], [1.5 * S, 1.2 * S, .3], 'plume'); f and b.limb([a, a + V(x * L_ * .5, L_ * .05, -L_ * .3), a + V(x * L_ * .95, L_ * .12, -L_ * .7)], [1.2, 1, .3], 'wingt')
        op = clamp01(b.flap * .8 + (.25 if f else 0)); sp = [9, 14, 22][f]; s0 = c + V(x * 5.4, 4, -.6) * S; n = 6 + f * 2
        for i in range(n): t = i / (n - 1); g = -1.35 + op * 1.9 - t * .55; d = V(x * np.cos(g) * (.35 + op), np.sin(g), -.25 - t * .3); b.leaf(s0 + V(x * -.4 * t, -t * 3.6 * S, -t * 1.4), d, sp * (1 - t * .25), 2.1 * S, ['wing', 'wingl', 'wingt'][i % 3] if f else ['wing', 'wingl'][i % 2], .05)
    if f:
        for k in range(1 + f):
            for i in range(22): g = i / 22 * 2.6 + k * 2.1 + b.t * .4; R0 = (9 + f * 4) * 1.0; b.ball(c + V(np.cos(g) * R0, -3 + k * 5 + i * .16, np.sin(g) * R0 * .7), .35 + .5 * i / 22, 'air')
clamp01 = lambda v: max(0, min(1, v))
BEASTS = {'stiltern': Kind(stiltern_b, stiltern_f, '#8fb8b8', '#5f8f96', 4), 'bogcap': Kind(bogcap_b, bogcap_f, '#6f7a4a', '#8f3a7a', 6), 'frillkin': Kind(frillkin_b, frillkin_f, '#e8a0a8', '#c86a86', 6), 'wispkit': Kind(wispkit_b, wispkit_f, '#4a4a6e', '#2b2a48', 6), 'fizzlet': Kind(fizzlet_b, fizzlet_f, '#5b5580', '#ffc82a', 7), 'gourdling': Kind(gourdling_b, gourdling_f, '#7a5236', '#d9741f', 7), 'tinnip': Kind(tinnip_b, tinnip_f, '#5f7285', '#aebcc6', 4), 'waxel': Kind(waxel_b, waxel_f, '#d9a878', '#c8563a', 1), 'hushowl': Kind(hushowl_b, hushowl_f, '#8a6a4e', '#3f8f9c', 4)}
SIZE = {'stiltern': [1.0, 1.16, 1.3], 'bogcap': [1.1, 1.3, 1.5], 'frillkin': [1.1, 1.25, 1.42], 'wispkit': [1.12, 1.35, 1.55], 'fizzlet': [1.04, 1.24, 1.45], 'gourdling': [1.15, 1.4, 1.65], 'tinnip': [1.1, 1.3, 1.46], 'waxel': [1.1, 1.3, 1.45], 'hushowl': [1.05, 1.16, 1.24]}
