"""First creatures. SIZE is how many pixels one unit is, for each form."""
from beast import *
def coalkin_b(b, f):  # Ember. A stocky dragon with ram's horns and a mane of living fire
    b.mat(body='#b8432e', belly='#f3c583', patt='#6f2430', claw='#e8d3b8')
    q = quadruped(b, f, long=[.86, 1, 1.06][f], fat=[1, 1.08, 1.16][f], neck=[(4.5, 4), (6.5, 5), (8, 6)][f], head=[1.18, .98, .86][f], leglen=[0, 1.4, 2.4][f], legr=[2.6, 2.9, 3.2][f], jaw=[0, .5, .9][f], snout=(4.3, 3.2, 3.9), tail=[(13, 6, 0), (17, 7, 0), (19, 8, 0)][f], paint=stripes('patt', .8, .22))
    b.eyes(q['h'], q['H'] * .62, q['H'] * .3, q['H'] * .72, '#ffcf4a', glowing=f > 0); return q
def coalkin_f(b, f, q):
    b.mat(horn='#6b5550', wing='#d9652f', bone='#8f2a33').glow('fire', '#d94a1c', '#ffc23f').glow('core', '#ff9d2a', '#fff3b0'); h, H = q['h'], q['H']
    for x in (-1, 1): b.curl(h + V(x * H * .72, H * .62, -.6), H * [.42, .62, .82][f], [.62, .85, 1.0][f], 'horn', x, [1.9, 2.3, 2.6][f], 1.2)
    n = [5, 7, 9][f]
    for i in range(n):  # the mane runs from the brow down the neck and onto the back
        t = i / (n - 1); p = h + V(0, H * .8, -H * .2) * (1 - t) + (V(0, q['back'] - .6, [2, 0, -2][f]) + q['o'] - h * 0) * t if False else h * (1 - t) + V(0, H * .72, -H * .3) * (1 - t) + (V(0, q['back'] - 1, [1, -2, -5][f]) + q['o']) * t; s = np.sin((t * .8 + .2) * np.pi)
        b.flame(p, [2.6, 3, 3.3][f] * (.6 + s * .5), [6.5, 9, 12][f] * (.55 + s * .6), (0, 0, -3 - 2 * f))
        if f: [b.flame(p + V(x * 2.6, -1.4, 0), 2.3, [0, 6.5, 9][f] * (.5 + s * .6), (x * 2.5, 0, -2)) for x in (-1, 1)]
    b.flame(q['tip'], [2.3, 3, 3.6][f], [6, 8.5, 11][f], (0, 0, -1.5))
    if f == 2: [b.wing(4.6, q['back'] - 1, 3, 23, 'wing', 'bone', .25, x, 4) for x in (-1, 1)]
def brinelet_b(b, f):  # Tide. A finned runner with a sail on its back like a breaking wave
    b.mat(body='#1f8a8c', belly='#fbe3b6', patt='#0f5566', claw='#fbe3b6')
    q = quadruped(b, f, long=[.9, 1.08, 1.2][f], fat=[.96, .94, .98][f], neck=[(5, 4.5), (8, 6), (11, 7)][f], head=[1.16, .94, .82][f], leglen=[.3, 2, 3][f], legr=[2.4, 2.4, 2.7][f], snout=(3.5, 2.7, 5), tail=[(15, 6, 0), (20, 6.6, 0), (25, 7.4, 0)][f], tailcurl=1.2, paint=stripes('patt', .95, .24))
    b.eyes(q['h'], q['H'] * .66, q['H'] * .3, q['H'] * .68, '#ffd05a'); return q
