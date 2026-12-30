"""Parts for building creatures. A creature is a function (f, m, form, a): it adds parts to the figure f and colours to m.
form is 0, 1 or 2. a is the pose: w walk step, up/fwd body shift, head lift, mouth 0..1, hurt, flap -1..1, t idle time.
Sheet: 3 rows (toward you, right, away) and 8 columns: stand, breathe, step, step, draw back, strike, breath, hurt."""
import numpy as np
from sculpt import *
CELL = [56, 80, 112]; FOOT = [5, 6, 8]
V = lambda *a: np.array(a, float)
POSES = [dict(t=0), dict(t=1), dict(w=.25, t=0), dict(w=.75, t=1), dict(back=1, t=0), dict(lunge=1, mouth=1), dict(cast=1, mouth=1), dict(hurt=1)]
class B:
    """A figure being built, at one size, with one pose."""
    def __init__(s, form, a, size=1.0):
        s.f = Fig(); s.m = {}; s.ns = ''; s.form = form; s.a = a; s.k = size; s.w = a.get('w'); s.t = a.get('t', 0); s.mouth = a.get('mouth', 0); s.hurt = a.get('hurt', 0)
        s.sw = np.sin(s.w * 2 * np.pi) if s.w is not None else 0; g = 1 - .8 * (s.t if s.w is None else 0)
        s.off = V(0, (1.2 if s.w is not None else 0) - .6 * s.t * (s.w is None), 0) + a.get('back', 0) * V(0, -1.2, -3.4) + a.get('lunge', 0) * V(0, 1.4, 5) + s.hurt * V(0, -1.4, -2.4) + a.get('cast', 0) * V(0, 1, 0)
        s.head = a.get('back', 0) * V(0, 1.6, -2) + a.get('lunge', 0) * V(0, -2.2, 3) + a.get('cast', 0) * V(0, 2.4, -.4) + s.hurt * V(0, -2, -1) + V(0, -.5 * s.t, 0) * (s.w is None)
        s.flap = a.get('flap', [.1, -.35][int(s.t)] if s.w is None else (.7 if s.w < .5 else -.6)) + a.get('back', 0) * .7 + a.get('lunge', 0) * -.8 + a.get('cast', 0) * .9
        s.tail = [-.4, .5][int(s.t)] + a.get('lunge', 0) * 1.2 + a.get('back', 0) * -.8
    def mat(s, **k):
        for n, c in k.items(): s.m[s.ns + n] = c if isinstance(c, tuple) else (glow(c[1:]),) if c[0] == '*' else ramp(c)
        return s
    def glow(s, n, a, b='#ffffff'): s.m[s.ns + n] = (glow(a, b),); return s
    def pt(s, k):
        if k.get('paint') and s.ns: f, ns = k['paint'], s.ns; k['paint'] = lambda P, N: [(ns + n, c) for n, c in f(P, N)]
        return k
    def ball(s, c, r, m, **k): s.f.ball(V(*c) * s.k, np.array(r, float) * s.k, s.ns + m, **s.pt(k)); return s
    def limb(s, p, r, m, **k): s.f.limb([V(*q) * s.k for q in p], np.array(r, float) * s.k, s.ns + m, **s.pt(k)); return s
    def tri(s, a, b, c, m, bias=0): s.f.tri(V(*a) * s.k, V(*b) * s.k, V(*c) * s.k, s.ns + m, bias); return s
    def quad(s, a, b, c, d, m, bias=0): return s.tri(a, b, c, m, bias).tri(a, c, d, m, bias)
    def mark(s, p, face, rows, pal, slack=3): s.f.mark(V(*p) * s.k, face, rows, pal, slack); return s
    # ---- shared parts ----
    def leg(s, x, y, z, i, m, r=2.6, foot=None, claw=None, bend=1.2, out=1.1, low=1.7):
        sw = s.sw * (1 if i in (0, 3) else -1); dz = sw * 3.4; up = max(0, -sw) * 1.4; o = s.off
        hip = V(x, y, z) + o; kn = V(x * out, (y + low) * .5 + up, z + dz * .4 + bend + o[2] * .5); ft = V(x * out, low + up, z + dz + .4)
        s.limb([hip, kn, ft], [r * 1.18, r * .92, r * .86], m); s.ball(ft + V(0, -.3, .9), (r * 1.05, r * .72, r * 1.32), foot or m)
        if claw:
            for c in (-1, 0, 1): s.limb([ft + V(c * r * .55, -.7, r * 1.5), ft + V(c * r * .7, -1.2, r * 2.15)], [.8, .3], claw)
    def eyes(s, h, x, y, z, col='#3a8f5a', big=0, face=.75, glowing=False, lid=None):
        """Pairs of eyes placed on a head at h. big adds rows for the larger forms."""
        K, W, C = '#1c1228', '#ffffff', ('*' if glowing else '') + col; p = {'K': K, 'W': W, 'C': C, 'L': lid or K, 'c': C}
        for q in (-1, 1):
            if s.hurt: r = ['KK.', '.KK', 'KK.'] if q < 0 else ['.KK', 'KK.', '.KK']
            elif s.form == 0 and not big: r = ['KW', 'KK', 'CC'] if q < 0 else ['WK', 'KK', 'CC']
            elif s.form == 1 or big == 1: r = ['LL..', 'KWL.', 'KKC.', '.CC.'] if q < 0 else ['..LL', '.LWK', '.CKK', '.CC.']
            else: r = ['LLL..', '.WKLL', '.KKC.', '..CC.'] if q < 0 else ['..LLL', 'LLKW.', '.CKK.', '.CC..']
            s.mark(h + V(q * x, y, z), (q * face, .1, .7), r, p, 3.5)
    def spike(s, a, d, L_, r, m, bend=(0, 0, 0)): a, d, b = V(*a), V(*d), V(*bend); return s.limb([a, a + d * L_ * .5 + b * .3, a + d * L_ + b], [r, r * .62, .25], m)
    def curl(s, c, r0, turns, m, side=1, r=2, out=1.5, start=0):
        """A ram's horn."""
        q = []
        for t in np.linspace(0, 1, 16): g = start + t * turns * 2 * np.pi; R0 = r0 * (1 - t * .62); q.append(V(*c) + V(side * (out * t * 2.2 + 1), np.cos(g) * R0, -np.sin(g) * R0))
        s.limb(q, np.linspace(r, .4, 16), m, n=60)
    def wing(s, x, y, z, span, m, bone, lift=0, side=1, fingers=3, notch=.72, back=1.0, tip=None):
        """A leather wing: a shoulder, a wrist, and fingers with a skin between them."""
        g = (lift + s.flap * .55); sh = V(side * x, y, z) + s.off; wr = sh + V(side * span * .52 * np.cos(g * .7), span * (.42 + g * .5), -span * .12 * back); tips = []
        for i in range(fingers): u = i / max(1, fingers - 1); an = .95 + g * .55 - u * 1.75; tips.append(wr + V(side * np.cos(an) * span * (.62 - .16 * u), np.sin(an) * span * (.66 - .06 * u), -span * (.12 + .26 * u) * back))
        root = sh + V(side * .5, -span * .1, -span * .34); e = [*tips, root]
        for i in range(len(e) - 1): mid = wr + ((e[i] + e[i + 1]) / 2 - wr) * notch; s.tri(wr, e[i], mid, m, .06 - i * .05); s.tri(wr, mid, e[i + 1], m, .02 - i * .05)
        s.tri(sh, wr, root, m, -.06); s.limb([sh, wr], [span * .075 + .5, span * .055 + .4], bone)
        for q in tips: s.limb([wr, (wr + q) / 2 + V(0, .5, 0), q], [span * .045 + .4, span * .035 + .3, .35], bone)
        s.limb([wr, wr + V(side * span * .06, span * .14, .6)], [.9, .3], tip or bone)
    def flame(s, p, r, h, lean=(0, 0, 0), a='fire', b='core'):
        """A tongue of fire that flickers between frames."""
        p = V(*p); q = V(*lean) + V(0, 0, [-.8, .9][int(s.t)] * h * .08); s.limb([p, p + V(0, h * .45, 0) + q * .4, p + V(0, h, 0) + q], [r, r * .82, .3], a); s.limb([p + V(0, 0, r * .35), p + V(0, h * .5, r * .4) + q * .5], [r * .62, .25], b); s.limb([p + V(r * .5, 0, 0), p + V(r * .7, h * .4, 0) + q * .3], [r * .5, .25], a); s.limb([p - V(r * .5, 0, 0), p + V(-r * .8, h * .55, 0) + q * .3], [r * .5, .25], a)
    def leaf(s, a, d, L_, w, m, bias=0):
        """A pointed leaf."""
        a, d = V(*a), V(*d); d = d / np.linalg.norm(d); u = np.cross(d, V(0, .2, 1)); u /= np.linalg.norm(u) + 1e-6; p = a + d * L_ * .45; s.tri(a, p + u * w, a + d * L_, m, bias + .08); s.tri(a, a + d * L_, p - u * w, m, bias - .1)
    def shard(s, a, d, L_, w, m, n=5):
        """A crystal with flat sides."""
        a, d = V(*a), V(*d); d = d / np.linalg.norm(d); u = np.cross(d, V(.3, .1, 1)); u /= np.linalg.norm(u); v = np.cross(d, u); ring = [a + d * L_ * .62 + (u * np.cos(i / n * 6.283) + v * np.sin(i / n * 6.283)) * w for i in range(n)]; base = [a + (u * np.cos(i / n * 6.283) + v * np.sin(i / n * 6.283)) * w * .7 for i in range(n)]; tip = a + d * L_
        for i in range(n): j = (i + 1) % n; s.quad(base[i], base[j], ring[j], ring[i], m); s.tri(ring[i], ring[j], tip, m, .1)
