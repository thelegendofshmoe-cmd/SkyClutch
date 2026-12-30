// ---------- Movement: every attack is acted out by the whole body ----------
const POSE = ['rear', 'crouch', 'neck', 'reach', 'head', 'tail', 'curl', 'wave', 'fx', 'fy', 'fx2', 'fy2', 'hx', 'hy', 'step', 'hang', 'power', 'shake', 'swell', 'mouth', 'flap', 'lean', 'bx', 'wag'];
const back2 = t => { const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); }, inQ = t => t * t, linear = t => t; // easings
// Move a unit toward a pose. Keys left out stay as they are. ox, oy, turn, spin and sq move the whole dragon.
function pose(u, to, len, e = ease) { const p = u.p, from = {}, ks = Object.keys(to); for (const k of ks) from[k] = k in WHOLE ? u[k] : p[k] || 0; return tween(len, v => { const q = e(v); for (const k of ks) { const x = lerp(from[k], to[k], q); if (k in WHOLE) u[k] = x; else p[k] = x; } }); }
const WHOLE = { ox: 0, oy: 0, turn: 1, spin: 0, sq: 1, fade: 1, sink: 0 };
const REST = Object.fromEntries(POSE.map(k => [k, 0]).concat(Object.entries(WHOLE)));
const settle = (u, len = .3, extra = {}) => pose(u, { ...REST, ...extra }, len, inOut).then(() => { if (!Object.keys(extra).length) { u.p = {}; Object.assign(u, WHOLE); } });
const thud = (n = 1) => { if (B) { B.shake = Math.max(B.shake, n); } }, hold = s => { if (B && !calm()) B.freeze = Math.max(B.freeze || 0, s); }; // a tiny pause sells the hit

