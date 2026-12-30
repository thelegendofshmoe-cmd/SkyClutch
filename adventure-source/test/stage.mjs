// Runs the game's own code in Node with a software WebGL, so real frames can be looked at without a browser.
// Needs: npm i gl @napi-rs/canvas   Run under: xvfb-run -a node test/<file>
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const here = path.dirname(new URL(import.meta.url).pathname), root = path.join(here, '..'); const req = createRequire(process.env.MODS || process.cwd() + '/'); const createGL = req('gl'), { createCanvas, loadImage, GlobalFonts } = req('@napi-rs/canvas');
export const FILES = JSON.parse(fs.readFileSync(path.join(root, 'src/order.json')));
for (const [f, n] of [['grenze-gotisch-700', 'Grenze Gotisch'], ['alegreya-sans-500', 'Alegreya Sans'], ['alegreya-sans-700', 'Alegreya Sans'], ['alegreya-sans-800', 'Alegreya Sans']]) try { GlobalFonts.registerFromPath(path.join(root, '../src/fonts/' + f + '.woff2'), n); } catch {}
globalThis.window = globalThis;
export async function stage(w, h, names, extra = '', dpr = 1) {
  const gl = createGL(w, h, { preserveDrawingBuffer: true, antialias: false }); const pics = {}; for (const f of fs.readdirSync(path.join(root, 'sheets')).filter(f => f.endsWith('.png'))) { const im = await loadImage(path.join(root, 'sheets', f)), c = createCanvas(im.width, im.height), x = c.getContext('2d'); x.drawImage(im, 0, 0); pics[f.slice(0, -4)] = { w: im.width, h: im.height, canvas: c, data: new Uint8Array(x.getImageData(0, 0, im.width, im.height).data) }; } pics.white = { w: 1, h: 1, data: new Uint8Array([255, 255, 255, 255]) };
  const kv = new Map(); const uiC = createCanvas(w, h), plat = { gl, w, h, dpr, uw: w / dpr, uh: h / dpr, uiW: w, store: { getItem: k => kv.get(k) ?? null, setItem: (k, v) => kv.set(k, String(v)) }, kv, ui: uiC.getContext('2d'), uiC, flora: JSON.parse(fs.readFileSync(path.join(root, 'sheets/flora.json'))), pixels: n => { if (!pics[n]) throw Error('no picture ' + n); return pics[n]; }, canvas: createCanvas };
  const src = FILES.map(f => fs.readFileSync(path.join(root, 'src', f), 'utf8')).join('\n'); const G = new Function('plat', src + '\n' + extra + `\n;return {${names}, plat};`)(plat);
  const shot = file => { const d = new Uint8Array(w * h * 4); gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.readPixels(0, 0, w, h, gl.RGBA, gl.UNSIGNED_BYTE, d); const c = createCanvas(w, h), x = c.getContext('2d'), id = x.createImageData(w, h); for (let y = 0; y < h; y++) id.data.set(d.subarray((h - 1 - y) * w * 4, (h - y) * w * 4), y * w * 4); for (let i = 3; i < id.data.length; i += 4) id.data[i] = 255; x.putImageData(id, 0, 0); x.drawImage(uiC, 0, 0); fs.writeFileSync(file, file.endsWith('.jpg') ? c.toBuffer('image/jpeg', 90) : c.toBuffer('image/png')); };
  return { ...G, gl, shot };
}
