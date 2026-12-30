"""Heroes and townsfolk. Sheet: 3 rows (toward you, right, away), 8 columns: stand, breathe, walk x4, act, hurt. Cell 48 x 56, feet 5 px from the bottom."""
import sys, numpy as np
from sculpt import *
CW, CH = 48, 56
P = lambda **k: k
PEOPLE = {
 'hero1': P(skin='#f0b98a', hair='#a8431f', coat='#1f7f86', trim='#f4d58a', pants='#4a3b57', boot='#6b3f2a', scarf='#e8a33a', style='spiky', cape='#175a66', lantern=1),
 'hero2': P(skin='#c98a5e', hair='#33263f', coat='#c9542f', trim='#ffe3ad', pants='#3a4a6b', boot='#4b352c', scarf='#4fa08e', style='short', hood=1, lantern=1, small=.9),
 'hero3': P(skin='#8a5238', hair='#221820', coat='#7a4ab0', trim='#ffd98a', pants='#3a3a5a', boot='#4a3040', scarf='#f0a03a', style='curls', cape='#55307e', lantern=1, small=.95, eye='#5a3a24'),
 'hero4': P(skin='#f3cba6', hair='#e6bc58', coat='#3f7f4a', trim='#fff0c8', pants='#5a4636', boot='#6a4430', scarf='#e0604a', style='braid', cape='#2f5f3a', lantern=1, small=.93, eye='#3a8a5a'),
 'hero5': P(skin='#dfa77e', hair='#3a2a28', coat='#35557f', trim='#e8c98a', pants='#4a4048', boot='#3a2c2a', scarf='#b8483a', style='beardy', beard='#3a2a28', cape='#26405f', lantern=1, wide=1.06),
 'hero6': P(skin='#c58d62', hair='#2a1c22', coat='#2f8a86', trim='#ffe6c0', pants='#4a3a5a', boot='#5a3a30', scarf='#f0a8a0', style='wrap', hoodc='#e88a86', lantern=1, small=.95, eye='#4a3424'),
 'dora': P(skin='#f0c4a4', hair='#c8c0cc', coat='#7a5a8a', trim='#f4dfae', pants='#4a4458', boot='#4a3428', scarf='#e8b84a', style='bun', apron='#efe0c0', robe=1, wide=1.05),
 'oren': P(skin='#a86f4a', hair='#3a2a2a', coat='#3f6a7a', trim='#e8c98a', pants='#5a4a3a', boot='#3a2c2a', scarf='#d8784a', style='straw', wide=1.06),
 'lark': P(skin='#f3cba6', hair='#b0482f', coat='#c05a6a', trim='#fff0c8', pants='#4a5a6a', boot='#6a4430', scarf='#8ac0a0', style='braid', small=.94),
 'bryony': P(skin='#c98f68', hair='#7a3b2a', coat='#b5652f', trim='#f4dfae', pants='#4c5a46', boot='#5a3c2a', scarf='#4f8f5a', style='bun', apron='#d8c090', staff=0, eye='#5a7a3a'),
 'fenwick': P(skin='#c98f68', hair='#7a3b2a', coat='#4f6b3f', trim='#c9b27a', pants='#5a4636', boot='#3c2c26', scarf='#8a6a4a', style='beardy', beard='#7a3b2a', apron='#7a6248', lantern=1, wide=1.08, eye='#5a7a3a'),
 'tup': P(skin='#8a5a40', hair='#2a1c24', coat='#e0a03c', trim='#fff0c8', pants='#4a7a6a', boot='#8a5a3a', scarf='#e0604a', style='curls', small=.74, eye='#4a3424'),
 'maud': P(skin='#e8b48c', hair='#8a8494', coat='#c84a5a', trim='#ffe0b0', pants='#4a4a62', boot='#3a5a7a', scarf='#f0c04a', style='bun', apron='#4a6a9a', wide=1.08, eye='#4a6a5a'),
 'otis': P(skin='#8f5c40', hair='#dcd8e0', coat='#4a6a8a', trim='#e8dcc0', pants='#5a5248', boot='#e0b03a', scarf='#7a9a5a', style='beardy', beard='#dcd8e0', eye='#4a3424'),
 'nell': P(skin='#c98a5e', hair='#3a2620', coat='#f0c43a', trim='#fff4cc', pants='#4a7aa0', boot='#e05a4a', scarf='#5ab0a0', style='braid', small=.76, eye='#5a3a24'),
 'posy': P(skin='#e2ab84', hair='#d8d4dc', coat='#3f7a78', trim='#f0c96a', pants='#5a4a5a', boot='#4a3430', scarf='#d8707a', style='bun', apron='#b88a58', wide=1.04, eye='#5a6a9a'),
 'elder': P(skin='#e9b591', hair='#e8e4ea', coat='#6b4a86', trim='#f0c96a', pants='#4a3560', boot='#3b2a35', scarf='#e8d9b8', style='bun', robe=1, staff=1),
 'smith': P(skin='#b9764f', hair='#3a2523', coat='#8a5232', trim='#e2b877', pants='#4b4a55', boot='#33272b', scarf='#d9c19a', style='bald', beard='#5a3426', apron='#c9a876', wide=1.18),
 'kid': P(skin='#f3c39b', hair='#e0a83c', coat='#d8604f', trim='#fff0c8', pants='#4a6a8a', boot='#7a4a2e', scarf='#fff0c8', style='bob', small=.78),
 'vesper': P(skin='#ead0c4', hair='#dfe3f2', coat='#e6e3ee', trim='#8f9cc4', pants='#8a8ca8', boot='#6a6f8f', scarf='#9fb0d8', style='long', robe=1, lantern=2, cape='#c3c8e0', eye='#5a78c8'),
 'wren': P(skin='#f0b98a', hair='#8f3f1f', coat='#7a5a2e', trim='#f4d58a', pants='#4a4a5a', boot='#5a3a2a', scarf='#c9483a', style='braid', lantern=1),
 'cook': P(skin='#d99a72', hair='#6b3a2a', coat='#b8603f', trim='#fff0d0', pants='#6a4a3a', boot='#4a2f2a', scarf='#fff0d0', style='bun', apron='#f3e6cc', wide=1.1, robe=1),
 'farmer': P(skin='#e0a67a', hair='#b07a3a', coat='#5f7a4a', trim='#e8d08a', pants='#6a5238', boot='#4a3428', scarf='#c9583a', style='straw'),
 'bram': P(skin='#c98f6c', hair='#c9c4c0', coat='#2f4f6e', trim='#e8c06a', pants='#3a3a4a', boot='#2f2a35', scarf='#a8483a', style='sailor', beard='#d8d2cc', wide=1.2, hat='#24384f'),
 'juno': P(skin='#8a5a3e', hair='#2a1c22', coat='#e0a92f', trim='#fff0c0', pants='#3f6a78', boot='#4a3a4a', scarf='#3f8f9c', style='hood', small=.88, hoodc='#e8b53a'),
 'tam': P(skin='#8f5f42', hair='#33222a', coat='#4f8f8a', trim='#ffe3a4', pants='#6a4a3a', boot='#4a3a4a', scarf='#e0a92f', style='bob', small=.72, lantern=1),
 'etta': P(skin='#eab890', hair='#7a5a8a', coat='#5a7a8f', trim='#ffd9a0', pants='#4a4a5a', boot='#3a3040', scarf='#d87a5a', style='braid', apron='#c9d8cf', robe=1),
 'perrin': P(skin='#e8c0a0', hair='#f0ece8', coat='#5f6a4a', trim='#c9b07a', pants='#4a4a50', boot='#33303a', scarf='#7a90a8', style='sailor', beard='#efe9e4', hat='#5a4a3a', small=.95),
 'isolde': P(skin='#d8a078', hair='#6a2f2a', coat='#8f3f2f', trim='#f0c05a', pants='#4a3530', boot='#3a2828', scarf='#e8a83a', style='brim', robe=1, hat='#5a2f2a', staff=1),
 'cass': P(skin='#f0c49c', hair='#c86a2f', coat='#6a7a3a', trim='#f3d98a', pants='#7a5a3a', boot='#4a3328', scarf='#c9583a', style='straw', small=.86),
 'miller': P(skin='#c98a62', hair='#4a3228', coat='#c9a86a', trim='#7a4a2e', pants='#6a4a38', boot='#3f2f28', scarf='#8f3f2f', style='bald', beard='#4a3228', apron='#efe2c4', wide=1.12),
 'astrid': P(skin='#c89070', hair='#dfe6ee', coat='#34406e', trim='#cfe4f2', pants='#3a3a5a', boot='#4a4258', scarf='#d86a5a', style='fur', robe=1, eye='#4a7ab0', cape='#28325a', hoodc='#e8eef4'),
 'nils': P(skin='#efc4a4', hair='#d8b87a', coat='#7a4a5a', trim='#f2ece4', pants='#3f4a6a', boot='#5a4a48', scarf='#5a90b0', style='fur', small=.8, hoodc='#c9b8a8'),
 'greta': P(skin='#e8b08a', hair='#b04a30', coat='#8a4a3a', trim='#ffe2b0', pants='#4a3a44', boot='#3a2c34', scarf='#4a8a8a', style='bun', apron='#f0e4d0', robe=1, wide=1.16),
 'aldo': P(skin='#c08a6a', hair='#e8e4e0', coat='#3f6068', trim='#d8c8a0', pants='#4a4a54', boot='#33303a', scarf='#c06a4a', style='fur', beard='#e8e2da', hoodc='#a08a72', wide=1.06),
 'emmet': P(skin='#d8a078', hair='#8a4030', coat='#4a6f80', trim='#f0e2c8', pants='#4a4038', boot='#3a2f30', scarf='#d8743a', style='fur', hoodc='#c0a07a'),
 'hettie': P(skin='#7a4a34', hair='#2a1c20', coat='#c8743a', trim='#ffe8b8', pants='#5a3a34', boot='#3a2828', scarf='#f0c060', style='bun', apron='#f6ead0', robe=1, wide=1.08),
 'plume': P(skin='#9a6a4c', hair='#f0ece8', coat='#b8323a', trim='#ffd86a', pants='#f0e6d2', boot='#2a2028', scarf='#ffd86a', style='top', cape='#5a2a6a', hat='#3a2348', beard='#efe9e4'),
 'dot': P(skin='#f0c8a4', hair='#5ac0c8', coat='#f0b43a', trim='#ffffff', pants='#c8406a', boot='#5a2a4a', scarf='#c8406a', style='bob', small=.86),
 'knox': P(skin='#7a4a38', hair='#1f1820', coat='#3f7a78', trim='#ffd86a', pants='#5a3a5a', boot='#2a2028', scarf='#e8704a', style='bun', wide=1.34),
 'vane': P(skin='#8a5a40', hair='#e6deee', coat='#3f7f9c', trim='#ffd86a', pants='#5a4a5a', boot='#4a3430', scarf='#e0553c', style='straw', apron='#e8c890', straw='#e0b45a', small=.96),
 'suds': P(skin='#f0c09c', hair='#8a5a3a', coat='#dfeaf0', trim='#6aa8cc', pants='#5a7a94', boot='#7a5a44', scarf='#f2a6b0', style='sailor', beard='#a87048', hat='#6aa8cc', wide=1.3, apron='#ffffff'),
 'nan': P(skin='#c98a62', hair='#efeae6', coat='#e0a63a', trim='#fff0c8', pants='#4a5a6a', boot='#3a4450', scarf='#4a8fa8', style='brim', robe=1, hat='#c98a2c', apron='#8fb4c0'),
 'lull': P(skin='#e8d8dc', hair='#5a6a9a', coat='#4a5aa0', trim='#e8ecff', pants='#c8cce4', boot='#8a8ab0', scarf='#e8ecff', style='nightcap', robe=1, hat='#6a7ac8', eye='#6a7ac8'),
 'forge': P(skin='#7a4a38', hair='#2a1a1c', coat='#6a3a3a', trim='#f0b060', pants='#4a3a3a', boot='#2f2426', scarf='#e8823a', style='short', apron='#8a5a3a', wide=1.12),
 'basil': P(skin='#8a5a3e', hair='#dcd8d0', coat='#5f8a4a', trim='#f0dca0', pants='#6a5238', boot='#4a3428', scarf='#d86a8a', style='straw', beard='#e4e0d8', apron='#c9b07a', wide=1.04),
 'ranger': P(skin='#8f5a3f', hair='#241a2a', coat='#4b6b3a', trim='#d8c27a', pants='#5a4636', boot='#3a2b28', scarf='#a03f3a', style='hood', cape='#3d5a35', hoodc='#4b6b3a'),
}
def person(o, a):
    f = Fig(); k = o.get('small', 1); wd = o.get('wide', 1); sw = np.sin(a.get('w', 0) * np.pi * 2) if 'w' in a else 0; up = abs(np.cos(a.get('w', .25) * np.pi * 2)) * 1.1 if 'w' in a else a.get('b', 0) * -.7
    act, hurt = a.get('act', 0), a.get('hurt', 0); lz = 3.6 * sw; robe = o.get('robe'); hy = 27.5 + up - hurt * 2; ty = up - hurt
    for s in (-1, 1):  # legs and boots
        z = lz * s; ft = max(0, -sw * s) * 1.6
        f.limb([(s * 2.6 * wd, 10 + ty, 0), (s * 2.9 * wd, 5.5 + ft, z * .5 + .4), (s * 3 * wd, 2.6 + ft, z)], [2.7, 2.4, 2.2], 'pants'); f.ball((s * 3 * wd, 1.7 + ft, z + .7), (2.4, 1.8, 3.2), 'boot'); f.limb([(s * 3 * wd, 4.2 + ft, z * .9), (s * 3 * wd, 2.6 + ft, z)], [2.6, 2.4], 'boot')
    # body, coat skirt
    f.limb([(0, 18.5 + ty, -.2), (0, 14 + ty, 0), (0, 10.5 + ty, .2)], [4.6 * wd, 4.9 * wd, 5.1 * wd], 'coat', flat=(1, .9, .82)); low = 2.2 if robe else 7.4
    for x in np.linspace(-1, 1, 9): f.limb([(x * 4 * wd, 11 + ty, np.sqrt(1 - x * x * .9) * 3.4), (x * 5.6 * wd, low + ty * .4, np.sqrt(1 - x * x * .9) * 4.4 + sw * x)], [1.7, 1.9 if robe else 1.6], 'coat'); f.limb([(x * 4 * wd, 11 + ty, -np.sqrt(1 - x * x * .9) * 3.2), (x * 5.6 * wd, low + ty * .4, -np.sqrt(1 - x * x * .9) * 4)], [1.7, 1.8], 'coat')
    for x in np.linspace(-1, 1, 15): f.ball((x * 5.9 * wd, low - .6 + ty * .4, np.sqrt(max(0, 1 - x * x)) * 4.7 + sw * x), .95, 'trim')
    f.limb([(0, 17 + ty, 4.1), (0, 9 + ty, 4.7)], [.55, .55], 'trim')
    for x in np.linspace(-1, 1, 11): f.ball((x * 5 * wd, 11.6 + ty, np.sqrt(max(0, 1 - x * x)) * 4.4), 1, 'belt'); f.ball((x * 5 * wd, 11.6 + ty, -np.sqrt(max(0, 1 - x * x)) * 4.1), 1, 'belt')
    f.ball((0, 11.6 + ty, 5), (1.3, 1.2, .8), 'trim')
    if o.get('apron'): f.limb([(0, 16.5 + ty, 3.2), (0, 7 + ty, 4.4)], [4, 4.6], 'apron', flat=(1, 1, .5))
    # arms: each swings against its leg
    for s in (-1, 1):
        z = -3.4 * sw * s; hand = np.array([s * 7.3 * wd, 10.6 + ty, z + 1.2]); el = np.array([s * 6.9 * wd, 14 + ty, z * .3 - .3])
        if act and s == 1: hand, el = np.array([6.4, 26.5, 6.0]), np.array([8.3, 20.5, 2.5])
        elif (o.get('lantern') or o.get('staff')) and s == 1: hand, el = np.array([7.9 * wd, 13.4 + ty, 4 - sw]), np.array([7.6 * wd, 13.6 + ty, .4])
        if hurt: hand, el = np.array([s * 9.5, 18, 2]), np.array([s * 8, 17, 0])
        f.limb([(s * 4.7 * wd, 18 + ty, -.2), el, hand], [2.5, 2.3, 2.1], 'coat'); f.ball(hand, 1.9, 'skin'); f.ball(hand * .8 + el * .2, 2.15, 'trim')
        if s == 1 and o.get('lantern'):
            q = hand + (0, -3.6, .8); f.ball(q + (0, 1.9, 0), (1.7, .7, 1.7), 'iron'); f.ball(q, (1.7, 1.9, 1.7), 'lamp'); f.ball(q - (0, 1.9, 0), (1.7, .6, 1.7), 'iron')
        if s == 1 and o.get('staff'): f.limb([(hand[0] + .4, 0, hand[2]), (hand[0] + .3, 27, hand[2] - .5), (hand[0] + 2, 32, hand[2]), (hand[0] - 1.5, 33.5, hand[2])], [.9, .8, .8, .5], 'wood'); f.ball((hand[0] - .2, 29.6, hand[2]), 1.7, 'lamp')
    # scarf
    for t in np.linspace(0, 2 * np.pi, 22): f.ball((np.cos(t) * 4.3 * wd, 19.6 + ty, np.sin(t) * 3.9), 1.55, 'scarf')
    if o.get('cape'):
        for x in np.linspace(-1, 1, 11): f.limb([(x * 4.6, 19 + ty, -3.2), (x * 6, 13 + ty, -5 - abs(sw)), (x * 6.8, 6 + ty * .4 + abs(x), -5.6 - 2 * abs(sw) + x * sw)], [1.3, 1.4, 1.5], 'cape')
    else: f.limb([(-1.5, 19.5 + ty, -4), (-2.6, 15 + ty, -5.4 - abs(sw)), (-3.2 + sw, 11 + ty, -5.6 - abs(sw) * 1.4)], [1.5, 1.4, 1], 'scarf')
    # head
    f.ball((0, hy, .2), (8, 7.7, 7.4), 'skin', bias=.08); f.ball((-7.6, hy - 1.2, 0), (1.3, 1.9, 1.3), 'skin'); f.ball((7.6, hy - 1.2, 0), (1.3, 1.9, 1.3), 'skin')
    eye = (['k', 'k'] if a.get('blink') else ['WK', 'WK', 'CC'][:3]); pal = {'K': '#241530', 'W': '#ffffff', 'C': o.get('eye', '#3d6a8a'), 'k': '#5a3324', 'm': '#a8553f', 'r': '#e88f6c'}
    if hurt: eye = ['kk']
    for s in (-1, 1):
        e = [r[::s] if len(r) > 1 else r for r in (['KK', 'KW', 'CC'] if s > 0 else ['KK', 'WK', 'CC'])] if not (hurt or a.get('blink')) else ['kk']
        f.mark((s * 3.2, hy - 1.0, 7.2), (s * .42, 0, 1), e, pal, 4); f.mark((s * 5.2, hy - 4, 6.2), (s * .6, 0, 1), ['r'], pal, 3)
    if not o.get('beard'): f.mark((0, hy - 4.6, 7.2), (0, 0, 1), ['mm'] if not hurt else ['mm', 'mm'], pal, 3)
    hair(f, o, hy, sw)
    if k != 1: 
        for i, q in enumerate(f.p): f.p[i] = (q[0], q[1] * k, None if q[2] is None else q[2] * k, *q[3:])
        f.marks = [(m[0] * k + (0, .6, 0), *m[1:]) for m in f.marks]
    mats = {n: ramp(c) for n, c in dict(skin=o['skin'], hair=o['hair'], coat=o['coat'], trim=o['trim'], pants=o['pants'], boot=o['boot'], scarf=o['scarf'], belt='#5a3a2a', iron='#4a4658', wood='#7a5236', apron=o.get('apron', '#ffffff'), cape=o.get('cape', '#000000'), hoodc=o.get('hoodc', o['coat']), beard=o.get('beard', '#000000'), hatc=o.get('hat', '#5a4a3a')).items()}
    mats['lamp'] = (glow('#5f8fd8', '#eaf4ff') if o.get('lantern') == 2 else glow('#ff9d2e', '#fff6c8'),); mats['straw'] = ramp('#d9b25a'); return f, mats
