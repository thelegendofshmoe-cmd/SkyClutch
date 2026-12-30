// ---------- Battle ----------
let B = null;
const Battle = {
  start(kind, li) {
    const L = LANDS[li]; S.here = li; let foes;
    if (kind === 'guard') foes = L.team.map(([sp, lv]) => ({ sp, lv, st: formAt(lv), spirit: 3, gild: 0 }));
    else {
      const total = L.wild.reduce((s, w) => s + w[1], 0); let r = Math.random() * total, id = L.wild[0][0]; for (const [sp, w] of L.wild) if ((r -= w) < 0) { id = sp; break; }
      S.dry++; // a family you don't have yet turns up sooner after a dry spell
      const fresh = L.wild.map(w => w[0]).filter(sp => !S.dragons.some(d => d.sp === sp)); if (S.dry > 4 && fresh.length) id = pick(fresh); if (fresh.includes(id)) S.dry = 0;
      const first = !S.won && li === 0, lead = team()[0].lv; let lv = L.lv[0] + roll(L.lv[1] - L.lv[0] + 1); if (first) { lv = 2; id = 'sprigwing'; } else if (li === 0) lv = clamp(lv, 2, Math.max(3, lead + 1));
      foes = [{ sp: id, lv, st: formAt(lv), spirit: 1 + Math.min(4, Math.floor(Math.pow(Math.random(), 1.5) * 5)), gild: Math.random() < 1 / 24 ? 1 : 0 }];
    }
    B = { kind, li, me: team().map(unit), foes: foes.map(unit), mi: 0, fi: 0, busy: true, msg: '', fx: [], pops: [], hearts: 0, shake: 0, tame: null, t: 0, used: new Set([team()[0].id]), sheet: '' };
    B.foes.forEach(f => mark(f.d.sp, f.st, 1)); B.need = [3, 4, 5][B.foes[0].sp.rare] + (B.foes[0].st > 1 ? 1 : 0); save(); go('battle'); this.intro();
  },
  get a() { return B.me[B.mi]; }, get f() { return B.foes[B.fi]; },
  async intro() {
    const f = this.f, a = this.a, b = B, n = nameOf(f.d); a.ox = -260; f.ox = 260; b.zoom = 1; b.tint = 0;
    say(b.kind === 'guard' ? (LANDS[b.li].keeper ? `Keeper ${LANDS[b.li].keeper} sends out ${n}!` : `${n} rises from the last light.`) : f.d.gild ? `A gilded ${n}! Those are very rare.` : `A wild ${n} looks you over.`);
    await Promise.all([arrive(a, -1), arrive(f, 1)]); if (f.d.gild) Sound.play('born'); await cry(f); await wait(.25); if (B === b) this.plan();
  },
  plan() { // the foe shows what it will do next
    const f = this.f, b = B; f.guard = this.a.guard = 0; B.busy = false;
    if (f.wound) f.next = 'slam'; else { const r = Math.random(); const hard = B.kind === 'guard'; f.next = f.br >= 4 && f.st > 0 && r < .75 ? 'sig' : f.br >= 2 && r < .5 ? 'breath' : r < .62 + (hard ? 0 : .1) && r > .5 && f.d.lv > 3 ? 'wind' : r > .92 ? 'guard' : 'claw'; }
    const tips = [['first', 'Body strikes build breath. Two make a breath attack.'], ['wind', 'It’s winding up a heavy hit. Guard next turn!'], ['tame', B.kind === 'wild' && f.hp < f.max * .6 && 'It’s tired. Tap Tame to win its trust!'], ['el', mult(bestEl(this.a.sp.els, f.sp.els), f.sp.els) > 1 && `${EL[bestEl(this.a.sp.els, f.sp.els)].name} is strong against ${EL[f.sp.els[0]].name}. Use your breath!`]];
    if (f.next === 'slam') return say(`${nameOf(f.d)} is about to slam. Guard!`); for (const [k, m] of tips) if (m && !S.tips[k] && (k !== 'wind')) { S.tips[k] = 1; return say(m); } say('What will ' + nameOf(this.a.d) + ' do?');
  },
  async act(move, arg) {
    if (B.busy) return; const b = B; B.busy = true; const a = this.a, f = this.f;
    if (move === 'swap') { await this.swapTo(arg); await this.foeTurn(); return this.end(b); }
    if (move === 'guard') { a.guard = 1; Sound.play('guard'); } if (f.next === 'guard') f.guard = 1;
    const mine = async () => { if (a.hp > 0 && f.hp > 0) await this.strike(a, f, move, 1); }, theirs = () => this.foeTurn();
    if (a.spd >= f.spd || move === 'guard') { await mine(); if (f.hp > 0) await theirs(); } else { await theirs(); if (a.hp > 0) await mine(); } await this.end(b);
  },
  async foeTurn() {
    const a = this.a, f = this.f; if (f.hp <= 0 || a.hp <= 0) return; if (f.stun) { f.stun = 0; f.wound = 0; say(`${nameOf(f.d)} is stunned and misses its turn.`); await settle(f, .3); await wait(.6); return; }
    if (f.next === 'wind') { f.wound = 1; f.br = Math.min(5, f.br + 1); Sound.play('wind'); say(`${nameOf(f.d)} rears back…`); fx('gather', f, EL[bestEl(f.sp.els, a.sp.els)].lite, { el: bestEl(f.sp.els, a.sp.els), big: 1 }); await pose(f, { rear: .34, neck: -.55, head: .3, swell: 1.2, power: 1.2, shake: .4, crouch: .25, flap: .8 }, .5); await wait(.35); return; }
    f.wound = 0; await this.strike(f, a, f.next, -1);
  },
  async strike(a, d, move, dir) {
    const name = nameOf(a.d); if (a.stun) { a.stun = 0; say(`${name} is stunned and misses its turn.`); await pose(a, { head: .5, neck: .4 }, .2); await settle(a, .3); await wait(.4); return; }
    if (move === 'guard') { a.guard = 1; a.br = Math.min(5, a.br + 1); say(`${name} braces itself.`); fx('ring', a, EL[a.sp.els[0]].lite); await pose(a, { crouch: .5, neck: .3, flap: .7, tail: -.2 }, .2); await wait(.35); return; }
    const el = bestEl(a.sp.els, d.sp.els), E = EL[el], h = damage(a, d, move, el), kind = a.sp.hit, big = move === 'sig' || move === 'slam', pa = pos(a), pd = pos(d); let hurt = Promise.resolve(), dealt = 0; B.top = a; B.look = d;
    const land = (part = 1, second) => { // the moment it connects
      if (h.miss) { if (second) return; d.dodge = 0; pop(d, h.miss, '#eafcf4', 20); Sound.play('whoosh'); hurt = pose(d, { ox: 34 * dir, oy: -26, hang: .6, flap: .8 }, .12).then(() => settle(d, .24)); return; }
      let v = Math.max(1, Math.round(h.v * part)); dealt += v; if (d.shield && !h.pierce) { const s = Math.min(d.shield, v); d.shield -= s; v -= s; } d.hp = Math.max(0, d.hp - v); d.flash = 1; d.fresh = 0; Sound.play(d.guard ? 'guard' : 'hurt'); if (byBody(move)) { Sound.play('claw'); fx('impact', d, '#fff', { kind, flip: second }); if (el && a.sp.els.length) fx('spark', d, E.lite, { el: a.sp.els[0] }); } hold(big ? .11 : .06); thud(big ? 1.1 : .35);
      pop(d, Math.round(h.v * part), h.m > 1 ? '#ffd84f' : h.m < 1 ? '#d9d2c0' : '#ffffff', h.v > d.max * .3 ? 38 : 30, second ? -22 : 0); if (!second) { if (h.m > 1) pop(d, 'Strong!', '#ffd84f', 20, 26); else if (h.m < 1) pop(d, 'Weak hit', '#e6dcc4', 18, 24); else if (h.lucky) pop(d, 'Lucky!', '#ffb3a0', 20, 26); } hurt = flinch(d, dir, byBody(move) ? '' : el, big, d.guard && !h.pierce);
    };
    if (move === 'claw') { a.br = Math.min(5, a.br + 1); say(`${name}: ${HIT[kind]}!`); await HITS[kind](a, d, dir, [Math.abs(pd[0] - pa[0]), pd[1] - pa[1]], land); }
    else if (move === 'breath') { a.br -= 2; say(`${name} breathes ${E.name.toLowerCase()}!`); await breathe(a, d, el, dir, land); }
    else { if (move === 'sig') a.br -= 4; say(move === 'sig' ? `${name} uses ${a.sp.move || E.sig}!` : `${name} slams down!`); B.tintTo = .5; B.tintC = mix(E.col, '#1a1024', .62); B.zoomTo = 1.1; if (move === 'sig') await BIG[el](a, d, dir, land); else { await settle(a, .12); await HITS.stomp(a, d, dir, [Math.abs(pd[0] - pa[0]), pd[1] - pa[1]], () => { fx('erupt', d, E.lite, { el, from: a, len: .85 }); land(); }); } B.tintTo = 0; B.zoomTo = 1; }
    await Promise.all([hurt, settle(a, .28)]); B.top = null;
    if (!h.miss) { if (move === 'sig') for (const e of a.sp.els) this.effect(e, a, d, dealt); if (byBody(move)) this.touch(a, d, dealt); } await wait(.2);
  },
  touch(a, d, v) { // traits that work when bodies meet
    if (has(a, 'venom') && d.hp > 0 && Math.random() < .3) { d.poison = Math.max(d.poison, 2); pop(d, 'Poisoned', EL.venom.lite, 18, 44); } if (has(a, 'shade')) { const q = Math.min(a.max - a.hp, Math.round(v * .18)); if (q > 0) { a.hp += q; pop(a, '+' + q, EL.shade.lite, 18, 44); } }
    if (has(d, 'storm') && a.hp > 1) { const q = Math.min(a.hp - 1, Math.max(1, Math.round(v * .12))); a.hp -= q; pop(a, q, EL.storm.lite, 20, 44); fx('crackle', a, EL.storm.lite); }
  },
  effect(e, a, d, v) {
    const say2 = (u, s, c) => pop(u, s, c, 18, 44);
    if (e === 'ember') { d.burn = 3; say2(d, 'Burning', EL.ember.lite); } if (e === 'frost') { d.weak = 3; say2(d, 'Weakened', EL.frost.lite); } if (e === 'storm' && Math.random() < .5) { d.stun = 1; say2(d, 'Stunned', EL.storm.lite); } if (e === 'stone') { d.br = 0; say2(d, 'Out of breath', EL.stone.lite); } if (e === 'venom') { d.poison = 4; say2(d, 'Poisoned', EL.venom.lite); } if (e === 'gale') { a.dodge = 1; say2(a, 'On the wind', EL.gale.lite); } if (e === 'shade') { d.blind = 2; say2(d, 'Blinded', EL.shade.lite); }
    if (e === 'grove') { a.shield = Math.round(a.max * .22); say2(a, 'Shield', EL.grove.lite); } if (e === 'tide') { const q = Math.min(a.max - a.hp, Math.round(v * .4)); a.hp += q; if (q) say2(a, '+' + q, EL.tide.lite); } if (e === 'star') a.br = Math.min(5, a.br + 2);
  },
  async end(b) {
    if (B !== b) return; for (const u of [this.a, this.f]) { for (const [k, e, n] of [['burn', 'ember', .07], ['poison', 'venom', .06]]) if (u.hp > 0 && u[k]) { u[k]--; const q = Math.max(1, Math.round(u.max * n)); u.hp = Math.max(0, u.hp - q); pop(u, q, EL[e].lite, 24); fx('spark', u, EL[e].lite, { el: e }); await wait(.35); } if (u.hp > 0 && u.hp < u.max && has(u, 'grove')) { const q = Math.min(u.max - u.hp, Math.max(1, Math.round(u.max * .04))); u.hp += q; pop(u, '+' + q, EL.grove.lite, 18); } if (u.weak) u.weak--; if (u.blind) u.blind--; if (u.guard) settle(u, .25); }
    if (this.f.hp <= 0) return this.foeDown(b); if (this.a.hp <= 0) return this.meDown(b); this.plan();
  },
  async drop(u, dir) { Sound.play('faint'); await pose(u, { neck: -.4, head: -.4, mouth: .8, rear: .2 }, .2); u.faint = 1; await pose(u, { crouch: 1.1, neck: 1.25, head: .35, rear: -.1, mouth: 0, flap: -.8, tail: -.35, ox: dir * 12 }, .4, inQ); dust(u, 0, 10); thud(.4); await wait(.25); await tween(.35, k => { u.fade = 1 - k; }); },
  async foeDown(b) {
    const f = this.f; say(b.kind === 'wild' ? `${nameOf(f.d)} has had enough and flies off.` : `${nameOf(f.d)} is worn out!`); await this.drop(f, 1); b.xp = (b.xp || 0) + winXp(f.d);
    if (b.fi < b.foes.length - 1) { b.fi++; const n = this.f; n.ox = 260; say(`Keeper ${LANDS[b.li].keeper} sends out ${nameOf(n.d)}!`); await arrive(n, 1); await cry(n); return this.plan(); }
    await cry(this.a); this.won(b, false);
  },
  async meDown(b) {
    const a = this.a; say(`${nameOf(a.d)} needs a rest!`); await this.drop(a, -1); const i = b.me.findIndex(u => u.hp > 0);
    if (i < 0) { Sound.play('lose'); const xp = Math.round((b.xp || 0) * .5 + winXp(this.f.d) * .25); this.finish(b, 'lost', xp); return; }
    b.mustSwap = true; b.sheet = 'swap'; say('Who goes next?'); b.busy = false;
  },
  async swapTo(i) {
    const was = this.a, forced = B.mustSwap; B.mustSwap = false; B.sheet = ''; if (!forced) { say(`${nameOf(was.d)}, come back!`); await pose(was, { turn: -1 }, .16); await pose(was, { ox: -260, step: 9 }, .3, inQ); } B.mi = i; B.used.add(this.a.d.id); const n = this.a; Object.assign(n, WHOLE, { p: {} }); n.ox = -260; say(`Go, ${nameOf(n.d)}!`); await arrive(n, -1); await wait(.15);
  },
  async forced(i) { const b = B; B.busy = true; await this.swapTo(i); if (B === b) this.plan(); },
  // Taming: three taps for each honeycake. Hearts stay filled between tries.
  tryTame() {
    if (B.busy || S.cakes < 1) return; S.cakes--; save(); B.busy = true; const f = this.f, tired = 1 - f.hp / f.max; B.tame = { a: -Math.PI / 2, dir: 1, left: 3, mid: Math.random() * TAU, wide: lerp(.62, 1.9, clamp(tired * 1.15, 0, 1)) * [1, .9, .82][f.sp.rare], speed: 2.5 + f.st * .25 + f.sp.rare * .15, in: 0, glow: 0, miss: 0 };
    say('Tap when the honeycake crosses the green.');
  },
  tapTame() {
    const m = B.tame; if (!m || m.in < .35 || m.done) return; let q = Math.abs(((m.a - m.mid) % TAU + TAU * 1.5) % TAU - Math.PI); const ok = q <= m.wide / 2 + .05; m.left--;
    if (ok) { B.hearts++; m.glow = 1; Sound.play('heart'); fx('spark', this.f, '#ff9c9c'); } else { m.miss = 1; Sound.play('miss'); } m.dir *= -1; m.speed *= 1.09; m.wide *= .93; m.mid = m.a + m.dir * (1.7 + Math.random() * 2.6);
    say(B.hearts >= B.need ? 'It trusts you!' : ok ? pick(['It leans closer.', 'Its ears perk up.', 'It likes that.']) : pick(['Too soon. It flinches.', 'Not quite.', 'It backs off a step.'])); if (B.hearts >= B.need || !m.left) { m.done = 1; this.afterTame(); }
  },
  async afterTame() {
    const b = B; await wait(.7); b.tame = null;
    if (b.hearts >= b.need) { const f = this.f; Sound.play('win'); say(`${nameOf(f.d)} is yours!`); for (let i = 0; i < 3; i++) { fx('spark', f, '#ff9c9c'); await tween(.3, u => { f.oy = -22 * Math.sin(u * Math.PI); f.p.hang = Math.sin(u * Math.PI) * .6; f.p.wag = 1; }); } b.got = addDragon({ sp: f.d.sp, st: f.d.st, lv: f.d.lv, xp: 0, spirit: f.d.spirit, gild: f.d.gild }); S.tamed++; b.xp = winXp(f.d); this.won(b, true); return; }
    say(`${nameOf(this.f.d)} isn’t sure about you yet.`); await wait(.6); await this.foeTurn(); await this.end(b);
  },
  won(b, tamed) {
    S.won++; const L = LANDS[b.li]; let note = '';
    if (b.kind === 'wild') { S.wins[b.li]++; S.cakes += tamed ? 0 : 1; if (!tamed) note = 'You found a honeycake.'; }
    else { S.cakes += 4; const first = !S.beat[b.li]; S.beat[b.li]++; note = 'You earned 4 honeycakes.'; if (first && b.li < LANDS.length - 1) note = `The way to ${LANDS[b.li + 1].name} is open. You earned 4 honeycakes.`; if (b.li === LANDS.length - 1) { b.got = addDragon({ sp: 'duskmote', st: 1, lv: 17, xp: 0, spirit: first ? 5 : 2 + roll(4), gild: 0 }); note = `${first ? 'A' : 'Another'} Halflight hatched from the last light and follows you home.`; } b.xp = Math.round(b.xp * 1.4); if (first) b.opened = 1; }
    this.finish(b, 'won', b.xp, note);
  },
  finish(b, how, xp, note = '') {
    const rows = team().filter(d => d !== b.got).map(d => { const full = b.used.has(d.id), q = Math.round(xp * (full ? 1 : .6)), was = { lv: d.lv, xp: d.xp }, old = stats(d); const up = gain(d, q); return { d, q, was, up, old }; });
    save(); if (how === 'won') Sound.play('win'); b.end = { how, rows, note, t: 0, rang: {} }; b.sheet = ''; say('');
  },
};
function say(m) { if (B) { B.msg = m; } if (m) tell(m); }
const stageH = () => H - 226;
function pos(u) { const me = B.me.includes(u), h = stageH(); return me ? [W * .3 + u.ox, h * .945 + u.oy] : [W * (u.st > 1 ? .665 : .715) + u.ox, h * .565 + u.oy]; }
function pop(u, s, c, size, dy = 0) { B.pops.push({ u, s: String(s), c, size, dy, t: 0, x: (Math.random() - .5) * 26 }); }
const zoomOf = u => Z[u.st] * (B.me.includes(u) ? 1.06 : .96) * (H < 640 ? .88 : 1) * (u.sp.plan === 'wyv' && u.st > 1 ? .9 : 1);
const tall = u => RIG[u.sp.plan][Math.min(2, u.st)].H * zoomOf(u);
async function arrive(u, side) { // flyers swoop in, the rest walk or slither
  const fly = u.sp.plan === 'wyv' || u.sp.plan === 'sky' || u.sp.look.wings !== 'none'; u.ox = side * 250; if (fly) { u.oy = -150; u.p.hang = 1; await Promise.all([pose(u, { ox: 0, oy: 0, hang: 0 }, .72), beat(u, .72, 3)]); dust(u, 0, 7); await pose(u, { crouch: .45, flap: .5 }, .08); } else await pose(u, { ox: 0, step: 19, wave: u.sp.plan === 'serp' ? .3 : 0 }, .75, linear); await settle(u, .2);
}
async function cry(u) { // a call, with a flash of its type
  QUIRK[u.sp.els[0]](u); Sound.play('roar'); await pose(u, { rear: .35, neck: -.45, head: -.2, mouth: 1, flap: .9, power: 1.2, tail: .25 }, .22); u.p.shake = .4; await wait(.28); await settle(u, .26);
}
const ADD = ['ox', 'oy', 'spin'];
function drawUnit(u, me, dt) {
  if (u.fade <= 0) return; const g = u.idle, z = zoomOf(u); g.w = clamp(g.w + (B.busy || B.tame ? -dt * 7 : dt * 3), 0, 1); const o = {}; for (const k of POSE) { const v = (u.p[k] || 0) + (g.p[k] || 0) * g.w; if (v) o[k] = v; } if (u.hp > 0 && u.hp < u.max * .28) { o.crouch = (o.crouch || 0) + .28; o.neck = (o.neck || 0) + .3; } // worn out
  const p = pos(u), ox = g.ox * g.w, oy = g.oy * g.w, jump = clamp((o.hang || 0) + (oy < 0 ? .5 : 0), 0, 1), sx = Math.abs(u.turn) < .12 ? .12 * (Math.sign(u.turn) || 1) : u.turn, shake = o.shake ? Math.sin(clock * 83) * 1.8 * o.shake : 0;
  G.save(); G.globalAlpha = u.fade; const wd = [44, 62, 100, 104][u.st] * z; if (u.shadow) { const b = B.me.includes(u) ? [W * .3, stageH() * .945] : [W * (u.st > 1 ? .665 : .715), stageH() * .565]; G.beginPath(); G.ellipse(b[0] + u.shadow[0], b[1] + u.shadow[1] + 2, wd * .8, 13 * z, 0, 0, TAU); G.fillStyle = alpha(INK, .4); G.fill(); } else { G.beginPath(); G.ellipse(p[0] + ox, p[1] + 2 + jump * 46, wd * (1 - jump * .35), [7, 10, 15, 15][u.st] * z * (1 - jump * .3), 0, 0, TAU); G.fillStyle = alpha(INK, .3 * (1 - jump * .4)); G.fill(); }
  G.translate(p[0] + ox + shake, p[1] + oy); const spin = u.spin + g.spin * g.w; if (spin) { G.translate(0, -tall(u) * .42); G.rotate(spin * (me ? 1 : -1)); G.translate(0, tall(u) * .42); } if (u.sink) { G.beginPath(); G.rect(-300, -600, 600, 602); G.clip(); G.translate(0, u.sink * tall(u) * 1.1); } G.scale((me ? z : -z) * sx, z * u.sq);
  const po = drawDragon(G, u.sp, u.st, { t: clock + (me ? 0 : 2), ...o, faint: u.faint, gild: u.d.gild, blink: ((clock + (me ? 0 : 1.7)) % 4.2) < .13 }); G.restore(); const rig = RIG[u.sp.plan][Math.min(2, u.st)]; u.last = { hd: po.hd, hr: po.hr, s: rig.h[2], air: (rig.air || 0) * 1.1, z, f: (me ? 1 : -1) * Math.sign(sx) };
  if (u.d.gild && u.hp > 0) for (let i = 0; i < 4; i++) { const v = (clock * .5 + i / 4) % 1; star(G, p[0] + Math.sin(i * 5 + 1) * 46, p[1] - tall(u) * (.15 + .7 * ((i * .37) % 1)), 6 * Math.sin(v * Math.PI), '#fff3b0', .8, 0, 4, .3); }
  if (u.flash > 0) { const m = mid(u), q = G.createRadialGradient(m[0], m[1], 4, m[0], m[1], tall(u) * .5); q.addColorStop(0, `rgba(255,255,255,${.75 * u.flash})`); q.addColorStop(1, 'rgba(255,255,255,0)'); G.fillStyle = q; G.beginPath(); G.arc(m[0], m[1], tall(u) * .5, 0, TAU); G.fill(); u.flash = Math.max(0, u.flash - dt * 5); }
  if (u.guard || u.shield) { const m = mid(u); G.save(); G.globalAlpha = u.guard ? .6 : .36; const c = EL[u.shield ? 'grove' : u.sp.els[0]].lite; G.beginPath(); for (let i = 0; i <= 6; i++) { const a = i / 6 * TAU + Math.PI / 6; G[i ? 'lineTo' : 'moveTo'](m[0] + Math.cos(a) * tall(u) * .62, m[1] + Math.sin(a) * tall(u) * .6); } G.closePath(); G.fillStyle = alpha(c, .3); G.fill(); ink(G, 3.4, c); G.restore(); }
  if (u.poison && !B.busy) bubbles(p[0], p[1] - tall(u) * .3, (clock * .4) % 1, .5, rng(5), 4); if (u.blind) for (let i = 0; i < 3; i++) { const m = mouthAt(u); flame(G, m[0] - (me ? 14 : -14), m[1] - 8, -1.6 + (i - 1) * .7, 24, 6, '#241c3a', '#4a3f70', 1.2, Math.sin(clock * 3 + i)); }
  if (!B.busy && !B.end && !calm() && u.hp > 0) { u.fid -= dt; if (u.fid < 0) { u.fid = 4 + Math.random() * 5; fidget(u); } }
}
function plate(u, x, y, w, me) {
  panel(x, y, w, me ? 56 : 52, { r: 12 }); const els = u.sp.els; seals(els, x + 21, y + 20, 11); const tx = x + 38 + (els.length - 1) * 23;
  text('Lv ' + u.d.lv, x + w - 12, y + 24, 16, { a: 'right', w: 800 }); text(nameOf(u.d), tx, y + 25, 19, { w: 800, max: w - (tx - x) - 62 });
  u.show += (u.hp - u.show) * .14; const v = u.hp / u.max; bar(x + 12, y + 32, w - 24 - (me ? 76 : 0), 11, v, v > .5 ? '#6fae3f' : v > .22 ? '#eab13a' : '#d9482b', { ghost: u.show / u.max }); if (me) text(`${Math.ceil(u.hp)}/${u.max}`, x + w - 12, y + 43, 15, { a: 'right', w: 700 });
  let bx = x + 14; const by = y + (me ? 56 : 52) + 13; const tag = (s, c) => { const q = measure(s, 13, 800) + 16; rr(bx, by - 9, q, 18, 9); G.fillStyle = c; G.fill(); ink(G, 1.4); text(s, bx + 8, by + 4.5, 13, { c: '#fff8e4', w: 800 }); bx += q + 5; };
  if (u.burn) tag('Burning', EL.ember.col); if (u.poison) tag('Poisoned', EL.venom.col); if (u.blind) tag('Blinded', EL.shade.col); if (u.dodge) tag('On the wind', EL.gale.col); if (u.weak) tag('Weakened', EL.frost.col); if (u.stun) tag('Stunned', EL.storm.col); if (u.shield) tag('Shield ' + u.shield, EL.grove.col);
}
const INTENT = { claw: ['Strike', c => ICON.claw(c)], breath: ['Breath', null], sig: ['Big breath', null], wind: ['Winding up', null], slam: ['Slam!', null], guard: ['Guard', c => ICON.guard(c)] };

