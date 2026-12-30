// ---------- Scenes ----------
let scene = null, sceneT = 0, scrollY = 0, scrollMax = 0, fadeIn = 0;
const SCENES = {};
function go(name, arg) { scene = SCENES[name]; sceneT = 0; scrollY = 0; scrollMax = 0; fadeIn = 1; hits = []; if (scene.enter) scene.enter(arg); }

const Dialog = {
  d: null, ask(title, body, opts) { this.d = { title, body, opts, t: 0 }; tell(title + '. ' + body); },
  draw(dt) {
    const d = this.d; d.t += dt; hits = []; G.fillStyle = alpha(INK, .6); G.fillRect(0, 0, W, H); hit('shade', 0, 0, W, H, () => {}); const parts = d.body.split('\n'), lines = parts.reduce((s, p) => s + wrap(p, W - 84, 17).length + .35, 0), h = 78 + lines * 22 + d.opts.length * 56 + 10, y = (H - h) / 2 + 20 * (1 - ease(d.t / .25)); panel(22, y, W - 44, h);
    text(d.title, W / 2, y + 44, 31, { a: 'center', head: 1, max: W - 80 }); let yy = y + 74; for (const p of parts) yy += para(p, 42, yy, W - 84, 17) + 7; yy = y + h - d.opts.length * 56 - 8;
    d.opts.forEach(([l, fn, c], i) => btn('dlg' + i, l, 40, yy + i * 56, W - 80, 44, () => { this.d = null; hits = []; fn(); }, { c: c || (i ? '#6d5a70' : RED) }));
  },
};
function howTo(done = () => {}) { Dialog.ask('How it works', 'Body strikes and Guard build breath. Spend breath on big hits of your dragon’s type.\nThe bubble shows what the other dragon does next. When it says Slam, guard.\nTire a wild dragon out, then tap Tame. Three hits in the green win most of them.\nDragons change form at level 8 and level 18. Two final forms of different types can merge.', [['Got it', done]]); }
function ringHelp() { go('types'); }

// ---------- Title and first egg ----------
const Title = SCENES.title = {
  draw() {
    land(5, W, H, .56); drift(G, W, H, 5, clock); const z = Math.min(1.05, H / 740); putDragon(SP[10], 2, W * .5, H * .76, z, false, { flap: Math.sin(clock * 1.6) * .22 });
    putDragon(SP[0], 0, W * .8, H * .8, .78, true, { ph: 2 }); putDragon(SP[2], 0, W * .19, H * .815, .74, false, { ph: 4, mouth: .4 });
    text('Skyclutch', W / 2, H * .135 + 18, 74, { a: 'center', head: 1, c: '#fff1cf', line: INK, lw: 10, max: W - 40 }); text('Raise dragons. Watch them change.', W / 2, H * .135 + 48, 18, { a: 'center', c: '#fff1cf', w: 700, line: INK, lw: 5 });
    const by = H - 122, look = !S && Cloud.state === 'looking';
    if (S) btn('play', 'Continue', 60, by, W - 120, 56, () => go('map'), { size: 25, pulse: 1 }); else btn('play', look ? 'Looking for your save…' : 'Choose an egg', 60, by, W - 120, 56, () => go('eggs'), { size: look ? 19 : 25, off: look, pulse: !look });
    const inst = App.canInstall(), mw = inst ? (W - 72) / 2 : W - 180; if (inst) btn('install', 'Install app', 30, H - 52, mw, 36, () => App.install(), { size: 18, c: '#6b7f34' }); btn('move', 'Move a saved game', inst ? 42 + mw : 90, H - 52, mw, 36, () => Move.open(), { size: 17, c: '#5d6f86', off: look });
  },
};
const EGGS = ['coalkin', 'brinelet', 'mosskit'];
function egg(g, sp, x, y, s, crack = 0, rot = 0) {
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s); const path = () => { g.beginPath(); g.moveTo(0, -46); g.bezierCurveTo(26, -46, 36, -10, 34, 8); g.bezierCurveTo(32, 32, 14, 38, 0, 38); g.bezierCurveTo(-14, 38, -32, 32, -34, 8); g.bezierCurveTo(-36, -10, -26, -46, 0, -46); g.closePath(); };
  path(); const q = g.createRadialGradient(-10, -14, 4, 0, 0, 50); q.addColorStop(0, mix(sp.pal.body, '#fff3d0', .55)); q.addColorStop(1, sp.pal.body); g.fillStyle = q; g.fill(); g.save(); path(); g.clip(); const r = rng(sp.i + 3); g.fillStyle = sp.pal.pattern; for (let i = 0; i < 12; i++) { g.beginPath(); g.ellipse(-30 + r() * 60, -40 + r() * 74, 3 + r() * 6, 2.5 + r() * 4, r() * 3, 0, TAU); g.fill(); } g.beginPath(); g.ellipse(24, 14, 22, 44, .3, 0, TAU); g.fillStyle = alpha(INK, .16); g.fill(); g.beginPath(); for (let i = 0; i < 9; i++) { g.moveTo(8 + i * 3, 36 - i * 3); g.lineTo(15 + i * 3, 22 - i * 5); } ink(g, .7, alpha(INK, .4));
  g.restore(); path(); ink(g, 2.4); if (crack) { const p = [[-34, -4], [-22, 5], [-14, -8], [-4, 6], [5, -9], [15, 5], [24, -7], [34, 2]].slice(0, 2 + crack * 2); poly(g, p, false); ink(g, 3); poly(g, p, false); ink(g, 1, sp.pal.glow); if (crack > 1) { poly(g, [[-4, 6], [-8, 18], [0, 24]], false); ink(g, 2); } } g.restore();
}
const Eggs = SCENES.eggs = {
  enter() { this.pick = 1; this.hatch = null; },
  draw(dt) {
    land(0, W, H, .4); drift(G, W, H, 0, clock); const sp = spOf(EGGS[this.pick]), h = this.hatch;
    if (!h) {
      text('Pick your first egg', W / 2, 62, 40, { a: 'center', head: 1, c: '#fff6df', line: INK, lw: 8, max: W - 30 });
      EGGS.forEach((id, i) => { const s = spOf(id), on = i === this.pick, x = W * (.19 + .31 * i), y = H * .43 - (on ? 14 + Math.sin(clock * 3) * 4 : 0); G.beginPath(); G.ellipse(x, H * .43 + 40, on ? 40 : 32, 9, 0, 0, TAU); G.fillStyle = alpha(INK, .3); G.fill(); hit('egg' + i, x - 58, H * .43 - 80, 116, 150, () => { this.pick = i; Sound.play('tap'); }); egg(G, s, x, y, on ? 1.3 : .95, 0, on ? Math.sin(clock * 2.4) * .06 : 0); });
      const y = H - 256; panel(14, y, W - 28, 164); putThumb(sp, 0, 24, y + 14, 108); text(sp.names[0], 142, y + 44, 30, { head: 1 }); seals(sp.els, 153, y + 64, 10); text(EL[sp.els[0]].name, 170, y + 70, 17, { w: 800 }); para(sp.about, 142, y + 94, W - 178, 16); text('Strong against ' + EL[sp.els[0]].beats.map(e => EL[e].name).join(' and '), 28, y + 146, 15, { w: 700, c: '#6b3a2a' }); btn('take', 'Take this egg', 60, H - 74, W - 120, 52, () => { this.hatch = { n: 0, t: 0, out: 0 }; }, { size: 22 }); return;
    }
    h.t += dt; const cx = W / 2, cy = H * .5;
    if (!h.out) { text(h.n ? (h.n < 2 ? 'Keep tapping!' : 'It’s moving!') : 'Tap the egg', W / 2, 74, 40, { a: 'center', head: 1, c: '#fff6df', line: INK, lw: 8 }); const w = Math.max(0, .5 - h.t) * 2; G.beginPath(); G.ellipse(cx, cy + 82, 74, 15, 0, 0, TAU); G.fillStyle = alpha(INK, .3); G.fill(); egg(G, sp, cx, cy, 2.2, h.n, Math.sin(h.t * 40) * .1 * w); hit('crack', 0, 0, W, H, () => { h.n++; h.t = 0; Sound.play('crack'); if (h.n >= 3) { h.out = 1; Sound.play('born'); newSave(sp.id); if (Cloud.state === 'looking' || Cloud.state === 'slow') S.early = true; save(); } }); return; }
    const u = ease(h.t / .6); burst(cx, cy, h.t, sp.pal.glow, EL[sp.els[0]].lite); putDragon(sp, 0, cx, cy + 86, 2.1 * u + Math.sin(clamp(h.t / .6, 0, 1) * Math.PI) * .25, false, { mouth: h.t > .7 && h.t < 1.5 ? .8 : 0 });
    for (const k of [-1, 1]) { const q = Math.min(h.t, 1.2); G.save(); G.globalAlpha = 1 - clamp((h.t - .8) / .4, 0, 1); G.translate(cx + k * 150 * ease(q), cy + 40 - 160 * q + 260 * q * q); G.rotate(k * q * 4); G.beginPath(); G.arc(0, 0, 40, 0, Math.PI); for (let i = 0; i <= 6; i++) G.lineTo(-40 + i * 13.3, i % 2 ? -13 : 0); G.closePath(); G.fillStyle = sp.pal.body; G.fill(); ink(G, 3); G.restore(); }
    text(sp.names[0] + ' hatched!', W / 2, 74, 42, { a: 'center', head: 1, c: '#fff6df', line: INK, lw: 8, max: W - 30 }); if (h.t > 1.2) btn('go', 'Set out', 60, H - 84, W - 120, 54, () => { go('map'); howTo(); }, { size: 23, pulse: 1 });
  },
};
function burst(x, y, t, c1, c2, a = .5) { G.save(); G.translate(x, y); G.rotate(clock * .15); const u = ease(t / .7); for (let i = 0; i < 14; i++) { G.rotate(TAU / 14); poly(G, [[0, 0], [-W * .13 * u, -H * u], [W * .13 * u, -H * u]]); G.fillStyle = alpha(i % 2 ? c1 : c2, a * (1 - .4 * clamp(t / 2, 0, 1))); G.fill(); } G.restore(); }