def belly(m, y=-.25, front=None):
    def p(P, N): return [(m, (N[..., 1] < y) | ((N[..., 2] > (front or 9))))]
    return p
def stripes(m, n=.9, w=.35, axis=2, top=.1):
    def p(P, N): return [(m, (np.sin(P[..., axis] * n + np.abs(P[..., 0]) * .35) > 1 - w * 2) & (N[..., 1] > top))]
    return p
def spots(m, n=.8, w=.5, top=0):
    def p(P, N): return [(m, (np.sin(P[..., 2] * n) * np.sin(P[..., 0] * n * 1.3 + 1) * np.sin(P[..., 1] * n + 2) > w) & (N[..., 1] > top))]
    return p
def both(*fs):
    def p(P, N): return [x for f in fs for x in f(P, N)]
    return p
def quadruped(b, f, body='body', bel='belly', long=1, fat=1, neck=(6, 5), legs=(4.6, 7, -6.5), legr=2.6, leglen=0, claw='claw', head=1.0, hsize=6.2, snout=(3.9, 3, 4.4), jaw=0, paint=None, tail=(15, 6, 3.2), foot=None, tailcurl=1, hy=0):
    """A four-legged body with a neck, a head and a tail. Returns the places to hang features on."""
    o, L_ = b.off, leglen; y = 12.5 + L_; pt = both(belly(bel, -.35), paint) if paint else belly(bel, -.35); lx, lf, lb = legs; lf, lb = lf * long, lb * long
    for i, (x, z) in enumerate([(-lx, lf), (lx, lf), (-lx, lb), (lx, lb)]): b.leg(x * fat, y - .6, z, i, body, legr, foot, claw)
    b.ball(V(0, y + .4, 0) + o, (6.4 * fat, 6 * fat, 9.6 * long), body, paint=pt); b.ball(V(0, y + 1.2, 5.6 * long) + o, (6 * fat, 6.2 * fat, 5.6), body, paint=pt); b.ball(V(0, y + .8, -5.8 * long) + o, (6 * fat, 6 * fat, 5.6), body, paint=pt)
    n0 = V(0, y + 3.6, 7.5 * long) + o; h = n0 + V(0, neck[0], neck[1]) + b.head + V(0, hy, 0); mid = (n0 + h) / 2 + V(0, .6, -1.2); b.limb([n0, mid, h], [4.8 * fat, 4 * fat ** .5, 3.9], body, paint=pt)
    H = hsize * head; b.ball(h + V(0, .8, .4), (H, H * .93, H), body, paint=paint); s = V(0, -H * .16, H * .72); q = b.mouth
    b.ball(h + s, V(*snout) * head, body, paint=belly(bel, -.1)); b.ball(h + s + V(0, -1.4 * head - 1.6 * q, -.4 - q * .3), V(snout[0] * .86 + jaw, snout[1] * .62 + jaw * .5, snout[2] * .92 + jaw * .6) * head, bel)
    if q: b.m.setdefault(b.ns + 'gum', ramp('#8a2438')); b.ball(h + s + V(0, -1.1 * head, .5), V(snout[0] * .74, 1.3, snout[2] * .86) * head, 'gum')
    for x in (-1, 1): b.mark(h + s + V(x * 1.5 * head, snout[1] * .45 * head, snout[2] * .82 * head), (x * .2, .3, 1), ['n'], {'n': '#2a1830'}, 3)
    t0 = V(0, y + 1, -9.4 * long) + o * .7; tl, tr, tu = tail[0], tail[1], tail[2]; sw = b.tail; T = [t0, t0 + V(sw * .8, -tl * .10, -tl * .32), t0 + V(sw * 2, tl * .02 * tailcurl, -tl * .66), t0 + V(sw * 3.2, tl * .34 * tailcurl, -tl * .92)]
    b.limb(T, [tr * .62, tr * .5, tr * .36, tr * .2], body, paint=belly(bel, -.4)); return dict(h=h, H=H, y=y, o=o, tip=T[-1], tail=T, snout=h + s, back=y + 6 * fat, L=long)