def hair(f, o, hy, sw):
    st = o['style']; H = 'hair'
    cap = lambda r=8.9, y=1.6, z=-1.3, m=H: f.ball((0, hy + y, z), (r, 7.9, 8.1), m)
    if st == 'spiky':
        cap()
        for x, y, z, X, Y, Z, r in [(-5, 5, 5, -8, 1.5, 7.6, 2.4), (-2.4, 6.5, 6, -4, 2.2, 8.4, 2.3), (1, 7, 6, 1.6, 2.6, 8.6, 2.3), (4.4, 5.6, 5, 6.6, 1.6, 7.6, 2.3), (-6, 7, 0, -10.8, 9.5, -1, 2.8), (-2, 8.5, 0, -4, 13.6, 0, 3), (2.5, 8.4, 0, 4.6, 13.4, -1, 3), (6, 6.5, -1, 11, 8.6, -2, 2.8), (-6.4, 0, -4, -9.6, -4.6, -5, 2.6), (6.4, 0, -4, 9.6, -4.6, -5, 2.6), (0, 0, -7, 0, -7.5, -8.4, 3.2), (-4, 1, -6.4, -6, -6.6, -8, 2.8), (4, 1, -6.4, 6, -6.6, -8, 2.8)]: f.limb([(x, hy + y, z), (X, hy + Y, Z)], [r, .5], H)
    elif st == 'short':
        cap(8.7, 1.9, -1.2)
        for x in (-5.4, -2.8, 0, 2.8, 5.2): f.limb([(x, hy + 6.6, 4.4), (x * 1.2 + 1.2, hy + 2.7 + abs(x) * -.1, 7.6)], [2.4, 1.1], H)
        for x in (-1, 1): f.limb([(x * 7.2, hy + 3, 1), (x * 8, hy - 2.6, 1.6)], [2, .8], H)
        f.limb([(1, hy + 8.6, -1), (3.4, hy + 12.4, -2.4)], [2, .5], H)
        for t in np.linspace(.15, .85, 14) * np.pi * 2 + np.pi / 2: f.ball((np.cos(t) * 5.8, 20.6, np.sin(t) * 5.4), 2.2, 'coat')
    elif st == 'curls':  # a great deal of curly hair
        r = np.random.default_rng(5); cap(8.9, 2, -1.4)
        for t in np.linspace(-.16, 1.16, 15) * np.pi:
            for d in (0, 1, 2): q = 8.6 + r.random() * 1.6; f.ball((np.cos(t) * q, hy + 1.6 + np.sin(t) * (q - .6), [3.6, -1.4, -5.4][d] + r.random()), 2.7 + r.random() * .7, H)
        for x in (-5.4, -2.6, .4, 3.4, 5.8): f.ball((x, hy + 5.4 + r.random(), 6.2), 2.2, H)
        for x in np.linspace(-1, 1, 5): f.ball((x * 6.6, hy - 3, -6.4), 3.2, H)
    elif st == 'beardy':
        cap(8.7, 1.9, -1.2)
        for x in (-5.4, -2.8, 0, 2.8, 5.2): f.limb([(x, hy + 6.8, 4.2), (x * 1.15 - 1, hy + 3.6 + abs(x) * -.1, 7.2)], [2.4, 1.2], H)
        for x in np.linspace(-1, 1, 9): f.limb([(x * 7.4, hy - 1.6 + abs(x) * 2, 5.8 - x * x * 4), (x * 5.6, hy - 6.6 + abs(x) * 2, 6.4 - x * x * 3)], [1.9, 1.5], 'beard')
        for x in (-1, 1): f.limb([(0, hy - 2.9, 8.1), (x * 3, hy - 3.4, 7.3)], [1, .8], 'beard'); f.limb([(x * 7.3, hy + 2, 1), (x * 7.8, hy - 2.6, 2)], [2, 1.4], H)
    elif st == 'wrap':  # a headscarf
        f.ball((0, hy + 1.2, -1.6), (9.4, 8.9, 8.4), 'hoodc')
        for t in np.linspace(-.3, 1.3, 26) * np.pi: f.ball((np.cos(t) * 7.9, hy - .4 + np.sin(t) * 7.5, 4.2 + np.sin(t) * .8), 1.7, 'hoodc', bias=.06)
        for x in np.linspace(-1, 1, 9): f.ball((x * 5.6, hy - 6.4 - (1 - x * x) * 1.6, 4 - x * x * 3), 2.3, 'hoodc')
        f.limb([(2, hy - 7, 5), (4.6, hy - 11, 5.4), (5.4, hy - 15, 4.6)], [2.2, 2, 1.2], 'hoodc')
    elif st == 'bun':
        cap(8.8, 1.7, -1.3); f.ball((0, hy + 9.6, -4), 4.4, H); f.limb([(-6, hy + 9.6, -3), (6.4, hy + 11, -3.4)], [.6, .6], 'trim')
        for x in (-1, 1): f.limb([(0, hy + 7.4, 5), (x * 5, hy + 4.4, 6.6), (x * 7.9, hy - 1, 3.4), (x * 7.8, hy - 5, 2)], [2.2, 2, 1.9, 1], H)
    elif st == 'bald':
        for x in np.linspace(-1, 1, 9): f.limb([(x * 7.4, hy + 1 - abs(x) * 1, -abs(1 - x * x) * 6 - 1), (x * 7.6, hy - 4, -abs(1 - x * x) * 6 - 1)], [1.7, 1.5], H)
        for x in np.linspace(-1, 1, 9): f.limb([(x * 6.8, hy - 3 + abs(x) * 2, 5.8 - x * x * 3), (x * 5, hy - 8.6 + abs(x) * 2.6, 6.2 - x * x * 2.6)], [2.2, 1.3], 'beard')
        f.limb([(-3.4, hy - 3.2, 7.4), (0, hy - 2.7, 8.2), (3.4, hy - 3.2, 7.4)], [1, 1.4, 1], 'beard')
        for x in (-1, 1): f.limb([(x * 1.8, hy + 1.7, 7.5), (x * 5, hy + 2, 6.4)], [.8, .7], 'beard')
    elif st == 'bob':
        cap(9.2, 1.4, -1.2)
        for x in np.linspace(-1, 1, 7): f.limb([(x * 3.6, hy + 7.4, 4.6), (x * 6, hy + 2.4, 7.3 - x * x * 2)], [2.4, 1.3], H)
        for t in np.linspace(0, np.pi, 9): f.limb([(np.cos(t) * 8, hy, -np.sin(t) * 6.6 + 1), (np.cos(t) * 8.8, hy - 6, -np.sin(t) * 7 + 1)], [2.4, 1.6], H)
        f.ball((5, hy + 7.6, 3), (2.4, 1.6, 1.4), 'coat'); f.ball((8, hy + 6.4, 2), (2, 1.8, 1.4), 'coat')
    elif st == 'long':
        cap(8.9, 1.7, -1.3)
        for t in np.linspace(-.12, 1.12, 13) * np.pi: f.limb([(np.cos(t) * 8, hy + 1, -np.sin(t) * 6.4), (np.cos(t) * 8.8, hy - 8, -np.sin(t) * 7.4 - 1), (np.cos(t) * 7.4, hy - 16, -np.sin(t) * 8 - 2)], [2.3, 2.1, .9], H)
        for x in (-1, 1): f.limb([(0, hy + 7.6, 5), (x * 4.6, hy + 4.8, 6.9), (x * 7.8, hy - .6, 4)], [2.1, 1.8, 1.1], H)
    elif st == 'braid':
        cap(8.9, 1.6, -1.2)
        for x in (-5.4, -2.6, .4, 3.4, 5.8): f.limb([(x, hy + 6.8, 4.4), (x * 1.25 - 1, hy + 2.5, 7.4)], [2.4, .9], H)
        for i in range(7): f.ball((3.4 + i * .6, hy - 1 - i * 2.6, -5.6 + i * 1.7), 2.4 - i * .16, H)
        f.ball((7.4, hy - 18.6, 5.4), 1.5, 'scarf')
    elif st == 'straw':
        cap(8.6, 1.2, -1.2); f.ball((0, hy + 4.8, -.4), (13.4, 1.5, 12.6), 'straw'); f.ball((0, hy + 7.4, -.6), (7.6, 4.6, 7.4), 'straw')
        for t in np.linspace(0, 6.28, 20): f.ball((np.cos(t) * 7.4, hy + 5.8, np.sin(t) * 7.2 - .5), 1, 'coat')
    elif st == 'sailor':
        for x in np.linspace(-1, 1, 9): f.limb([(x * 7.6, hy + 2, -abs(1 - x * x) * 6 - 1), (x * 7.8, hy - 4.4, -abs(1 - x * x) * 6 - 1)], [2, 1.5], H)
        f.ball((0, hy + 6.4, -.8), (9, 3.4, 8.6), 'hatc'); f.ball((0, hy + 8.4, -1.2), (9.6, 3, 9.2), 'hatc'); f.limb([(-5.6, hy + 4.2, 7), (0, hy + 4, 9.6), (5.6, hy + 4.2, 7)], [1.4, 1.9, 1.4], 'belt'); f.ball((0, hy + 6.8, 7.8), (1.6, 1.6, .9), 'trim')
        if o.get('beard'):
            for x in np.linspace(-1, 1, 9): f.limb([(x * 6.8, hy - 3 + abs(x) * 2, 5.8 - x * x * 3), (x * 4.6, hy - 9.6 + abs(x) * 3, 6.4 - x * x * 2.6)], [2.3, 1.4], 'beard')
            f.limb([(-3.4, hy - 3.2, 7.4), (0, hy - 2.7, 8.2), (3.4, hy - 3.2, 7.4)], [1, 1.4, 1], 'beard')
    elif st == 'brim':
        cap(8.7, 1.2, -1.2); f.ball((0, hy + 5, -.4), (13, 1.3, 11.6), 'hatc'); f.limb([(0, hy + 5.6, -.8), (0, hy + 9.6, -1.4), (1.6, hy + 13, -2.4)], [7.2, 5.4, 3.4], 'hatc')
        for t in np.linspace(0, 6.28, 20): f.ball((np.cos(t) * 7.3, hy + 6.4, np.sin(t) * 7.1 - .6), 1.1, 'trim')
        for x in (-1, 1): f.limb([(x * 6.6, hy + 2.6, 4), (x * 8.2, hy - 3, 3), (x * 7.4, hy - 9, 2.4)], [2.2, 2.1, .9], H)
    elif st == 'top':  # a tall hat with a plume in it
        for x in np.linspace(-1, 1, 9): f.limb([(x * 7.6, hy + 2, -abs(1 - x * x) * 6 - 1), (x * 7.8, hy - 4.4, -abs(1 - x * x) * 6 - 1)], [2, 1.5], H)
        f.ball((0, hy + 5.2, -.6), (11.4, 1.3, 10.6), 'hatc'); f.limb([(0, hy + 6, -.8), (0, hy + 10, -.8), (0, hy + 14.6, -1)], [7, 6.9, 7.3], 'hatc')
        for t in np.linspace(0, 6.28, 20): f.ball((np.cos(t) * 7.2, hy + 7, np.sin(t) * 7 - .8), 1.2, 'trim')
        f.limb([(6.4, hy + 8, 1), (9.6, hy + 14, -1), (8.6, hy + 19, -5)], [1.4, 2.2, .5], 'coat')
        for x in (-1, 1): f.limb([(0, hy - 3, 8.2), (x * 3.6, hy - 3.8, 7.6), (x * 6.6, hy - 1.6, 6.4)], [1.1, 1.2, .3], 'beard')
    elif st == 'nightcap':  # a long floppy cap with a star on the end of it
        for x in np.linspace(-1, 1, 7): f.limb([(x * 7.8, hy + 2.4, -abs(1 - x * x) * 6 - .6), (x * 8.4, hy - 4, -abs(1 - x * x) * 6 - .6)], [2.1, 1.1], H)
        f.ball((0, hy + 4.6, -.8), (9.4, 5.2, 8.8), 'hatc'); f.limb([(0, hy + 7, -1), (3, hy + 12, -2), (8, hy + 11.4, -3), (10.6, hy + 5, -3)], [6.6, 4.8, 3, 1.4], 'hatc')
        for t in np.linspace(0, 6.28, 20): f.ball((np.cos(t) * 8.8, hy + 2.8, np.sin(t) * 8.2 - .8), 1.5, 'trim')
        f.ball((10.8, hy + 3, -3), 2.2, 'trim')
        for x in (-3.4, 0, 3): f.limb([(x, hy + 3.4, 6.8), (x * 1.2 + .8, hy + .6, 8)], [1.6, .6], H)
    elif st == 'fur':
        f.ball((0, hy + 1.2, -1.8), (9.6, 9.1, 8.4), 'coat'); r = np.random.default_rng(3)
        for t in np.linspace(-.24, 1.24, 24) * np.pi: f.ball((np.cos(t) * 8.8, hy - .8 + np.sin(t) * 8.4, 4.2 + np.sin(t) * .8), 1.9 + r.random() * .5, 'hoodc', bias=.08)
        for x in (-4, -1, 2.6): f.limb([(x, hy + 6.2, 5.6), (x * 1.3 + 1, hy + 2.6, 7.7)], [2, .8], H)
    elif st == 'hood':
        f.ball((0, hy + 1.2, -1.8), (9.8, 9.3, 8.6), 'hoodc'); f.limb([(0, hy + 8, -4), (0, hy + 6, -11)], [4, .8], 'hoodc')
        for t in np.linspace(-.18, 1.18, 22) * np.pi: f.ball((np.cos(t) * 8.4, hy - .6 + np.sin(t) * 8, 4.4 + np.sin(t) * .8), 1.5, 'hoodc', bias=.08)
        for x in (-4, -1, 2.6): f.limb([(x, hy + 6.2, 5.6), (x * 1.3 + 1, hy + 2.6, 7.7)], [2, .8], H)
FR = [dict(b=0), dict(b=1), dict(w=.25), dict(w=.5), dict(w=.75), dict(w=1.), dict(act=1), dict(hurt=1)]
YAW = [0, 68, 180]
def sheet(o):
    im = Image.new('RGBA', (CW * 8, CH * 3))
    for r, y in enumerate(YAW):
        for c, a in enumerate(FR): f, m = person(o, a); im.paste(render(f, m, CW, CH, yaw=y, pitch=16), (c * CW, r * CH))
    return im
if __name__ == '__main__':
    out = sys.argv[1]
    from multiprocessing import Pool
    def one(n): sheet(PEOPLE[n]).save(f'{out}/{n}.png', optimize=True)
    with Pool(4) as p: p.map(one, [n for n in PEOPLE if len(sys.argv) < 3 or n in sys.argv[2:]])
