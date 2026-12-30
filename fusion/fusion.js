// ---------- Merging: two final-form dragons of different types become one dragon with both ----------
const FUSION = (() => {
  // The blended type for every pair of elements. The game reads `els` for damage; these are the names and flavour.
  const BLEND = {
    'ember+frost': ['Frostburn', 'Thaw and Shatter', 'Half of it steams while the other half frosts over.'],
    'ember+grove': ['Wildwood', 'Forest Blaze', 'New leaves grow back out of its own ashes.'],
    'ember+star': ['Nova', 'Last Ember of Dawn', 'Carries a small sunrise in its chest.'],
    'ember+storm': ['Plasma', 'White Lightning', 'The air snaps and glows wherever it lands.'],
    'ember+tide': ['Steam', 'Boiling Surge', 'Hisses like a kettle when it is pleased.'],
    'frost+grove': ['Evergreen', 'Winter Roots', 'Blooms once a year, on the coldest night.'],
    'frost+star': ['Aurora', 'Curtain of Light', 'Paints the sky green when it dreams.'],
    'frost+storm': ['Blizzard', 'Whiteout', 'You hear it long before you see it.'],
    'frost+tide': ['Icefloe', 'Glacier Break', 'Drifts for weeks, then moves all at once.'],
    'grove+star': ['Moonbloom', 'Midnight Garden', 'Night flowers turn to follow it.'],
    'grove+storm': ['Stormbloom', 'Seedburst Gale', 'Lightning only makes its flowers open.'],
    'grove+tide': ['Mangrove', 'Tangled Tide', 'People have mistaken its back for an island.'],
    'star+storm': ['Meteor', 'Skyfall Spark', 'Lands hard and leaves a glowing ring.'],
    'star+tide': ['Moontide', 'Pull of the Moon', 'The sea leans toward it.'],
    'ember+stone': ['Magma', 'Mountain Wakes', 'Leaves warm footprints that glow until morning.'],
    'ember+iron': ['Forge', 'Hammer and Flame', 'Reshapes its own armour when it is bored.'],
    'ember+venom': ['Brimstone', 'Smouldering Bile', 'Smells of matches and bad decisions.'],
    'ember+gale': ['Firestorm', 'Burning Sky', 'Every beat of its wings fans the fire.'],
    'ember+shade': ['Cinderdark', 'Last Coal', 'All you see of it at night is the embers.'],
    'frost+stone': ['Glacier', 'Slow White Weight', 'Moves one valley over every hundred years.'],
    'frost+iron': ['Coldsteel', 'Winter Blades', 'Its edges never dull and never warm.'],
    'frost+venom': ['Rimebite', 'Numbing Cold', 'You stop feeling the bite. That is the problem.'],
    'frost+gale': ['Snowgale', 'Howling White', 'Arrives with the first snow and leaves with the last.'],
    'frost+shade': ['Longnight', 'Midwinter Dark', 'It is only seen on the shortest day.'],
    'grove+stone': ['Highland', 'Roots Through Rock', 'Goats live on it. It has names for them.'],
    'grove+iron': ['Ironwood', 'Thornblade Thicket', 'Its leaves ring like bells in the wind.'],
    'grove+venom': ['Nightshade', 'Poison Garden', 'Every flower on it is lovely. Touch none of them.'],
    'grove+gale': ['Pollen', 'Seeds on the Wind', 'Where it flies in spring, meadows follow.'],
    'grove+shade': ['Deepwood', 'Where Paths End', 'The part of the forest that moves when you look away.'],
    'stone+storm': ['Lodestone', 'Thunder Quarry', 'Compasses point at it.'],
    'iron+storm': ['Conductor', 'Lightning Rods', 'Collects thunderbolts and gives them back sharpened.'],
    'storm+venom': ['Acid Rain', 'Bitter Downpour', 'Umbrellas are no help at all.'],
    'gale+storm': ['Tempest', 'The Whole Sky', 'Weather forecasts mention it by name.'],
    'shade+storm': ['Blackout', 'Dark Between Flashes', 'It moves closer each time the lightning stops.'],
    'stone+tide': ['Reef', 'Breakwater', 'Whole shoals of fish call it home.'],
    'iron+tide': ['Anchor', 'Deep Iron', 'Wrecked ships get back up to follow it.'],
    'tide+venom': ['Brackish', 'Jellyfish Tide', 'Beautiful in the water. Look, but do not swim.'],
    'gale+tide': ['Waterspout', 'Sea Reaches Sky', 'Has rained fish on three different villages.'],
    'shade+tide': ['Abyss', 'Below the Light', 'Something down there is looking up.'],
    'star+stone': ['Moonrock', 'Fallen Moon', 'Tides change a little when it sits down.'],
    'iron+star': ['Orrery', 'Clockwork Heavens', 'Its rings keep perfect time.'],
    'star+venom': ['Wormwood', 'Bitter Star', 'An old poem warns about it. The poem is right.'],
    'gale+star': ['Solar Wind', 'Breath of Suns', 'The northern lights are just it passing by.'],
    'shade+star': ['Eclipse', 'Day Goes Out', 'Noon turns to dusk while it decides.'],
    'iron+stone': ['Ore', 'Bones of the Hills', 'Miners leave it a sandwich, to be safe.'],
    'stone+venom': ['Basalt Asp', 'Cave Breath', 'Its cave has a sign. The sign is not enough.'],
    'gale+stone': ['Sandstorm', 'Desert on the Move', 'Polishes mountains smooth on its way through.'],
    'shade+stone': ['Hollow Hill', 'Under the Barrow', 'The hill was not there yesterday.'],
    'iron+venom': ['Quicksilver', 'Envenomed Edge', 'Drips, shines, and never quite holds one shape.'],
    'gale+iron': ['Razorwind', 'A Sky of Knives', 'You hear it whistle, and then you duck.'],
    'iron+shade': ['Black Iron', 'Blades Unseen', 'Its armour eats lamplight.'],
    'gale+venom': ['Miasma', 'Sickly Breeze', 'Hold your breath until it has gone past.'],
    'shade+venom': ['Dread', 'The Second Bite', 'You dreamed about it first.'],
    'gale+shade': ['Gloaming', 'Wind After Dark', 'The candle goes out, and nobody opened a window.'],
    'storm+tide': ['Monsoon', 'Flood of Thunder', 'Brings a season of rain in one afternoon.'],
  };
  // Front and back half of a merged name, by family
  const PARTS = {
    coalkin: ['Anvil', 'forge'], wickling: ['Beacon', 'wick'], brinelet: ['Mael', 'reef'], rillworm: ['Delu', 'coil'],
    mosskit: ['Elder', 'moss'], sprigwing: ['Canopy', 'frond'], fizzlet: ['Tempest', 'bolt'], gustling: ['Cyclo', 'squall'],
    rimelet: ['Avala', 'rime'], flurrel: ['Winter', 'sleet'], duskmote: ['Ever', 'dusk'],
    pebblit: ['Mount', 'crag'], shalet: ['Quarry', 'slate'], tinkit: ['Basti', 'plate'], snipwing: ['Sabre', 'razor'], stinglet: ['Dread', 'barb'],
    hisslet: ['Venom', 'mire'], breezel: ['Sky', 'ribbon'], flitling: ['Gale', 'plume'], gloomlet: ['Night', 'gloom'], murkit: ['Hollow', 'wraith'],
  };
  const front = s => PARTS[s.id] ? PARTS[s.id][0] : s.names[2].slice(0, 5);
  const back = s => PARTS[s.id] ? PARTS[s.id][1] : s.names[2].slice(-4).toLowerCase();
  const blend = els => BLEND[els.slice().sort().join('+')] || ['', '', 'Two dragons that decided to be one.'];

  const gap = (a, b) => { const x = rgb(a), y = rgb(b); return Math.hypot(x[0] - y[0], x[1] - y[1], x[2] - y[2]); };
  const light = c => rgb(c).reduce((s, v) => s + v, 0) / 3;
  function apart(col, from, min) { // push a marking colour until it reads against the body
    const to = light(from) > 120 ? INK : '#fff3d0';
    for (let i = 0; i < 9 && gap(col, from) < min; i++) col = mix(col, to, .15);
    return col;
  }

  function canMerge(a, b) {
    if (!a || !b) return 'Pick two dragons to merge.';
    if (a.id === b.id) return 'Pick two different dragons.';
    if (a.st === 3 || b.st === 3) return 'A merged dragon can’t merge again.';
    if (a.st !== 2 || b.st !== 2) return 'Both dragons must reach their final form first.';
    if (spOf(a.sp).els[0] === spOf(b.sp).els[0]) return 'Pick two dragons of different types.';
    return '';
  }

  // One parent gives the build and head, the other gives the tail, markings and a second pair of wings.
  function species(idA, idB) {
    const [x, y] = [idA, idB].sort().map(spOf), swap = (x.i + y.i) % 2, A = swap ? y : x, B = swap ? x : y, P = A.pal, Q = B.pal, L = A.look, M = B.look;
    const els = [A.els[0], B.els[0]], bl = blend(els), name = front(A) + back(B);
    const base = A.base.map((v, i) => { const w = B.base[i]; return Math.ceil(Math.max(v, w) * .75 + Math.min(v, w) * .25); });
    const pal = {
      body: P.body, body2: Q.body, belly: mix(P.belly, Q.belly, .5), pattern: apart(Q.pattern, P.body, 70),
      wing: P.wing, wing2: P.wing2, twin: Q.wing, twin2: Q.wing2, accent: Q.accent, horn: P.horn, glow: Q.glow, eye: Q.eye,
    }, grove = [A, B].find(v => v.els[0] === 'grove');
    pal.of = Object.fromEntries([A, B].map(v => [v.els[0], { accent: v.pal.accent, glow: v.pal.glow }])); // each type feature keeps its own parent's colours
    if (grove) { pal.tree = grove.pal.wing; pal.tree2 = grove.pal.wing2; pal.bark = grove.pal.horn; }
    // Both parents' type features come from the two types themselves. Wings: the head's own first, then the other's; no wings at all if neither had any.
    const winged = L.wings !== 'none', other = M.wings !== 'none', look = {
      horns: L.horns, bulk: Math.min(1.2, (L.bulk || 1) * 1.05), jaw: L.jaw || 0, snout: L.snout || 1, mask: L.mask || 0, brow: L.brow || 0, lance: L.lance || M.lance || 0,
      wings: winged ? L.wings : M.wings, wingSize: (winged ? L.wingSize : M.wingSize) || 1, twin: winged && other ? M.wings : 'none',
      tail: M.tail, tailSize: (M.tailSize || 1) * 1.1, pattern: M.pattern, spikes: 'none',
    };
    if (!winged && other) { pal.wing = Q.wing; pal.wing2 = Q.wing2; }
    for (const f of ['mane', 'cheek', 'beard', 'rock', 'cap']) { const v = M[f] || L[f]; if (v) look[f] = v; }
    // Wings are kept smaller and the features along the back larger, so that both types can be read from the outline
    const ridge = { ember: 'flame', frost: 'crystal', tide: 'sail', stone: 'peak', iron: 'blade', shade: 'smoke' }, any = look.wings !== 'none', backs = els.filter(e => ridge[e]).length;
    for (const f of ['cloud', 'stream', 'hood']) { const v = L[f] || M[f]; if (v) look[f] = Math.max(.75, v); }
    for (const e of els) if (ridge[e]) look[ridge[e]] = (e === 'stone' ? .92 : e === 'ember' ? 1.5 : 1.12) * (any ? 1.14 : 1);
    if (any && backs) look.wingSize *= backs > 1 ? .62 : .74; else if (any && els.includes('grove') && look.wings !== 'leaf') look.wingSize *= .8;
    return { id: [x.id, y.id].join('+'), i: 100 + x.i * 40 + y.i, names: [name], els, plan: A.plan, hit: A.hit, base, rare: 2, about: bl[2], blend: bl[0], move: bl[1], pal, look };
  }

  function merge(a, b) { // keeps the best of both: level, spirit and gold
    return { id: '', sp: [a.sp, b.sp].sort().join('+'), st: 3, lv: Math.max(a.lv, b.lv), xp: 0, spirit: Math.max(a.spirit || 1, b.spirit || 1), gild: a.gild || b.gild ? 1 : 0 };
  }

  // ---------- The merge scene ----------
  const ceremonyTime = 5.4, T_LIFT = 1.1, T_MEET = 2.9, T_BORN = 3.3;
  function hill(g, w, h, y, amp, seed, col, line) {
    const r = rng(seed), n = 7, p = []; for (let i = 0; i <= n; i++) p.push([w * i / n, y - r() * amp]);
    g.beginPath(); g.moveTo(-9, h + 9); g.lineTo(-9, p[0][1]);
    for (let i = 0; i < n; i++) g.quadraticCurveTo(p[i][0], p[i][1], (p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2);
    g.lineTo(w + 9, p[n][1]); g.lineTo(w + 9, h + 9); g.closePath(); g.fillStyle = col; g.fill(); if (line) ink(g, 1.4, alpha(INK, line));
  }
  function backdrop(g, w, h, gy, t, c1, c2, heat) {
    const sky = g.createLinearGradient(0, 0, 0, gy); sky.addColorStop(0, '#2d2140'); sky.addColorStop(.55, '#7a4560'); sky.addColorStop(1, '#e79a6a'); g.fillStyle = sky; g.fillRect(-6, -6, w + 12, h + 12);
    const r = rng(41); for (let i = 0; i < 34; i++) { const x = r() * w, y = r() * gy * .62, s = .7 + r() * 1.5; g.globalAlpha = .4 + .5 * Math.abs(Math.sin(t * (1 + r()) + i)); star(g, x, y, s * 1.6, '#fff0cc', 0, i, 4, .35); } g.globalAlpha = 1;
    hill(g, w, h, gy - h * .07, h * .1, 7, '#6b4058', .4); hill(g, w, h, gy - h * .02, h * .05, 19, '#4d3049', .5);
    const gr = g.createLinearGradient(0, gy - 20, 0, h); gr.addColorStop(0, '#8a5a4a'); gr.addColorStop(.35, '#5b3a45'); gr.addColorStop(1, '#2c1d2e'); hill(g, w, h, gy - h * .012, h * .012, 3, gr, .8);
    const R = Math.min(w, h * .6) * .4, ry = R * .2; // the ring on the ground, one colour from each parent
    for (const [c, s] of [[c1, Math.PI / 2], [c2, -Math.PI / 2]]) { g.beginPath(); g.ellipse(w / 2, gy + ry * .35, R, ry, 0, s, s + Math.PI); g.strokeStyle = INK; g.lineWidth = 8; g.stroke(); g.strokeStyle = mix(mix(c, INK, .45), c, heat); g.lineWidth = 4.5; g.stroke(); }
    for (let i = 0; i < 10; i++) { const a = i / 10 * TAU + .3, x = w / 2 + Math.cos(a) * R, y = gy + ry * .35 + Math.sin(a) * ry, z = 7 + (i % 3) * 2; g.beginPath(); g.moveTo(x - z, y + 3); g.lineTo(x - z * .6, y - z * 1.1); g.lineTo(x + z * .5, y - z * 1.25); g.lineTo(x + z, y + 3); g.closePath(); g.fillStyle = '#8d7a80'; g.fill(); ink(g, 1.5); }
  }
  function orb(g, x, y, r, c, lite, t) {
    g.save(); g.translate(x, y); for (const [k, a] of [[2.6, .14], [1.8, .24], [1.3, .45]]) { g.beginPath(); g.arc(0, 0, r * k * (1 + Math.sin(t * 14 + k) * .04), 0, TAU); g.fillStyle = alpha(lite, a); g.fill(); }
    g.beginPath(); g.arc(0, 0, r, 0, TAU); g.fillStyle = lite; g.fill(); ink(g, 2, c); g.beginPath(); g.arc(-r * .2, -r * .25, r * .45, 0, TAU); g.fillStyle = '#fffbe8'; g.fill(); g.restore();
  }
  const fit = (sp, st, w, h) => Math.min(w, h * .6) / 390 * (st === 3 ? .88 : .56) * (sp.plan === 'wyv' ? .92 : 1);
  function ceremony(g, w, h, t, a, b, d) {
    t = clamp(t, 0, ceremonyTime);
    const sa = spOf(a.sp), sb = spOf(b.sp), sd = spOf(d.sp) || species(a.sp, b.sp), ea = EL[sa.els[0]], eb = EL[sb.els[0]];
    const gy = h * .6, cx = w / 2, cy = gy - h * .2, heat = clamp(t / T_MEET, 0, 1), after = t - T_BORN;
    g.save(); g.beginPath(); g.rect(0, 0, w, h); g.clip();
    g.fillStyle = '#2d2140'; g.fillRect(0, 0, w, gy); g.fillStyle = '#2c1d2e'; g.fillRect(0, gy, w, h - gy);
    const quake = t > T_LIFT && t < T_BORN + .3 ? inOut((t - T_LIFT) / 1.8) * 3 * (after > 0 ? 1 - after / .3 : 1) : 0; g.translate(Math.sin(t * 61) * quake, Math.cos(t * 53) * quake);
    backdrop(g, w, h, gy, t, eb.lite, ea.lite, heat);
    if (after > 0) { // rays behind the new dragon, alternating the two types
      const p = ease(after / .7), fade = .5 - .28 * clamp(after / 1.6, 0, 1); g.save(); g.beginPath(); g.rect(-9, -9, w + 18, gy - h * .012 + 9); g.clip(); g.translate(cx, cy); g.rotate(t * .12);
      for (let i = 0; i < 16; i++) { g.rotate(TAU / 16); g.beginPath(); g.moveTo(0, 0); g.lineTo(-w * .11 * p, -h * .62 * p); g.lineTo(w * .11 * p, -h * .62 * p); g.closePath(); const ry = g.createRadialGradient(0, 0, 10, 0, 0, h * .6); const c = i % 2 ? ea.lite : eb.lite; ry.addColorStop(0, alpha(c, fade)); ry.addColorStop(1, alpha(c, 0)); g.fillStyle = ry; g.fill(); }
      g.restore();
    }
    if (t < T_MEET) for (const [s, e, own, dir] of [[sa, ea, a, 1], [sb, eb, b, -1]]) {
      const inn = ease(t / .7), u = clamp((t - T_LIFT) / (T_MEET - T_LIFT), 0, 1), x0 = cx - dir * w * .25 - dir * (1 - inn) * w * .6;
      const ang = (dir > 0 ? Math.PI : 0) + u * u * TAU * 1.5, rad = w * .27 * (1 - u * u * u), up = inOut(u * 2.2);
      const x = lerp(x0, cx + Math.cos(ang) * rad, up), y = lerp(gy + 6, cy + Math.sin(ang) * rad * .55, up), z = 1 - inOut((u - .05) / .4);
      if (z > .02) { g.save(); g.translate(x, lerp(gy + 6, y + 40 * z, up)); const f = fit(s, 2, w, h) * lerp(.1, 1, z); g.scale(f * dir, f); drawDragon(g, s, 2, { t, gild: own.gild, flap: up * Math.sin(t * 12) * .9, lean: .35 * (1 - up) * clamp(t - .5, 0, 1), mouth: t > .6 && t < T_LIFT ? .7 : 0 }); g.restore(); }
      if (u > .1) { for (let i = 9; i > 0; i--) { const v = Math.max(0, u - i * .012), q = (dir > 0 ? Math.PI : 0) + v * v * TAU * 1.5, R = w * .27 * (1 - v * v * v); if (v > .22) { g.beginPath(); g.arc(cx + Math.cos(q) * R, cy + Math.sin(q) * R * .55, 13 * (1 - i / 11), 0, TAU); g.fillStyle = alpha(e.lite, .5 * (1 - i / 10)); g.fill(); } } orb(g, x, y, lerp(4, 16, inOut((u - .1) / .35)), e.col, e.lite, t); }
    }
    if (t >= T_MEET && after < .25) { const p = (t - T_MEET) / (T_BORN - T_MEET); orb(g, cx, cy, 18 + p * 16, ea.col, mix(ea.lite, eb.lite, .5), t); }
    if (after > -.05) {
      const p = ease(after / .8), z = fit(sd, 3, w, h) * (p + Math.sin(clamp(after / .8, 0, 1) * Math.PI) * .1), land = inOut((after - .3) / .7);
      g.beginPath(); g.ellipse(cx, gy + 10, w * .3 * p, 13 * p, 0, 0, TAU); g.fillStyle = alpha(INK, .35); g.fill();
      g.save(); g.translate(cx + 14 * z, lerp(cy + 60, gy + 8, land)); g.scale(z, z); drawDragon(g, sd, 3, { t, gild: d.gild, flap: Math.sin(t * 10) * .8 * (1 - land), mouth: after > 1 && after < 1.7 ? Math.sin((after - 1) / .7 * Math.PI) : 0 }); g.restore();
    }
    const r = rng(97); // sparks: drawn in while they merge, thrown out when they do
    for (let i = 0; i < 46; i++) { const q = r() * TAU, s = .4 + r() * .6, o = r(), e = i % 2 ? ea : eb; let R, al;
      if (after > 0) { R = s * w * .75 * ease(after / 1.5); al = 1 - clamp(after / 1.9, 0, 1); } else { const v = (t * .55 + o) % 1; R = s * w * .6 * (1 - v); al = heat * v; }
      if (al > .02) { g.globalAlpha = al; star(g, cx + Math.cos(q + (after > 0 ? 0 : t)) * R, cy + Math.sin(q + (after > 0 ? 0 : t)) * R * .8 + (after > 0 ? after * after * 22 : 0), 2.5 + s * 4, e.lite, 0, q, 4, .35); } }
    g.globalAlpha = 1; const flash = after < 0 ? inOut((t - T_MEET) / .4) : 1 - after / .55; if (flash > 0 && t > T_MEET) { g.fillStyle = alpha('#fff8e2', clamp(flash, 0, 1) * .92); g.fillRect(-9, -9, w + 18, h + 18); }
    g.restore();
  }
  return { canMerge, species, merge, ceremony, ceremonyTime };
})();