// ---------- Tabs along the bottom ----------
function tabs(on) {
  const y = H - 62; rr(-6, y, W + 12, 80, 18); G.fillStyle = '#4a3038'; G.fill(); ink(G, 2.4); const w = W / 3;
  [['map', 'Map'], ['roost', 'Roost'], ['book', 'Book']].forEach(([id, l], i) => { const x = i * w, sel = id === on; hit('tab-' + id, x, y, w, 62, () => { Sound.play('tap'); go(id); }); if (sel) { rr(x + 8, y + 6, w - 16, 50, 12); G.fillStyle = '#6d4650'; G.fill(); } G.save(); G.translate(x + w / 2, y + 22); ICON[id](sel ? '#ffe0a0' : '#e4cfae'); G.restore(); text(l, x + w / 2, y + 50, 15, { a: 'center', c: sel ? '#ffe0a0' : '#e4cfae', w: 800 }); if (id === 'roost' && S.dragons.some(ready)) { G.beginPath(); G.arc(x + w / 2 + 18, y + 13, 6, 0, TAU); G.fillStyle = '#ffd257'; G.fill(); ink(G, 1.8); } });
}
function header(title, y = 44) { text(title, 16, y, 38, { head: 1, max: W - 130 }); }
function cakeCount(x, y) { const s = String(S.cakes), w = measure(s, 18) + 40; panel(x - w, y - 16, w, 32, { r: 16, plain: 1 }); cake(G, x - w + 18, y, 9); text(s, x - w + 32, y + 6, 18, { w: 800 }); return w; }
function parchment() { G.drawImage(pic('paper' + (H | 0), W, H, (g, w, h) => { const s = g.createLinearGradient(0, 0, 0, h); s.addColorStop(0, '#f3e2b9'); s.addColorStop(1, '#dcbf87'); g.fillStyle = s; g.fillRect(0, 0, w, h); const r = rng(9); for (let i = 0; i < 260; i++) { g.beginPath(); g.ellipse(r() * w, r() * h, r() * 3 + .4, r() * 1.4 + .3, r() * 3, 0, TAU); g.fillStyle = alpha('#8a5a2c', .05 + r() * .09); g.fill(); } }), 0, 0, W, H); }