const BattleScene = {
  draw(dt) {
    B.t += dt; const sh = stageH(), quake = B.shake > 0 && !calm() ? B.shake * 7 : 0, fdt = B.freeze > 0 ? 0 : dt; B.shake = Math.max(0, B.shake - dt * 2.4); B.zoom = lerp(B.zoom || 1, calm() ? 1 : B.zoomTo || 1, Math.min(1, dt * 6)); B.tint = lerp(B.tint || 0, B.tintTo || 0, Math.min(1, dt * 7));
    const a = Battle.a, f = Battle.f; G.save(); G.beginPath(); G.rect(0, 0, W, sh + 8); G.clip(); if (B.zoom > 1.002 && B.look) { const c = pos(B.look); G.translate(c[0], c[1] - 60); G.scale(B.zoom, B.zoom); G.translate(-c[0], -c[1] + 60); } G.translate(Math.sin(clock * 70) * quake, Math.cos(clock * 57) * quake); land(B.li, W, sh + 26, .3); if (B.tint > .01) { G.fillStyle = alpha(B.tintC, B.tint); G.fillRect(-20, -20, W + 40, sh + 60); }
    if (B.top === f) { drawUnit(a, true, fdt); drawUnit(f, false, fdt); } else { drawUnit(f, false, fdt); drawUnit(a, true, fdt); } drift(G, W, sh, B.li, clock); drawFx(fdt); G.restore();
    plate(f, 12, 12, W * .56, false); if (B.kind === 'guard') for (let i = 0; i < B.foes.length; i++) { G.beginPath(); G.arc(24 + i * 17, 80, 6, 0, TAU); G.fillStyle = B.foes[i].hp > 0 ? RED : '#9b8f7d'; G.fill(); ink(G, 1.6); }
    if (!B.busy && f.next && !B.end && !B.mustSwap) { // what it will do next
      const [label] = INTENT[f.next], bad = f.next === 'slam' || f.next === 'sig', w = measure(label, 16) + 34, x = W - 12 - w, y = 18, b = bad ? Math.sin(clock * 8) * 1.5 : 0; rr(x, y + b, w, 30, 15); G.fillStyle = bad ? '#ffd257' : '#fffaf0'; G.fill(); ink(G, 2); G.beginPath(); G.moveTo(x + w * .5, y + 29 + b); G.lineTo(x + w * .5 + 3, y + 40 + b); G.lineTo(x + w * .5 + 13, y + 29 + b); G.fillStyle = bad ? '#ffd257' : '#fffaf0'; G.fill(); ink(G, 1.6); G.fillRect(x + w * .5 + 1, y + 26 + b, 11, 3.4);
      G.save(); G.translate(x + 17, y + 15 + b); if (f.next === 'claw' || f.next === 'guard') { G.scale(.8, .8); INTENT[f.next][1](INK); } else seal(G, bestEl(f.sp.els, a.sp.els), 0, 0, 9); G.restore(); text(label, x + 29, y + 20.5 + b, 16, { w: 800 });
    }
    if (B.kind === 'wild' && B.hearts) for (let i = 0; i < B.need; i++) heart(G, 25 + i * 20, 82, 7.5, i < B.hearts ? '#ef6a6a' : '#e6d6b2');
    // the control panel
    rr(-6, sh, W + 12, H - sh + 20, 20); G.fillStyle = '#4a3038'; G.fill(); ink(G, 2.6); const my = sh - 34; plate(a, W * .4, my, W * .6 - 12, true);
    for (let i = 0; i < 5; i++) { const x = 25 + i * 21, y = sh + 11; G.beginPath(); G.arc(x, y + 2, 7.4, 0, TAU); G.fillStyle = i < a.br ? EL[a.sp.els[0]].lite : '#332028'; G.fill(); ink(G, 1.8); } text('Breath', 14, my + 28, 14, { c: '#fff6df', w: 800, line: INK, lw: 4 });
    const lines = wrap(B.msg || '', W - 32, 17, 700); lines.slice(0, 2).forEach((l, i) => text(l, W / 2, sh + (lines.length > 1 ? 42 : 50) + i * 19, 17, { a: 'center', c: '#fff3d6', w: 700 }));
    if (B.tame) this.tame(dt); else if (B.end) Results.draw(dt); else if (B.sheet === 'swap') this.swap(); else this.moves(sh + 70);
  },
  moves(y) {
    const a = Battle.a, f = Battle.f, off = B.busy, gap = 8, w = (W - 24 - gap) / 2, el = bestEl(a.sp.els, f.sp.els), E = EL[el], m = mult(el, f.sp.els), hint = m > 1 ? ', strong here' : m < 1 ? ', weak here' : '';
    const sealIcon = c => seal(G, el, 0, 0, 11), h = 47;
    btn('claw', HIT[a.sp.hit], 12, y, w, h, () => Battle.act('claw'), { off, icon: ICON.claw, sub: '+1 breath', c: '#8a5a43' });
    btn('guard', 'Guard', 12 + w + gap, y, w, h, () => Battle.act('guard'), { off, icon: ICON.guard, sub: 'Block most, +1 breath', c: '#5d6f86', pulse: !off && f.next === 'slam' });
    btn('breath', E.name + ' breath', 12, y + h + 9, w, h, () => Battle.act('breath'), { off: off || a.br < 2, icon: sealIcon, sub: a.br < 2 ? 'Needs 2 breath' : 'Costs 2' + hint, c: E.col });
    if (a.st) btn('sig', a.sp.move || E.sig, 12 + w + gap, y + h + 9, w, h, () => Battle.act('sig'), { off: off || a.br < 4, icon: sealIcon, sub: a.br < 4 ? 'Needs 4 breath' : 'Costs 4' + hint, c: mix(E.col, '#7a2a5a', .35), pulse: !off && a.br >= 4 });
    else btn('sig', 'Big breath', 12 + w + gap, y + h + 9, w, h, () => {}, { off: true, icon: sealIcon, sub: 'Learned in form 2' });
    const y3 = y + h * 2 + 18, n = B.me.filter(u => u.hp > 0 && u !== a).length, wild = B.kind === 'wild', c3 = (W - 24 - gap * 2) / 3;
    if (wild) btn('tame', `Tame  ${S.cakes}`, 12, y3, c3, 34, () => Battle.tryTame(), { off: off || !S.cakes, icon: () => cake(G, 0, 0, 10), c: '#6b7f34', size: 17, pulse: !off && S.cakes > 0 && f.hp < f.max * .4 });
    btn('swap', 'Swap', wild ? 12 + c3 + gap : 12, y3, c3, 34, () => { B.sheet = 'swap'; }, { off: off || !n, icon: ICON.swap, c: '#6d5a70', size: 17 });
    btn('run', wild ? 'Leave' : 'Give up', 12 + (c3 + gap) * 2, y3, c3, 34, () => { if (wild) { say(''); B = null; go('map'); } else Dialog.ask('Give up this battle?', 'You keep everything you have. The Keeper will wait.', [['Give up', () => { B = null; go('map'); }], ['Keep going', () => {}]]); }, { off, icon: ICON.run, c: '#6d5a70', size: 17 });
  },
  swap() {
    const y = stageH() + 66, w = (W - 24 - 16) / 3; B.me.forEach((u, i) => { const x = 12 + i * (w + 8), off = u.hp <= 0 || i === B.mi, on = !off && hit('sw' + i, x, y, w, 104, () => { if (B.mustSwap) Battle.forced(i); else { B.sheet = ''; Battle.act('swap', i); } }); panel(x, y + (on ? 3 : 0), w, 104, { c: off ? '#c9b893' : PAPER, c2: off ? '#b5a27b' : PAPER2, plain: 1 }); G.globalAlpha = u.hp > 0 ? 1 : .4; putThumb(u.sp, u.st, x + w / 2 - 32, y + 2, 64, { gild: u.d.gild }); G.globalAlpha = 1; text(nameOf(u.d), x + w / 2, y + 80, 15, { a: 'center', w: 800, max: w - 10 }); bar(x + 10, y + 87, w - 20, 9, u.hp / u.max, '#6fae3f'); });
    if (!B.mustSwap) btn('back', 'Back', 12, y + 112, W - 24, 34, () => { B.sheet = ''; }, { c: '#6d5a70', size: 17 });
  },
  tame(dt) {
    const m = B.tame, sh = stageH(), x = W * .56, y = sh * .43, R = Math.min(118, W * .3); m.in += dt; if (!m.done) m.a += m.dir * m.speed * dt * (calm() ? .75 : 1); m.glow = Math.max(0, m.glow - dt * 2.5); m.miss = Math.max(0, m.miss - dt * 3);
    G.beginPath(); G.rect(0, 0, W, sh); G.arc(x, y, R + 26, 0, TAU, true); G.fillStyle = alpha(INK, .42 * ease(m.in / .3)); G.fill();
    G.beginPath(); G.arc(x, y, R, 0, TAU); ink(G, 21); ink(G, 16, m.miss ? mix('#f5e8c9', '#e0523a', m.miss) : '#f5e8c9'); G.lineCap = 'butt'; G.beginPath(); G.arc(x, y, R, m.mid - m.wide / 2, m.mid + m.wide / 2); G.strokeStyle = INK; G.lineWidth = 18; G.stroke(); G.beginPath(); G.arc(x, y, R, m.mid - m.wide / 2 + .02, m.mid + m.wide / 2 - .02); G.strokeStyle = mix('#77b13f', '#fff7b0', m.glow); G.lineWidth = 14; G.stroke();
    cake(G, x + Math.cos(m.a) * R, y + Math.sin(m.a) * R, 17); for (let i = 0; i < B.need; i++) heart(G, x + (i - (B.need - 1) / 2) * 30, y + R + 40, 11, i < B.hearts ? '#ef6a6a' : '#f5e8c9', 2);
    hit('tamepad', 0, 0, W, H, () => {}); btn('tametap', 'Now!', W / 2 - 90, sh + 78, 180, 66, () => {}, { c: '#6b7f34', size: 28 }); text(`${m.left} ${m.left === 1 ? 'tap' : 'taps'} left`, W / 2, sh + 172, 16, { a: 'center', c: '#fff3d6' });
  },
};

