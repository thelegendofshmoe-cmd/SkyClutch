"""python3 fish.py <out folder>: things that come up on the end of a line. One picture, 48 x 40 a cell, each facing right"""
import sys
from beast import *
from beasts6 import loop
from PIL import Image
W, H = 48, 40
def fish(b, body, belly_, fin, L_=13, h=6, w=4, tail=6, top=4, stripe=None, dot=None, nose=0, eye='#ffd86a', glowing=False, whisk=0, low=3):
    b.mat(body=body, belly=belly_, fin=fin, st=stripe or body, dt=dot or body); c = V(0, 14, 0)
    def pt(P, N):
        r = [('belly', N[..., 1] < -.25)]
        if stripe: r.append(('st', (np.sin(P[..., 2] * .85) > .55) & (N[..., 1] > -.3)))
        if dot: r.append(('dt', (np.sin(P[..., 2] * 1.3) * np.sin(P[..., 1] * 1.5 + 1) > .45) & (N[..., 1] > -.1)))
        return r
    b.limb([c + V(0, 0, -L_ * .92), c + V(0, .3, -L_ * .4), c + V(0, .2, L_ * .35), c + V(0, -.4, L_ * .95 + nose)], [h * .34, h * .86, h, h * .42], 'body', flat=(w / h, 1, 1), paint=pt)
    t = c + V(0, 0, -L_ * .95)
    for s in (1, -1): b.tri(t, t + V(.4, s * tail, -tail * 1.1), t + V(.2, s * .6, -tail * .55), 'fin', .1); b.tri(t, t + V(.2, s * .6, -tail * .55), t + V(.4, s * tail, -tail * 1.1), 'fin', .1)
    for i in range(4): z = 4 - i * 3.2; a = c + V(0, h * .8, z); b.tri(a, a + V(0, top, -2.6), a + V(0, 0, -3.6), 'fin'); b.tri(a, a + V(0, 0, -3.6), a + V(0, top, -2.6), 'fin')
    a = c + V(w * .8, -h * .3, L_ * .25); b.tri(a, a + V(2.6, -low, -3.4), a + V(.8, .6, -3.6), 'fin', .3); b.tri(a, a + V(.8, .6, -3.6), a + V(2.6, -low, -3.4), 'fin', .3)
    if glowing: b.glow('gl', '#ffe08a', '#ffffff')
    e = c + V(w * .74, h * .22, L_ * .62); b.mat(ew='#fff8e8', ek='#1c1228'); b.ball(e, (1.2, 1.7, 1.7), 'ew'); b.ball(e + V(1, 0, .3), (.7, 1.0, 1.0), 'ek'); b.limb([c + V(w * .5, -h * .42, L_ * .95 + nose), c + V(w * .74, -h * .5, L_ * .66)], [.45, .35], 'ek')
    for k in range(whisk): b.limb([c + V(w * .4, -h * .4, L_ * .9), c + V(w * .9, -h * .9 - k * 1.6, L_ * 1.1 + k * 1.6)], [.5, .25], 'fin')
    return c