// ---------- Map ----------
const SPOT = [[.25, .84], [.72, .7], [.27, .55], [.73, .41], [.29, .27], [.72, .135]];
const isOpen = i => i === 0 || S.beat[i - 1] > 0;
const MapScene = SCENES.map = {
  enter(sel) { this.sel = sel ?? null; this.t = 0; this.last = [0, 1, 2, 3, 4, 5].filter(isOpen).pop(); },
  draw(dt) {
    const top = 62, bh = H - 62 - top, P = i => [W * SPOT[i][0], top + bh * SPOT[i][1]];
    G.drawImage(pic('map' + (H | 0), W, H, (g, w, h) => {
      const s = g.createLinearGradient(0, 0, 0, h); s.addColorStop(0, '#e9c9a0'); s.addColorStop(.25, '#e6d0a0'); s.addColorStop(1, '#cfd09a'); g.fillStyle = s; g.fillRect(0, 0, w, h); const r = rng(77);
      g.beginPath(); g.moveTo(-5, top + bh * .5); g.bezierCurveTo(w * .1, top + bh * .56, w * .02, top + bh * .62, w * .16, top + bh * .66); g.bezierCurveTo(w * .3, top + bh * .72, w * .06, top + bh * .74, -5, top + bh * .72); g.closePath(); g.fillStyle = '#8cc3bd'; g.fill(); ink(g, 1.6); g.beginPath(); for (let i = 0; i < 9; i++) { const x = 4 + r() * w * .1, y = top + bh * (.55 + r() * .16); g.moveTo(x, y); g.quadraticCurveTo(x + 5, y - 3, x + 10, y); } ink(g, 1, alpha(INK, .4));
      for (let i = 0; i < 9; i++) { const x = w * (.45 + r() * .55), y = top + bh * (.44 + r() * .1), q = 13 + r() * 12; if (Math.abs(x - w * .73) < 56) continue; poly(g, [[x - q, y], [x - q * .1, y - q * 1.5], [x + q, y]]); g.fillStyle = '#e7ecf4'; g.fill(); ink(g, 1.4); g.beginPath(); for (let k = 0; k < 4; k++) { g.moveTo(x + k * 3, y - q * 1.3 + k * 6); g.lineTo(x + 3 + k * 4, y - 3); } ink(g, .8, alpha(INK, .5)); }
      for (let i = 0; i < 12; i++) { const x = w * (.02 + r() * .56), y = top + bh * (.1 + r() * .12), q = 11 + r() * 12; if (Math.abs(x - w * .29) < 52 && y > top + bh * .16) continue; poly(g, [[x - q, y], [x - q * .4, y - q * 1.1], [x, y - q * 1.8], [x + q * .5, y - q], [x + q, y]]); g.fillStyle = '#a98a92'; g.fill(); ink(g, 1.4); g.beginPath(); for (let k = 0; k < 4; k++) { g.moveTo(x + k * 3, y - q * 1.3 + k * 5); g.lineTo(x + 3 + k * 4, y - 3); } ink(g, .8, alpha(INK, .5)); }
      for (let i = 0; i < 20; i++) { const x = w * (.42 + r() * .56), y = top + bh * (.8 + r() * .18); tree(g, x, y, .36 + r() * .16, mix('#7d9c4a', '#c3b14c', r() * .7)); }
      for (let i = 0; i < 5; i++) { const x = w * (.46 + r() * .12), y = top + bh * (.64 + r() * .1); rock(g, x, y, .55 + r() * .4, '#b0705a'); }
      const Q = SPOT.map(([x, y]) => [w * x, top + bh * y]); for (const [lw, c, dash] of [[7, alpha('#fff3d0', .8), []], [3.2, '#7a4a3a', [2, 9]]]) { g.beginPath(); g.moveTo(...Q[0]); for (let i = 1; i < 6; i++) { const a = Q[i - 1], b = Q[i]; g.bezierCurveTo(a[0], (a[1] + b[1]) / 2, b[0], (a[1] + b[1]) / 2, b[0], b[1]); } g.setLineDash(dash); ink(g, lw, c); } g.setLineDash([]);
    }), 0, 0, W, H);
    const R = Math.min(W * .118, bh * .068);
    LANDS.forEach((L, i) => {
      const [x, y] = P(i), o = isOpen(i), dn = hit('land' + i, x - R - 14, y - R - 6, R * 2 + 28, R * 2 + 34, () => { Sound.play('tap'); this.sel = i; this.t = 0; }) && o; if (i === this.last && !S.beat[i] && !calm()) { G.beginPath(); G.arc(x, y, R + 6 + Math.sin(clock * 3) * 3, 0, TAU); ink(G, 4, alpha('#fff3b0', .9)); }
      G.save(); G.beginPath(); G.arc(x, y + (dn ? 2 : 0), R, 0, TAU); G.fillStyle = INK; G.fill(); G.clip(); const q = pic('med' + i, 130, 130, g => paintLand(g, 130, 130, i, { hz: .46 })); G.drawImage(q, x - R * 1.05, y - R * 1.05, R * 2.1, R * 2.1); if (!o) { G.fillStyle = alpha('#d9c59a', .58); G.fillRect(x - R, y - R, R * 2, R * 2); } G.restore(); G.beginPath(); G.arc(x, y + (dn ? 2 : 0), R, 0, TAU); ink(G, 5.5); ink(G, 2.4, o ? '#f5e8c9' : '#cbb68c');
      if (!o) { rr(x - 9, y - 3, 18, 14, 3); G.fillStyle = '#7a6a5c'; G.fill(); ink(G, 1.8); G.beginPath(); G.arc(x, y - 4, 6, Math.PI, 0); ink(G, 2.6); }
      if (S.beat[i]) star(G, x + R * .74, y - R * .74, 11, '#f2b632', 2, -Math.PI / 2); text(L.name, x, y + R + 19, 17, { a: 'center', w: 800, line: '#f3e4bd', lw: 4, c: o ? INK : '#7a6a5c' }); if (o) text(`Lv ${L.lv[0]} to ${L.lv[1]}`, x, y + R + 35, 14, { a: 'center', w: 500, line: '#f3e4bd', lw: 4 });
    });
    const at = clamp(S.here, 0, this.last), [hx, hy] = P(at), lead = team()[0], side = SPOT[at][0] < .5 ? 1 : -1; putDragon(spOf(lead.sp), lead.st, hx + side * (R + 40), hy + R * .8, [.56, .42, .3, .3][lead.st], side > 0, { gild: lead.gild });
    header('Skyclutch'); const cw = cakeCount(W - 58, 32); void cw; hit('gear', W - 52, 8, 50, 48, () => this.menu()); panel(W - 48, 14, 36, 36, { r: 18, plain: 1 }); G.save(); G.translate(W - 30, 32); G.scale(.9, .9); ICON.gear(INK); G.restore(); tabs('map');
    if (this.sel !== null) this.sheet(dt);
  },
  menu() { Dialog.ask('Settings', 'Your game saves by itself after every battle.', [[S.opts.snd ? 'Sound is on' : 'Sound is off', () => { S.opts.snd = S.opts.snd ? 0 : 1; save(); this.menu(); }, '#6b7f34'], [S.opts.calm ? 'Calm motion is on' : 'Calm motion is off', () => { S.opts.calm = S.opts.calm ? 0 : 1; save(); this.menu(); }, '#6b7f34'], ['Move a saved game', () => Move.open(), '#5d6f86'], ['How it works', () => howTo(), '#5d6f86'], ['The eleven types', () => ringHelp(), '#5d6f86'], ['Start over', () => Dialog.ask('Start over?', `This lets go of all ${S.dragons.length} of your dragons and can’t be undone.`, [['Keep my dragons', () => {}, '#6b7f34'], ['Start over', () => { S = null; try { localStorage.removeItem(KEY); } catch {} go('eggs'); }]])], ['Close', () => {}, '#6d5a70']]); },
  sheet(dt) {
    this.t += dt; const i = this.sel, L = LANDS[i], o = isOpen(i), h = o ? 336 : 150, y = lerp(H, H - h - 10, ease(this.t / .3)); G.fillStyle = alpha(INK, .45 * ease(this.t / .3)); G.fillRect(0, 0, W, H); hits = []; hit('shut', 0, 0, W, y, () => { this.sel = null; }); hit('hold', 0, y, W, h, () => {}); panel(10, y, W - 20, h);
    text(L.name, 28, y + 44, 34, { head: 1, max: W - 110 }); hit('x', W - 66, y, 56, 56, () => { this.sel = null; }); G.beginPath(); G.moveTo(W - 42, y + 24); G.lineTo(W - 28, y + 38); G.moveTo(W - 28, y + 24); G.lineTo(W - 42, y + 38); ink(G, 3);
    if (!o) { para(`The road is closed. Win over ${LANDS[i - 1].keeper ? 'Keeper ' + LANDS[i - 1].keeper : 'the Keeper'} in ${LANDS[i - 1].name} to open it.`, 28, y + 78, W - 56, 17); return; }
    text(`Wild dragons, level ${L.lv[0]} to ${L.lv[1]}`, 28, y + 68, 16, { w: 500 }); const st = formAt(L.lv[1]), ids = L.wild.map(w => w[0]), n = ids.length, per = n > 10 ? 7 : n > 5 ? 4 : 5, rows = Math.ceil(n / per), z = Math.min(62, (W - 56) / per - 4, 92 / rows);
    ids.forEach((id, k) => { const s = spOf(id), known = [0, 1, 2].some(q => S.book[id + ':' + q]), own = S.dragons.some(d => d.sp.split('+').includes(id)), sp = (W - 52) / per, px = 26 + (k % per) * sp + (sp - z) / 2, py = y + 76 + Math.floor(k / per) * (z + 2); putThumb(s, st, px, py, z, { dark: known ? '' : '#6b5344', res: 62 }); if (own) star(G, px + z - 3, py + 8, 6, '#f2b632', 1.3, -Math.PI / 2); });
    const w = S.wins[i], ky = y + 176, beat = S.beat[i], can = w >= L.need || beat; text(L.keeper ? `Keeper ${L.keeper}` : 'The Last Light', 28, ky + 14, 19, { w: 800 }); if (!can) { text(`Win ${L.need - w} more here to meet them`, 28, ky + 34, 16, { w: 500 }); for (let k = 0; k < L.need; k++) { G.beginPath(); G.arc(W - 36 - (L.need - 1 - k) * 22, ky + 10, 8, 0, TAU); G.fillStyle = k < w ? '#f2b632' : '#cdb98c'; G.fill(); ink(G, 1.8); } } else para('“' + L.line + '”', 28, ky + 34, W - 60, 16);
    if (can && L.team) { const x0 = W - 34 - L.team.length * 26; L.team.forEach(([id], k) => seal(G, spOf(id).els[0], x0 + 18 + k * 26, ky + 8, 10)); }
    btn('explore', 'Explore', 26, y + 236, W - 52, 40, () => Battle.start('wild', i), { size: 21, c: '#6b7f34' }); btn('keeper', beat ? 'Battle again' : L.keeper ? `Challenge Keeper ${L.keeper}` : 'Face the Last Light', 26, y + 286, W - 52, 36, () => Battle.start('guard', i), { off: !can, size: 18, pulse: can && !beat });
  },
};

