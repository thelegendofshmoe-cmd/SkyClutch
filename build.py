#!/usr/bin/env python3
"""python3 build.py makes everything a player downloads, from the source files.

  battle/index.html      the dragon battle game (src/ and fusion/). Its address never changes.
  index.html             the main page: a copy of whichever game MAIN names below
  sw.js, manifest.webmanifest   offline copy, updates and install, for the whole site
  claude-page.html       the battle game for its Claude page, with no install or offline parts

To let the adventure take over the main page: put it in adventure/ (index.html plus files.json, the list of files it needs), set MAIN = 'adventure', build.
The battle game stays at battle/ with its saves, because saves belong to the site and not to a page.
Fonts are in src/fonts (both under the SIL Open Font License). Icons are drawn by test/icons.mjs."""
import base64, hashlib, json, pathlib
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
extra = []  # files the adventure needs, already in place in adventure/
if (adv / 'files.json').exists():
    extra = ['adventure/' + f for f in json.loads((adv / 'files.json').read_text())]
if MAIN == 'battle': out['index.html'] = battle('./')
else:  # the main page is the adventure's own page, told to find its files in adventure/
    out['index.html'] = (adv / 'index.html').read_text().replace('<head>', '<head>\n<base href="adventure/">', 1)
out['manifest.webmanifest'] = (src / 'manifest.webmanifest').read_text()
core = ['index.html', 'battle/index.html', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png'] + extra
sw = (src / 'sw.js').read_text().replace('/*CORE*/[]', json.dumps(core))
seen = hashlib.sha256((''.join(out.values()) + sw).encode())
for f in extra: seen.update((here / f).read_bytes())
build = seen.hexdigest()[:10]  # changes whenever anything a player gets changes
out['sw.js'] = sw
for f, t in out.items():
    (here / f).parent.mkdir(exist_ok=True); (here / f).write_text(t.replace('/*BUILD*/', build))
(here / 'claude-page.html').write_text(page.replace('<!--WEB-->\n', '').replace('/*ROOT*/', '').replace('/*BUILD*/', ''))
print('build', build, 'main page:', MAIN, len(page) // 1024, 'KB')
