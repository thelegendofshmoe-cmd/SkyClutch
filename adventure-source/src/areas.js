// ---------- The places of the world ----------
const AREAS = {};
const area = d => AREAS[d.id] = d;
const built = {}; let builtOrder = [];
function placeOf(id) { // builds a place the first time; keeps the last three so phones don't run out of memory
  if (built[id]) return built[id]; AREAS[id].prep?.(S?.flags || {}); const p = new Place(AREAS[id]); AREAS[id].paint(p); p.build(); built[id] = p; builtOrder.push(id); while (builtOrder.length > 3) { const o = builtOrder.shift(); if (o === id) { builtOrder.push(o); continue; } built[o].free_(); delete built[o]; } return p;
}
const rebuild = id => { if (built[id]) { built[id].free_(); delete built[id]; builtOrder = builtOrder.filter(o => o !== id); } }; // after the story changes how a place looks
const GREENS = ['tuft1', 'tuft1', 'tuft2', 'tuft1', 'tuft2', 'fern2', 'white', 'yellow', 'blue', 'red'];
area({
  id: 'wickhollow', name: 'Wickhollow', w: 46, h: 40, seed: 11, mood: 'gold', roll: .35,
  paint(p) {
    p.shelf(1, -2, -2, 50, 16.2); p.mound(.35, 18.4, 18.6, 3.6, 2.6);
    p.blob(1, 23, 23.5, 6, 4.2); p.path(1, [[23, 27], [23.4, 31], [22.6, 36], [22.8, 41]], 2.4); p.path(1, [[25, 21], [28.2, 18.6], [28.5, 15.5], [28.5, 12]], 2.5); p.path(0, [[19, 24.4], [14.5, 25], [10.8, 25.2]], 1.7); p.path(0, [[27.5, 24], [32, 25.2], [35.5, 25]], 1.8); p.path(0, [[22.8, 31], [17, 31.8], [12.4, 32.4]], 1.5); p.path(0, [[23.4, 30.6], [28, 30], [31, 29.4]], 1.4);
    p.path(1, [[28.5, 12.5], [28.4, 9], [28.6, 5], [28.6, -2]], 2.3); p.path(0, [[28, 10.6], [22, 11.2], [16.4, 11]], 1.5); p.blob(0, 18.4, 18.8, 3.8, 2.4); p.blob(1, 28.5, 11.4, 2.6, 1.8);
    p.ramp(27, 13.4, 3, 2.6, 'n', 0, 1, true);
    p.river([[41.5, -2], [40.4, 6], [41.2, 13], [40.2, 19], [40.8, 25], [39.5, 31], [40.6, 42]], 2.5); p.water((x, z) => Math.hypot((x - 34.6) / 3, (z - 32) / 1.7) < 1); p.rect(2, 31.3, 28.6, 6.6, 6.2, .8);
    house(p, { id: 'smith', x: 10.4, z: 21.8, w: 5, d: 3.6, h: 2.1, roof: 't_roof_red', wall: 't_plaster', gable: 'x', rise: 1.9, doorX: .6, wins: [-1.5], ivy: [-1], chim: -.55 }); house(p, { id: 'home', x: 12, z: 29.6, w: 4.2, d: 3.2, h: 1.85, roof: 't_thatch', wall: 't_plaster', gable: 'z', rise: 2, wins: [-1.35, 1.35], chim: .5, over: .5 });
    house(p, { id: 'inn', x: 34.4, z: 21.6, w: 6, d: 4, h: 2.6, roof: 't_roof_green', gable: 'x', rise: 2.1, doorX: -1.1, wins: [-2.35, .75, 2.1], porch: 1, ivy: [1], chim: .62 }); house(p, { id: 'elder', x: 15.6, z: 8.2, w: 4.6, d: 3.4, h: 2, roof: 't_roof_blue', wall: 't_wall', timber: 0, gable: 'z', rise: 2.3, wins: [-1.45, 1.45], chim: -.5, wc: [1.05, 1, 1.05] }); house(p, { id: 'mill', x: 36, z: 8.4, w: 4, d: 3.2, h: 2.2, roof: 't_thatch', wall: 't_planks', gable: 'x', rise: 1.8, wins: [1.2], doorX: -.7, chim: 0, box: 0 });
    p.treeTips = greatTree(p, 18.4, 18.4, { s: 1.28, seed: 8 }); Prop.gate(p, 28.6, 3.4, { w: 3.4 });
    for (const [x, z, n] of [[14.6, 17.2, 4], [16.2, 16.7, 3], [20.8, 16.8, 5], [22.3, 17.0, 3], [21.2, 20.2, 3], [15.8, 20.4, 4]]) Prop.candles(p, x, z, n);
    for (const [x, z, a] of [[20, 27.2, .8], [26.4, 26.8, -.8], [26.2, 20, 0], [25.9, 11.6, .8], [31.3, 11.2, 0], [21.2, 34.4, .8], [14.4, 23.9, 0], [31, 26.6, .8], [9.4, 33, 0], [31, 16.8, 0]]) Prop.lamp(p, x, z, { arm: a });
    Prop.well(p, 24.8, 23.2); Prop.bench(p, 20.2, 22.0); Prop.bench(p, 28.4, 21.6, { turn: -.2 }); Prop.sign(p, 26.4, 5.8); Prop.sign(p, 20.4, 36);
    for (const [x, z, s] of [[13.8, 22.8, 1], [14.4, 22.3, .85], [37.9, 24.2, 1], [38.5, 23.6, .9], [33, 10.8, 1]]) Prop.barrel(p, x, z, { s }); for (const [x, z, s, u] of [[7.4, 24.2, .8, 0], [8.2, 24.4, .6, 0], [7.5, 24.2, .5, .8], [38.6, 10.8, .8, 0], [30.3, 24.1, .7, 0]]) Prop.crate(p, x, z, { s, up: u });
    for (const [x, z, s] of [[9.6, 31.9, 1.2], [8.8, 32.5, .8], [14.9, 31.6, 1], [33.2, 24.6, 1.1], [32.2, 24.9, .75], [24.9, 25.9, 1], [21.6, 26.4, .8], [30.8, 21, 1.2], [12.6, 11, 1], [19, 10.8, 1.2]]) Prop.pumpkin(p, x, z, { s });
    Prop.fence(p, [[31, 28.2], [31, 35], [38, 35], [38, 28.2], [35.6, 28.2]]); Prop.fence(p, [[33.6, 28.2], [31, 28.2]]); Prop.fence(p, [[7, 27], [7, 33.8], [14, 34.6]]); Prop.bridge(p, 40.3, 25, 3.8, 1.9, 'x');
    for (const [x, z, s] of [[7.4, 18.6, 1], [23.8, 16.4, .8], [31.8, 15.6, 1], [37.4, 16, 1.2], [13, 16.4, .9], [43.4, 21, 1.2], [36.8, 12.6, .7], [21, 13.0, .7]]) Prop.rock(p, x, z, { s });
    for (const [x, z, k] of [[8, 26.4, 'bush1'], [16.6, 28, 'berry'], [17.2, 27.6, 'bush2'], [30, 27.4, 'bush1'], [24.4, 17.4, 'bush1'], [32.6, 17.4, 'berry'], [30.9, 18.4, 'bush2'], [12.4, 12.6, 'bush1'], [21, 8.6, 'berry'], [22, 8.2, 'bush1'], [33, 6.6, 'bush2'], [18.8, 33.8, 'bush1'], [26.2, 34, 'berry'], [9.6, 18.4, 'bush2']]) Prop.bush(p, x, z, { kind: k });
    for (const [x, z, k, s] of [[16.6, 21.2, 'fern1', 1.1], [20.8, 21, 'fern1', 1], [22.6, 18.4, 'fern1', 1.1], [14.2, 18.9, 'fern2', 1.2], [21.6, 19.4, 'blue', 1.1], [15.2, 21.6, 'blue', 1], [24.8, 18.4, 'blue', 1], [13.6, 19.8, 'shroomb', 1], [23.3, 20, 'red', 1]]) k === 'shroomb' ? Prop.shrooms(p, x, z, { blue: 1 }) : Prop.plant(p, x, z, k, { s });
    for (const [x, z] of [[32.6, 30.6], [37, 31.2], [33, 33.8], [36.8, 33.6], [39, 20], [41.8, 16], [38.9, 28], [42, 30]]) Prop.plant(p, x, z, 'reed');
    for (const [x, z, l, s] of [[7.6, 15.6, 'gold', 1.2], [24, 8.4, 'gold', 1], [38.4, 18.4, 'green', 1.15], [28.6, 34, 'green', 1.15], [17.6, 25.6, 'pink', .9], [10.6, 6.6, 'green', 1.2], [32.4, 5.8, 'green', 1.1]]) Prop.tree(p, x, z, { leaf: l, s });
    woods(p, (x, z) => x < 6 || z < 3.4 || z > 36.4 || x > 42.6 && Math.abs(z - 25) > 2, { gap: 1.75, kinds: ['green', 'lush', 'pine', 'green', 'gold'] }); scatter(p, 1500, GREENS);
    p.wallRect(0, 0, 4.5, 40, 0); p.wallRect(43.6, 0, 3, 40, 0); p.wallRect(0, 38.6, 46, 2, 0); p.wallRect(0, 0, 26.6, 2.2, 0); p.wallRect(30.6, 0, 16, 2.2, 0);
  },
});
area({
  id: 'thistledown', name: 'Thistledown Way', w: 38, h: 66, seed: 23, mood: 'gold', moodTo: 'dusk', roll: .6, flow: [.05, .012],
  paint(p) {
    p.hill(1, (x, z) => z < 31 && z > 0 || (x > 30 && z < 40) || Math.hypot((x - 5) / 4.4, (z - 36) / 4.5) < 1); p.hill(2, (x, z) => z < 16.6 || (Math.hypot((x - 31) / 5, (z - 21) / 4) < 1));
    p.path(0, [[18.6, 68], [18.6, 60], [14, 54], [12.2, 47.6], [13, 42], [19, 38.4], [24.6, 35.6], [25.4, 30]], 1.9); p.path(0, [[25.4, 30], [24.4, 26.4], [18.4, 24.4], [12.6, 21.6], [12.2, 17]], 1.8); p.path(1, [[12.2, 16.4], [14, 13.4], [18.6, 11.2]], 2); p.path(1, [[18.6, 10], [18.6, 4], [18.6, -2]], 2.4); p.blob(1, 18.6, 10.4, 5.6, 3.9);
    p.path(0, [[15, 54.6], [22, 55.4], [28.4, 53.4]], 1.2); p.path(0, [[19, 38.4], [11, 37]], 1); p.blob(0, 28.8, 53, 2.2, 1.6); p.path(0, [[18, 24.4], [26, 21.8]], 1);
    p.ramp(24, 29.4, 2.8, 2.6, 'n', 0, 1, true); p.ramp(10.8, 15.4, 2.8, 2.4, 'n', 1, 2, true);
    p.river([[-3, 48.6], [5, 46.8], [12.4, 45.4], [20, 46.8], [28, 44.6], [41, 45.4]], 2.5); p.water((x, z) => Math.hypot((x - 27) / 3.6, (z - 44) / 2.2) < 1); Prop.bridge(p, 12.4, 45.6, 2.1, 4.2, 'z');
    Prop.gate(p, 18.6, 3.6, { w: 3.6, c: '#7ac4ff', beam: 0 }); for (let i = 0; i < 9; i++) { const a = i / 9 * TAU + .35; if (Math.abs(Math.cos(a)) < .3 && Math.sin(a) > 0) continue; const x = 18.6 + Math.cos(a) * 6.3, z = 10.2 + Math.sin(a) * 4.7, h = 1.3 + hash(i, 5) * 1.2, y = p.y(x, z); box(p.m, 't_wall', x, y - .3, z, .8, h, .62, { off: i * .3, top: [1.4, 1.35, 1.4], c: [1.05, 1, 1.08] }); p.wallRect(x - .4, z - .32, .8, .64, 1); if (i % 3 === 0) Prop.candles(p, x + .7, z + .5, 3); }
    lantern(p, 14.2, p.y(14.2, 6.8), 6.8, { s: 2.2, c: '#ffb04a', r: 5 }); lantern(p, 23, p.y(23, 6.8), 6.8, { s: 2.2, c: '#ffb04a', r: 5 }); p.wallRound(14.2, 6.8, .5); p.wallRound(23, 6.8, .5);
    for (const [x, z, a, c] of [[16.4, 59.4, .8], [11, 52, .8], [14.6, 43.4, -.8], [22.8, 34.6, .8], [22.6, 28.6, 0], [15.4, 22.2, -.8, '#7ac4ff'], [14.6, 17.6, 0, '#7ac4ff']]) Prop.lamp(p, x, z, { arm: a, c });
    Prop.sign(p, 20.8, 61); Prop.bench(p, 26.6, 34.2, { turn: -.3 }); Prop.fence(p, [[21.6, 63], [27, 62], [31, 58]]); Prop.fence(p, [[8.8, 51], [6.4, 55]]);
    for (const [x, z, s] of [[8.6, 43.4, 1.3], [17, 48.8, 1], [22.8, 48.6, 1.5], [6.4, 24.6, 1.3], [28.6, 26.6, 1.1], [30, 30, 1.6], [20, 33.4, .9], [8.6, 19.4, 1.2], [21.4, 18.4, 1.1], [27, 12, 1.4], [10, 9.6, 1.3], [26.6, 38.6, 1.2], [10.6, 57.6, .9]]) Prop.rock(p, x, z, { s });
    for (const [x, z] of [[7, 21.4], [8.2, 22.4], [6.2, 27.6], [9.4, 26.8], [28.6, 19.6], [30.4, 22.2], [11, 12.6], [26, 9.6]]) Prop.shrooms(p, x, z, { blue: 1, s: 1.2 }); for (const [x, z] of [[30.4, 54.4], [27.4, 51.6], [6.6, 38]]) Prop.shrooms(p, x, z, { s: 1.1 });
    for (const [x, z] of [[9.6, 47.8], [15.8, 47.4], [19, 45], [23.6, 46.6], [30.6, 46.6], [25, 41.6], [6, 45.4], [31, 43.6]]) Prop.plant(p, x, z, 'reed', { s: 1.1 });
    greatTree(p, 30.2, 24.6 - 3.4, { s: .7, less: 1, seed: 21 }); for (const [x, z, l, s] of [[8.2, 58.6, 'gold', 1.2], [24, 58.4, 'pink', 1], [20.6, 51.6, 'green', 1.2], [7.6, 40, 'gold', 1.3], [17.2, 34.8, 'green', 1.1], [30.4, 36.4, 'gold', 1.2], [20.6, 28.2, 'dark', 1.2], [10.4, 28.2, 'dark', 1.3], [16, 19.6, 'dark', 1.1], [25.6, 14.4, 'dark', 1.2], [9.2, 13.8, 'dark', 1.1]]) Prop.tree(p, x, z, { leaf: l, s });
    for (const [x, z, w] of [[24, 53, 3.4], [8, 49.6, 0], [23, 39.4, 2.6], [18, 42.6, 3], [22.4, 23.6, 0]]) if (w) for (let i = 0; i < w * 16; i++) { const a = hash(i, x) * TAU, r = Math.sqrt(hash(i, z, 2)) * w, X = x + Math.cos(a) * r, Z = z + Math.sin(a) * r * .7; if (!p.isWater(X, Z) && p.painted(X, Z) < .3 && !p.solid(X, Z)) Prop.plant(p, X, Z, 'wheat', { s: 1.15 }); }
    woods(p, (x, z) => x < 5 || x > 33 || z > 63 || z < 2.6 || (z < 13 && (x < 9 || x > 28.6)), { gap: 1.8, kinds: ['green', 'lush', 'pine', 'dark', 'gold'], n: 11 }); scatter(p, 2300, [...GREENS, 'tuft2', 'wheat']);
    p.wallRect(0, 0, 3.8, 66, 0); p.wallRect(34.2, 0, 4, 66, 0); p.wallRect(0, 0, 16.4, 2.2, 0); p.wallRect(20.8, 0, 18, 2.2, 0); p.wallRect(0, 65.2, 16.6, 1, 0); p.wallRect(20.6, 65.2, 18, 1, 0);
  },
});