// ---------- Roost ----------
const Roost = SCENES.roost = {
  draw() {
    parchment(); const T = team(), y0 = 66, w = (W - 32 - 16) / 3, rest = S.dragons.filter(d => !S.team.includes(d.id)).sort((a, b) => b.lv - a.lv || a.sp.localeCompare(b.sp)), gy = y0 + 178, cw = (W - 24) / 4, ch = 98, rows = Math.ceil(rest.length / 4);
    scrollMax = Math.max(0, gy + rows * ch + 90 - H); G.save(); G.translate(0, -scrollY);
    text('Your team', 18, y0 + 14, 18, { w: 800 }); for (let i = 0; i < 3; i++) { const d = T[i], x = 16 + i * (w + 8), y = y0 + 22; if (d) this.card(d, x, y, w, 120, 1); else { rr(x, y, w, 120, 12); G.setLineDash([6, 6]); ink(G, 2, alpha(INK, .4)); G.setLineDash([]); text('Empty', x + w / 2, y + 66, 16, { a: 'center', w: 500, c: alpha(INK, .6) }); } }
    text(rest.length ? 'Resting' : 'Tame wild dragons and they rest here.', 18, gy, 18, { w: rest.length ? 800 : 500 }); rest.forEach((d, i) => { const x = 12 + (i % 4) * cw, y = gy + 10 + Math.floor(i / 4) * ch; if (y - scrollY > H || y + ch - scrollY < 40) return; this.card(d, x + 3, y, cw - 6, ch - 8); });
    G.restore(); G.drawImage(cache.get('paper' + (H | 0)), 0, 0, W * RES, 60 * RES, 0, 0, W, 60); G.beginPath(); G.moveTo(0, 60); G.lineTo(W, 60); ink(G, 1.6, alpha(INK, .5)); hits = hits.filter(h => !h.scroll || h.y + h.h > 60);
    header('Roost'); const fin = S.dragons.filter(d => d.st === 2).length; btn('merge', 'Merge', W - 112, 14, 98, 34, () => go('merge'), { size: 18, c: fin > 1 ? '#7a4a86' : '#8f7f86', pulse: fin > 1 && !S.dragons.some(d => d.st === 3) }); tabs('roost');
  },
  card(d, x, y, w, h, big) {
    const s = spOf(d.sp), z = Math.min(w - 6, h - 34), on = hit('d-' + d.id, x, y - scrollY, w, h, () => { Sound.play('tap'); go('detail', d.id); }); hits[hits.length - 1].scroll = 1; panel(x, y + (on ? 2 : 0), w, h, { r: 11, plain: 1, c: d.gild ? '#ffeeb8' : PAPER, c2: d.gild ? '#eec56a' : PAPER2 }); putThumb(s, d.st, x + (w - z) / 2, y + 2, z, { gild: d.gild }); seals(s.els, x + 14, y + 14, 8);
    text(nameOf(d), x + w / 2, y + h - (big ? 22 : 20), big ? 16 : 13.5, { a: 'center', w: 800, max: w - 8 }); if (ready(d)) { rr(x + 6, y + h - 18, w - 12, 15, 7); G.fillStyle = '#7a4a86'; G.fill(); text('Can evolve', x + w / 2, y + h - 6, 13, { a: 'center', c: '#fff3d6', w: 800, max: w - 16 }); } else text('Lv ' + d.lv, x + w / 2, y + h - 6, big ? 15 : 13.5, { a: 'center', w: 500 });
  },
};
SCENES.detail = {
  enter(id) { this.id = id; this.bump = 0; this.g = { p: {}, ...WHOLE }; this.next = 2.5; this.on = 0; },
  async act(fn) { if (this.on) return; this.on = 1; const g = this.g; await fn(g); if (g === this.g) this.on = 0; },
  roar(sp) { Sound.play('roar'); Sound.play('b-' + sp.els[0]); return this.act(async g => { await pose(g, { rear: .5, neck: -.5, head: -.2, mouth: 1, flap: 1.1, power: 1.4, tail: .3, fy: .3 }, .25); g.p.shake = .5; await wait(.5); await settle(g, .35); }); },
  draw(dt) {
    const d = byId(this.id); if (!d) return go('roost'); const s = spOf(d.sp), q = stats(d), top = H * .4, li = LANDS.findIndex(L => L.wild.some(w => w[0] === s.id.split('+')[0])); land(li < 0 ? 5 : li, W, top + 40, .5); this.bump = Math.max(0, this.bump - dt * 3); const z = [1.55, 1.2, .9, .92][d.st] * Math.min(1, H / 760) * (1 + .06 * Math.sin(this.bump * Math.PI)); { const g = this.g, zz = z * (s.plan === 'wyv' && d.st > 1 ? .9 : 1); this.next -= dt; if (this.next < 0 && !this.on && !calm()) { this.next = 3 + Math.random() * 4; this.act(pick(IDLE[s.plan])); } putDragon(s, d.st, W * .48, top - 6 + g.oy, zz, false, { ...g.p, gild: d.gild, blink: (clock % 4.2) < .13, ...(this.bump > 0 ? { mouth: .8 } : {}) }); hit('pet', 60, 60, W - 120, top - 70, () => this.roar(s)); } if (d.gild) for (let i = 0; i < 5; i++) star(G, W * (.2 + .15 * i), top * (.35 + .5 * ((i * .37) % 1)), 6 * Math.abs(Math.sin(clock * 1.5 + i)), '#fff3b0', 1, 0, 4, .3);
    hit('back', 0, 0, 96, 60, () => go('roost')); panel(12, 12, 78, 36, { r: 18, plain: 1 }); text('Back', 51, 36, 18, { a: 'center', w: 800 }); const cw = cakeCount(W - 14, 30); void cw;
    panel(-8, top, W + 16, H - top + 20, { plain: 1 }); let y = top + 38; text(nameOf(d), 26, y, 34, { head: 1, max: W - 130 }); starsRow(d.spirit, W - 92, y - 10, 7); y += 24; seals(s.els, 36, y - 5, 10); let tx = 52 + (s.els.length - 1) * 22; text(s.els.map(e => EL[e].name).join(' and ') + (s.blend ? ', ' + s.blend.toLowerCase() : '') + (d.gild ? ', gilded' : ''), tx, y, 17, { w: 700, max: W - tx - 90 }); text('Lv ' + d.lv, W - 26, y, 20, { a: 'right', w: 800 });
    y += 12; bar(26, y, W - 52, 12, d.lv >= CAP ? 1 : d.xp / need(d.lv), '#e9a63a'); y += 34; const sw = (W - 52) / 4; [['Health', q.hp], ['Attack', q.atk], ['Defence', q.def], ['Speed', q.spd]].forEach(([l, v], i) => { const x = 26 + sw * (i + .5); text(String(v), x, y + 6, 25, { a: 'center', w: 800 }); text(l, x, y + 23, 14.5, { a: 'center', w: 500 }); });
    y += 40; const room = H - y - 118; // the three forms, future ones in shadow
    if (d.st < 3) { const fz = clamp(room - 20, 40, 84), fw = (W - 52) / 3; for (let i = 0; i < 3; i++) { const x = 26 + fw * i, has = i <= d.st; if (i === d.st) { rr(x + 3, y - 2, fw - 6, fz + 21, 10); G.fillStyle = alpha('#e9a63a', .3); G.fill(); } putThumb(s, i, x + (fw - fz) / 2, y, fz, { gild: d.gild, dark: has ? '' : '#7d6550', res: 84 }); text(has ? s.names[i] : 'Level ' + EVO[i - 1], x + fw / 2, y + fz + 14, 14.5, { a: 'center', w: has ? 800 : 500, max: fw - 8 }); if (i < 2) { G.beginPath(); G.moveTo(x + fw - 5, y + fz * .5 - 5); G.lineTo(x + fw + 2, y + fz * .5); G.lineTo(x + fw - 5, y + fz * .5 + 5); ink(G, 2.6); } } }
    else { para(s.about, 26, y + 14, W - 52, 17); text('Merged from ' + d.sp.split('+').map(k => spOf(k).names[2]).join(' and '), 26, y + 62, 16, { w: 700, max: W - 52 }); }
    const y0 = H - 104, my = y + (d.st < 3 ? clamp(room - 20, 40, 84) + 26 : 78), E = EL[s.els[0]]; // what makes it its type
    if (y0 - my > 40) { G.beginPath(); G.moveTo(26, my); G.lineTo(W - 26, my); ink(G, 1, alpha(INK, .25)); const e = s.els[Math.floor(sceneT / 5) % s.els.length], T = EL[e]; seal(G, e, 36, my + 21, 9); text(T.mark, 52, my + 26, 16, { w: 800, max: W - 78 }); if (y0 - my > 60) text(`${T.trait}: ${T.traitNote}`, 26, my + 47, 15.5, { w: 500, max: W - 52 }); if (y0 - my > 84) { const strong = [...new Set(s.els.flatMap(q => EL[q].beats))].map(q => EL[q].name); text(d.st ? `${HIT[s.hit]}, and ${s.move || E.sig}` : `${HIT[s.hit]}, and ${E.sig} from its second form`, 26, my + 68, 15.5, { w: 700, max: W - 52 }); if (y0 - my > 104) text(strong.length ? 'Strong against ' + strong.join(', ') : 'No strong side, and no weak one', 26, my + 89, 15.5, { w: 500, max: W - 52 }); } }
    const y1 = H - 104, inT = S.team.includes(d.id), w2 = (W - 60) / 2; if (ready(d)) btn('evolve', 'Evolve!', 26, y1, w2, 40, () => Evolve.start(d, () => go('detail', d.id)), { c: '#7a4a86', pulse: 1 }); else btn('feed', 'Feed a cake', 26, y1, w2, 40, () => { S.cakes--; const n = gain(d, 24 + d.lv * 7); this.bump = 1; Sound.play(n ? 'level' : 'heart'); save(); }, { off: !S.cakes || d.lv >= CAP, c: '#c07a1e', icon: () => cake(G, 0, 0, 10), size: 18 });
    btn('team', inT ? 'Rest at roost' : S.team.length < 3 ? 'Join team' : 'Swap into team', 34 + w2, y1, w2, 40, () => { if (inT) S.team = S.team.filter(i => i !== d.id); else if (S.team.length < 3) S.team.push(d.id); else { Dialog.ask('Who should rest?', `${nameOf(d)} will take their place.`, team().map((m, i) => [`${nameOf(m)}, level ${m.lv}`, () => { S.team[i] = d.id; save(); }, '#5d6f86']).concat([['Cancel', () => {}, '#6d5a70']])); return; } save(); }, { off: inT && S.team.length === 1, c: '#5d6f86', size: 18 });
    if (inT && S.team[0] !== d.id) btn('lead', 'Send out first', 26, y1 + 51, w2, 34, () => { S.team = [d.id, ...S.team.filter(i => i !== d.id)]; save(); }, { c: '#6b7f34', size: 16 }); else if (inT) text('Goes out first', 26 + w2 / 2, y1 + 74, 16, { a: 'center', w: 700 });
    btn('free', 'Set free', inT && S.team.length ? 34 + w2 : 34 + w2, y1 + 51, w2, 34, () => Dialog.ask(`Set ${nameOf(d)} free?`, 'It flies home and leaves you 2 honeycakes. You can’t get this one back.', [['Keep it', () => {}, '#6b7f34'], ['Set free', () => { S.dragons = S.dragons.filter(q => q !== d); S.team = S.team.filter(i => i !== d.id); S.cakes += 2; save(); go('roost'); }]]), { off: S.dragons.length < 2 || (inT && S.team.length === 1), c: '#8a5a43', size: 16 });
  },
};

