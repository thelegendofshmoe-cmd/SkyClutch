"""Three more, so that every type has three families: a kite, a penguin and a cat."""
from beast import *
from beasts2 import ears, ruff, zig, R_
SZ = [1, 1.3, 1.65]
# ---------- Kitelet, storm ray ----------
U_, N_ = V(0, .9, -.436), V(0, .436, .9)  # up along the sail, and out of the front of it
def kitelet_b(b, f):
    b.mat(body='#46548f', belly='#f2ecd6', patt='#2f3a6c', fin='#5f70b8'); S = SZ[f]; o = b.off; y = [19, 27, 37][f] + b.t * 1.6 - b.flap * 1.6; c = V(0, y, 0) + o + b.head * .4
    b.ball(c, V(6, 6.6, 4) * S, 'body', paint=lambda P, N: [('belly', (N[..., 1] * .436 + N[..., 2] * .9) > .72)])
    for x in (-1, 1):  # the two little fins that rays have beside the mouth
        a = c + (V(x * 2.8, 0, 0) + U_ * 4.6) * S; b.limb([a, a + (V(x * 1.4, 0, 1.6) + U_ * (3.4 + b.mouth)) * S, a + (V(x * (.4 + b.mouth), 0, 3.4) + U_ * 5.8) * S], [1.8 * S, 1.5 * S, .5 * S], 'fin'); w = c + V(x * 5, 0, 0) * S; b.limb([w, w + (V(x * 5, 0, 0) + N_ * (b.flap * 2.4) + U_ * .6) * S, w + (V(x * 9.4, 0, 0) + N_ * (b.flap * 5.4) - U_ * .4) * S], [3 * S, 2 * S, .4], 'body', flat=(1, 1, .5))
    h = c + N_ * 1.4 * S; b.eyes(h, 2.9 * S, 1.3 * S, 2.6 * S, '#ffd23a', big=0, glowing=f == 2)
    if b.mouth: b.mat(gum='#8a2438'); b.ball(c + (N_ * 3.7 - U_ * 1.7) * S, V(1.7, 1.5, .9) * S, 'gum')
    else: [b.ball(c + (N_ * 3.75 + V(np.sin(g) * 2, 0, 0) - U_ * (1.5 + .7 * np.cos(g))) * S, .34 * S, 'patt') for g in np.linspace(-1.2, 1.2, 9)]
    T = c - U_ * 5.6 * S; return anchors(h, 4.4 * S, y - 5 * S, o, y + 4 * S, T, .6, tail=[T, T - V(0, 2, 1) * S, T - V(0, 4, 1.4) * S, T - V(0, 6, 1) * S], kitec=c, S=S)
def kitelet_f(b, f, q):  # a sail, a string, and rather a lot of bows
    b.mat(sail='#f4c53a', saill='#ffe48a', sail2='#e8704a', saild='#5a78d8', spar='#6a4a38', cord='#f2ecd6', bow='#e8704a', bow2='#5ac0d8').glow('bolt', '#ffe45a', '#ffffff'); own = 'kitec' in q; o = q['o']; W = [15, 21, 28][f] * (1 if own else .82); c = (q['kitec'] - N_ * 2.6 * q['S']) if own else V(0, q['back'] + W * .62, -3.4 * q['L']) + o; fl = b.flap * W * .2 + b.t * .6
    top, bot, mid = c + U_ * W * .98, c - U_ * W * (.86 if own else .74), c - N_ * W * .1; sd = {x: c + V(x * W * .96, 0, 0) + U_ * W * .16 + N_ * fl for x in (-1, 1)}
    for x in (-1, 1):
        for a, m1, m2 in ((top, 'sail' if x < 0 else 'saild', 'saill' if x < 0 else 'saild'), (bot, 'sail2' if x < 0 else 'sail', 'sail2' if x < 0 else 'saill')): e = (a + sd[x]) / 2 - (((a + sd[x]) / 2) - mid) * .12; b.tri(mid, a, e, m1); b.tri(mid, e, sd[x], m2, -.05)
        b.limb([mid + N_ * .5, sd[x] + N_ * .3], [.5 + f * .14, .4], 'spar')
    b.limb([bot, mid + N_ * .5, top], [.5 + f * .14] * 3, 'spar')
    if f: [b.leaf(top + V(x * 1, 0, 0), (x * .8, .8, 0), 4 + f * 2, 1.4 + f * .5, 'bow' if x < 0 else 'bow2') for x in (-1, 1)]
    n = [5, 7, 9][f]; root = bot if own else q['tip'] + V(0, 1, 0); L_ = [3, 3.8, 4.6][f]
    for k in ([0] if f < 2 else [-1, 1]):
        P = [root + V(np.sin(i * 1.1 + b.t * 1.2 + k) * 2.2 + k * i * 1.1 + b.tail * i * .25, -i * L_ * (.52 if own else .3) + (0 if own else i * i * .12), -i * L_ * .42 - .4) for i in range(n)]
        P = [V(p[0], max(1.4, p[1]), p[2]) for p in P]; b.limb(P, [.42 + f * .08] * n, 'cord', n=40)
        for i, p in enumerate(P[1:]): w = [2.2, 2.8, 3.5][f] * (1 - i * .05); m = ['bow', 'bow2', 'sail'][i % 3]; [b.tri(p, p + V(x * w, w * .55, .4), p + V(x * w, -w * .55, .4), m) for x in (-1, 1)]; b.ball(p, .6 + f * .12, 'cord')
        e = P[-1]; b.ball(e, 1.2 + f * .5, 'bolt'); zig(b, e, (0 + k * .4, -.5 if e[1] > 8 else .4, -.8), 2, 3 + f, .7 + f * .2)
    if f:  # sparks along the edge of the sail
        for x in (-1, 1): zig(b, sd[x], (x, .35 + b.t * .3, .1), 3, 2.6 + f * .9, .8 + f * .2)
    if f == 2: zig(b, top, (.15, 1, -.1), 3, 3.6, 1.2)
