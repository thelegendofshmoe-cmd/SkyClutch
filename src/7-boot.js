// ---------- Start ----------
const canvas = document.getElementById('game'), live = document.getElementById('live');
let lastTell = ''; function tell(s) { if (s !== lastTell) { lastTell = s; live.textContent = s; } } // screen readers hear the battle line
let CW = 390, CH = 780, slow = 0, skip = false, prev = 0;
function size() {
  const vw = document.documentElement.clientWidth || innerWidth, vh = innerHeight; CH = vh; CW = Math.min(vw, vh * .66); W = 390; H = Math.max(560, 390 * CH / CW); const fit = Math.min(CW / W, CH / H), dpr = Math.min(devicePixelRatio || 1, 2.5);
  RES = Math.max(1, Math.min(3, fit * dpr)); canvas.style.width = W * fit + 'px'; canvas.style.height = H * fit + 'px'; canvas.width = Math.round(W * RES); canvas.height = Math.round(H * RES); cache.clear();
}
function frame(now) {
  requestAnimationFrame(frame); if (skip && (skip = !skip, 1) && slow > 40) return; if (slow > 40) skip = true; // on a slow phone, draw every other frame
  const t0 = performance.now(), dt = Math.min(.05, (now - (prev || now)) / 1000); prev = now; step(dt); const ms = performance.now() - t0; slow = clamp(slow + (ms > 13 ? 1 : -.25), 0, 80);
}
function step(dt) {
  clock += dt; sceneT += dt; const still = B && B.freeze > 0; if (still) B.freeze -= dt; runTweens(still ? 0 : dt); G.setTransform(RES, 0, 0, RES, 0, 0); hits = []; if (B && scene !== SCENES.battle && scene !== Evolve) B = null;
  scene.draw(dt); if (Dialog.d) Dialog.draw(dt); if (fadeIn > 0) { G.fillStyle = alpha(INK, fadeIn * .7); G.fillRect(0, 0, W, H); fadeIn = Math.max(0, fadeIn - dt * 5); }
}
const at = e => { const r = canvas.getBoundingClientRect(); return [(e.clientX - r.left) * W / r.width, (e.clientY - r.top) * H / r.height]; };
canvas.addEventListener('pointerdown', e => {
  e.preventDefault(); Sound.on(); const [x, y] = at(e); if (B && B.tame && !Dialog.d) return Battle.tapTame(); const h = hits.filter(h => x >= h.x && x <= h.x + h.w && y >= h.y && y <= h.y + h.h).pop(); press = { id: h && h.id, x, y, s: scrollY, drag: false, v: 0, last: y }; try { canvas.setPointerCapture(e.pointerId); } catch {}
});
canvas.addEventListener('pointermove', e => { if (!press) return; const [, y] = at(e); if (Math.abs(y - press.y) > 9 && scrollMax > 0 && !Dialog.d) press.drag = true; if (press.drag) scrollY = clamp(press.s - (y - press.y), 0, scrollMax); });
canvas.addEventListener('pointerup', e => { const p = press; press = null; if (!p || p.drag || !p.id) return; const [x, y] = at(e), h = hits.filter(h => h.id === p.id).pop(); if (h && x >= h.x - 12 && x <= h.x + h.w + 12 && y >= h.y - 12 && y <= h.y + h.h + 12) h.fn(); });
canvas.addEventListener('pointercancel', () => { press = null; });
canvas.addEventListener('wheel', e => { scrollY = clamp(scrollY + e.deltaY * .6, 0, scrollMax); e.preventDefault(); }, { passive: false });
canvas.addEventListener('contextmenu', e => e.preventDefault());
addEventListener('resize', size); document.addEventListener('visibilitychange', () => { prev = 0; if (Sound.ac) document.hidden ? Sound.ac.suspend() : Sound.ac.resume(); });

G = canvas.getContext('2d'); size(); S = loadLocal(); go('title'); Cloud.start(); App.start();
const begin = () => requestAnimationFrame(frame);
if (document.fonts && document.fonts.load) Promise.race([Promise.all([document.fonts.load(`700 30px ${HEAD}`), document.fonts.load(`800 18px ${BODY}`), document.fonts.load(`500 18px ${BODY}`), document.fonts.load(`700 18px ${BODY}`)]), new Promise(r => setTimeout(r, 1500))]).catch(() => {}).then(begin); else begin();