// ---------- Evolving ----------
const Evolve = SCENES.evolve = {
  start(d, done) { const from = d.st, old = stats(d); d.st++; mark(d.sp, d.st, 2); save(); go('evolve', { d, from, old, done }); Sound.play('evolve'); tell(`${spOf(d.sp).names[from]} is evolving`); },
  enter(o) { Object.assign(this, o); this.t = 0; this.rang = 0; },
  draw(dt) {
    this.t += dt; const { d, from, old, t } = this, s = spOf(d.sp), E = EL[s.els[0]], cx = W / 2, gy = H * .6, T1 = 2.6;
    const q = G.createLinearGradient(0, 0, 0, H); q.addColorStop(0, mix(E.col, '#2b1a3a', .72)); q.addColorStop(.6, mix(E.col, '#2b1a3a', .25)); q.addColorStop(1, mix(E.col, INK, .75)); G.fillStyle = q; G.fillRect(0, 0, W, H); burst(cx, gy - H * .2, t < T1 ? t * .25 : 1 + t, E.lite, mix(E.lite, E.col, .5), t < T1 ? .16 + t * .07 : .34);
    G.beginPath(); G.ellipse(cx, gy + 4, W * .38, 24, 0, 0, TAU); G.fillStyle = alpha(INK, .4); G.fill(); const size = Math.min(W * .98, H * .52);
    if (t < T1) { const b = t < .7 ? 0 : inOut((t - .7) / .5), swap = t > 1.1 && Math.sin(Math.pow(t - 1.1, 2) * 13) > 0, st = swap ? from + 1 : from, z = fits(s, st), k = size / 330 * z * (1 + .04 * Math.sin(t * 20)); if (b < 1) G.drawImage(thumb(s, from, 300, { gild: d.gild }), cx - size / 330 * fits(s, from) / 2, gy - size / 330 * fits(s, from) * .94, size / 330 * fits(s, from), size / 330 * fits(s, from)); G.globalAlpha = b; G.drawImage(thumb(s, st, 300, { white: 1, gild: d.gild }), cx - k / 2, gy - k * .94, k, k); G.globalAlpha = 1; const r = rng(4); for (let i = 0; i < 30; i++) { const v = (t * .7 + r()) % 1, a = r() * TAU + t, R = W * .55 * (1 - v); bit(s.els[0], cx + Math.cos(a) * R, gy - H * .2 + Math.sin(a) * R, a, 12 * v, E.lite); } text(`${s.names[from]} is changing…`, cx, 74, 34, { a: 'center', head: 1, c: '#fff1cf', line: INK, lw: 7, max: W - 30 }); }
    else {
      const u = t - T1; if (!this.rang) { this.rang = 1; Sound.play('born'); tell(`It became ${s.names[from + 1]}`); } putDragon(s, from + 1, cx - 4, gy, size / 330 * ease(u / .4) * (1 + .1 * Math.sin(clamp(u / .5, 0, 1) * Math.PI)), false, { gild: d.gild, mouth: u > .5 && u < 1.4 ? .9 : 0, flap: Math.sin(clock * (u < 1.5 ? 9 : 2)) * (u < 1.5 ? .6 : .2) }); const r = rng(8); for (let i = 0; i < 26; i++) { const a = r() * TAU, R = W * (.2 + r() * .6) * ease(u / 1.2); G.globalAlpha = 1 - clamp(u / 1.6, 0, 1); bit(s.els[0], cx + Math.cos(a) * R, gy - H * .2 + Math.sin(a) * R + u * u * 30, a + u * 3, 14, E.lite); } G.globalAlpha = 1; if (u < .5) { G.fillStyle = alpha('#fff8e2', 1 - u / .5); G.fillRect(0, 0, W, H); }
      text(s.names[from + 1] + '!', cx, 82, 56, { a: 'center', head: 1, c: '#fff1cf', line: INK, lw: 9, max: W - 30 }); if (u > .7) this.card(ease((u - .7) / .4), old, stats(d), from ? 'Its big breath hits harder than ever.' : `Learned ${E.sig}. ${E.sigNote}.`, this.done);
    }
  },
  card(k, a, b, line, done) { const h = 190, y = lerp(H, H - h - 12, k); panel(12, y, W - 24, h); text(line, W / 2, y + 34, 17, { a: 'center', w: 700, max: W - 50 }); const w = (W - 48) / 4;[['Health', 'hp'], ['Attack', 'atk'], ['Defence', 'def'], ['Speed', 'spd']].forEach(([l, f], i) => { const x = 24 + w * (i + .5); text(String(b[f]), x, y + 76, 30, { a: 'center', w: 900, c: RED }); text('was ' + a[f], x, y + 95, 14.5, { a: 'center', w: 500 }); text(l, x, y + 113, 15, { a: 'center', w: 800 }); }); btn('evodone', 'Wonderful', 60, y + 130, W - 120, 44, done, { size: 21 }); },
};

