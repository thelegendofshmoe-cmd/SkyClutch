"""python3 art/ship.py sheets: the Loose String, a fishing boat hung under a paper lantern as big as a house.
ship.png has cells of 144 x 144: eight directions across (the bow towards you, then turning to the right), and two rows, flying and tied up"""
import sys
from beast import *
from spots import B
from PIL import Image
W = H = 144
def ship(b, tied):
    b.mat(w='#9a6a48', w2='#7a5040', d='#5a3a34', r='#c9b08a', t='#e0b060', c='#d8705a', c2='#fff0d0', n='#4a7a9a'); b.glow('g', '#ffb24a', '#fff2c0'); b.glow('g2', '#f08a3a', '#ffd890'); b.glow('lamp', '#ffd070', '#ffffff')
    y0 = 16  # the boat: round ribs from the stern to the bow, open at the top
    for k in np.linspace(-1, 1, 23):
        z = k * 33; w = 13.4 * (1 - abs(k) ** 2.6) ** .6 + .6; lift = 9 * max(0, abs(k) - .45) ** 1.5 * 2.2
        P = [V(-w, y0 + 13 + lift, z), V(-w * .92, y0 + 6 + lift * .8, z), V(-w * .5, y0 + 1 + lift * .6, z), V(0, y0 - 1 + lift * .5, z), V(w * .5, y0 + 1 + lift * .6, z), V(w * .92, y0 + 6 + lift * .8, z), V(w, y0 + 13 + lift, z)]
        b.limb(P, [2.2] * 7, 'w' if int((k + 1) * 11.5) % 2 else 'w2')
    for s in (-1, 1): b.limb([V(s * (13.4 * (1 - abs(k) ** 2.6) ** .6 + .8), y0 + 14.6 + 9 * max(0, abs(k) - .45) ** 1.5 * 2.2, k * 33.4) for k in np.linspace(-1, 1, 15)], [1.7] * 15, 't')
    for z in np.linspace(-24, 24, 9): b.limb([V(-10, y0 + 7, z), V(10, y0 + 7, z)], [3.2, 3.2], 'r')
    b.limb([V(0, y0 + 10, 31), V(0, y0 + 24, 38), V(0, y0 + 25, 43)], [2.4, 1.8, 1], 'd'); b.ball(V(0, y0 + 21, 43), (2.8, 3.4, 2.8), 'lamp')
    b.limb([V(0, y0 + 14, -30), V(0, y0 + 26, -35)], [1.6, 1.2], 'd'); [b.tri(V(0, y0 + 25, -34), V(s * 11, y0 + 31, -45), V(s * 9, y0 + 14, -46), 'c' if s > 0 else 'c2') for s in (-1, 1)]; [b.tri(V(0, y0 + 25, -34.5), V(s * 9, y0 + 14, -46.5), V(0, y0 + 12, -46.5), 'c2' if s > 0 else 'c') for s in (-1, 1)]
    b.limb([V(0, y0 + 13, -20), V(0, y0 + 19, -20)], [1.2, 1.2], 'd'); b.limb([V(np.cos(a) * 5, y0 + 21 + np.sin(a) * 5, -20) for a in np.linspace(0, 6.3, 15)], [1] * 15, 't')
    cy, R, HY = 88, 31, 34  # the great lantern
    def paint(P, N): a = np.arctan2(P[..., 0], P[..., 2]); y = (P[..., 1] - cy) / HY; return [('g2', (np.sin(a * 6) > .1)), ('c', np.abs(np.sin(a * 6)) < .13), ('c', np.abs(y + .12) < .035), ('n', np.abs(y - .62) < .05), ('n', np.abs(y + .72) < .05)]
    b.ball(V(0, cy, 0), (R, HY, R), 'g', paint=paint); b.ball(V(0, cy + HY - 1, 0), (9, 3.4, 9), 'c'); b.ball(V(0, cy + HY + 3, 0), (2.2, 3, 2.2), 't'); b.limb([V(np.cos(a) * 11, cy - HY + 2, np.sin(a) * 11) for a in np.linspace(0, 6.3, 19)], [2.2] * 19, 'c')
    b.flame(V(0, y0 + 24, 0), 4.4, 13, a='g', b='lamp'); b.ball(V(0, y0 + 21, 0), (6, 3, 6), 'd'); b.limb([V(0, y0 + 9, 0), V(0, y0 + 20, 0)], [2, 2.6], 'd')
    for sx in (-1, 1):
        for z, q in ((-23, .8), (-8, .3), (8, -.3), (23, -.8)): a = np.arctan2(z, sx * 14); b.limb([V(sx * 12.6, y0 + 15, z), V(np.cos(a) * 17, cy - HY + 12, np.sin(a) * 17)], [.7, .7], 'r')
    for i, z in enumerate((-20, -7, 7, 20)): [b.ball(V(sx * 14.6, y0 + 8.6, z), (1.9, 2.4, 1.9), 'lamp') for sx in (-1, 1)]
    P = [V(np.sin(k * 5) * 3, y0 + 20 - k * 12, -46 - k * 13) for k in np.linspace(0, 1, 7)]  # a kite's tail
    b.limb(P, [.7] * 7, 'r'); [b.limb([p + V(-3, 1.5, 0), p, p + V(3, 1.5, 0)], [1.3, .7, 1.3], 'c' if i % 2 else 'n') for i, p in enumerate(P[1:])]
    if tied: [b.limb([V(sx * 1 + 13.4 + 1.4, y0 + 13, z), V(17 + sx * 0, 0, z)], [.8, .8], 'r') for sx in (0,) for z in (-3.4, 3.4)]; [b.limb([V(16 + k * .4, y0 + 10 - k * 6, -3.4), V(16 + k * .4, y0 + 10 - k * 6, 3.4)], [1, 1], 't') for k in range(5)]
if __name__ == '__main__':
    im = Image.new('RGBA', (W * 8, H * 2))
    for r in (0, 1):
        for c in range(8): b = B(1, dict(t=0), 1.0); ship(b, r); im.paste(render(b.f, b.m, W, H, yaw=-45 * c, pitch=22, foot=16), (W * c, H * r))
    im.save(sys.argv[1] + '/ship.png', optimize=True); print(im.size)
