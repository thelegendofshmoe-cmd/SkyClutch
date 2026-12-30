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
const HIT = { ram: 'Horn charge', dive: 'Sky dive', tail: 'Tail sweep', coil: 'Coil spring', stomp: 'Stomp', bite: 'Bite', claw: 'Claw swipe', sting: 'Sting', wing: 'Wing slash', pounce: 'Pounce', whirl: 'Whirl', pinch: 'Pinch', kick: 'Thunder kick', slide: 'Belly slide' };
// ---------- Creatures. base: health, attack, defence, speed. New ones go at the end; an id never changes ----------
const SP = {};
const sp = (id, names, el, hit, base, rare, about, o = {}) => SP[id] = { id, names, els: [].concat(el), hit, base, rare, about, ...o };
sp('coalkin', ['Coalkin', 'Forgefang', 'Anvilarch'], 'ember', 'ram', [72, 15, 15, 9], 1, 'Eats charcoal and naps in cold hearths.', { rank: 7, pre: 'Cinder', suf: 'anvil' });
sp('brinelet', ['Brinelet', 'Reefrunner', 'Maelstrake'], 'tide', 'tail', [76, 14, 14, 11], 1, 'Collects shells and will not say why.', { rank: 7, pre: 'Mael', suf: 'strake' });
sp('mosskit', ['Mosskit', 'Bramblehorn', 'Eldergrove'], 'grove', 'stomp', [82, 13, 17, 7], 1, 'Stands so still that birds nest on it.', { rank: 8, pre: 'Elder', suf: 'grove' });
sp('cairnip', ['Cairnip', 'Lanterncrab', 'Shrineclaw'], 'stone', 'pinch', [78, 14, 18, 6], 0, 'Moves into old stone lanterns and keeps them lit.', { rank: 3, pre: 'Shrine', suf: 'claw' });
sp('gloamoth', ['Gloamoth', 'Velvane', 'Nocturnarch'], 'shade', 'wing', [62, 16, 11, 15], 0, 'The eyes on its wings are painted. It is shy about them.', { fly: 1, rank: 2, pre: 'Noct', suf: 'moth' });
sp('flickhare', ['Flickhare', 'Boltear', 'Tempesthare'], 'storm', 'kick', [62, 16, 11, 18], 0, 'Its ears point at tomorrow’s weather.', { rank: 5, pre: 'Tempest', suf: 'hare' });
sp('stiltern', ['Stiltern', 'Streamwade', 'Galeheron'], 'gale', 'dive', [66, 15, 12, 17], 0, 'Sleeps on one leg. It has forgotten which.', { rank: 4, pre: 'Zephyr', suf: 'heron', way: 'shy' });
sp('bogcap', ['Bogcap', 'Capcroak', 'Mycotoad'], 'venom', 'stomp', [84, 14, 15, 6], 0, 'The mushrooms do the thinking. The toad does the singing.', { rank: 6, pre: 'Myco', suf: 'croak', way: 'calm' });
sp('frillkin', ['Frillkin', 'Coralotl', 'Abysslotl'], 'tide', 'tail', [80, 13, 14, 12], 0, 'Smiles at everyone. It is not being polite, that is its face.', { rank: 6, pre: 'Coral', suf: 'lotl', way: 'bold' });
sp('wispkit', ['Wispkit', 'Foxfire', 'Hollowvane'], 'shade', 'pounce', [66, 17, 12, 16], 1, 'Leads lost people home the long way, for the company.', { rank: 6, pre: 'Wisp', suf: 'fox', way: 'shy' });
sp('fizzlet', ['Fizzlet', 'Thundrel', 'Tempestrix'], 'storm', 'bite', [68, 17, 12, 16], 1, 'Hums before rain. Do not pet it with wet hands.', { rank: 7, pre: 'Thunder', suf: 'drake', way: 'bold' });
sp('gourdling', ['Gourdling', 'Vinetusk', 'Harvestboar'], 'grove', 'ram', [86, 15, 16, 8], 0, 'Plants itself in a field every spring and is always surprised.', { rank: 7, pre: 'Harvest', suf: 'tusk', way: 'bold' });
sp('tinnip', ['Tinnip', 'Plateback', 'Ironplough'], 'iron', 'ram', [72, 15, 19, 7], 0, 'Farmers leave the gate open for it. It does the whole field by morning.', { rank: 4, pre: 'Iron', suf: 'plough', way: 'calm' });
sp('waxel', ['Waxel', 'Tallowcoil', 'Candelarch'], 'ember', 'whirl', [76, 16, 15, 4], 0, 'Every candle on its shell is lit for somebody. It won’t say who.', { rank: 1, pre: 'Tallow', suf: 'coil', way: 'calm' });
sp('hushowl', ['Hushowl', 'Galewing', 'Strigale'], 'gale', 'wing', [68, 15, 12, 16], 0, 'Asks who. Already knows.', { rank: 4, pre: 'Hush', suf: 'owl', way: 'shy' });
sp('craglet', ['Craglet', 'Ledgehorn', 'Summitram'], 'stone', 'ram', [82, 15, 17, 9], 0, 'It has never once looked for the stairs.', { rank: 6, pre: 'Summit', suf: 'ram', way: 'bold' });
sp('hisslet', ['Hisslet', 'Mirehood', 'Venomarch'], 'venom', 'bite', [68, 17, 13, 14], 1, 'Hums lullabies. Do not fall asleep.', { rank: 5, pre: 'Venom', suf: 'hood', way: 'shy' });
sp('rimelet', ['Rimelet', 'Glacihorn', 'Avalanth'], 'frost', 'stomp', [84, 15, 17, 6], 1, 'Snow falls near it, even indoors.', { rank: 8, pre: 'Glaci', suf: 'lanth', way: 'calm' });
sp('snowlet', ['Snowlet', 'Rimefang', 'Winterhowl'], 'frost', 'bite', [70, 17, 13, 16], 0, 'Howls at the moon and is always pleased when the moon says nothing rude.', { rank: 6, pre: 'Winter', suf: 'howl', way: 'bold' });
sp('quillet', ['Quillet', 'Pinback', 'Thousandspire'], 'iron', 'whirl', [76, 15, 18, 8], 0, 'Would love a hug. Has thought about how.', { rank: 5, pre: 'Pin', suf: 'spire', way: 'calm' });
sp('duskmote', ['Duskmote', 'Halflight', 'Everstar'], 'star', 'claw', [80, 18, 16, 15], 2, 'Hatched from the last light of an old evening.', { rank: 7, pre: 'Star', suf: 'mantle', way: 'shy' });
sp('glimjel', ['Glimjel', 'Lumidrift', 'Starmedusa'], 'star', 'whirl', [74, 16, 15, 13], 1, 'Swims through the air because nobody told it that was water’s job.', { fly: 1, rank: 2, pre: 'Lumi', suf: 'medusa', way: 'calm' });
sp('cluckle', ['Cluckle', 'Blazecomb', 'Sunspur'], 'ember', 'claw', [68, 17, 12, 15], 0, 'Believes it wakes the sun. The sun has never denied it.', { rank: 4, pre: 'Sun', suf: 'comb', way: 'bold' });
sp('strawling', ['Strawling', 'Crowkeep', 'Harrowking'], 'shade', 'pounce', [74, 16, 14, 11], 0, 'Was put in a field to frighten crows. Made friends with them instead.', { rank: 1, pre: 'Crow', suf: 'king', way: 'calm' });
sp('grubble', ['Grubble', 'Geodig', 'Hollowgem'], 'stone', 'claw', [82, 15, 17, 6], 0, 'Digs all night, and never says what it’s looking for.', { rank: 5, pre: 'Geo', suf: 'gem', way: 'shy' });
sp('dinglet', ['Dinglet', 'Knellwing', 'Carillarch'], 'iron', 'dive', [68, 16, 15, 15], 0, 'Finds its way in the dark by ringing. The dark rings back.', { fly: 1, rank: 2, pre: 'Knell', suf: 'chime', way: 'calm' });
sp('puddlet', ['Puddlet', 'Tarnback', 'Lagoonarch'], 'tide', 'stomp', [90, 13, 18, 5], 0, 'Walks very level, so as not to upset the fish.', { rank: 6, pre: 'Tarn', suf: 'lagoon', way: 'calm' });
sp('sprigget', ['Sprigget', 'Petalyx', 'Orchidarch'], 'grove', 'claw', [66, 18, 12, 16], 0, 'It’s a flower. It’s a flower. It’s a flower. It’s not a flower.', { rank: 3, pre: 'Petal', suf: 'orchid', way: 'bold' });
sp('nimbud', ['Nimbud', 'Cirrusk', 'Cloudmere'], 'gale', 'ram', [88, 15, 14, 9], 0, 'Slept in a cloud once, and the cloud came home with it.', { fly: 1, rank: 4, pre: 'Cirro', suf: 'mere', way: 'calm' });
sp('barbet', ['Barblet', 'Tailwick', 'Lampscourge'], 'venom', 'tail', [70, 17, 15, 11], 0, 'Holds its lamp high, so that everybody can see where not to stand.', { rank: 3, pre: 'Lamp', suf: 'scourge', way: 'bold' });
sp('kitelet', ['Kitelet', 'Skyray', 'Stormanta'], 'storm', 'whirl', [64, 17, 12, 16], 0, 'Nobody’s holding the other end of the string. Nobody ever was.', { fly: 1, rank: 2, pre: 'Kite', suf: 'manta', way: 'shy' });
sp('flipkin', ['Flipkin', 'Skaterel', 'Emperorime'], 'frost', 'slide', [80, 15, 16, 10], 0, 'It walks badly on purpose. It slides beautifully by accident.', { rank: 3, pre: 'Emper', suf: 'orime', way: 'calm' });
sp('orbitty', ['Orbitty', 'Ringlynx', 'Saturnyx'], 'star', 'pounce', [76, 17, 14, 14], 1, 'Things go round it. It thinks that’s normal.', { rank: 4, pre: 'Satur', suf: 'nyx' });
const FAMILIES = Object.keys(SP).length;
// ---------- Merged creatures: two families in one body. The id is both names in order, joined with a plus ----------
const FUSED = {}, fuseId = (a, b) => [a, b].sort().join('+');
function spOf(id) { // any id, plain or merged
  if (Object.hasOwn(SP, id)) return SP[id]; if (Object.hasOwn(FUSED, id)) return FUSED[id]; const p = String(id).split('+'); if (p.length !== 2 || p[0] >= p[1] || !Object.hasOwn(SP, p[0]) || !Object.hasOwn(SP, p[1])) return null; const A = SP[p[0]], B = SP[p[1]]; if (!A.rank || !B.rank || A.els[0] === B.els[0]) return null; const body = B.rank > A.rank ? B : A, other = body === A ? B : A, n = other.pre + body.suf;
  return FUSED[id] = { id, names: [n, n, n, n], els: [body.els[0], other.els[0]], hit: body.hit, base: A.base.map((v, i) => Math.round((v + B.base[i]) / 2 + Math.abs(v - B.base[i]) * .2)), rare: 2, about: `${body.names[2]} and ${other.names[2]}, sharing one flame.`, fly: body.fly, way: 'calm', fused: [body.id, other.id] };
}
const canMerge = (a, b) => a && b && a !== b && a.st === 2 && b.st === 2 && !!spOf(fuseId(a.sp, b.sp));
const CAP = 40, EVO = [8, 16], FORM = [1, 1.22, 1.5, 1.7]; const need = lv => Math.round(14 + lv * 9 + lv * lv * 1.15); const formAt = lv => lv >= EVO[1] ? 2 : lv >= EVO[0] ? 1 : 0;
const nameOf = d => { const s = spOf(d.sp); return d.nick || s.names[Math.min(d.st, s.names.length - 1)]; };
function stats(d) { const b = spOf(d.sp).base, m = FORM[d.st] * (1 + .1 * (d.lv - 1)); return { hp: Math.round(b[0] * m), atk: Math.round(b[1] * m), def: Math.round(b[2] * m), spd: Math.round(b[3] * (1 + .06 * (d.lv - 1)) * FORM[d.st]) }; }
const movesOf = (id, st) => { const s = spOf(id), m = [s.hit]; for (const e of s.els) m.push(e + '1'); if (st > 0) for (const e of s.els) m.push(e + '2'); return m; };
function moveInfo(id) { if (HIT[id]) return { id, name: HIT[id], kind: 'body', pow: 1, cost: -1 }; const e = id.slice(0, -1), n = id.slice(-1), E = EL[e]; if (!E) return null; return n === '1' ? { id, name: E.b1, kind: 'breath', el: e, pow: 1.55, cost: 2 } : { id, name: E.b2, kind: 'big', el: e, pow: 2.3, cost: 4, fx: E.fx, note: E.note }; }
function newCreature(hid, n, id, lv, st = formAt(lv)) { return { uid: hid + '-' + n, sp: id, st, lv, xp: 0, hp: 1, moves: movesOf(id, st), from: hid }; } // hp is the share of health left, 0..1
function cleanCreature(x) { // anything in, a sound creature or null out. Everything loaded or received goes through here
  if (!x || typeof x !== 'object' || typeof x.sp !== 'string' || !spOf(x.sp) || typeof x.uid !== 'string' || !/^[\w-]{1,40}$/.test(x.uid)) return null; const lv = Math.round(+x.lv); if (!(lv >= 1 && lv <= CAP)) return null; const both = !!spOf(x.sp).fused, st = both ? 3 : clamp(Math.round(+x.st) || 0, 0, 2), known = movesOf(x.sp, st);
  const o = { uid: x.uid, sp: x.sp, st, lv, xp: clamp(Math.round(+x.xp) || 0, 0, need(lv)), hp: Number.isFinite(+x.hp) ? clamp(+x.hp) : 1, moves: known, from: typeof x.from === 'string' && /^\w{1,20}$/.test(x.from) ? x.from : '' }; if (typeof x.nick === 'string' && /^[A-Za-zÀ-ÿ]{1,12}$/.test(x.nick)) o.nick = x.nick;
  if (both) { if (!Array.isArray(x.parts) || x.parts.length !== 2) return null; const p = x.parts.map(cleanCreature); if (!p[0] || !p[1] || p[0].uid === p[1].uid || !canMerge(...p) || fuseId(p[0].sp, p[1].sp) !== x.sp) return null; o.parts = p; o.lv0 = clamp(Math.round(+x.lv0) || lv, 1, lv); } return o;
}
function mergeOf(uid, a, b) { const id = fuseId(a.sp, b.sp), lv = Math.max(a.lv, b.lv); return { uid, sp: id, st: 3, lv, xp: 0, hp: 1, moves: movesOf(id, 3), from: a.from, parts: [a, b], lv0: lv }; } // the two stay whole inside
function partOf(c) { const up = c.lv - c.lv0; return c.parts.map(p => ({ ...p, lv: Math.min(CAP, p.lv + up), hp: 1 })); } // what one learned, both learned
const xpFor = u => Math.round((16 + u.lv * 10.5) * [1, 1.3, 1.75, 2.3][u.st]);