// ---------- Merging: rules, species and the scene come from the merge module ----------
SCENES.merge = {
  enter() { this.a = this.b = null; },
  draw() {
    parchment(); const L = S.dragons.filter(d => d.st >= 2).sort((a, b) => a.st - b.st || b.lv - a.lv), fin = L.filter(d => d.st === 2), A = byId(this.a), D = byId(this.b), why = FUSION.canMerge(A, D), n = !why && FUSION.merge(A, D), top = 62, sh = Math.min(236, H * .32);
    hit('back', 0, 0, 96, 58, () => go('roost')); panel(12, 12, 78, 36, { r: 18, plain: 1 }); text('Back', 51, 36, 18, { a: 'center', w: 800 }); text('Merge', W / 2, 44, 38, { a: 'center', head: 1 });
    G.save(); rr(10, top, W - 20, sh, 14); G.save(); G.clip(); land(5, W, sh + top, .5); G.restore(); rr(10, top, W - 20, sh, 14); ink(G, 2.4);
    if (n) { const s = spOf(n.sp); G.drawImage(thumb(s, 3, 220, { gild: n.gild }), W * .5 - sh * .47, top + sh * .03, sh * .94, sh * .94); } else [[A, .28], [D, .72]].forEach(([d, x], i) => { const z = sh * .74, cx = W * x; if (d) { G.save(); G.translate(cx, 0); if (i) G.scale(-1, 1); putThumb(spOf(d.sp), d.st, -z / 2, top + sh * .2, z, { gild: d.gild, res: 160 }); G.restore(); } else { G.beginPath(); G.ellipse(cx, top + sh * .78, 54, 14, 0, 0, TAU); G.setLineDash([7, 7]); ink(G, 3, '#ffe9b0'); G.setLineDash([]); } }); G.restore();
    const y = top + sh + 12; panel(10, y, W - 20, n ? 128 : 74);
    if (n) { const s = spOf(n.sp), q = stats(n); text(s.names[0], 28, y + 36, 31, { head: 1, max: W - 150 }); text('Lv ' + n.lv, W - 28, y + 34, 20, { a: 'right', w: 800 }); seals(s.els, 38, y + 54, 10); text(s.els.map(e => EL[e].name).join(' and '), 74, y + 60, 17, { w: 800 }); if (s.blend) text(s.blend, W - 28, y + 60, 17, { a: 'right', w: 700, c: '#6b3a2a' }); const w = (W - 48) / 4; ['Health', 'Attack', 'Defence', 'Speed'].forEach((l, i) => { const f = ['hp', 'atk', 'def', 'spd'][i], x = 24 + w * (i + .5); text(String(q[f]), x, y + 94, 24, { a: 'center', w: 800 }); text(l, x, y + 112, 14.5, { a: 'center', w: 500 }); }); }
    else para(fin.length < 2 ? 'Two dragons in their final form, of different types, can become one dragon with both. Final forms open at level 18.' : A && D ? why : 'Pick two dragons in their final form, of different types. They become one dragon with both.', 28, y + 28, W - 56, 17, { w: A && D ? 700 : 500 });
    const ly = y + (n ? 140 : 90), cw = (W - 24) / 4, ch = 96; if (n) btn('domerge', 'Merge them', 40, H - 66, W - 80, 50, () => this.warn(A, D, n), { c: '#7a4a86', size: 23, pulse: 1 }); const bot = n ? H - 78 : H - 8; scrollMax = Math.max(0, Math.ceil(L.length / 4) * ch + ly - bot);
    G.save(); G.beginPath(); G.rect(0, ly - 4, W, bot - ly + 4); G.clip(); L.forEach((d, i) => { const x = 12 + (i % 4) * cw, yy = ly + Math.floor(i / 4) * ch - scrollY, sel = d.id === this.a || d.id === this.b, s = spOf(d.sp); if (yy > bot || yy < ly - ch) return; if (yy + ch / 2 > ly && yy + ch / 2 < bot) hit('m-' + d.id, x + 3, yy, cw - 6, ch - 8, () => { Sound.play('tap'); if (d.id === this.a) { this.a = this.b; this.b = null; } else if (d.id === this.b) this.b = null; else if (!this.a) this.a = d.id; else this.b = d.id; }); panel(x + 3, yy, cw - 6, ch - 8, { r: 11, plain: 1, c: sel ? '#ffe39a' : PAPER, c2: sel ? '#f0b94a' : PAPER2 }); G.globalAlpha = d.st === 3 ? .55 : 1; putThumb(s, d.st, x + (cw - 56) / 2, yy + 2, 56, { gild: d.gild }); G.globalAlpha = 1; seals(s.els, x + 16, yy + 13, 8); text(nameOf(d), x + cw / 2, yy + ch - 28, 13.5, { a: 'center', w: 800, max: cw - 14 }); text(d.st === 3 ? 'Merged' : 'Lv ' + d.lv, x + cw / 2, yy + ch - 14, 13.5, { a: 'center', w: 500 }); }); G.restore();
  },
  warn(a, b, n) { Dialog.ask('Merge for good?', `${nameOf(a)} (level ${a.lv}) and ${nameOf(b)} (level ${b.lv}) will both be gone, and ${nameOf(n)} takes their place. This can’t be undone.`, [['Keep them both', () => {}, '#6b7f34'], ['Merge them', () => this.run(a, b), '#7a4a86']]); },
  run(a, b) {
    if (FUSION.canMerge(a, b)) return; const d = FUSION.merge(a, b), old = { a: stats(a), b: stats(b) }, spot = Math.min(...[a.id, b.id].map(i => { const k = S.team.indexOf(i); return k < 0 ? 9 : k; }));
    S.dragons = S.dragons.filter(q => q !== a && q !== b); S.team = S.team.filter(i => i !== a.id && i !== b.id); d.id = 'd' + S.next++; S.dragons.push(d); mark(d.sp, 3, 2); if (spot < 9) S.team.splice(spot, 0, d.id); else if (S.team.length < 3) S.team.push(d.id); save(); go('ceremony', { a, b, d, old }); Sound.play('evolve');
  },
};
SCENES.ceremony = {
  enter(o) { Object.assign(this, o); this.t = 0; this.rang = 0; },
  draw(dt) {
    this.t += dt * (calm() ? .8 : 1); const { a, b, d, t, old } = this, s = spOf(d.sp), L = FUSION.ceremonyTime; FUSION.ceremony(G, W, H, t < L ? t : L, a, b, d); if (t >= L) { /* keep it breathing after the scene ends */ }
    if (t > 3.3 && !this.rang) { this.rang = 1; Sound.play('born'); tell(`${s.names[0]} was born`); } if (t > 4.1) text(s.names[0] + '!', W / 2, 82, 54, { a: 'center', head: 1, c: '#fff1cf', line: INK, lw: 9, max: W - 30 });
    if (t > L - .5) { const top = f => Math.max(old.a[f], old.b[f]); Evolve.card(ease((t - L + .5) / .4), { hp: top('hp'), atk: top('atk'), def: top('def'), spd: top('spd') }, stats(d), `${s.els.map(e => EL[e].name).join(' and ')} in one dragon. New move: ${s.move || EL[s.els[0]].sig}.`, () => go('detail', d.id)); }
  },
};