def thumbling(b): fish(b, '#8fa8b8', '#f4f0e0', '#c8d8dc', L_=8, h=3.6, w=2.6, tail=4, top=2, stripe='#5f7a90')
def dawdler(b): fish(b, '#a8824a', '#f2dca8', '#c86a3a', dot='#6a4a2c')
def perch(b): c = fish(b, '#5a8a4e', '#f0e0a0', '#e0703a', h=7, stripe='#2f5a3c', top=6); b.glow('la', '#ffc45a', '#fff6d0'); p = c + V(0, 11, 13); b.limb([c + V(0, 6, 6), c + V(0, 12, 9), p], [.7, .55, .45], 'fin'); b.ball(p - V(0, 1.4, 0), 2.1, 'la')
def gerald(b): c = fish(b, '#c89a3a', '#f8e6b0', '#9a5a2c', L_=16, h=9, w=6, tail=8, top=4, dot='#8a6224', whisk=2); b.mat(hat='#4a3a5a', band='#c9484a'); b.limb([c + V(0, 8.4, 6), c + V(0, 9.2, 6)], [4.6, 4.6], 'hat'); b.limb([c + V(0, 9, 6), c + V(0, 13.6, 6)], [3, 3.1], 'hat'); b.limb([c + V(0, 9.8, 6), c + V(0, 10.6, 6)], [3.2, 3.2], 'band')
def mudwink(b): fish(b, '#6a5a4a', '#b8a888', '#4a3e3a', L_=14, h=5, w=6, tail=5, top=2, whisk=3, low=5)
def char_(b): fish(b, '#7ab0d8', '#f4fbff', '#c4e6f8', stripe='#4a80b8', top=6, tail=7); b.mat(ice='#d8f2ff'); [b.shard(V(0, 19, 3 - i * 4), (0, 1, -.3), 6 - i, 1.4, 'ice') for i in range(3)]
def kitefish(b): c = fish(b, '#e0603f', '#ffe0a0', '#3f7ab8', L_=11, h=5, w=3, tail=4); [ (b.tri(c + V(1, 2, 4), c + V(4, 15, -5), c + V(1, 2, -6), m, .2), b.tri(c + V(1, 2, 4), c + V(1, 2, -6), c + V(4, 15, -5), m, .2)) for m in ('fin',)]; b.mat(rib='#f0c050'); [b.ball(c + V(0, -2 + np.sin(i * 1.4) * 2, -15 - i * 2.4), (1, 1.5, 1), 'rib' if i % 2 else 'fin') for i in range(4)]
def toast(b): b.mat(fin='#5a2a1c').glow('ho', '#ffb03a', '#fff0b0'); P = [V(0, 9 + np.sin(i * .9) * 3.6, 17 - i * 3.4) for i in range(11)]; b.mat(body='#c87a34', belly='#f6d69a', cr='#7a3f1e'); b.limb(P, [2.6, 3.4, 3.4, 3.2, 3, 2.8, 2.6, 2.2, 1.8, 1.2, .5], 'body', paint=lambda P_, N: [('belly', N[..., 1] < -.2), ('cr', np.sin(P_[..., 2] * 1.5) > .72)]); b.mat(ew='#fff8e8', ek='#1c1228'); e = P[0] + V(2.4, 1.6, .6); b.ball(e, (1, 1.3, 1.3), 'ew'); b.ball(e + V(.8, 0, .4), (.6, .8, .8), 'ek'); [b.flame(P[i] + V(0, 2.4, 0), .9, 4, a='ho', b='ho') for i in (3, 5, 7)]
def moonbream(b): c = fish(b, '#c8c8ec', '#ffffff', '#8a8ad0', L_=11, h=9, w=3.4, tail=6, top=5); b.glow('mo', '#fff0b8', '#ffffff'); loop(b, c + V(3.4, 0, 0), .1, 5, .8, 'mo', 1, 14); [b.ball(c + V(3.4, np.sin(g) * 4.6, np.cos(g) * 4.6 - 1), (.7, 1.0, 1.0), 'mo') for g in np.linspace(1.2, 5.1, 12)]
def sock(b): b.mat(a='#c9484a', b_='#fff0d8', c_='#4f8fa8'); P = [V(0, 27, -4), V(0, 20, -4), V(0, 12, -3), V(0, 8, 2), V(0, 7, 10)]; b.limb(P, [4.4, 4.4, 4.6, 4.8, 3.8], 'a', flat=(.7, 1, 1), paint=lambda P_, N: [('b_', np.sin(P_[..., 1] * 1.3) > .45), ('c_', P_[..., 2] > 9)]); b.limb([V(0, 25, -4), V(0, 28, -4)], [4.9, 4.9], 'b_', flat=(.7, 1, 1)); b.mat(dr='#7ac0e0'); [b.ball(V(1, 3 - i * 1.5, i * 4 - 3), .9, 'dr') for i in range(3)]
def chorister(b): c = fish(b, '#e8d8e4', '#fff8f6', '#c8a0c0', L_=12, h=6, w=4, tail=6, top=3); b.mat(gum='#8a3a5a', skin='#e8d8e4'); b.ball(c + V(2.8, 1.4, 7.6), (1.7, 2.1, 2.1), 'skin'); b.limb([c + V(3.6, 1, 6.6), c + V(3.9, .5, 8), c + V(3.6, 1, 9.2)], [.4, .4, .4], 'gum'); b.ball(c + V(1.6, -1.6, 11.4), (2, 2.4, 1.6), 'gum'); b.glow('no', '#ffd878', '#fff8dc'); [ (b.ball(V(0, 25 + i * 4, 13 + i * 4), (1.3, 1.2, 1.5), 'no'), b.limb([V(0, 25 + i * 4, 14.2 + i * 4), V(0, 30 + i * 4, 14.2 + i * 4)], [.4, .4], 'no')) for i in (0, 1)]
def nibbler(b): fish(b, '#fff4ea', '#ffffff', '#f49a6a', L_=11, h=5.6, w=4.6, tail=9, top=5, dot='#e8582a', low=6)
def herring(b): c = fish(b, '#9ad0c0', '#f4fff4', '#e8f4d8', L_=12, h=4.4, w=3, tail=5, top=2); b.mat(lf='#7ab04a', lf2='#b8d860'); [b.leaf(c + V(1.4, 2.4, z), (.3, .8, -.7), 12, 3, m, .2) for z, m in ((3, 'lf'), (-1, 'lf2'))]; b.leaf(c + V(1.4, 2.4, 3), (.3, .8, -.7), 12, -3, 'lf', .2)
def grumble(b): c = fish(b, '#5a5a8a', '#c8b8c8', '#3a3a5e', L_=11, h=9, w=7, tail=5, top=3, dot='#3f3f68', low=4); b.mat(br='#1c1830', lip='#b87a8a'); b.limb([c + V(6.2, 5.2, 5.4), c + V(5, 3.8, 9.4)], [1, .8], 'br'); b.limb([c + V(4.8, -5, 7), c + V(3.6, -2.8, 10.4), c + V(0, -2.6, 11.6)], [1, 1.2, 1.2], 'lip')
def brolly(b):
    c = fish(b, '#5a7ab8', '#eef4ff', '#8ab0e0', L_=12, h=5.4, w=4, tail=6, top=.5); b.mat(p1='#d8485a', p2='#fff0dc', st='#7a5a44'); t = c + V(0, 15.5, 0); b.limb([c + V(0, 4, 0), t], [.6, .5], 'st')
    for i in range(10): g, k = i / 10 * 6.283, (i + 1) / 10 * 6.283; P = lambda a: t + V(np.cos(a) * 7, -5.4, np.sin(a) * 10.5); m = 'p1' if i % 2 else 'p2'; M = lambda a: t + V(np.cos(a) * 4.6, -1.6, np.sin(a) * 7); b.tri(t + V(0, .4, 0), M(g), M(k), m); b.tri(t + V(0, .4, 0), M(k), M(g), m); b.quad(M(g), P(g), P(k), M(k), m); b.quad(M(k), P(k), P(g), M(g), m)
    b.ball(t + V(0, 1, 0), .9, 'st')
