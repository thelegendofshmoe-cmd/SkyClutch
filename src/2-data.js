// ---------- Types: each one is strong against two others and weak to two others ----------
// mark: the feature that shows the type. trait: what it does in battle, in words.
const EL = {
  ember: { name: 'Ember', beats: ['frost', 'shade'], col: '#d9482b', lite: '#ffb35c', sig: 'Wildfire', sigNote: 'Burns for 3 turns', mark: 'A mane of living fire', trait: 'Kindled', traitNote: 'Hits a quarter harder below half health.' },
  frost: { name: 'Frost', beats: ['grove', 'gale'], col: '#3f86b5', lite: '#c5ecf7', sig: 'Deep Freeze', sigNote: 'Weakens attacks for 3 turns', mark: 'A ridge of ice on its back', trait: 'Thick ice', traitNote: 'The first hit it takes does half damage.' },
  grove: { name: 'Grove', beats: ['storm', 'stone'], col: '#4d7f35', lite: '#b8d873', sig: 'Rootgrasp', sigNote: 'Raises a shield', mark: 'A sprout that grows into a tree', trait: 'Deep roots', traitNote: 'Heals a little every turn.' },
  storm: { name: 'Storm', beats: ['tide', 'iron'], col: '#8a5a12', lite: '#ffd84f', sig: 'Thunderfall', sigNote: 'Can stun for a turn', mark: 'A collar of thundercloud', trait: 'Static', traitNote: 'Anything that touches it gets a shock.' },
  tide: { name: 'Tide', beats: ['ember', 'venom'], col: '#14807f', lite: '#8fe0d2', sig: 'High Water', sigNote: 'Heals as it hits', mark: 'A sail like a breaking wave', trait: 'Deep breath', traitNote: 'Starts each battle with 1 more breath.' },
  star: { name: 'Star', beats: [], col: '#7a4a86', lite: '#ffe6a6', sig: 'Falling Sky', sigNote: 'Gives breath back', mark: 'A ring with small worlds on it', trait: 'Wonder', traitNote: 'Lands lucky hits far more often.' },
  stone: { name: 'Stone', beats: ['ember', 'gale'], col: '#6e6255', lite: '#e3d3b4', sig: 'Landslide', sigNote: 'Knocks the breath out of it', mark: 'A mountain on its back', trait: 'Bedrock', traitNote: 'Slams and big breaths hurt it a third less.' },
  iron: { name: 'Iron', beats: ['frost', 'stone'], col: '#55667a', lite: '#dfe9ee', sig: 'Thousand Cuts', sigNote: 'Goes through guards and shields', mark: 'Rows of blades and a lance', trait: 'Keen edge', traitNote: 'Its body strikes hit a fifth harder.' },
  venom: { name: 'Venom', beats: ['grove', 'iron'], col: '#6d3a86', lite: '#c8ea4c', sig: 'Black Bile', sigNote: 'Poisons for 4 turns', mark: 'A spread hood with staring marks', trait: 'Toxic', traitNote: 'Its body strikes can poison.' },
  gale: { name: 'Gale', beats: ['venom', 'shade'], col: '#3f8f9c', lite: '#eafcf4', sig: 'Eye of the Gale', sigNote: 'Dodges the next hit', mark: 'Long streamers and a ring of wind', trait: 'Tailwind', traitNote: 'Sometimes slips past a hit.' },
  shade: { name: 'Shade', beats: ['storm', 'tide'], col: '#3a2f55', lite: '#c9a4f0', sig: 'Swallowed Light', sigNote: 'Blinds for 2 turns', mark: 'A back that turns to smoke', trait: 'Hungry dark', traitNote: 'Its body strikes heal it a little.' },
};
const TYPES = Object.keys(EL);
const mult1 = (a, d) => EL[a].beats.includes(d) ? 1.5 : EL[d].beats.includes(a) ? .7 : 1;
const mult = (a, els) => els.reduce((m, d) => m * mult1(a, d), 1); // one attacking type against one or two defending types
const bestEl = (els, foe) => els.slice().sort((a, b) => mult(b, foe) - mult(a, foe))[0]; // a two-type dragon strikes with whichever suits
const has = (u, e) => u.sp.els.includes(e);