// u strikes d. dir is 1 for the player's side. land() is called at the moment of contact.
const HITS = {
  async ram(u, d, dir, far, land) { // head down, paw the ground, gallop in, horns up through the hit
    await pose(u, { crouch: .45, neck: .75, head: .35, tail: .5, ox: -16 * dir }, .24); for (let i = 0; i < 2; i++) { await pose(u, { fx: .35, fy: .12 }, .08); await pose(u, { fx: -.3, fy: 0 }, .1); dust(u, -1, 4); }
    await Promise.all([pose(u, { ox: far[0] * .6 * dir, oy: far[1] * .74, step: 13, crouch: .2, flap: -.3 }, .3, inQ), trail(u, .3)]); land(); thud(.7); await pose(u, { neck: -.5, head: -.5, rear: .35, ox: far[0] * .68 * dir, oy: far[1] * .8 - 8, crouch: 0 }, .13); await wait(.1);
  },
  async dive(u, d, dir, far, land) { // crouch, leap off the top of the screen, fold, drop with claws out
    await pose(u, { crouch: .8, flap: 1, neck: .35, tail: -.3 }, .24); dust(u, 0, 9); Sound.play('whoosh'); await Promise.all([pose(u, { crouch: -.3, rear: .8, neck: -.4, oy: -H * .85, ox: 30 * dir, hang: 1 }, .34, inQ), beat(u, .34, 2)]); u.shadow = [far[0] * dir, far[1]]; u.ox = far[0] * dir * .72; u.oy = -H * .9; Object.assign(u.p, { rear: -.75, neck: .3, flap: .9, hang: .4, fx: .5, fy: -.1, mouth: .8 }); await wait(.16);
    await Promise.all([pose(u, { oy: far[1] * .86 - 6, ox: far[0] * dir * .84 }, .2, inQ), trail(u, .2, 1)]); land(); thud(1); u.shadow = null; await pose(u, { rear: .3, crouch: .5, flap: 1, neck: 0, fx: 0 }, .13); await wait(.07); await Promise.all([pose(u, { oy: -46, ox: far[0] * dir * .35, rear: .35, crouch: 0, hang: 1 }, .24), beat(u, .24, 2)]);
  },
  async tail(u, d, dir, far, land) { // step in, turn around, and swing the tail through
    await pose(u, { ox: far[0] * .5 * dir, oy: far[1] * .55, step: 6.3, crouch: .2, curl: -.35 }, .26, inOut); await pose(u, { turn: -1, crouch: .35, tail: -.35, curl: -.5, neck: .3 }, .2, inOut); await pose(u, { tail: -.7, curl: -.55, crouch: .5 }, .1); Sound.play('whoosh'); fx('arc', u, '#fff6df', { dir }); await pose(u, { tail: 1.25, curl: .55, ox: far[0] * .72 * dir, crouch: .1 }, .12, inQ); land(); thud(.9); await pose(u, { tail: 1.7, curl: .8 }, .12); await wait(.06); await pose(u, { turn: 1, tail: .2, curl: 0, crouch: 0 }, .22, inOut);
  },
  async coil(u, d, dir, far, land) { // draw back into a spring, then unwind all at once
    await pose(u, { neck: -.95, reach: -.28, crouch: .5, curl: .6, ox: -26 * dir, head: .75, wave: .15 }, .34); u.p.shake = .5; await wait(.1); await Promise.all([pose(u, { neck: 1.0, reach: .75, crouch: 0, curl: -.3, head: -.15, mouth: 1, ox: far[0] * .66 * dir, oy: far[1] * .7 }, .13, inQ), trail(u, .13)]); land(); u.p.mouth = .1; await pose(u, { reach: .5, head: .3 }, .08); await wait(.08);
  },
  async stomp(u, d, dir, far, land) { // rise up on the hind legs and come down with everything
    await pose(u, { ox: far[0] * .42 * dir, oy: far[1] * .45, step: 6.3 }, .28, inOut); await pose(u, { rear: .72, neck: -.25, fy: .55, fy2: .4, fx: .3, mouth: .7, flap: .8, tail: -.25, step: 0 }, .3); await wait(.08); await pose(u, { rear: -.12, neck: .3, fy: 0, fy2: 0, fx: .3, ox: far[0] * .62 * dir, oy: far[1] * .68, crouch: .3, mouth: 0 }, .11, inQ); land(); thud(1.2); dust(u, 1, 14); fx('ring', u, '#f3e2b9', { ground: 1 }); await wait(.16);
  },
  async bite(u, d, dir, far, land) { // the neck pulls back, the jaws open, then a snap and a shake
    await pose(u, { neck: -.7, reach: -.2, mouth: .25, ox: -12 * dir, crouch: .25 }, .22); await pose(u, { mouth: 1.15, head: -.25 }, .09); await Promise.all([pose(u, { neck: .7, reach: .5, head: .1, ox: far[0] * .5 * dir, oy: far[1] * .72, step: 6.3, crouch: .1 }, .15, inQ), trail(u, .15)]); u.p.mouth = 0; land(); for (const q of [.3, -.25, .2]) await pose(u, { head: q, neck: .7 + q * .4 }, .06, linear); await pose(u, { mouth: .5, neck: .2, ox: far[0] * .42 * dir }, .12);
  },
  async claw(u, d, dir, far, land) { // two swipes, one paw after the other
    await pose(u, { ox: far[0] * .62 * dir, oy: far[1] * .66, step: 6.3, crouch: .2 }, .22, inQ); await pose(u, { rear: .5, fx: -.35, fy: .95, crouch: 0, step: 0 }, .12); await pose(u, { fx: .95, fy: .1, rear: .22, neck: .2 }, .09, inQ); land(.55); await pose(u, { fx: 0, fy: .3, fx2: -.35, fy2: .95, rear: .5 }, .11); await pose(u, { fx2: .95, fy2: .05, rear: .15 }, .09, inQ); land(.45, 1); await wait(.1);
  },
  async pounce(u, d, dir, far, land) { // sink low, wait, leap in an arc with every claw forward
    await pose(u, { crouch: .95, neck: .55, head: -.45, tail: -.3, wag: 1 }, .28); await wait(.14); Sound.play('whoosh'); const x0 = u.ox, y0 = u.oy; u.p.wag = 0; await Promise.all([tween(.26, v => { u.ox = lerp(x0, far[0] * .78 * dir, v); u.oy = lerp(y0, far[1] * .84, v) - Math.sin(v * Math.PI) * 64; }), pose(u, { crouch: -.2, rear: .3, fx: .7, fy: .45, fx2: .8, fy2: .3, hx: -.35, hy: .1, tail: .35, neck: 0, mouth: .8 }, .2), trail(u, .26)]); land(); thud(.6); await pose(u, { rear: -.15, crouch: .5, fx: .4, fy: 0, fx2: .4, fy2: 0, hx: 0, hy: 0, mouth: 0 }, .1); await wait(.08);
  },
  async sting(u, d, dir, far, land) { // scuttle in low, arch the tail right over the back, stab down
    await pose(u, { ox: far[0] * .5 * dir, oy: far[1] * .55, step: 12.6, crouch: .45, neck: .25 }, .3, inOut); await pose(u, { curl: .75, tail: .45, crouch: .65, rear: -.05 }, .2); u.p.shake = .4; await wait(.1); await pose(u, { curl: 2.35, tail: 1.15, ox: far[0] * .74 * dir, oy: far[1] * .74, crouch: .35 }, .1, inQ); land(); await pose(u, { curl: 2.15, tail: 1.05 }, .06); await wait(.08); await pose(u, { curl: .5, tail: .2 }, .16);
  },
  async wing(u, d, dir, far, land) { // wings high, a rush past, and the edges do the cutting
    await pose(u, { flap: 1.15, crouch: .5, neck: .3, ox: -14 * dir }, .22); dust(u, 0, 6); Sound.play('whoosh'); await Promise.all([pose(u, { ox: far[0] * .6 * dir, oy: far[1] * .74 - 16, hang: 1, crouch: 0, rear: .2 }, .18, inQ), trail(u, .18)]); for (const n of [.5, .5]) { fx('arc', u, '#ffffff', { dir, up: n }); await pose(u, { flap: -1.1, rear: -.12 }, .08, inQ); land(n, n !== .5); await pose(u, { flap: 1.1, rear: .25 }, .11); }
  },
  async whirl(u, d, dir, far, land) { // a loop in the air that ends on the target
    await pose(u, { wave: .35, crouch: .5, neck: -.5 }, .22); Sound.play('whoosh'); await Promise.all([tween(.42, v => { const a = v * TAU; u.spin = a; u.ox = lerp(0, far[0] * .7 * dir, inQ(v)); u.oy = lerp(0, far[1] * .72, v) - Math.sin(v * Math.PI) * 74; }), trail(u, .42), pose(u, { wave: .7, neck: .4, crouch: 0 }, .3)]); u.spin = 0; land(); thud(.5); await pose(u, { wave: .1, neck: .7, reach: .2, mouth: .7 }, .1); await wait(.06);
  },
};
const beat = (u, len, n) => tween(len, v => { u.p.flap = Math.cos(v * n * TAU); }); // wing beats
const trail = (u, len) => tween(len, v => { if (B && !calm() && (u.tk = !u.tk)) B.fx.push({ type: 'speed', u, at: mid(u), t: 0, dir: Math.sign(u.ox) || 1, r: rng(Math.random() * 1e9 | 0) }); });
const dust = (u, side, n) => fx('dust', u, '#e9d5a8', { side, n });

