#!/usr/bin/env python3
"""python3 build.py makes everything a player downloads.

  index.html             the main page and the installed app: the game MAIN names below
  adventure/index.html   the adventure's own page, with the install, offline and update parts added between its SITE marks
  battle/index.html      the dragon battle game (src/ and fusion/), kept safe. Nothing links to it, and it isn't part of the app
  sw.js, manifest.webmanifest   offline copy, updates and install, for the whole site
  claude-page.html       the battle game for its Claude page

The adventure's files come from adventure/ (index.html plus files.json, the list of files it needs). Its source is in adventure-source/.
To make the battle game the main page again: set MAIN = 'battle', run node test/icons_battle.mjs, and build with "python3 build.py release".
Saves belong to the site and not to a page, and each game has its own, so switching loses nothing.
Fonts are in src/fonts (both under the SIL Open Font License). Icons are drawn by test/icons.mjs."""
import base64, hashlib, json, pathlib, re, sys
MAIN = 'adventure'
here = pathlib.Path(__file__).parent; src = here / 'src'; adv = here / 'adventure'
fonts = [('Grenze Gotisch', 700, 'grenze-gotisch-700'), ('Alegreya Sans', 500, 'alegreya-sans-500'), ('Alegreya Sans', 700, 'alegreya-sans-700'), ('Alegreya Sans', 800, 'alegreya-sans-800')]
css = '\n'.join(f'@font-face{{font-family:"{n}";font-weight:{w}{" 900" if w == 800 else ""};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode((src / "fonts" / (f + ".woff2")).read_bytes()).decode()}) format("woff2")}}' for n, w, f in fonts)
parts = [src / '1-art.js', src / '2-data.js', here / 'fusion' / 'fusion.js'] + [src / n for n in ('3-paint.js', '4-game.js', '5a-moves.js', '5b-effects.js', '5-battle.js', '6a-move.js', '6b-app.js', '6-screens.js', '7-boot.js')]
page = (src / 'page.html').read_text().replace('/*FONTS*/', css).replace('/*GAME*/', '\n'.join(p.read_text() for p in parts))
NAME = 'Lanternkin' if MAIN == 'adventure' else 'Skyclutch'
ABOUT = 'A creature adventure in a lantern-lit pixel world. A free game for your phone.' if MAIN == 'adventure' else 'Hatch, tame, battle, evolve and merge dragons. A free game for your phone.'
head = lambda root: f'''<meta name="description" content="{ABOUT}">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="{NAME}">
<link rel="manifest" href="{root}manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="{root}icons/icon-192.png">
<link rel="apple-touch-icon" href="{root}icons/icon-180.png">'''
battle = lambda root: page.replace('<!--WEB-->', head(root)).replace('/*ROOT*/', root)

