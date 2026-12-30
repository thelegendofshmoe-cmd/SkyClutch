// ---------- One tick of everything ----------
function tick(dt) {
  dt = Math.min(dt, .05); if (S?.opts.fast && (G.mode === 'battle' && B && !B.tame || G.mode === 'evolve')) dt *= 1.8; UI.t += dt; pollPad(); const tw = G.tweens; G.tweens = []; for (const t of tw) { t.t += dt; const k = clamp(t.t / t.d); t.fn(t.e(k)); if (k >= 1) t.res(); else G.tweens.push(t); } bitsTick(dt); Cam.shake = Math.max(0, Cam.shake - dt * 4); if (calm()) Cam.shake = 0;
  if (G.mode === 'title') { air(dt); drawTitle(dt); } else if (G.mode === 'walk') { worldTick(dt); if (G.mode === 'walk') { air(dt); drawWalk(dt); } } else if (G.mode === 'battle' && B) { air(dt); drawBattle(dt); } else if (G.mode === 'evolve' && G.evo) drawEvolve(dt);
  U = PLAT.ui; uw = PLAT.uw; uh = PLAT.uh; const k = PLAT.uw ? PLAT.uiW / PLAT.uw : 1; U.setTransform(k, 0, 0, k, 0, 0); U.clearRect(0, 0, uw, uh); UI.hits = [];
  if (G.mode === 'title') titleHud(); else if (G.mode === 'walk') hud(dt); else if (G.mode === 'battle' && B) battleHud(dt); else if (G.mode === 'evolve' && G.evo) { const e = G.evo, x = uw * .5, y = uh * .13, a = .35 + .65 * Math.abs(Math.sin(e.t * 2.4)); for (let i = 0; i < 26; i++) { U.globalAlpha = .25 + .5 * hash(i, 7); U.fillStyle = '#dfe6ff'; U.fillRect(hash(i, 1) * uw, hash(i, 2) * uh * .3, 2, 2); } U.globalAlpha = e.star; U.fillStyle = '#fff3c4'; const s = 3 + 4 * a * e.star; U.fillRect(x - s, y - 1.5, s * 2, 3); U.fillRect(x - 1.5, y - s, 3, s * 2); U.globalAlpha = 1; }
  if (G.chart) drawChart(); if (G.card) drawCard(); if (G.menu) MENUS[G.menu.k](dt); talkDraw(dt); toastDraw(dt); UI.prev = UI.hits;
}
window.SKY = { calm: () => (G.mode === 'title' && !G.menu) || (G.mode === 'walk' && !G.busy && !Talk.q && !G.menu && !G.dirty) }; // may the page reload for an update now?
