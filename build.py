#!/usr/bin/env python3
"""python3 build.py makes everything a player downloads, from the source files.

  battle/index.html      the dragon battle game (src/ and fusion/). Its address never changes.
  index.html             the main page: a copy of whichever game MAIN names below
  sw.js, manifest.webmanifest   offline copy, updates and install, for the whole site
  claude-page.html       the battle game for its Claude page, with no install or offline parts

To let the adventure take over the main page: put it in adventure/ (index.html plus files.json, the list of files it needs), set MAIN = 'adventure', build.
The battle game stays at battle/ with its saves, because saves belong to the site and not to a page.
"python3 build.py release" also puts the install, offline and update parts into adventure/index.html (between its SITE marks) and
adds the adventure's files to the offline copy. Plain "python3 build.py" leaves adventure/ alone.
Fonts are in src/fonts (both under the SIL Open Font License). Icons are drawn by test/icons.mjs."""
import base64, hashlib, json, pathlib, re, sys
MAIN = 'battle'
here = pathlib.Path(__file__).parent; src = here / 'src'; adv = here / 'adventure'
fonts = [('Grenze Gotisch', 700, 'grenze-gotisch-700'), ('Alegreya Sans', 500, 'alegreya-sans-500'), ('Alegreya Sans', 700, 'alegreya-sans-700'), ('Alegreya Sans', 800, 'alegreya-sans-800')]
css = '\n'.join(f'@font-face{{font-family:"{n}";font-weight:{w}{" 900" if w == 800 else ""};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode((src / "fonts" / (f + ".woff2")).read_bytes()).decode()}) format("woff2")}}' for n, w, f in fonts)
parts = [src / '1-art.js', src / '2-data.js', here / 'fusion' / 'fusion.js'] + [src / n for n in ('3-paint.js', '4-game.js', '5a-moves.js', '5b-effects.js', '5-battle.js', '6a-move.js', '6b-app.js', '6-screens.js', '7-boot.js')]
page = (src / 'page.html').read_text().replace('/*FONTS*/', css).replace('/*GAME*/', '\n'.join(p.read_text() for p in parts))
head = lambda root: f'''<meta name="description" content="Hatch, tame, battle, evolve and merge dragons. A free game for your phone.">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Skyclutch">
<link rel="manifest" href="{root}manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="{root}icons/icon-192.png">
<link rel="apple-touch-icon" href="{root}icons/icon-180.png">'''
battle = lambda root: page.replace('<!--WEB-->', head(root)).replace('/*ROOT*/', root)

out = {'battle/index.html': battle('../')}
extra = []; release = 'release' in sys.argv or MAIN == 'adventure'
UPDATE = """<script>
addEventListener('load', () => { // offline copy, and a new version only when the game says nothing would be lost
  const sw = navigator.serviceWorker, calm = () => { try { return !window.SKY || !SKY.calm || SKY.calm(); } catch { return true; } }; if (!sw || location.protocol !== 'https:') return; let newer = false;
  sw.addEventListener('message', e => { const b = e.data && e.data.skyclutch; if (typeof b === 'string' && b !== '/*BUILD*/') newer = true; }); setInterval(() => { if (newer && calm()) { newer = false; location.reload(); } }, 700);
  sw.register('../sw.js', { scope: '../' }).then(r => { document.addEventListener('visibilitychange', () => { if (!document.hidden) r.update().catch(() => {}); }); return r.update(); }).catch(() => {});
});
</script>"""
if release and (adv / 'index.html').exists():
    t = re.sub(r'<!--SITE-->.*?<!--/SITE-->\n?', '', (adv / 'index.html').read_text(), flags=re.S)
    assert t.count('<head>') == 1, 'adventure/index.html needs one plain <head>'
    out['adventure/index.html'] = t.replace('<head>', '<head>\n<!--SITE-->\n' + head('../') + '\n' + UPDATE + '\n<!--/SITE-->', 1)
    files = [f for f in json.loads((adv / 'files.json').read_text()) if f != 'index.html']; assert all((adv / f).is_file() and '..' not in f for f in files), 'a file in files.json is missing'
    for f in files:  # ask for each file by its contents, so a new page never meets old pictures and an unchanged file is not downloaded again
        name = f + '?b=' + hashlib.sha256((adv / f).read_bytes()).hexdigest()[:10]; extra.append('adventure/' + name)
        p = re.compile(r'(["\'])(?:\./)?' + re.escape(f) + r'(?:\?b=\w+)?\1'); assert p.search(out['adventure/index.html']), f + ' is not named in the page'
        out['adventure/index.html'] = p.sub(lambda m: m[1] + name + m[1], out['adventure/index.html'])
if MAIN == 'battle': out['index.html'] = battle('./')
else:  # the main page is the adventure's own page, told to find its files in adventure/
    out['index.html'] = out['adventure/index.html'].replace('<head>', '<head>\n<base href="adventure/">', 1)
out['manifest.webmanifest'] = (src / 'manifest.webmanifest').read_text()
core = ['index.html', 'battle/index.html', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png'] + (['adventure/index.html'] if 'adventure/index.html' in out else [])
sw = (src / 'sw.js').read_text().replace('/*CORE*/[]', json.dumps(core)).replace('/*EXTRA*/[]', json.dumps(extra))
seen = hashlib.sha256((''.join(out.values()) + sw).encode())
build = seen.hexdigest()[:10]  # changes whenever anything a player gets changes
out['sw.js'] = sw
for f, t in out.items():
    (here / f).parent.mkdir(exist_ok=True); (here / f).write_text(t.replace('/*BUILD*/', build))
(here / 'claude-page.html').write_text(page.replace('<!--WEB-->\n', '').replace('/*ROOT*/', '').replace('/*BUILD*/', ''))
print('build', build, 'main page:', MAIN, len(page) // 1024, 'KB')