alone = page.replace('<!--WEB-->\n', '').replace('/*ROOT*/', '').replace('/*BUILD*/', '')  # the battle game by itself, with no install or offline parts
out = {'battle/index.html': battle('../') if MAIN == 'battle' else alone}
extra = []; release = 'release' in sys.argv or MAIN == 'adventure'
UPDATE = """<script>
addEventListener('load', () => { // offline copy, and a new version only when the game says nothing would be lost
  const sw = navigator.serviceWorker, calm = () => { try { return !window.SKY || !SKY.calm || SKY.calm(); } catch { return true; } }; if (!sw || location.protocol !== 'https:') return; let newer = false;
  sw.addEventListener('message', e => { const b = e.data && e.data.skyclutch; if (typeof b === 'string' && b !== '/*BUILD*/') newer = true; }); setInterval(() => { if (newer && calm()) { newer = false; location.reload(); } }, 700);
  sw.register('../sw.js', { scope: '../' }).then(r => { document.addEventListener('visibilitychange', () => { if (!document.hidden) r.update().catch(() => {}); }); return r.update(); }).catch(() => {});
});
{ // an Install button in the corner of the title screen, only while the phone offers it. On iPhone it says where to tap
  const app = (() => { try { return navigator.standalone || matchMedia('(display-mode: standalone)').matches; } catch { return false; } })(), ios = !app && /iPhone|iPad|iPod/.test(navigator.userAgent); let offer = null;
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); offer = e; }); addEventListener('appinstalled', () => { offer = null; });
  if (app) try { navigator.storage.persist().catch(() => {}); } catch {} // ask the phone not to clear the save
  addEventListener('load', () => {
    const b = document.createElement('button'); b.id = 'install'; b.hidden = true; b.textContent = 'Install app';
    b.style.cssText = 'position:fixed;top:calc(12px + env(safe-area-inset-top,0px));right:calc(12px + env(safe-area-inset-right,0px));margin:0;max-width:min(300px,90vw);z-index:2;background:#4d7f35;border:2px solid #d9ad5e';
    b.onclick = () => { if (offer) { const p = offer; offer = null; p.prompt(); } else b.textContent = 'Tap Share in Safari, then Add to Home Screen'; }; document.body.append(b);
    const home = () => { try { return document.getElementById('msg').hidden && document.getElementById('box').hidden && G.mode === 'title' && Title.step === 'home' && !G.menu; } catch { return false; } };
    setInterval(() => { b.hidden = !((offer || ios) && home()); }, 300);
  });
}
</script>"""
if release and (adv / 'index.html').exists():
    t = re.sub(r'<!--SITE-->.*?<!--/SITE-->\n?', '', (adv / 'index.html').read_text(), flags=re.S)
    assert t.count('<head>') == 1, 'adventure/index.html needs one plain <head>'
    out['adventure/index.html'] = t.replace('<head>', '<head>\n<!--SITE-->\n<meta charset="utf-8">\n' + head('../') + '\n' + UPDATE + '\n<!--/SITE-->', 1)
    files = [f for f in json.loads((adv / 'files.json').read_text()) if f != 'index.html']; assert all((adv / f).is_file() and '..' not in f for f in files), 'a file in files.json is missing'
    for f in files:  # ask for each file by its contents, so a new page never meets old pictures and an unchanged file is not downloaded again
        name = f + '?b=' + hashlib.sha256((adv / f).read_bytes()).hexdigest()[:10]; extra.append('adventure/' + name)
        p = re.compile(r'(["\'])(?:\./)?' + re.escape(f) + r'(?:\?b=\w+)?\1'); assert p.search(out['adventure/index.html']), f + ' is not named in the page'
        out['adventure/index.html'] = p.sub(lambda m: m[1] + name + m[1], out['adventure/index.html'])
if MAIN == 'battle': out['index.html'] = battle('./')
else:  # the main page is the adventure's own page, told to find its files in adventure/
    out['index.html'] = out['adventure/index.html'].replace('<head>', '<head>\n<base href="adventure/">', 1)
out['manifest.webmanifest'] = re.sub(r'"src": "(icons/[\w-]+\.png)"', lambda m: f'"src": "{m[1]}?b={hashlib.sha256((here / m[1]).read_bytes()).hexdigest()[:10]}"', (src / ('manifest.webmanifest' if MAIN == 'adventure' else 'manifest-battle.webmanifest')).read_text())  # phones only notice a new icon when its address changes
core = ['index.html', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png'] + (['battle/index.html'] if MAIN == 'battle' else []) + (['adventure/index.html'] if 'adventure/index.html' in out else [])
sw = (src / 'sw.js').read_text().replace('/*CORE*/[]', json.dumps(core)).replace('/*EXTRA*/[]', json.dumps(extra))
seen = hashlib.sha256((''.join(out.values()) + sw).encode())
build = seen.hexdigest()[:10]  # changes whenever anything a player gets changes
out['sw.js'] = sw
for f, t in out.items():
    (here / f).parent.mkdir(exist_ok=True); (here / f).write_text(t.replace('/*BUILD*/', build))
(here / 'claude-page.html').write_text(alone)
print('build', build, 'main page:', MAIN, len(out['index.html']) // 1024, 'KB')