// ---------- Types ----------
SCENES.types = {
  draw() {
    parchment(); hit('back', 0, 0, 96, 58, () => go('book')); panel(12, 12, 78, 36, { r: 18, plain: 1 }); text('Back', 51, 36, 18, { a: 'center', w: 800 }); text('Types', W / 2, 44, 38, { a: 'center', head: 1 }); const rh = Math.min(64, (H - 78) / TYPES.length); text('is strong against', W - 20, 66, 14.5, { a: 'right', w: 500 });
    TYPES.forEach((e, i) => { const E = EL[e], y = 72 + i * rh; panel(10, y, W - 20, rh - 6, { r: 11, plain: 1 }); const big = rh > 52; seal(G, e, 32, y + (rh - 6) / 2, Math.min(14, rh * .26)); text(E.name, 54, y + (big ? 24 : (rh - 6) / 2 + 6), 19, { w: 800 }); if (big) text(E.mark, 54, y + 43, 14, { w: 500, max: W - 54 - 132 }); E.beats.forEach((b, k) => { const x = W - 30 - (1 - k) * 52; seal(G, b, x - 4, y + (rh - 6) / 2 - (big ? 6 : 0), Math.min(11, rh * .2)); if (big) text(EL[b].name, x - 4, y + 49, 13, { a: 'center', w: 700 }); }); if (!E.beats.length) text('Even with all', W - 24, y + (rh - 6) / 2 + 5, 14.5, { a: 'right', w: 700 }); });
  },
};

