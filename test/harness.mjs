// Plays the real index.html without a browser: jsdom for the page, Skia (the drawing engine Chrome uses) for the canvas.
// Needs: npm i jsdom @napi-rs/canvas
import { JSDOM } from 'jsdom'; import { createCanvas, GlobalFonts } from '@napi-rs/canvas'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const dir = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
for (const [f, n] of [['grenze-gotisch-700', 'Grenze Gotisch'], ['alegreya-sans-500', 'Alegreya Sans'], ['alegreya-sans-700', 'Alegreya Sans'], ['alegreya-sans-800', 'Alegreya Sans']]) GlobalFonts.registerFromPath(`${dir}/src/fonts/${f}.woff2`, n);
export function open({ page = 'index.html', w = 390, h = 780, dpr = 1.5, store = {}, seed = 1, claude, blind } = {}) { // blind: skip the drawing, for long automatic play
  let html = fs.readFileSync(dir + '/' + page, 'utf8').replace(/@font-face\{[^}]*\}/g, ''); const at = html.lastIndexOf('}\n</script>');
  html = html.slice(0, at) + ';window.T={drawDragon,TYPES,pose,HITS,get S(){return S},set S(v){S=v},get B(){return B},get hits(){return hits},get scene(){return Object.keys(SCENES).find(k=>SCENES[k]===scene)},go,step,Battle,get Dialog(){return Dialog.d},get max(){return scrollMax},scroll(v){scrollY=v},W:()=>W,H:()=>H,stats,spOf,FUSION,SP,LANDS,EL,mult,save,need,EVO,addDragon,Cloud,formAt,damage,unit,winXp};' + html.slice(at);
  const errors = [], stub = new Proxy({}, { get: (o, k) => k in o ? o[k] : k === 'measureText' ? s => ({ width: String(s).length * 8 }) : /Gradient/.test(String(k)) ? () => ({ addColorStop() {} }) : () => {}, set: (o, k, v) => (o[k] = v, true) });
  const real = blind ? { width: 1, height: 1, getContext: () => stub } : createCanvas(10, 10), spare = () => blind ? { getContext: () => stub } : createCanvas(1, 1);
  const dom = new JSDOM(html, { url: 'https://example.test/', runScripts: 'dangerously', beforeParse(win) {
    let s = seed; win.Math.random = () => { s = (s * 16807 + 11) % 2147483647; return s / 2147483647; };
    Object.defineProperty(win, 'innerHeight', { value: h, writable: true }); Object.defineProperty(win, 'innerWidth', { value: w, writable: true }); win.devicePixelRatio = dpr; Object.defineProperty(win.HTMLElement.prototype, 'clientWidth', { get: () => w });
    win.requestAnimationFrame = () => 0; win.matchMedia = () => ({ matches: false }); for (const k in store) win.localStorage.setItem(k, store[k]);
    const make = win.document.createElement.bind(win.document); win.document.createElement = t => t === 'canvas' ? spare() : make(t);
    const P = win.HTMLCanvasElement.prototype; P.getContext = () => real.getContext('2d'); for (const k of ['width', 'height']) Object.defineProperty(P, k, { get: () => real[k], set: v => { real[k] = v; } });
    P.getBoundingClientRect = () => ({ left: 0, top: 0, width: win.T ? win.T.W() : 390, height: win.T ? win.T.H() : h }); P.setPointerCapture = () => {};
    win.addEventListener('error', e => errors.push(e.message + ' ' + (e.error && e.error.stack || '').split('\n')[1])); win.addEventListener('unhandledrejection', e => errors.push('' + e.reason)); if (claude) win.claude = claude;
  } });
  const win = dom.window, T = win.T; if (!T) throw new Error('page did not start: ' + errors.join('\n')); const cv = win.document.getElementById('game');
  const ev = (type, x, y) => { const e = new win.Event(type, { bubbles: true, cancelable: true }); e.clientX = x; e.clientY = y; e.pointerId = 1; cv.dispatchEvent(e); };
  const g = { win, T, errors, real,
    async run(sec, fps = 30) { for (let i = 0; i < sec * fps; i++) { T.step(1 / fps); await null; await null; await null; await new Promise(r => setImmediate(r)); } },
    shot(f) { fs.writeFileSync(f, real.toBuffer('image/png')); }, has: id => T.hits.some(h => h.id === id), ids: () => T.hits.map(h => h.id),
    async tap(id) { const h = T.hits.filter(h => h.id === id).pop(); if (!h) throw new Error('no button ' + id + ' in ' + T.scene + ': ' + g.ids()); const x = h.x + h.w / 2, y = h.y + h.h / 2; ev('pointerdown', x, y); await g.run(.07); ev('pointerup', x, y); await g.run(.1); },
    async tapAt(x, y) { ev('pointerdown', x, y); ev('pointerup', x, y); await g.run(.05); }, ev,
    store: () => ({ 'skyclutch.save.v1': win.localStorage.getItem('skyclutch.save.v1') }) };
  return g;
}
