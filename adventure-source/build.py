#!/usr/bin/env python3
"""python3 build.py joins src/ and sheets/ into index.html (the game) and art.js (its pictures), and lists them in files.json.
To swap a picture, draw over the PNG in sheets/ (same size, same grid) and run this again. See README.md for the grids."""
import base64, json, pathlib
here = pathlib.Path(__file__).parent; src = here / 'src'; fd = here.parent / 'src' / 'fonts'
if not fd.exists(): fd = here / 'fonts'
fonts = [('Grenze Gotisch', 700, 'grenze-gotisch-700'), ('Alegreya Sans', 500, 'alegreya-sans-500'), ('Alegreya Sans', 700, 'alegreya-sans-700'), ('Alegreya Sans', 800, 'alegreya-sans-800')]
css = '\n'.join(f'@font-face{{font-family:"{n}";font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode((fd / (f + ".woff2")).read_bytes()).decode()}) format("woff2")}}' for n, w, f in fonts)
code = '\n'.join((src / f).read_text() for f in json.loads((src / 'order.json').read_text()) + ['boot.js']); assert '</script' not in code
(here / 'index.html').write_text((src / 'page.html').read_text().replace('/*FONTS*/', css).replace('/*GAME*/', code).replace('<!--WEB-->', ''))
import hashlib, io, os, tempfile
from concurrent.futures import ProcessPoolExecutor
CACHE = pathlib.Path(tempfile.gettempdir()) / 'skyclutch-webp'; CACHE.mkdir(exist_ok=True)
def small(p):  # the same picture as WebP, pixel for pixel; about half the size of the PNG. Kept in a temporary folder so the next build is quick
    from PIL import Image
    raw = p.read_bytes(); c = CACHE / (hashlib.sha1(raw).hexdigest() + '.webp')
    if not c.exists(): im = Image.open(io.BytesIO(raw)).convert('RGBA'); q = c.with_suffix(f'.{os.getpid()}'); im.save(q, 'WEBP', lossless=True, exact=p.parent.name != 'merged', quality=100, method=5); assert p.parent.name == 'merged' or Image.open(q).convert('RGBA').tobytes() == im.tobytes(), p; q.replace(c)
    return p.stem, base64.b64encode(c.read_bytes()).decode()
def pack(L):
    with ProcessPoolExecutor(4) as ex: return dict(ex.map(small, L, chunksize=8))
art = pack(sorted((here / 'sheets').glob('*.png')))
(here / 'art.js').write_text('// The pictures in sheets/, packed by build.py\nconst FLORA_ = ' + (here / 'sheets' / 'flora.json').read_text() + ';\nconst ART = {\n' + ',\n'.join(f'{json.dumps(k)}:"{v}"' for k, v in art.items()) + '\n};\n')
import re
kind = dict(re.findall(r"^sp\('(\w+)', \[.*?\], '(\w+)'", (src / 'data.js').read_text(), re.M)); ids = sorted(kind); need = [f'm_{a}_{b}' for i, a in enumerate(ids) for b in ids[i + 1:] if kind[a] != kind[b]]; miss = [n for n in need if not (here / 'sheets' / 'merged' / (n + '.png')).exists()]; assert not miss, ('merged pictures not drawn yet', miss)
both = pack([p for p in sorted((here / 'sheets' / 'merged').glob('*.png')) if p.stem in set(need)])
(here / 'art2.js').write_text('// Merged creatures, packed by build.py. The game starts without waiting for this file\nwindow.ART2 = {\n' + ',\n'.join(f'{json.dumps(k)}:"{v}"' for k, v in both.items()) + '\n};\n')
(here / 'files.json').write_text(json.dumps(['index.html', 'art.js', 'art2.js'])); print('index.html', (here / 'index.html').stat().st_size // 1024, 'KB, art.js', (here / 'art.js').stat().st_size // 1024, 'KB,', len(art), 'pictures, art2.js', (here / 'art2.js').stat().st_size // 1024, 'KB,', len(both), 'merged')