// ---------- Book ----------
SCENES.book = {
  draw() {
    parchment(); const got = SP.reduce((n, s) => n + [0, 1, 2].filter(i => S.book[s.id + ':' + i] === 2).length, 0), rh = 116, cw = (W - 24) / 3, mk = Object.keys(S.book).filter(k => k.includes('+')).map(k => k.split(':')[0]), my = 74 + SP.length * rh + 24, all = SP.reduce((n, a, i) => n + SP.slice(i + 1).filter(b => b.els[0] !== a.els[0]).length, 0); scrollMax = my + 60 + Math.ceil(Math.max(1, mk.length) / 3) * rh + 70 - H;
    G.save(); G.translate(0, -scrollY); SP.forEach((s, r) => { const y = 74 + r * rh; if (y - scrollY > H || y + rh - scrollY < 50) return; panel(10, y, W - 20, rh - 10, { r: 12, plain: 1 }); const seen = [0, 1, 2].some(i => S.book[s.id + ':' + i]); if (seen) seals(s.els, 28, y + 18, 10); for (let i = 0; i < 3; i++) { const v = S.book[s.id + ':' + i] || 0, x = 12 + i * cw; putThumb(s, i, x + (cw - 80) / 2, y + 4, 80, { dark: v ? '' : '#8a7058' }); text(v ? s.names[i] : '?', x + cw / 2, y + 99, 15.5, { a: 'center', w: 800, max: cw - 10 }); if (v === 2) star(G, x + cw - 18, y + 18, 7.5, '#f2b632', 1.5, -Math.PI / 2); } });
    text('Merged dragons', 18, my + 16, 26, { head: 1 }); text(`${mk.length} of ${all}`, W - 18, my + 14, 17, { a: 'right', w: 700 }); if (!mk.length) para('Two final forms of different types can merge. Each pair makes its own dragon.', 18, my + 42, W - 36, 16); mk.forEach((id, k) => { const s = spOf(id), x = 12 + (k % 3) * cw, y = my + 32 + Math.floor(k / 3) * rh; panel(x + 2, y, cw - 4, rh - 10, { r: 12, plain: 1 }); putThumb(s, 3, x + (cw - 78) / 2, y + 4, 78); seals(s.els, x + 16, y + 16, 8); text(s.names[0], x + cw / 2, y + 98, 15, { a: 'center', w: 800, max: cw - 12 }); });
    G.restore(); G.drawImage(cache.get('paper' + (H | 0)), 0, 0, W * RES, 60 * RES, 0, 0, W, 60); G.beginPath(); G.moveTo(0, 60); G.lineTo(W, 60); ink(G, 1.6, alpha(INK, .5)); text('Dragon book', 16, 44, 34, { head: 1, max: W - 200 }); text(`${got} of ${SP.length * 3}`, W - 104, 40, 18, { a: 'right', w: 800 }); btn('types', 'Types', W - 92, 14, 80, 32, () => go('types'), { size: 17, c: '#5d6f86' }); tabs('book');
  },
};
SCENES.battle = { ...BattleScene, draw: BattleScene.draw, enter() { if (B && B.end) B.me.forEach(u => { u.st = u.d.st; u.fade = u.hp > 0 ? 1 : 0; }); } };