// Breath: fill the chest, hold it, let go. Each type breathes in its own rhythm.
const BREATH = {
  ember: { rear: .45, swell: 1.4, hold: .1, out: .5, kick: -.1 }, frost: { rear: .25, swell: .9, hold: .16, out: .46, kick: 0 }, grove: { rear: .5, swell: 1, hold: .05, out: .5, kick: .1 }, storm: { rear: -.1, swell: .5, hold: .2, out: .3, kick: -.3 }, tide: { rear: .35, swell: 1.7, hold: .06, out: .56, kick: -.15 }, star: { rear: .55, swell: .6, hold: .2, out: .5, kick: 0 },
  stone: { rear: .6, swell: 1.1, hold: .06, out: .4, kick: -.05 }, iron: { rear: .15, swell: .5, hold: .1, out: .34, kick: -.2 }, venom: { rear: .3, swell: 1.2, hold: .12, out: .34, kick: -.3 }, gale: { rear: .4, swell: 1.6, hold: .04, out: .56, kick: -.1 }, shade: { rear: -.15, swell: .4, hold: .22, out: .56, kick: .15 },
};
async function breathe(u, d, el, dir, land, big) {
  const m = BREATH[el]; fx('gather', u, EL[el].lite, { el, big }); await pose(u, { rear: Math.max(.1, m.rear), neck: -.62, head: .28, swell: m.swell * (big ? 1.3 : 1), power: 1, ox: -14 * dir, flap: .6, crouch: m.rear < 0 ? .5 : 0, tail: -.2 }, big ? .42 : .3); if (el === 'storm' || el === 'venom') u.p.shake = .6; await wait(m.hold + (big ? .12 : 0));
  Sound.play('b-' + el); fx('breath', u, EL[el].lite, { el, to: d, big, len: m.out + (big ? .22 : 0) }); await pose(u, { rear: .06, neck: dir > 0 ? -.02 : .48, reach: .24, head: dir > 0 ? -.34 : .16, mouth: 1, swell: -.2, ox: (10 + 12 * m.kick) * dir, flap: -.35, crouch: .12, shake: 0 }, .13, back2); await wait(m.out * .42); land(); u.p.shake = .3; await wait(m.out * .5 + (big ? .18 : 0)); await pose(u, { mouth: .15, power: 0, reach: 0 }, .14);
}
// Big breaths: a scene of its own for each type, started by a different movement
const BIG = {
  async ember(u, d, dir, land) { await pose(u, { rear: .85, fy: .6, fy2: .5, neck: -.4, mouth: .9, power: 1.4, flap: 1, tail: -.4 }, .4); Sound.play('roar'); await wait(.18); await breathe(u, d, 'ember', dir, land, 1); },
  async frost(u, d, dir, land) { await slam(u, dir); fx('erupt', d, EL.frost.lite, { el: 'frost', from: u, len: 1 }); await wait(.42); land(); await wait(.45); },
  async grove(u, d, dir, land) { await pose(u, { crouch: .9, neck: .8, head: .4, power: 1.4 }, .4); fx('erupt', d, EL.grove.lite, { el: 'grove', from: u, len: 1.25 }); await pose(u, { crouch: 0, rear: .5, neck: -.3 }, .3); await wait(.2); land(); await wait(.55); },
  async storm(u, d, dir, land) { Sound.play('whoosh'); await Promise.all([pose(u, { oy: -86, hang: 1, rear: .5, power: 1.6, neck: -.3 }, .4), beat(u, .4, 2)]); await pose(u, { flap: 1.1, mouth: .8, head: -.4 }, .14); fx('erupt', d, EL.storm.lite, { el: 'storm', from: u, len: .8 }); Sound.play('b-storm'); await wait(.12); land(); thud(1.3); await Promise.all([wait(.5), beat(u, .5, 2)]); await pose(u, { oy: 0, hang: 0, rear: 0 }, .22, inQ); dust(u, 0, 8); },
  async tide(u, d, dir, land) { await pose(u, { turn: -1, tail: -.5, crouch: .4, power: 1.3 }, .26, inOut); await pose(u, { tail: 1.1, curl: .7 }, .14, inQ); fx('erupt', d, EL.tide.lite, { el: 'tide', from: u, len: 1.15 }); Sound.play('b-tide'); thud(.6); await pose(u, { turn: 1, tail: 0, curl: 0, crouch: 0 }, .24, inOut); await wait(.16); land(); await wait(.5); },
  async star(u, d, dir, land) { await Promise.all([pose(u, { oy: -46, hang: 1, rear: .7, power: 1.8, neck: -.5, head: -.4 }, .5), beat(u, .5, 1)]); fx('erupt', d, EL.star.lite, { el: 'star', from: u, len: 1.2 }); Sound.play('b-star'); await wait(.5); land(); thud(1); await wait(.5); await pose(u, { oy: 0, hang: 0, rear: 0 }, .22, inQ); },
  async stone(u, d, dir, land) { await pose(u, { crouch: .9 }, .2); await pose(u, { oy: -70, hang: 1, crouch: -.2, rear: .2 }, .26); await pose(u, { oy: 0, hang: 0, crouch: .6, rear: -.1 }, .14, inQ); thud(1.6); dust(u, 0, 16); Sound.play('b-stone'); fx('erupt', d, EL.stone.lite, { el: 'stone', from: u, len: 1.1 }); await wait(.34); land(); await wait(.5); },
  async iron(u, d, dir, land) { fx('gather', u, EL.iron.lite, { el: 'iron', big: 1 }); await pose(u, { rear: .3, power: 2, neck: -.4, flap: 1.1, crouch: .2 }, .34); await pose(u, { power: -.6, neck: .4, crouch: .6, flap: -.8 }, .1, inQ); Sound.play('b-iron'); fx('erupt', d, EL.iron.lite, { el: 'iron', from: u, len: 1 }); await wait(.44); land(); await wait(.42); },
  async venom(u, d, dir, land) { await pose(u, { rear: .6, neck: -.5, power: 2.2, head: .4, curl: .5 }, .36); u.p.shake = .8; await wait(.24); u.p.shake = 0; await pose(u, { neck: dir > 0 ? 0 : .5, head: dir > 0 ? -.3 : .15, mouth: 1.1, rear: 0, reach: .3 }, .12, back2); Sound.play('b-venom'); fx('erupt', d, EL.venom.lite, { el: 'venom', from: u, len: 1.3 }); await wait(.4); land(); await wait(.6); },
  async gale(u, d, dir, land) { await pose(u, { crouch: .4, flap: 1.1, power: 1.5 }, .2); fx('erupt', d, EL.gale.lite, { el: 'gale', from: u, len: 1.25 }); Sound.play('b-gale'); await Promise.all([beat(u, .55, 3), pose(u, { rear: .55, crouch: 0, wave: .5, neck: -.2 }, .3)]); land(); await wait(.45); },
  async shade(u, d, dir, land) { await pose(u, { crouch: .7, power: 1.6 }, .2); Sound.play('b-shade'); await pose(u, { sink: 1, fade: 0 }, .34, inQ); fx('erupt', d, EL.shade.lite, { el: 'shade', from: u, len: 1.15 }); await wait(.52); land(); thud(.8); await wait(.4); await pose(u, { sink: 0, fade: 1, crouch: 0 }, .3); },
};
async function slam(u, dir) { await pose(u, { rear: .8, neck: -.35, fy: .6, fy2: .5, power: 1.4, mouth: .5 }, .36); await wait(.08); await pose(u, { rear: -.12, neck: .35, fy: 0, fy2: 0, crouch: .35, mouth: 0 }, .1, inQ); thud(1.2); dust(u, 1, 12); Sound.play('b-frost'); }