def brinelet_f(b, f, q):
    b.mat(fin='#f08a6a', bone='#b9475a', horn='#fff0d6', wave='#2f7fc4', foam='#eafcff'); h, H = q['h'], q['H']
    for x in (-1, 1):  # cheek fins
        c = h + V(x * H * .82, 0, -H * .1); e = [5.5, 7.5, 9][f]
        for i, g in enumerate((.9, .25, -.45)): b.tri(c + V(0, 1.4 - i, 0), c + V(0, -.6 - i, 0), c + V(x * e * np.cos(g), e * np.sin(g), -e * .5), 'fin', .1 - i * .06); b.limb([c + V(0, .8 - i, 0), c + V(x * e * np.cos(g), e * np.sin(g), -e * .5)], [.7, .3], 'bone')
    n = 18; R0 = [8.5, 12.5, 17][f]; zc = [0, -1, -2][f]  # the wave: a tall sheet of water that curls forward with foam along the lip
    for i in range(n):
        t = i / (n - 1); z = zc - R0 * .95 + t * R0 * 1.75; H0 = R0 * np.sin((t * .8 + .14) * np.pi) ** .8; bend = R0 * .42 * t ** 1.5; r = [1.5, 1.8, 2.3][f]; by = q['back'] - 1.6 - abs(t - .5) * 2.4
        b.limb([V(0, by, z) + q['o'], V(0, by + H0 * .55, z - 1) + q['o'], V(0, by + H0 * .92, z + bend * .5) + q['o'], V(0, by + H0 * .88, z + bend + 1.5) + q['o']], [r * 1.25, r, r * .8, r * .62], 'wave'); b.ball(V(0, by + H0 * .93 + (i % 2) * .6, z + bend * .9 + b.t * .8) + q['o'], r * .78, 'foam'); b.ball(V(0, by + H0 * .74, z + bend + 1.9) + q['o'], r * .5, 'foam')
    T = q['tip']; e = [6, 8.5, 11][f]
    for g in (1.2, .5, -.2, -.9): b.tri(T + V(0, .8, .5), T + V(0, -.8, .5), T + V(b.tail, e * np.sin(g), -e * np.cos(g) * .8), 'fin', g * .06); b.limb([T, T + V(b.tail, e * np.sin(g), -e * np.cos(g) * .8)], [.7, .3], 'bone')
    if f: [b.spike(h + V(x * H * .5, H * .7, -H * .3), (x * .35, .7, -.75), [0, 6, 9][f], 1.4, 'horn', (0, 0, -1)) for x in (-1, 1)]
def mosskit_b(b, f):  # Grove. A calm, heavy dragon; the sprout on its back grows into a tree
    b.mat(body='#6b8a3a', belly='#f0e2ae', patt='#8aa83f', claw='#e8d9b0')
    q = quadruped(b, f, long=[.84, .98, 1.1][f], fat=[1.1, 1.2, 1.3][f], neck=[(3.6, 4), (5, 5.4), (6.5, 6.6)][f], head=[1.2, 1, .86][f], leglen=[-.6, .6, 1.8][f], legr=[2.9, 3.4, 3.9][f], snout=(4.4, 3.3, 3.8), tail=[(9, 6, 0), (13, 7.5, 0), (15, 9, 0)][f], paint=spots('patt', .62, .32, .15)); b.eyes(q['h'], q['H'] * .62, q['H'] * .3, q['H'] * .72, '#ffb52e'); return q