const Results = {
  draw(dt) {
    const e = B.end, won = e.how === 'won', rows = e.rows, got = B.got, ph = 96 + rows.length * 62 + (got ? 76 : 0) + (e.note ? 26 : 0) + 66, y0 = Math.max(10, H - ph - 14); e.t += dt; const y = lerp(H, y0, ease(e.t / .45)); G.fillStyle = alpha(INK, .4 * ease(e.t / .4)); G.fillRect(0, 0, W, H); panel(10, y, W - 20, ph);
    text(won ? (got && B.kind === 'wild' ? 'A new friend!' : B.kind === 'guard' ? (LANDS[B.li].keeper ? `Keeper ${LANDS[B.li].keeper} bows` : 'The last light is yours') : 'You won!') : 'Worn out', W / 2, y + 42, 36, { a: 'center', head: 1, max: W - 60 }); let yy = y + 56;
    if (!won) { para('Your team rests and is ready again. They still learned a little.', 28, yy + 14, W - 56, 16); yy += 32; }
    if (e.note) { const l = wrap(e.note, W - 60, 16, 700); l.slice(0, 2).forEach((s, i) => text(s, W / 2, yy + 14 + i * 18, 16, { a: 'center', c: '#6b3a2a', max: W - 50 })); yy += 26 + (l.length > 1 ? 12 : 0); }
    if (got) { const s = spOf(got.sp); putThumb(s, got.st, 26, yy, 72, { gild: got.gild }); text(nameOf(got), 106, yy + 26, 22, { w: 800 }); seals(s.els, 116, yy + 44, 9); text(`Lv ${got.lv}${got.gild ? ', gilded' : ''}`, 132, yy + 49, 16, { w: 700 }); starsRow(got.spirit, 112, yy + 64, 5.5); text(S.team.includes(got.id) ? 'Joined your team' : 'Waiting in the roost', W - 26, yy + 49, 15, { a: 'right', w: 500 }); yy += 76; }
    rows.forEach((r, i) => { // experience fills up, one level at a time
      const u = clamp((e.t - .5 - i * .18) / 1.1, 0, 1); let left = r.q * ease(u), lv = r.was.lv, xp = r.was.xp; while (lv < CAP && xp + left >= need(lv)) { left -= need(lv) - xp; xp = 0; lv++; } xp += left; if (lv > (e.rang[i] || r.was.lv)) { e.rang[i] = lv; Sound.play('level'); }
      const s = spOf(r.d.sp); putThumb(s, r.d.st, 20, yy + 2, 56, { gild: r.d.gild }); text(nameOf(r.d), 82, yy + 22, 18, { w: 800, max: 150 }); text(`Lv ${lv}`, W - 26, yy + 22, 18, { a: 'right', w: 800, c: lv > r.was.lv ? RED : INK }); bar(82, yy + 30, W - 108, 12, lv >= CAP ? 1 : xp / need(lv), '#e9a63a');
      const now = stats(r.d); text(lv > r.was.lv && u >= 1 ? `Health +${now.hp - r.old.hp}  Attack +${now.atk - r.old.atk}  Defence +${now.def - r.old.def}` : lv >= CAP ? 'Top level' : `+${r.q} experience`, 82, yy + 57, 14, { w: lv > r.was.lv ? 700 : 500, c: lv > r.was.lv ? '#6b3a2a' : INK, max: W - 110 }); yy += 62;
    });
    const evo = team().concat(got || []).find(ready), by = y + ph - 58, li = B.li; if (e.t < .6) return;
    if (evo) btn('evo', `Evolve ${nameOf(evo)}!`, 24, by, W - 48, 44, () => Evolve.start(evo, () => { e.t = 9; go('battle'); }), { c: '#7a4a86', pulse: 1 });
    else { const w = (W - 56) / 2, opened = B.opened; btn('map', opened ? 'See the map' : 'Map', 24, by, opened ? W - 48 : w, 44, () => { B = null; go('map'); }, { c: opened ? RED : '#6d5a70', pulse: opened }); if (!opened) btn('again', won ? (B.kind === 'wild' ? 'Explore more' : 'Battle again') : 'Try again', 32 + w, by, w, 44, () => Battle.start(B.kind, li)); }
  },
};
