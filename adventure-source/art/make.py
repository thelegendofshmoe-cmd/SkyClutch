"""python3 make.py <out folder> [names]: draws every creature sheet. Files are named b_<id><form>.png"""
import sys, importlib, glob, os
from multiprocessing import Pool
import beast
def mods():
    r = {}
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'beasts*.py'))): m = importlib.import_module(os.path.basename(f)[:-3]); r.update({k: (v, m.SIZE.get(k, [1, 1.25, 1.5])) for k, v in m.BEASTS.items()})
    return r
def one(q): n, f, out = q; fn, s = mods()[n]; im = beast.sheet(fn, f, s[f]); im.save(f'{out}/b_{n}{f}.png', optimize=True); return n, f
if __name__ == '__main__':
    out, only = sys.argv[1], sys.argv[2:]
    with Pool(4) as p:
        for r in p.imap_unordered(one, [(n, f, out) for n in mods() if not only or n in only for f in range(3)]): pass