// Reactions: how a dragon takes a hit depends on what hit it
async function flinch(u, dir, el, heavy, guarded) {
  const back = 15 * dir * (heavy ? 1.8 : 1); if (guarded) { await pose(u, { ox: back * .4, crouch: .75 }, .06); return pose(u, { ox: 0, crouch: .5 }, .16); }
  const kick = { rear: .22, neck: -.7, head: .55, mouth: .7, ox: back, flap: .6, tail: .35 }; if (el === 'storm') { for (let i = 0; i < 4; i++) await pose(u, { ox: back * (i % 2 ? .5 : -.2), neck: i % 2 ? -.5 : .1, mouth: .8, flap: i % 2 ? .8 : -.3, shake: 1 }, .045, linear); } else if (el === 'gale') await pose(u, { ...kick, oy: -34, spin: -.35 * dir, hang: 1 }, .14); else if (el === 'stone' || el === 'iron') await pose(u, { ...kick, crouch: .6, neck: .5, head: .3 }, .07); else await pose(u, kick, .08);
  await pose(u, { ox: back * .55, neck: .3, head: -.1, crouch: .35, rear: 0, mouth: .2, oy: 0, spin: 0, hang: 0 }, .13); await settle(u, .22, u.guard ? { crouch: .5 } : {});
}
// Now and then, while waiting, a dragon does something of its own
const IDLE = {
  quad: [u => pose(u, { neck: .9, head: .3 }, .5).then(() => wait(.5)).then(() => settle(u, .5)), async u => { for (let i = 0; i < 3; i++) { await pose(u, { hx: .12, hy: .3, neck: -.3, head: .5 }, .1); await pose(u, { hx: .3, hy: .42 }, .08); } await settle(u, .3); }],
  low: [async u => { await pose(u, { crouch: .7, neck: .3 }, .5); await pose(u, { mouth: .8, head: -.4 }, .35); await wait(.35); await settle(u, .5); }, async u => { await pose(u, { tail: .35, wag: 1 }, .4); await wait(.8); await settle(u, .4); }],
  wyv: [async u => { await pose(u, { flap: 1.1, neck: -.3 }, .35); await pose(u, { flap: -.5 }, .2); await settle(u, .4); }, async u => { await pose(u, { neck: -.8, head: 1.1, reach: -.1 }, .45); for (let i = 0; i < 3; i++) await pose(u, { head: 1.1 + (i % 2 ? .12 : -.12) }, .1); await settle(u, .4); }],
  serp: [async u => { await pose(u, { wave: .16, curl: .3 }, .5); await wait(.7); await settle(u, .5); }, async u => { await pose(u, { reach: .22, neck: .2, head: -.2 }, .4); await wait(.4); await settle(u, .4); }],
  sky: [async u => { await tween(.9, v => { u.oy = -34 * Math.sin(v * Math.PI); u.p.wave = .35 * Math.sin(v * Math.PI); }); await settle(u, .3); }, async u => { await pose(u, { neck: -.5, head: -.3, wave: .2 }, .5); await wait(.3); await settle(u, .5); }],
};
const QUIRK = { // a habit that belongs to the type
  ember: u => fx('puffs', u, '#8a7a78', { el: 'ember' }), frost: u => fx('puffs', u, '#eafaff', { el: 'frost' }), grove: u => fx('spark', u, '#ffd3e4', { el: 'grove' }), storm: u => { fx('crackle', u, EL.storm.lite); }, tide: u => fx('spark', u, EL.tide.lite, { el: 'tide' }), star: u => fx('spark', u, EL.star.lite, { el: 'star' }), stone: u => fx('dust', u, '#d8c7a4', { side: 0, n: 7 }), iron: u => fx('glint', u, '#ffffff'), venom: u => fx('spark', u, EL.venom.lite, { el: 'venom' }), gale: u => fx('spark', u, '#ffffff', { el: 'gale' }), shade: u => fx('puffs', u, '#5a4a80', { el: 'shade' }),
};
// Habits play on a layer of their own, so an attack can start at any moment without a jerk
async function fidget(u) { if (u.idle.on || u.hp <= 0) return; const g = u.idle; g.on = 1; if (Math.random() < .45) { QUIRK[pick(u.sp.els)](u); await pose(g, { neck: -.35, mouth: .5 }, .25); await settle(g, .35); } else await pick(IDLE[u.sp.plan])(g); g.on = 0; }
const ghost = () => ({ p: {}, ...WHOLE, on: 0, w: 1 });
