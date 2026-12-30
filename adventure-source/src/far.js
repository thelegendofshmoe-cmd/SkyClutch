// ---------- Past the far edge: a rising hill with things growing on it, so a tall screen never looks out over bare ground ----------
const FAR = {
  longacre: { tex: 't_snow', c: [.92, .94, 1.02], kinds: ['snowpine', 'snowpine', 'dead'], s: 1.25 }, glasshouse: { tex: 't_grass', kinds: ['pine', 'lush', 'dark', 'pine'], s: 1.25 },
  deepstair: { tex: 't_crag', kinds: ['rock', 'cap', 'rock', 'rock'], rock: 't_crag', c: [.8, .8, .95], s: 1.5 }, gloamdeep: { tex: 't_moss', kinds: ['rock', 'cap', 'rock', 'rock', 'cap'], rock: 't_crag', s: 1.4 },
  mendery: { tex: 't_grass', kinds: ['gold', 'lush', 'pine', 'amber'], s: 1.2 }, tangle: { tex: 't_dirt', kinds: ['dead', 'pine', 'rock', 'amber'], rock: 't_rock', s: 1.2 },
  ebb: { tex: 't_sand', kinds: ['rock', 'rock', 'crystal'], rock: 't_crag', c: [.8, .85, .95], s: 1.7 }, windward: { tex: 't_grass', kinds: ['pine', 'gold', 'green'], s: 1.15 },
  drizzle: { tex: 't_grass', kinds: ['green', 'lush', 'pine'], s: 1.2 },
  russet: null, crownstair: null,
};
function farHill(p, o) { const n0 = p.m.tris;
  const T = (p.def.ground || []).includes(o.tex) ? o.tex : p.def.ground[0], C = o.c || [1, 1, 1], gaps = (AREAS[p.def.id].exits || []).filter(e => e.y < 1 && e.h < 4).map(e => [e.x + e.w / 2, e.w / 2 + .6]), wet = x => p.isWater(clamp(x, .3, p.w - .3), .3);
  const y0 = x => Place.prototype.y.call(p, clamp(x, .1, p.w - .1), .15), y = (x, z) => y0(x) + (z > -1.4 ? 0 : (o.up ?? 2.2) * Math.sin(clamp((-1.4 - z) / 9) * Math.PI / 2)) * (.7 + .6 * noise2(x * .13, 3, p.seed));
  const Z = [.02, -1.4, -3.2, -5.4, -8, -12], m = p.m; for (let x = -16; x < p.w + 16; x++) { if (wet(x) || wet(x + 1)) continue; for (let i = 0; i < Z.length - 1; i++) { const a = Z[i], b = Z[i + 1], k = 1 - i * .1; m.poly(T, [[x, y(x, a), a], [x + 1, y(x + 1, a), a], [x + 1, y(x + 1, b), b], [x, y(x, b), b]], [[x / 4, a / 4], [(x + 1) / 4, a / 4], [(x + 1) / 4, b / 4], [x / 4, b / 4]], { n: [0, .9, .44], c: C.map(v => v * k) }); } }
  const r = rng(p.seed + 5), g = 1.9, CAPS = [[[.28, .62, .78], [.5, 1.05, 1.15]], [[.62, .34, .80], [1.05, .6, 1.2]], [[.30, .42, .82], [.55, .8, 1.25]], [[.80, .38, .58], [1.2, .65, .85]]]; p.y = y; p.light = () => ({}); try {
    for (let j = 0; j < 4; j++) for (let x = -9 + (j % 2) * .9; x < p.w + 9; x += g) { const X = x + (r() - .5) * .8, z = -.9 - j * 1.7 - r() * .5, q = r(), n = o.kinds[Math.floor(r() * o.kinds.length)], s = o.s * (.85 + q * .35); if (wet(X) || j < 3 && gaps.some(([a, b]) => Math.abs(X - a) < b + .4)) continue;
      if (n === 'rock') Prop.rock(p, X, z, { s: s * 1.1, tex: o.rock }); else if (n === 'cap') { const [c, g2] = CAPS[Math.floor(q * 4)]; Prop.bigcap(p, X, z, { s: s * (.55 + r() * .45), c: c.map(v => v * .82), g: g2.map(v => v * .9) }); } else if (n === 'crystal') Prop.crystal(p, X, z, { s: s * .8, purple: q > .5, solid: 0 }); else if (n === 'pine' || n === 'snowpine') Prop.pine(p, X, z, { s, snow: n === 'snowpine' }); else Prop.tree(p, X, z, { leaf: n, s, n: j < 2 ? 9 : 6 }); }
  } finally { delete p.y; delete p.light; } p.farN = p.m.tris - n0;
}
for (const id in FAR) if (FAR[id]) { const A = AREAS[id], f0 = A.paint; A.paint = function (p) { f0.call(A, p); farHill(p, FAR[id]); }; }