def mosskit_f(b, f, q):
    b.mat(horn='#a87a4c', bark='#6e4a34', leaf='#4f8a35', leaf2='#8fbf45', bloom='#f6a9c4'); h, H, o = q['h'], q['H'], q['o']
    for x in (-1, 1):  # antlers like twigs
        a = h + V(x * H * .5, H * .72, -1); e = [4.5, 8.5, 12.5][f]; p = a + V(x * e * .62, e * .72, -e * .25); b.limb([a, a + V(x * e * .5, e * .3, 0), p], [1.5, 1.2, .5], 'horn')
        if f: b.limb([a + V(x * e * .5, e * .3, 0), a + V(x * e * 1.05, e * .42, .6)], [1.1, .4], 'horn'); b.leaf(p, (x * .4, 1, 0), 4, 1.7, 'leaf2'); b.leaf(a + V(x * e * 1.05, e * .42, .6), (x, .4, 0), 3.6, 1.5, 'leaf')
        b.leaf(h + V(x * H * .86, .4, -1), (x, .1, -.5), [5, 6, 7][f], [2.1, 2.5, 2.8][f], 'leaf')
        if f == 2: b.limb([a + V(x * e * .3, e * .2, 0), a + V(x * e * .3, e * .85, 1)], [1.1, .4], 'horn')
    c = V(0, q['back'] - .8, [0, -1, -2][f]) + o
    if f == 0:
        b.limb([c, c + V(.4, 4.5, -.3)], [1.1, .8], 'leaf2')
        for x in (-1, 1): b.leaf(c + V(.4, 4, -.3), (x, .75, .1 + b.t * .2), 7.2, 2.8, 'leaf2'); b.leaf(c + V(.4, 4, -.3), (x * .5, .5, -1), 5, 2, 'leaf')
    else:
        T = [0, 7.5, 12][f]; b.limb([c - V(0, 1, 0), c + V(.8, T * .5, .4), c + V(-.4, T, -.4)], [[0, 2.2, 3.4][f], [0, 1.5, 2.3][f], 1.2], 'bark'); [b.limb([c + V(0, T * .55, 0), c + V(x * T * .5, T * .95, 0)], [1.2, .6], 'bark') for x in (-1, 1)]; r = np.random.default_rng(4); R0 = [0, 6.4, 10.5][f]; k = [0, 34, 74][f]
        for i in range(k): u = r.normal(size=3); u /= np.linalg.norm(u); u[1] = u[1] * .72 + .1; p = c + V(0, T + R0 * .55, 0) + u * R0 * (.8 + .2 * r.random()); b.ball(p + V(b.t * .4, 0, 0), R0 * .27, 'leaf' if u[1] < .25 + r.random() * .5 else 'leaf2'); (i % 7 == 0) and b.ball(p + u * R0 * .2, 1.05, 'bloom')
        for i in range(8): p = V((r.random() - .5) * 9, q['back'] - 1.2, (r.random() - .5) * 15) + o; b.leaf(p, (r.normal() * .5, 1, r.normal() * .5), 3 + r.random() * 2, 1, 'leaf2')
    b.leaf(q['tip'] - V(0, 0, 0), (b.tail * .3, .5, -1), [6, 8, 9][f], [2.6, 3.3, 3.8][f], 'leaf')
def cairnip_b(b, f):  # Stone. A hermit crab that lives in an old stone lantern
    b.mat(shell='#c4653e', shell2='#e8a066', pale='#f3d5a8')
    o = b.off; K = [1, 1.02, 1.04][f]; y = [6.5, 8, 10][f]; w = [6, 7.2, 8.6][f]
    for x in (-1, 1):  # walking legs
        for i in range(3):
            g = (i - .9) * .72; st = b.sw * (1 if (i + (x > 0)) % 2 else -1) * 1.8; a = V(x * w * .62, y - .6, 1.5 - i * 2.6) + o; kn = a + V(x * (4.6 + f), 2.6 + f, -g * 3 + st * .4); ft = V(a[0] + x * (6.6 + 1.6 * f), .8 + max(0, st) * .7, a[2] - g * 5.4 + st); b.limb([a, kn, ft], [1.9, 1.6, .6], 'shell')
        c = V(x * (w * .95), y + 1 + (b.a.get('lunge', 0) * 2), w * .62 + b.a.get('lunge', 0) * 3 - b.a.get('back', 0) * 1.5) + o; big = (1.35 if x > 0 else 1.0) * [1, 1.25, 1.6][f]; e = c + V(x * 3.2, 1.6, 4.4)  # claws, one larger than the other
        b.limb([V(x * w * .6, y, 3) + o, c + V(x * 2, .6, 1.4), e], [2, 1.9, 2.2], 'shell'); op = .5 + .7 * b.mouth
        b.ball(e + V(0, 0, 1.6 * big), V(2.7, 2.3, 3) * big, 'shell'); b.limb([e + V(0, 1.2, 3 * big), e + V(-x * .4, 1.7 + op, 6.4 * big)], [1.7 * big, .5], 'shell2'); b.limb([e + V(0, -1, 3 * big), e + V(-x * .4, -1 - op * .5, 6 * big)], [1.5 * big, .5], 'shell2')
    b.ball(V(0, y, 2.4) + o, (w * .86, 4.4 + f, 5.4 + f * .5), 'shell', paint=belly('pale', -.2)); hd = V(0, y + 1.2, 6.6 + f * .4) + o + b.head * .4
    for x in (-1, 1): t = hd + V(x * (2.6 + f * .4), 4.8 + f + b.t * -.4, 1); b.limb([hd + V(x * 1.8, 0, 0), t], [1.1, .95], 'shell2'); b.ball(t + V(0, .6, 0), 2.2 + f * .2, 'pale'); b.mark(t + V(0, .8, 2), (x * .15, .1, 1), ['KW', 'KK', 'KK'] if not b.hurt else ['KK'], {'K': '#241530', 'W': '#ffffff'}, 4)
    b.limb([hd + V(-1.4, -1.4, 2.4), hd + V(1.4, -1.4, 2.4)], [.8, .8], 'pale'); [b.limb([hd + V(x * 1.2, .4, 1.6), hd + V(x * 4.5, 3.6 + b.t, 6.5)], [.5, .3], 'shell2') for x in (-1, 1)]
    return anchors(hd + V(0, 1, 0), 5.4, y, o, y + 4.4, V(0, y + 1, -7) + o, .8, crab=1)
