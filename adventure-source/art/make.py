"""python3 make.py <out folder> [names]: draws every creature sheet. Files are named b_<id><form>.png"""
import sys, importlib, glob, os
from multiprocessing import Pool
import beast
def mods():
    r = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'beasts*.py'))): m = importlib.import_module(os.path.basename(f)[:-3]); r.update({k: (v, getattr(m, 'SIZE', {}).get(k, [1, 1.25, 1.5])) for k, v in m.BEASTS.items()})
    return r
def pair(q):  # a merged creature: the heavier one gives the body
    a, b, out = q; M = mods(); (A, sa), (B, sb) = M[a], M[b]
    if B.rank > A.rank: A, sa = B, sb; first = b
    else: first = a
    other = M[b if first == a else a][0]; im = beast.sheet(beast.fused(A, other), 2, sa[2] * .97, POSES_M); im.quantize(120, method=2, dither=0).save(f'{out}/m_{a}_{b}.png', optimize=True); return a, b
POSES_M = {(1, i) for i in range(8)} | {(0, 0), (0, 2), (0, 3), (2, 0), (2, 2), (2, 3)}
def one(q): n, f, out = q; fn, s = mods()[n]; im = beast.sheet(fn, f, s[f]); im.save(f'{out}/b_{n}{f}.png', optimize=True); return n, f
if __name__ == '__main__':
    out, only = sys.argv[1], sys.argv[2:]
    if only and only[0] == 'pairs':
        import itertools; N = [n for n in mods() if isinstance(mods()[n][0], beast.Kind)]; L = [tuple(sorted(p)) + (out,) for p in itertools.combinations(N, 2)]; want = only[1:]
        L = [q for q in L if not want or '+'.join(q[:2]) in want or (want == ['new'] and not os.path.exists(f'{out}/m_{q[0]}_{q[1]}.png'))]
        with Pool(4) as p: list(p.imap_unordered(pair, L)); sys.exit()
    with Pool(4) as p:
        for r in p.imap_unordered(one, [(n, f, out) for n in mods() if not only or n in only for f in range(3)]): pass