# ---------- Flipkin, frost penguin ----------
def flipkin_b(b, f):
    b.mat(body='#34588a', belly='#f6f9ff', patt='#223d66', beak='#f2a23c', foot='#e88a30', cheek='#9fd8f0'); S = SZ[f]; o = b.off; H0 = [8.4, 11.8, 15.6][f]; W = [6.4, 8, 9.8][f]; wd = b.sw * 1.2; c = V(wd * .5, 3 + H0, 0) + o
    b.ball(c, (W, H0 * 1.02, W * .92), 'body', paint=lambda P, N: [('belly', (N[..., 2] > .42) & (N[..., 1] < .82))]); b.ball(c - V(0, H0 * .42, 0), (W * 1.08, H0 * .58, W), 'body', paint=lambda P, N: [('belly', N[..., 2] > .36)])
    for x in (-1, 1): s = b.sw * x; b.ball(V(x * W * .5, 1.3 + max(0, s) * 2, 1.6 * S + s * 2.6) + o * .3, V(2.5, 1.1, 3.4) * S, 'foot'); [b.limb([V(x * W * .5 + k * 1.3 * S, 1 + max(0, s) * 2, 3.8 * S + s * 2.6) + o * .3, V(x * W * .5 + k * 1.8 * S, .8 + max(0, s) * 2, 5.6 * S + s * 2.6) + o * .3], [.9 * S, .4], 'foot') for k in (-1, 0, 1)]
    h = c + V(-wd * .3, H0 + [3.4, 4, 4.8][f], .8 * S) + b.head * .8; H = 5 * S; b.ball(h, V(5.4, 5, 5.1) * S, 'body', paint=lambda P, N: [('belly', (N[..., 2] > .34) & (np.abs(np.abs(N[..., 0]) - .42) < .34) & (N[..., 1] < .55)), ('belly', (N[..., 2] > .3) & (N[..., 1] < -.25))]); [b.ball(h + V(x * 3.9, -1.6, 2.6) * S, V(1, .8, .8) * S, 'cheek') for x in (-1, 1)]
    b.eyes(h, 2.4 * S, .8 * S, 4.2 * S, '#4ab0e0'); k = b.mouth; b.limb([h + V(0, -.7, 4) * S, h + V(0, -.9 + k * .5, 7.6) * S], [1.7 * S, .4], 'beak', flat=(1.2, .7, 1)); b.limb([h + V(0, -1.6 - k, 3.8) * S, h + V(0, -1.9 - k * 1.8, 6.4) * S], [1.3 * S, .3], 'beak', flat=(1.1, .6, 1))
    for x in (-1, 1): up = max(0, b.flap) * 5 + b.a.get('lunge', 0) * 5 + b.a.get('cast', 0) * 6; a = c + V(x * W * .86, H0 * .5, 0); b.limb([a, a + V(x * (3 + up * .5), -3.4 + up * .6, .6) * S, a + V(x * (3.8 + up), -7.6 + up * 1.5, 1) * S], [2.4 * S, 2.2 * S, .6], 'body', flat=(.62, 1, 1), paint=lambda P, N: [('belly', N[..., 0] * -x > .5)])
    T = c + V(b.tail, -H0 * .62, -W * .9); b.limb([T, T + V(b.tail, .6, -4) * S], [2 * S, .4], 'patt'); return anchors(h, H, c[1] - o[1] - H0, o, c[1] - o[1] + H0 * .4, T + V(0, .6, -4) * S, .55, tail=[T, T + V(0, .2, -1) * S, T + V(0, .4, -2.4) * S, T + V(0, .6, -4) * S], peng=1, S=S, c=c, W=W, H0=H0)