def cairnip_f(b, f, q):
    b.mat(stone='#8f8794', stone2='#6d6478', cap='#a79fa6', moss='#7d9a3c').glow('lite', '#ff9a2e', '#fff3b8'); o, y = q['o'], q['y']
    def block(c, r, h, m, n=6, tw=.26, top=1.0, cap=True):  # a cut stone with flat sides
        P = lambda q, yy: [c + V(np.cos(i / n * 6.283 + tw) * q, yy, np.sin(i / n * 6.283 + tw) * q) for i in range(n)]; A, D = P(r, 0), P(r * top, h)
        for i in range(n): j = (i + 1) % n; b.quad(A[i], A[j], D[j], D[i], m)
        if cap: [b.tri(D[0], D[i], D[i + 1], m, .05) for i in range(1, n - 1)]
    s = V(0, q['back'] - (1.8 if q.get('crab') else .6), -2.8) + o; u = [1, 1.28, 1.62][f] * (1 if q.get('crab') else .8)
    block(s - V(0, 1.4, 0), 6.6 * u, 2.6 * u, 'stone2', top=.92); block(s + V(0, 1.2 * u, 0), 4.3 * u, 2.2 * u, 'stone'); block(s + V(0, 3.2 * u, 0), 5.9 * u, 1.5 * u, 'cap'); L0 = s + V(0, 4.6 * u, 0); b.ball(L0 + V(0, 2.3 * u, 0), V(3.5, 2.6, 3.5) * u, 'lite')
    for i in range(6): g = i / 6 * 6.283 + .26; b.limb([L0 + V(np.cos(g), 0, np.sin(g)) * 4 * u, L0 + V(np.cos(g) * 4 * u, 4.4 * u, np.sin(g) * 4 * u)], [.85 * u, .85 * u], 'stone')
    R0 = L0 + V(0, 4.4 * u, 0); n = 6; e = [R0 + V(np.cos(i / n * 6.283 + .26) * 7.6 * u, (.9 if i % 1 == 0 else 0) * u, np.sin(i / n * 6.283 + .26) * 7.6 * u) for i in range(n)]; tp = R0 + V(0, 4.8 * u, 0)
    for i in range(n): j = (i + 1) % n; b.tri(e[i], e[j], tp, 'cap'); b.tri(e[i], e[j], R0 - V(0, .4, 0), 'stone2', -.2); b.limb([e[i], e[i] + V(np.cos(i / n * 6.283 + .26), 1.4, np.sin(i / n * 6.283 + .26)) * u], [.95 * u, .4], 'cap')
    b.ball(tp + V(0, .8 * u, 0), 1.6 * u, 'stone'); b.limb([tp + V(0, 1.6 * u, 0), tp + V(0, 3.6 * u, 0)], [1.1 * u, .3], 'cap'); r = np.random.default_rng(3)
    for i in range([5, 9, 16][f]): g = r.random() * 6.283; b.ball(R0 + V(np.cos(g) * 5 * u, 1.9 * u, np.sin(g) * 5 * u), (1.7 * u, .8 * u, 1.7 * u), 'moss')
    if f:  # little lanterns hang from the eaves
        for i in range(0, 6, 2 if f == 1 else 1): p = e[i] - V(0, 2.6 * u, 0); b.limb([e[i], p], [.35, .35], 'stone2'); b.ball(p, 1.5 * u, 'lite'); b.ball(p + V(0, 1.2 * u, 0), (1.5 * u, .5 * u, 1.5 * u), 'stone2')
