// ---------- Types: each beats two others and is weak to two ----------
const EL = {
  ember: { name: 'Ember', beats: ['frost', 'shade'], col: '#d9482b', lite: '#ffb35c', b1: 'Ember breath', b2: 'Wildfire', fx: 'burn', note: 'Burns for 3 turns', trait: 'Kindled', tnote: 'Hits a quarter harder below half health.' },
  frost: { name: 'Frost', beats: ['grove', 'gale'], col: '#3f86b5', lite: '#c5ecf7', b1: 'Frost breath', b2: 'Deep freeze', fx: 'weak', note: 'Weakens attacks for 3 turns', trait: 'Thick ice', tnote: 'The first hit it takes does half damage.' },
  grove: { name: 'Grove', beats: ['storm', 'stone'], col: '#4d7f35', lite: '#b8d873', b1: 'Leaf storm', b2: 'Rootgrasp', fx: 'shield', note: 'Raises a shield', trait: 'Deep roots', tnote: 'Heals a little every turn.' },
  storm: { name: 'Storm', beats: ['tide', 'iron'], col: '#a8741a', lite: '#ffd84f', b1: 'Spark breath', b2: 'Thunderfall', fx: 'stun', note: 'Can stun for a turn', trait: 'Static', tnote: 'Anything that touches it gets a shock.' },
  tide: { name: 'Tide', beats: ['ember', 'venom'], col: '#14807f', lite: '#8fe0d2', b1: 'Water breath', b2: 'High water', fx: 'drink', note: 'Heals as it hits', trait: 'Deep breath', tnote: 'Starts each battle with 1 more breath.' },
  star: { name: 'Star', beats: [], col: '#7a4a86', lite: '#ffe6a6', b1: 'Starlight', b2: 'Falling sky', fx: 'breath', note: 'Gives breath back', trait: 'Wonder', tnote: 'Lands lucky hits far more often.' },
  stone: { name: 'Stone', beats: ['ember', 'gale'], col: '#7a6a5a', lite: '#e3d3b4', b1: 'Gravel breath', b2: 'Landslide', fx: 'wind', note: 'Knocks the breath out of it', trait: 'Bedrock', tnote: 'Big breaths and slams hurt it a third less.' },
  iron: { name: 'Iron', beats: ['frost', 'stone'], col: '#55667a', lite: '#dfe9ee', b1: 'Shard breath', b2: 'Thousand cuts', fx: 'pierce', note: 'Goes through guards and shields', trait: 'Keen edge', tnote: 'Its body strikes hit a fifth harder.' },
  venom: { name: 'Venom', beats: ['grove', 'iron'], col: '#6d3a86', lite: '#c8ea4c', b1: 'Venom breath', b2: 'Black bile', fx: 'poison', note: 'Poisons for 4 turns', trait: 'Toxic', tnote: 'Its body strikes can poison.' },
  gale: { name: 'Gale', beats: ['venom', 'shade'], col: '#3f8f9c', lite: '#dffaf0', b1: 'Gust', b2: 'Eye of the gale', fx: 'dodge', note: 'Dodges the next hit', trait: 'Tailwind', tnote: 'Sometimes slips past a hit.' },
  shade: { name: 'Shade', beats: ['storm', 'tide'], col: '#4a3d72', lite: '#c9a4f0', b1: 'Dusk breath', b2: 'Swallowed light', fx: 'blind', note: 'Blinds for 2 turns', trait: 'Hungry dark', tnote: 'Its body strikes heal it a little.' },
};
const TYPES = Object.keys(EL); const mult1 = (a, d) => EL[a].beats.includes(d) ? 1.5 : EL[d].beats.includes(a) ? .7 : 1; const mult = (a, els) => els.reduce((m, d) => m * mult1(a, d), 1); const bestEl = (els, foe) => els.slice().sort((a, b) => mult(b, foe) - mult(a, foe))[0];
const HIT = { ram: 'Horn charge', dive: 'Sky dive', tail: 'Tail sweep', coil: 'Coil spring', stomp: 'Stomp', bite: 'Bite', claw: 'Claw swipe', sting: 'Sting', wing: 'Wing slash', pounce: 'Pounce', whirl: 'Whirl', pinch: 'Pinch', kick: 'Thunder kick' };
// ---------- Creatures. base: health, attack, defence, speed. New ones go at the end; an id never changes ----------
const SP = {};
const sp = (id, names, el, hit, base, rare, about, o = {}) => SP[id] = { id, names, els: [].concat(el), hit, base, rare, about, ...o };
sp('coalkin', ['Coalkin', 'Forgefang', 'Anvilarch'], 'ember', 'ram', [72, 15, 15, 9], 1, 'Eats charcoal and naps in cold hearths.');
sp('brinelet', ['Brinelet', 'Reefrunner', 'Maelstrake'], 'tide', 'tail', [76, 14, 14, 11], 1, 'Collects shells and will not say why.');
sp('mosskit', ['Mosskit', 'Bramblehorn', 'Eldergrove'], 'grove', 'stomp', [82, 13, 17, 7], 1, 'Stands so still that birds nest on it.');
sp('cairnip', ['Cairnip', 'Lanterncrab', 'Shrineclaw'], 'stone', 'pinch', [78, 14, 18, 6], 0, 'Moves into old stone lanterns and keeps them lit.');
sp('gloamoth', ['Gloamoth', 'Velvane', 'Nocturnarch'], 'shade', 'wing', [62, 16, 11, 15], 0, 'The eyes on its wings are painted. It is shy about them.', { fly: 1 });
sp('flickhare', ['Flickhare', 'Boltear', 'Tempesthare'], 'storm', 'kick', [62, 16, 11, 18], 0, 'Its ears point at tomorrow’s weather.');
const CAP = 40, EVO = [8, 18], FORM = [1, 1.22, 1.5, 1.7]; const need = lv => Math.round(14 + lv * 9 + lv * lv * 1.15); const formAt = lv => lv >= EVO[1] ? 2 : lv >= EVO[0] ? 1 : 0;
const nameOf = d => { const s = SP[d.sp]; return d.nick || s.names[Math.min(d.st, s.names.length - 1)]; };
function stats(d) { const b = SP[d.sp].base, m = FORM[d.st] * (1 + .1 * (d.lv - 1)); return { hp: Math.round(b[0] * m), atk: Math.round(b[1] * m), def: Math.round(b[2] * m), spd: Math.round(b[3] * (1 + .06 * (d.lv - 1)) * FORM[d.st]) }; }
const movesOf = (id, st) => { const s = SP[id], m = [s.hit]; for (const e of s.els) m.push(e + '1'); if (st > 0) for (const e of s.els) m.push(e + '2'); return m; };
function moveInfo(id) { if (HIT[id]) return { id, name: HIT[id], kind: 'body', pow: 1, cost: -1 }; const e = id.slice(0, -1), n = id.slice(-1), E = EL[e]; if (!E) return null; return n === '1' ? { id, name: E.b1, kind: 'breath', el: e, pow: 1.55, cost: 2 } : { id, name: E.b2, kind: 'big', el: e, pow: 2.3, cost: 4, fx: E.fx, note: E.note }; }
function newCreature(hid, n, id, lv, st = formAt(lv)) { return { uid: hid + '-' + n, sp: id, st, lv, xp: 0, hp: 1, moves: movesOf(id, st), from: hid }; } // hp is the share of health left, 0..1
function cleanCreature(x) { // anything in, a sound creature or null out. Everything loaded or received goes through here
  if (!x || typeof x !== 'object' || !Object.hasOwn(SP, x.sp) || typeof x.uid !== 'string' || !/^[\w-]{1,40}$/.test(x.uid)) return null; const lv = Math.round(+x.lv); if (!(lv >= 1 && lv <= CAP)) return null; const top = SP[x.sp].names.length - 1, st = clamp(Math.round(+x.st) || 0, 0, top), known = movesOf(x.sp, st);
  const o = { uid: x.uid, sp: x.sp, st, lv, xp: clamp(Math.round(+x.xp) || 0, 0, need(lv)), hp: Number.isFinite(+x.hp) ? clamp(+x.hp) : 1, moves: known, from: typeof x.from === 'string' && /^\w{1,20}$/.test(x.from) ? x.from : '' }; if (typeof x.nick === 'string' && /^[A-Za-zÀ-ÿ]{1,12}$/.test(x.nick)) o.nick = x.nick; return o;
}
const xpFor = u => Math.round((14 + u.lv * 9) * [1, 1.25, 1.6, 2][u.st]);