def flipkin_f(b, f, q):  # a snowflake as big as a cartwheel. No two are the same
    b.mat(ice='#a8def4', icel='#e8fbff', iced='#5fa8d0').glow('gl', '#c8f4ff', '#ffffff'); h, H, o = q['h'], q['H'], q['o']; own = 'peng' in q; R0 = [6.4, 13, 20][f]; w = [.7, 1.05, 1.5][f]
    c = h + V(0, H * 1.25, -H * .2) if f == 0 else (q['c'] + V(0, q['H0'] * .55, -q['W'] * .95 - 1) if own else V(0, q['back'] + 5, -2 * q['L']) + o) + V(0, [0, 2, 5][f], 0); r0 = b.t * .12
    if f == 0: R0 = 4.6
    for i in range(6):
        g = i / 6 * 6.283 + np.pi / 6 + r0; d = V(np.cos(g), np.sin(g), 0)
        if c[1] + d[1] * R0 < 1: continue
        e = c + d * R0; b.limb([c, e], [w, w * .7], 'icel' if i % 2 else 'ice'); b.shard(e - d * w, d, 3 * w + f, w * 1.1, 'icel')
        for t, l in (((.55, .42),) if f == 0 else ((.4, .36), (.68, .3)) if f == 1 else ((.34, .34), (.56, .34), (.78, .24))):
            for s in (-1, 1): g2 = g + s * .95; p = c + d * R0 * t; b.limb([p, p + V(np.cos(g2), np.sin(g2), 0) * R0 * l], [w * .8, w * .35], 'ice' if s < 0 else 'icel')
    b.ball(c, (w * 2, w * 2, w * 1.3), 'gl')
    if f:  # a collar of icicles
        a = (q['c'] + V(0, q['H0'] * .74, .6)) if own else h + V(0, -H * 1.05, -H * .5); rx = q['W'] * .74 if own else H * .86; n = [0, 9, 13][f]
        for i in range(n): g = -.25 + i / (n - 1) * 3.64; p = a + V(np.cos(g) * rx, 0, np.sin(g) * rx * .95); b.ball(p, 1.1 + f * .35, 'icel'); b.limb([p, p + V(np.cos(g) * .6, -(3 + f * 1.5) * (.7 + .5 * (i % 2)), np.sin(g) * .8)], [1 + f * .3, .15], 'ice' if i % 2 else 'icel')
    [b.ball(c + V(np.cos(g) * R0 * 1.12, np.sin(g) * R0 * .9 + ((i * 1.9 + b.t * 2) % 3) - 1.5, 3), .5 + f * .13, 'gl') for i, g in enumerate(np.linspace(.2, 3, 3 + f * 2))]