def gloamoth_b(b, f):  # Shade. A soft moth; its wings stare back at you
    b.mat(fur='#5c5078', furl='#b9a8cc', leg='#33284a')
    o = b.off; hv = [13, 17, 23][f] + [0, 1.6][int(b.t)] + b.sw; c = V(0, hv, 0) + o; S_ = [1, 1.18, 1.42][f]; fl = b.flap
    b.ball(c, V(4.6, 4.8, 4.4) * S_, 'fur'); b.limb([c - V(0, 2, 1), c - V(0, 6, 3.4) * S_, c - V(0, 9.5, 4) * S_], [4 * S_, 3.3 * S_, 1.4], 'fur', paint=stripes('furl', 1.5, .3, 1, -2))
    r = np.random.default_rng(2)
    for i in range(26): g = r.random() * 6.283; b.limb([c + V(np.cos(g) * 3, 2.6, np.sin(g) * 3) * S_, c + V(np.cos(g) * 5.4, .6 + r.random() * 2, np.sin(g) * 5.4) * S_], [1.5 * S_, .5], 'furl')
    h = c + V(0, 6.2 * S_, 1.8) + b.head * .5; b.ball(h, V(4.9, 4.5, 4.5) * S_, 'fur'); b.ball(h + V(0, -1.4, 2.2) * S_, V(3, 2.2, 2.8) * S_, 'furl')
    for x in (-1, 1):
        e = ['KW', 'KK', 'KK', 'PP'] if x < 0 else ['WK', 'KK', 'KK', 'PP']; b.mark(h + V(x * 2.9, .6, 3.4) * S_, (x * .5, .1, 1), e if not b.hurt else ['KK', 'KK'], {'K': '#160e28', 'W': '#ffffff', 'P': '*#ff7ab8'}, 4)
    b.up = [0, 2, 8][f]
    for x in (-1, 1): b.limb([c + V(x * 2, -2, 2) * S_, c + V(x * 3.4, -5.4, 4.4) * S_, c + V(x * 2.4, -7.4, 5) * S_], [.8, .7, .4], 'leg')
    return anchors(h, 4.9 * S_, hv - 2, o, hv + 3 * S_, c - V(0, 9.5, 4) * S_, .5, c=c, S=S_, moth=1)
def gloamoth_f(b, f, q):
    b.mat(furl='#b9a8cc', wing='#4a3d72', wing2='#7a62a8', dark='#231a3c').glow('spark', '#ff9ad0', '#fff0fa').glow('ring', '#ffc05a', '#fff2c0'); h, fl = q['h'], b.flap; S_ = [1, 1.18, 1.42][f]; own = q.get('moth'); c = q['c'] if own else V(0, q['back'], 1) + q['o']
    for x in (-1, 1):
        a = h + V(x * 1.8, 3.6, .6) * S_; L_ = [8, 11, 15][f]; pts = [a, a + V(x * L_ * .35, L_ * .6, 1), a + V(x * L_ * .95, L_ * .82, 2.4)]; b.limb(pts, [.7, .6, .4], 'furl')
        for t in np.linspace(.25, .95, 5 + f): p = pts[0] * (1 - t) ** 2 + pts[1] * 2 * t * (1 - t) + pts[2] * t * t; b.limb([p, p + V(x * 1.2, -2.4 - f * .6, .4)], [.4, .25], 'furl')
        b.ball(pts[-1], 1.3 + f * .3, 'spark')
        for up in (1, 0):  # upper and lower wings, each with a staring ring
            sp = [15, 21, 30 if own else 25][f] * (1 if up else .72); an = (.42 if up else -.62) + fl * (.42 if up else .3); d = V(x * np.cos(an), np.sin(an), -.32); u = V(-x * np.sin(an), np.cos(an), 0); s0 = c + V(x * 2.6, 1.6 if up else -1.4, -1.4) * S_; nn = 9; rim = []
            for i in range(nn): t = i / (nn - 1); g = (t - .5) * (2.0 if up else 2.2); rr = sp * (1 - .20 * abs(g) ** 1.6 - (.05 if i % 2 else 0) + (.16 if i == (nn - 1 if up else 0) else 0)); rim.append(s0 + d * np.cos(g) * rr + u * np.sin(g) * rr * .82)
            for i in range(nn - 1): b.tri(s0, rim[i], rim[i + 1], 'wing', .04 * (i % 2)); b.tri(s0 + (rim[i] - s0) * .84 + V(0, 0, .3), rim[i] + V(0, 0, .3), rim[i + 1] + V(0, 0, .3), 'dark'); b.tri(s0 + (rim[i] - s0) * .84 + V(0, 0, .3), rim[i + 1] + V(0, 0, .3), s0 + (rim[i + 1] - s0) * .84 + V(0, 0, .3), 'dark')
            q = s0 + d * sp * .58 + V(0, 0, .5); n_ = V(x * .3, 0, 1); R_ = sp * (.20 if up else .17)
            for m, k, z in (('dark', 1.35, .1), ('ring', 1.05, .25), ('dark', .68, .4), ('spark', .26, .55)):
                P = [q + (d * np.cos(g) + u * np.sin(g)) * R_ * k + V(0, 0, z) for g in np.linspace(0, 6.283, 13)]; [b.tri(q + V(0, 0, z), P[i], P[i + 1], m) for i in range(12)]
            if f == 2 and not up and own: b.limb([rim[1], rim[1] + V(x * 2, -8, -1), rim[1] + V(x * 5, -13 + b.t, -1)], [1.8, 1.4, .5], 'wing2')