// ---------- How each family strikes with its body ----------
const HIT = { ram: 'Horn charge', dive: 'Sky dive', tail: 'Tail sweep', coil: 'Coil spring', stomp: 'Stomp', bite: 'Bite', claw: 'Claw swipe', sting: 'Sting', wing: 'Wing slash', pounce: 'Pounce', whirl: 'Whirl' };

// ---------- The families. Base stats: hp, attack, defence, speed. New ones go at the end, so saved games keep working ----------
const SP = [
  { id: 'coalkin', names: ['Coalkin', 'Forgefang', 'Anvilarch'], els: ['ember'], plan: 'quad', hit: 'ram', base: [72, 15, 15, 9], rare: 1, about: 'Eats charcoal and naps in cold hearths.',
    pal: { body: '#b8432e', belly: '#f3c583', pattern: '#6f2430', wing: '#d9652f', wing2: '#8f2a33', accent: '#f0862c', horn: '#6b5550', glow: '#ffd76a', eye: '#ffcf4a' }, look: { horns: 'ram', wings: 'flame', wingSize: .92, tail: 'flame', spikes: 'none', pattern: 'saddle', bulk: 1.14, jaw: 1, snout: .92 } },
  { id: 'wickling', names: ['Wickling', 'Flarewick', 'Beaconwyrm'], els: ['ember'], plan: 'wyv', hit: 'dive', base: [60, 18, 11, 15], rare: 0, about: 'Its horns burn like candles. Sailors steer by the big ones.',
    pal: { body: '#8d3557', belly: '#f7d9a8', pattern: '#5a2146', wing: '#f3b04a', wing2: '#d9583a', accent: '#ff9c3a', horn: '#f6e6c8', glow: '#ffe07a', eye: '#ffd24a' }, look: { horns: 'candle', wings: 'flame', tail: 'flame', tailSize: .7, flame: .6, spikes: 'none', pattern: 'spot', snout: .96 } },
  { id: 'brinelet', names: ['Brinelet', 'Reefrunner', 'Maelstrake'], els: ['tide'], plan: 'quad', hit: 'tail', base: [76, 14, 14, 11], rare: 1, about: 'Collects shells and will not say why.',
    pal: { body: '#1f8a8c', belly: '#fbe3b6', pattern: '#0f5566', wing: '#f08a6a', wing2: '#b9475a', accent: '#f58f6c', horn: '#fff0d6', glow: '#ffd3a8', eye: '#ffd05a' }, look: { horns: 'fins', wings: 'none', sail: 1.32, tail: 'fin', tailSize: 1.2, spikes: 'none', pattern: 'stripe', cheek: 'fin', snout: 1.04 } },
  { id: 'rillworm', names: ['Rillworm', 'Eddycoil', 'Deluvane'], els: ['tide'], plan: 'serp', hit: 'coil', base: [70, 15, 13, 13], rare: 0, about: 'Sleeps in streams, tied in a loose knot.',
    pal: { body: '#3a6fa8', belly: '#e9f0d2', pattern: '#254a80', wing: '#8fd3cf', wing2: '#3f8fae', accent: '#7fd6c8', horn: '#f3e3bd', glow: '#d6fff0', eye: '#ffc94f' }, look: { horns: 'whisk', wings: 'fin', wingSize: .9, sail: .62, tail: 'fin', spikes: 'none', pattern: 'spot', beard: 'fin', snout: 1.05 } },
  { id: 'mosskit', names: ['Mosskit', 'Bramblehorn', 'Eldergrove'], els: ['grove'], plan: 'quad', hit: 'stomp', base: [82, 13, 17, 7], rare: 1, about: 'Stands so still that birds nest on it.',
    pal: { body: '#6b8a3a', belly: '#f0e2ae', pattern: '#47622b', wing: '#5f9440', wing2: '#c8c24a', accent: '#a9c44c', horn: '#a87a4c', glow: '#fbe3ee', eye: '#ffb52e' }, look: { horns: 'antler', wings: 'none', tail: 'leaf', tailSize: 1.15, spikes: 'none', pattern: 'saddle', bulk: 1.12, beard: 'leaf', snout: .95 } },
  { id: 'sprigwing', names: ['Sprigwing', 'Fernflight', 'Canoparch'], els: ['grove'], plan: 'wyv', hit: 'dive', base: [64, 16, 12, 14], rare: 0, about: 'Changes colour in autumn, then sulks until spring.',
    pal: { body: '#a8662f', belly: '#f6e4b4', pattern: '#7a4326', wing: '#6fa044', wing2: '#c4c24a', accent: '#7cae48', horn: '#8a5c3c', glow: '#ffd9e6', eye: '#a6e04a' }, look: { horns: 'crown', wings: 'leaf', tail: 'leaf', tailSize: .95, spikes: 'leaf', spikeSize: .6, pattern: 'stripe', mask: 1, snout: 1.08 } },
  { id: 'fizzlet', names: ['Fizzlet', 'Thundrel', 'Tempestrix'], els: ['storm'], plan: 'quad', hit: 'bite', base: [66, 17, 12, 16], rare: 1, about: 'Hums before rain. Do not pet it with wet hands.',
    pal: { body: '#5b5580', belly: '#f1e6cf', pattern: '#3b3560', wing: '#7d6aa8', wing2: '#3f3a6c', accent: '#ffd545', horn: '#ffe58a', glow: '#fff4b0', eye: '#7ff0ff' }, look: { horns: 'bolt', wings: 'bolt', tail: 'bolt', tailSize: 1.15, spikes: 'none', pattern: 'stripe', bulk: .94, snout: 1 } },
  { id: 'gustling', names: ['Gustling', 'Squallwing', 'Cyclonarch'], els: ['storm'], plan: 'wyv', hit: 'dive', base: [62, 15, 12, 18], rare: 0, about: 'Races the weather and usually wins.',
    pal: { body: '#d8b45a', belly: '#fff5dc', pattern: '#a97a35', wing: '#f7f0dc', wing2: '#8fb3bf', accent: '#5f8fa3', horn: '#6a6a80', glow: '#ffe98a', eye: '#3fa7d6' }, look: { horns: 'swept', wings: 'feather', wingSize: 1.02, tail: 'bolt', cloud: .9, spikes: 'spike', spikeSize: .6, pattern: 'saddle', mask: 1, cheek: 'spike', snout: 1.02 } },
  { id: 'rimelet', names: ['Rimelet', 'Glacihorn', 'Avalanth'], els: ['frost'], plan: 'quad', hit: 'stomp', base: [80, 14, 18, 6], rare: 1, about: 'Snow falls near it, even indoors.',
    pal: { body: '#a9cfe0', belly: '#ffffff', pattern: '#6f9fc0', wing: '#d8f0f5', wing2: '#7fa9d0', accent: '#dff6fb', horn: '#5f87b8', glow: '#ffffff', eye: '#e0567a' }, look: { horns: 'crystal', wings: 'none', crystal: 1.5, tail: 'crystal', tailSize: 1.2, spikes: 'none', pattern: 'spot', bulk: 1.2, jaw: 1, beard: 'crystal', snout: .9 } },
  { id: 'flurrel', names: ['Flurrel', 'Sleetcoil', 'Winterwyrm'], els: ['frost'], plan: 'serp', hit: 'coil', base: [68, 16, 13, 12], rare: 0, about: 'Follows skaters at a polite distance.',
    pal: { body: '#e4eaf0', belly: '#fff6ea', pattern: '#b9c8dc', wing: '#c3daf0', wing2: '#6d7fc0', accent: '#8ea6e0', horn: '#8474a8', glow: '#eaf6ff', eye: '#3f9fd0' }, look: { horns: 'swept', wings: 'ice', tail: 'crystal', crystal: .85, spikes: 'none', pattern: 'stripe', cheek: 'crystal', snout: 1 } },
  { id: 'duskmote', names: ['Duskmote', 'Halflight', 'Everstar'], els: ['star'], plan: 'quad', hit: 'claw', base: [80, 18, 16, 15], rare: 2, about: 'Hatched from the last light of an old evening.',
    pal: { body: '#4a3568', belly: '#f8dfc0', pattern: '#7a55a0', wing: '#5a3f8a', wing2: '#e79a8a', accent: '#ffd98a', horn: '#ffe9b8', glow: '#fff6d0', eye: '#ffe27a' }, look: { horns: 'crown', wings: 'astral', wingSize: 1.12, tail: 'star', spikes: 'none', pattern: 'spot', cheek: 'spike', snout: 1.04 } },
  { id: 'pebblit', names: ['Pebblit', 'Cragback', 'Mountarch'], els: ['stone'], plan: 'low', hit: 'tail', base: [84, 14, 19, 5], rare: 0, about: 'Mistaken for a hill at least once a week.',
    pal: { body: '#9c7a58', belly: '#ecd9b0', pattern: '#73553d', wing: '#b59a72', wing2: '#7d644c', accent: '#c9b48c', horn: '#ece0c4', glow: '#ffdf8f', eye: '#7fd05a' }, look: { horns: 'tusk', wings: 'none', brow: 1, tail: 'club', spikes: 'none', pattern: 'saddle', bulk: 1.12, jaw: 1, snout: .88 } },
  { id: 'shalet', names: ['Shalet', 'Slatecoil', 'Quarrywyrm'], els: ['stone'], plan: 'serp', hit: 'bite', base: [78, 15, 17, 8], rare: 1, about: 'Digs in circles, then forgets which hole was home.',
    pal: { body: '#7c8a86', belly: '#e6dcc0', pattern: '#5a6866', wing: '#9aa8a0', wing2: '#5f6c68', accent: '#b8c2b4', horn: '#d8b98a', glow: '#ffcf7a', eye: '#ff9a4a' }, look: { horns: 'tusk', wings: 'none', brow: 1, peak: .62, rock: '#a7785c', cap: '#d8c79a', tail: 'club', tailSize: .85, spikes: 'none', pattern: 'band', bulk: 1.16, jaw: 1, snout: .92 } },
  { id: 'tinkit', names: ['Tinkit', 'Platehorn', 'Bastiron'], els: ['iron'], plan: 'quad', hit: 'ram', base: [80, 15, 19, 7], rare: 0, about: 'Polishes itself every morning. Every single morning.',
    pal: { body: '#5f7285', belly: '#e7dcc6', pattern: '#43546a', wing: '#8fa3b3', wing2: '#4d6076', accent: '#c3d0d6', horn: '#f0d9a0', glow: '#ffb070', eye: '#ffa63a' }, look: { horns: 'tusk', wings: 'none', lance: 1, blade: 1.18, tail: 'sword', spikes: 'none', pattern: 'band', bulk: 1.12, jaw: 1, snout: .94 } },
  { id: 'snipwing', names: ['Snipwing', 'Razorkite', 'Sabrelord'], els: ['iron'], plan: 'wyv', hit: 'wing', base: [62, 18, 13, 16], rare: 1, about: 'Never needs scissors. Is often asked to help anyway.',
    pal: { body: '#8c4a42', belly: '#f0dcc0', pattern: '#63312f', wing: '#d9e2e4', wing2: '#8497a4', accent: '#c9d5da', horn: '#e8eef0', glow: '#ffd9a0', eye: '#7fe0e8' }, look: { horns: 'blade', wings: 'blade', wingSize: 1.02, blade: .62, tail: 'sword', tailSize: .8, spikes: 'none', pattern: 'stripe', mask: 1, snout: 1.08 } },
  { id: 'stinglet', names: ['Stinglet', 'Barbtail', 'Dreadsting'], els: ['venom'], plan: 'low', hit: 'sting', base: [68, 17, 14, 12], rare: 1, about: 'Apologises after every sting, and means it.',
    pal: { body: '#5d3a72', belly: '#dfe6a0', pattern: '#3f2454', wing: '#8a5aa0', wing2: '#4a2a60', accent: '#a5d13c', horn: '#f0eac0', glow: '#d8f55a', eye: '#ffde3a' }, look: { horns: 'crown', wings: 'none', hood: .85, tail: 'sting', spikes: 'spike', spikeSize: .85, pattern: 'band', bulk: .96, snout: 1 } },
  { id: 'hisslet', names: ['Hisslet', 'Mirehood', 'Venomarch'], els: ['venom'], plan: 'serp', hit: 'bite', base: [66, 17, 12, 14], rare: 0, about: 'Hums lullabies. Do not fall asleep.',
    pal: { body: '#3f6b4a', belly: '#f2e6a8', pattern: '#2a4a38', wing: '#7a9a4a', wing2: '#3d5a34', accent: '#b0487a', horn: '#efe6c4', glow: '#d8f55a', eye: '#ff5a5a' }, look: { horns: 'whisk', wings: 'none', hood: 1.18, tail: 'sting', tailSize: .72, spikes: 'none', pattern: 'band', snout: 1 } },
  { id: 'breezel', names: ['Breezel', 'Ribbondrift', 'Skysovereign'], els: ['gale'], plan: 'sky', hit: 'whirl', base: [64, 16, 12, 18], rare: 1, about: 'Has never once touched the ground. Asks what it is like.',
    pal: { body: '#5fb3a8', belly: '#fff8e4', pattern: '#3c8f8c', wing: '#f7f3dc', wing2: '#f0a48c', accent: '#f6f2e0', horn: '#fbe0a0', glow: '#ffd98a', eye: '#ff8a5a' }, look: { horns: 'streams', wings: 'none', tail: 'plume', spikes: 'leaf', spikeSize: .55, pattern: 'stripe', beard: 'leaf', snout: 1.06 } },
  { id: 'flitling', names: ['Flitling', 'Plumewing', 'Galecrest'], els: ['gale'], plan: 'wyv', hit: 'wing', base: [60, 15, 11, 20], rare: 0, about: 'Dances for anyone who will watch, and for anyone who won’t.',
    pal: { body: '#e88f78', belly: '#fff3dc', pattern: '#c4605a', wing: '#fbf2d8', wing2: '#58b0a8', accent: '#58b0a8', horn: '#fff0d0', glow: '#ffd24a', eye: '#2f8fb0' }, look: { horns: 'streams', wings: 'plume', wingSize: .92, stream: .7, tail: 'plume', tailSize: 1.1, spikes: 'none', pattern: 'saddle', mask: 1, snout: 1.04 } },
  { id: 'gloomlet', names: ['Gloomlet', 'Duskwing', 'Nightmantle'], els: ['shade'], plan: 'wyv', hit: 'dive', base: [62, 18, 11, 16], rare: 0, about: 'Afraid of the dark. Has told no one.',
    pal: { body: '#4b4468', belly: '#cfc0d8', pattern: '#332c50', wing: '#6a5a92', wing2: '#2c2444', accent: '#8a72b8', horn: '#e4dcef', glow: '#ff9ad0', eye: '#ff7ab8' }, look: { horns: 'crescent', wings: 'smoke', smoke: .62, tail: 'wisp', spikes: 'none', pattern: 'spot', snout: 1.02 } },
  { id: 'murkit', names: ['Murkit', 'Wraithpaw', 'Hollowking'], els: ['shade'], plan: 'quad', hit: 'pounce', base: [70, 18, 13, 14], rare: 1, about: 'You never see it arrive. You only notice it is there.',
    pal: { body: '#35384f', belly: '#a9b0c8', pattern: '#23263a', wing: '#4a5070', wing2: '#22243a', accent: '#5c6a94', horn: '#dfe6f2', glow: '#8ff0d8', eye: '#7ff5d8' }, look: { horns: 'crescent', wings: 'none', smoke: 1.35, tail: 'wisp', tailSize: 1.2, spikes: 'none', pattern: 'stripe', bulk: .96, thin: 1, snout: .98 } },
];
SP.forEach((s, i) => s.i = i);
const spCache = {};
// A merged dragon's id is its two families joined with '+', and its species is worked out by the merge module
const spOf = id => spCache[id] ||= id.includes('+') ? FUSION.species(...id.split('+')) : SP.find(s => s.id === id);

// ---------- Growth ----------
const CAP = 40, EVO = [8, 18]; // level cap, and the levels where form 2 and form 3 open up
const FORM = [1, 1.22, 1.5, 1.85]; // stat multiplier for forms 1, 2, 3 and merged
function stats(d) {
  const b = spOf(d.sp).base, m = FORM[d.st] * (1 + .1 * (d.lv - 1)) * (1 + .03 * (d.spirit - 1));
  return { hp: Math.round(b[0] * m), atk: Math.round(b[1] * m), def: Math.round(b[2] * m), spd: Math.round(b[3] * (1 + .06 * (d.lv - 1)) * FORM[d.st]) };
}
const need = lv => Math.round(14 + lv * 9 + lv * lv * 1.15); // experience to the next level
const nameOf = d => { const s = spOf(d.sp); return s.names[Math.min(d.st, s.names.length - 1)]; };