# ---------- Orbitty, star cat ----------
def orbitty_b(b, f):
    b.mat(body='#e8b886', belly='#fff2dc', patt='#c4835a', inner='#f09a8a', claw='#fff2dc', nose='#e8707a', whisk='#ffffff'); q = quadruped(b, f, long=[.72, .84, .96][f], fat=[.84, .88, .96][f], neck=[(4.4, 3.6), (6.4, 4.4), (8.4, 5)][f], head=[1.12, .98, .9][f], leglen=[-3.6, -1.4, .8][f], legr=[1.9, 2.2, 2.6][f], snout=(2.9, 2.1, 2.2), claw=None, tail=([12, 16, 19][f], 4.6, 2.2), paint=both(belly('belly', -.45), stripes('patt', [1.0, .8, .66][f], .34))); h, H, o = q['h'], q['H'], q['o']; ears(b, h, H, 'body', 'inner', H * 1.25, H * .46, .42, -.1); b.eyes(h, H * .5, H * .16, H * .84, '#5ad8c8', glowing=f == 2); s = q['snout']
    b.ball(s + V(0, H * .16, H * .3), (H * .17, H * .13, H * .1), 'nose'); [b.limb([s + V(x * H * .34, -.2 + k * .5, H * .1), s + V(x * H * 1.25, .5 + k * 1.7, -H * .1)], [.28, .12], 'whisk') for x in (-1, 1) for k in (-1, 0, 1)]
    if f: ruff(b, h + V(0, -H * .8, -H * .3), H * .8, 14 + f * 4, H * .5, 'belly', 3, .8)
    return q
def orbitty_f(b, f, q):  # rings, like the ones round a planet, and a moon or two
    b.mat(ringa='#8a6ad0', ringb='#d8c4ff', ringc='#5ac8c0', moon='#e4e0ee', moond='#a8a2c0', moon2='#f0a06a').glow('gl', '#d8c0ff', '#ffffff'); o = q['o']; h, H = q['h'], q['H']
    def ring(c, r, w, tilt=.34, n=46, sq=.94):
        ax, az = V(np.cos(tilt), np.sin(tilt), 0), V(0, -.20, .98)
        for k, m in enumerate(('ringa', 'ringb', 'ringc')):
            R1 = r + k * w * 1.5; P = [c + (ax * np.cos(g) + az * np.sin(g) * sq) * R1 for g in np.linspace(0, 6.2832, n)]
            for i in range(n - 1): b.quad(P[i], P[i + 1], P[i + 1] + (P[i + 1] - c) / R1 * w * 1.3, P[i] + (P[i] - c) / R1 * w * 1.3, m, .02 * k)
        return ax, az
    def moon(c, ax, az, r, g, s, m): p = c + (ax * np.cos(g) + az * np.sin(g)) * r; b.ball(p, s, m, paint=lambda P, N: [('moond', (np.sin(P[..., 0] * 2.1) * np.sin(P[..., 1] * 2.3) > .45) | (N[..., 0] > .6))]); b.ball(p + V(-s * .3, s * .3, s * .7), s * .22, 'gl')
    tp = q['tail'][3] + V(0, 1.4, 0); s0 = [2.1, 2.8, 3.6][f]; b.ball(tp, s0, 'moon2', paint=lambda P, N: [('ringb', np.abs(np.sin(N[..., 1] * 5)) > .8)]); ring(tp, s0 * 1.35, .45 + f * .16, .5 + b.t * .1, 26)
    if f:
        c = V(0, q['y'] + 1.4, -1.4 * q['L']) + o; r = [0, 12.6, 16.6][f] * max(.86, q['L'] ** .4); ax, az = ring(c, r, [0, .9, 1.25][f], .26 + b.t * .03); g0 = b.t * .5
        for i, (g, s, m) in enumerate([(.5, 2.3, 'moon'), (3.7, 1.8, 'moon2'), (2.2, 2.9, 'moon')][:1 + f]): moon(c, ax, az, r * 1.2, g + g0, s * (1 + (f - 1) * .25), m)
    if f == 2:  # a small crown of stars, going round
        [(b.limb([p - V(1.8, 0, 0), p + V(1.8, 0, 0)], [.2, .2], 'gl'), b.limb([p - V(0, 2.2, 0), p + V(0, 2.2, 0)], [.2, .2], 'gl'), b.ball(p, .85, 'gl')) for p in [h + V(np.cos(g + g0) * H * 1.5, H * 1.9 + np.sin(g * 2) * .8, np.sin(g + g0) * H * 1.2) for g in np.arange(5) * 1.2566]]
BEASTS = {'kitelet': Kind(kitelet_b, kitelet_f, '#46548f', '#f4c53a', 2), 'flipkin': Kind(flipkin_b, flipkin_f, '#34588a', '#a8def4', 3), 'orbitty': Kind(orbitty_b, orbitty_f, '#e8b886', '#8a6ad0', 4)}
SIZE = {'kitelet': [1.0, 1.12, 1.24], 'flipkin': [1.12, 1.26, 1.4], 'orbitty': [1.12, 1.34, 1.52]}