def flickhare_b(b, f):  # Storm. A hare with a thundercloud mane and ears like lightning rods
    b.mat(fur='#d9b36a', furl='#fff0cc', paw='#fff0cc')
    o = b.off; L_ = [0, 2.4, 4.6][f]; S_ = [1, 1.06, 1.16][f]; hop = max(0, b.sw) * 2.6 if b.w is not None else 0; o = o + V(0, hop, 0); y = 9.5 + L_
    for x in (-1, 1):  # long hind legs, light front legs
        z = -5 - b.sw * 3; hip = V(x * 4, y, -4.2) + o; kn = V(x * 5.2, y - 2.2 - L_ * .2, 1 - L_ * .5) + o * .8; ank = V(x * 5, 3 + hop * .7 + L_ * .3, z - .6); b.ball(hip, V(3.4, 4.6 + L_ * .3, 4.6) * S_, 'fur'); b.limb([hip, kn, ank], [3.2, 2.3, 1.5], 'fur'); b.limb([ank, V(x * 5, 1.5 + hop * .7, z + 5.4 + f)], [1.6, 1.8], 'paw')
        zz = 5 + b.sw * 2.6 * x + b.a.get('lunge', 0) * 4; b.limb([V(x * 2.8, y, 4.4) + o, V(x * 3, y * .5, 5.6) + o * .6, V(x * 3, 1.5 + hop * .5 + b.a.get('lunge', 0) * 5, zz + 1)], [2, 1.6, 1.5], 'fur'); b.ball(V(x * 3, 1.4 + hop * .5 + b.a.get('lunge', 0) * 5, zz + 1.8), (1.8, 1.4, 2.3), 'paw')
    b.ball(V(0, y + .6, -2.4) + o, V(5.2, 5.4, 6.6) * S_, 'fur', paint=belly('furl', -.3)); b.ball(V(0, y + 1, 3.2) + o, V(4.6, 5, 4.6) * S_, 'fur', paint=belly('furl', -.1))
    h = V(0, y + 8.6 + f * 1.2, 6 + f) + o + b.head; k = [1.14, 1, .95][f]; b.limb([V(0, y + 2, 4) + o, h], [3.6, 3.2], 'fur'); b.ball(h, V(4.9, 4.6, 5) * k, 'fur'); b.ball(h + V(0, -1.3, 3.2) * k, V(2.9, 2.2, 2.7) * k, 'furl'); b.mark(h + V(0, -.4, 5.8) * k, (0, .1, 1), ['nn', '.n'], {'n': '#8a3f4a'}, 3)
    if b.mouth: b.mat(gum='#8a2438'); b.ball(h + V(0, -2.7, 4) * k, (1.6, 1.3, 1.4), 'gum')
    b.eyes(h, 3.7 * k, .8 * k, 3.1 * k, '#5ad0ff', glowing=True); T = V(0, y + 2.4, -8.4 * S_) + o; b.ball(T, 2.8 + f * .5, 'furl'); ear = []
    for x in (-1, 1): a = h + V(x * 2, 3.6, -.6) * k; e = [10, 13.5, 18][f]; lay = b.hurt * .8 + b.a.get('lunge', 0) * .5; mid = a + V(x * e * .16, e * (.55 - lay * .3), -e * (.12 + lay * .4)); tip = a + V(x * e * .42, e * (1 - lay * .7), -e * (.28 + lay * .7)); b.limb([a, mid, tip], [1.7, 2.1 + f * .3, .8], 'fur', flat=(1, 1, .7)); b.limb([a + V(0, .6, 1), mid + V(0, 0, 1.3), tip + V(0, -1, .8)], [.8, 1.2, .4], 'furl'); ear.append((tip, x))
    return anchors(h, 4.9 * k, y, o, y + 6 * S_, T, .8, ears=ear)