def anchors(h, H, y, o, back, tip, L=1, **k): return dict(h=h, H=H, y=y, o=o, back=back, tip=tip, L=L, tail=k.get('tail') or [tip, tip, tip, tip], **{a: c for a, c in k.items() if a != 'tail'})
class Kind:
    """A family: body(b, f) builds the animal and returns its anchor points, feat(b, f, q) hangs its feature on any body."""
    def __init__(s, body, feat, main, patt, rank=5): s.body, s.feat, s.main, s.patt, s.rank = body, feat, main, patt, rank
    def __call__(s, b, f): q = s.body(b, f); s.feat(b, f, q)
def fused(A, B_):
    """The body and feature of one, the colours blended, and the feature of the other."""
    def fn(b, f):
        q = A.body(b, 2); A.feat(b, 2, q)
        for n in ('body', 'fur', 'shell'):
            if n in b.m: b.m[n] = ramp(blend(A.main, B_.main, .34))
        for n in ('patt', 'belly2'):
            if n in b.m: b.m[n] = ramp(B_.main)
        b.ns = 'z_'; q2 = dict(q); q2['fused'] = 1; B_.feat(b, 2, q2); b.ns = ''
    return fn
def blend(a, b, t): x = mix(hexrgb(a), hexrgb(b), t); return '#%02x%02x%02x' % tuple(int(v) for v in np.clip(x, 0, 255))
def sheet(fn, form, size=1.0, poses=None):
    from PIL import Image
    c = CELL[min(form, 2)]; im = Image.new('RGBA', (c * 8, c * 3)); FY = [-22, 62, 158]
    for r, yaw in enumerate(FY):
        for i, a in enumerate(POSES):
            if poses and (r, i) not in poses: continue
            b = B(min(form, 2), a, size); fn(b, min(form, 2)); up = getattr(b, 'up', 0); im.paste(render(b.f, b.m, c, c, yaw=yaw, pitch=15, foot=FOOT[min(form, 2)], shift=(0, up)), (i * c, r * c))
    return im