def welly(b): b.mat(a='#e0b03a', b_='#fbe48e', s_='#5a4a4a', o_='#3a2c34', w='#4aa0c8'); b.limb([V(0, 20, -5), V(0, 14, -5), V(0, 9, -4), V(0, 7, 1)], [5, 4.8, 5, 4.8], 'a', flat=(.8, 1, 1)); b.limb([V(0, 7, 0), V(0, 6.6, 9), V(0, 6.4, 12)], [4.6, 4.4, 3.6], 'a', flat=(.95, 1, 1)); [b.ball(V(0, 2.4, z), (4, 1.7, 3), 's_') for z in (-6, -2, 2, 6, 10, 13)]; [b.ball(V(0, y, -5), (4.6, 1.2, 5.6), 'b_') for y in (23, 24.6)]; [b.ball(V(0, 20 + i, -5), (4.1, 1.4, 5), 'a') for i in range(3)]; b.ball(V(1, 26, -5), (3.6, .8, 4.4), 'o_'); b.limb([V(3, 26, -8), V(3.4, 31, -12)], [.9, .7], 'w'); b.ball(V(3.4, 31, -12), (1, 1.6, 1.6), 'w')
ALL = [thumbling, dawdler, perch, gerald, mudwink, char_, nibbler, kitefish, grumble, toast, moonbream, sock, chorister, herring, brolly, welly]
if __name__ == '__main__':
    im = Image.new('RGBA', (W * len(ALL), H))
    for i, f in enumerate(ALL): b = B(1, dict(t=0), 1.0); f(b); im.paste(render(b.f, b.m, W, H, yaw=-78, pitch=10, foot=6, shift=(0, -2)).transpose(Image.FLIP_LEFT_RIGHT), (W * i, 0))
    im.save(sys.argv[1] + '/fish.png', optimize=True)