def flickhare_f(b, f, q):
    b.mat(cloud='#6f6a92', cloud2='#a9a3c4').glow('bolt', '#ffd23a', '#fffdf0'); r = np.random.default_rng(6); o, y = q['o'], q['back'] - 6.5; h = q['h']; own = 'ears' in q
    for i in range([20, 34, 54][f]):  # the cloud
        g = r.random() * 6.283; w = r.random(); R_ = [5.6, 7.4, 9.6][f]; p = V(0, y + 3.4 + f * .6, 3.0) + o + V(np.cos(g) * R_ * (.75 + w * .3), (r.random() - .45) * R_ * .95, np.sin(g) * R_ * .72 - 1); b.ball(p + V(0, b.t * .4 * np.sin(i), 0), [2.4, 3, 3.7][f] * (.7 + w * .5), 'cloud2' if p[1] > y + 4.4 + o[1] + w * 2 else 'cloud')
    def zig(a, d, n, s, r0, m='bolt'):  # a jagged bolt
        p = V(*a); u = V(d[1], -d[0], 0); q = [p]
        for i in range(n): p = p + V(*d) * s + u * s * (.62 if i % 2 else -.62); q.append(p)
        for i in range(len(q) - 1): b.limb([q[i], q[i + 1]], [r0 * (1 - i / n * .75), r0 * (1 - (i + 1) / n * .75)], m)
    for tip, x in q.get('ears') or [(h + V(x * q['H'] * .6, q['H'] * .9, -1), x) for x in (-1, 1)]: zig(tip - V(0, .6, 0), V(x * .35, .9, 0), 2 + f, 1.9 + .3 * f, 1.15 + .2 * f)
    T = q['tip']
    if f: zig(T + V(0, 1.4, -1.4), V(0, .8, 0) + V(.3 * (b.t - .5), 0, 0), 3 + f, 2.8, 1.5); [zig(V(x * 5, y + 5, -1) + o, V(x * .75, .75, 0), 2 + f, 2.1, 1.1) for x in (-1, 1)]
SIZE = {'coalkin': [1.05, 1.28, 1.55], 'brinelet': [1.02, 1.2, 1.42], 'mosskit': [1.08, 1.3, 1.6], 'cairnip': [1.0, 1.24, 1.46], 'gloamoth': [1.0, 1.14, 1.24], 'flickhare': [1.08, 1.34, 1.64]}
BEASTS = {'coalkin': Kind(coalkin_b, coalkin_f, '#b8432e', '#6f2430', 7), 'brinelet': Kind(brinelet_b, brinelet_f, '#1f8a8c', '#0f5566', 7), 'mosskit': Kind(mosskit_b, mosskit_f, '#6b8a3a', '#8aa83f', 8), 'cairnip': Kind(cairnip_b, cairnip_f, '#8f8794', '#6d6478', 3), 'gloamoth': Kind(gloamoth_b, gloamoth_f, '#5c5078', '#231a3c', 2), 'flickhare': Kind(flickhare_b, flickhare_f, '#d9b36a', '#6f6a92', 5)}
