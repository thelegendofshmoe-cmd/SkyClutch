// ---------- Lands ----------
const LANDS = [
  { name: 'Fernwater Vale', sky: ['#a9d3c4', '#fbe8b8'], sun: '#fff4cf', far: '#a9c39a', mid: '#7fa45c', near: '#5d8444', ground: '#8fae55', gdark: '#5f7f3a', bit: 'leaf', bits: '#d9e27a',
    lv: [2, 6], wild: [['sprigwing', 5], ['rillworm', 4], ['gustling', 3], ['pebblit', 4], ['flitling', 3], ['mosskit', 1], ['brinelet', 1]], need: 3, keeper: 'Marn', line: 'Slow down and listen. That is how you hear wings.', team: [['rillworm', 6], ['sprigwing', 7]] },
  { name: 'Cinder Steps', sky: ['#d9694a', '#ffd793'], sun: '#fff0b8', far: '#b96a58', mid: '#8e4844', near: '#6b3339', ground: '#a8604a', gdark: '#6d3636', bit: 'ember', bits: '#ffcf6a',
    lv: [7, 11], wild: [['wickling', 6], ['tinkit', 5], ['pebblit', 3], ['gustling', 2], ['fizzlet', 2], ['coalkin', 2]], need: 3, keeper: 'Odrin', line: 'Mind your sleeves. Everything here is a little on fire.', team: [['tinkit', 11], ['coalkin', 12]] },
  { name: 'Gullwrack Coast', sky: ['#7cc4c6', '#ffe9c4'], sun: '#fffbe0', far: '#8fb9b4', mid: '#4f9a9c', near: '#2f7480', ground: '#e3c78c', gdark: '#a98a55', bit: 'gull', bits: '#ffffff',
    lv: [12, 16], wild: [['hisslet', 5], ['rillworm', 4], ['flitling', 3], ['brinelet', 2], ['stinglet', 2], ['breezel', 2]], need: 3, keeper: 'Sela', line: 'The tide takes what you do not hold on to.', team: [['brinelet', 16], ['flitling', 16], ['stinglet', 17]] },
  { name: 'Hoarfrost Pass', sky: ['#8fb0dc', '#fbe3e4'], sun: '#ffffff', far: '#b9c9e6', mid: '#8ba5d0', near: '#6680b0', ground: '#eef3fa', gdark: '#a9bbdc', bit: 'snow', bits: '#ffffff',
    lv: [17, 22], wild: [['flurrel', 6], ['gloomlet', 4], ['shalet', 3], ['rimelet', 3], ['snipwing', 2], ['mosskit', 2]], need: 4, keeper: 'Yrsa', line: 'You came all this way uphill? Good. Then you are ready.', team: [['gloomlet', 21], ['snipwing', 21], ['rimelet', 23]] },
  { name: 'Stormcrown Peak', sky: ['#574a75', '#f2b778'], sun: '#ffe9b0', far: '#8a6a86', mid: '#5f4a6c', near: '#433552', ground: '#8d7470', gdark: '#52424f', bit: 'rain', bits: '#dfe6ff',
    lv: [23, 28], wild: [['fizzlet', 4], ['breezel', 4], ['murkit', 3], ['snipwing', 3], ['shalet', 2], ['stinglet', 2], ['coalkin', 2]], need: 4, keeper: 'Vane', line: 'Thunder is only the sky saying your name.', team: [['breezel', 28], ['murkit', 28], ['fizzlet', 30]] },
  { name: 'The Last Light', sky: ['#3a2757', '#f39a76'], sun: '#ffe2a8', far: '#7a4c7c', mid: '#523565', near: '#38244c', ground: '#6d4a72', gdark: '#3c2850', bit: 'star', bits: '#ffe9b0',
    lv: [29, 36], wild: ['coalkin', 'wickling', 'brinelet', 'rillworm', 'mosskit', 'sprigwing', 'fizzlet', 'gustling', 'rimelet', 'flurrel', 'pebblit', 'shalet', 'tinkit', 'snipwing', 'stinglet', 'hisslet', 'breezel', 'flitling', 'gloomlet', 'murkit'].map(id => [id, 2]), need: 4, keeper: '', line: 'Something old is awake, and it has noticed you.', team: [['duskmote', 36]] },
];

function ridge(g, w, h, y, amp, seed, col, jag, lw = 1.4) {
  const r = rng(seed), a = r() * 9, b = r() * 9, c = r() * 9, p = [[-8, h + 8]], top = [];
  for (let x = -8; x <= w + 8; x += jag ? 13 : 7) { const u = x / w; let v = Math.sin(u * 5 + a) * .5 + Math.sin(u * 11 + b) * .3 + Math.sin(u * 23 + c) * .14; if (jag) v += (r() - .5) * jag; top.push([x, y - v * amp]); }
  p.push(...top, [w + 8, h + 8]); poly(g, p); g.fillStyle = col; g.fill();
  g.beginPath(); top.forEach((q, i) => { const n = top[i + 1]; if (n && n[1] > q[1] + (jag ? 3 : .5)) for (let k = 0; k < 2; k++) { const x = lerp(q[0], n[0], k / 2), y1 = lerp(q[1], n[1], k / 2) + 3; g.moveTo(x, y1); g.lineTo(x + 5 + r() * 4, y1 + 9 + r() * 13); } }); ink(g, lw * .5, alpha(INK, .3));
  poly(g, top, false); ink(g, lw, alpha(INK, .75)); return top;
}
function cloud(g, x, y, s, col) { g.beginPath(); g.moveTo(x - 40 * s, y); g.bezierCurveTo(x - 46 * s, y - 16 * s, x - 22 * s, y - 20 * s, x - 18 * s, y - 14 * s); g.bezierCurveTo(x - 12 * s, y - 32 * s, x + 14 * s, y - 30 * s, x + 16 * s, y - 14 * s); g.bezierCurveTo(x + 30 * s, y - 20 * s, x + 46 * s, y - 10 * s, x + 42 * s, y); g.closePath(); g.fillStyle = col; g.fill(); ink(g, 1, alpha(INK, .38)); g.beginPath(); g.moveTo(x - 24 * s, y - 5 * s); g.lineTo(x + 8 * s, y - 5 * s); g.moveTo(x + 14 * s, y - 5 * s); g.lineTo(x + 26 * s, y - 5 * s); ink(g, .7, alpha(INK, .28)); }
function pine(g, x, y, s, col, snow) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y - 8 * s); ink(g, 3 * s, INK); for (let i = 0; i < 3; i++) { const yy = y - (6 + i * 11) * s, ww = (13 - i * 3) * s; g.beginPath(); g.moveTo(x - ww, yy); g.quadraticCurveTo(x - ww * .3, yy - 5 * s, x, yy - 18 * s); g.quadraticCurveTo(x + ww * .3, yy - 5 * s, x + ww, yy); g.quadraticCurveTo(x, yy + 3 * s, x - ww, yy); g.fillStyle = i === 2 && snow ? '#fff' : mix(col, snow ? '#ffffff' : '#fff2b0', i * .13); g.fill(); ink(g, 1.1); } }
function tree(g, x, y, s, col) { g.beginPath(); g.moveTo(x - 3 * s, y); g.quadraticCurveTo(x - s, y - 12 * s, x - 6 * s, y - 24 * s); g.lineTo(x + 6 * s, y - 24 * s); g.quadraticCurveTo(x + s, y - 12 * s, x + 4 * s, y); g.closePath(); g.fillStyle = '#7a5238'; g.fill(); ink(g, 1.2); for (const [dx, dy, r, c] of [[-13, -30, 13, 0], [12, -31, 14, 0], [0, -43, 17, .18]]) { g.beginPath(); for (let i = 0; i <= 9; i++) { const a = i / 9 * TAU, q = r * s * (1 + (i % 2 ? .1 : -.04)); g[i ? 'quadraticCurveTo' : 'moveTo'](...(i ? [x + dx * s + Math.cos(a - .35) * q * 1.16, y + dy * s + Math.sin(a - .35) * q * 1.16] : []), x + dx * s + Math.cos(a) * q, y + dy * s + Math.sin(a) * q); } g.closePath(); g.fillStyle = mix(col, '#fff2a0', c); g.fill(); ink(g, 1.2); } }
function rock(g, x, y, s, col) { poly(g, [[x - 16 * s, y], [x - 13 * s, y - 13 * s], [x - 3 * s, y - 21 * s], [x + 9 * s, y - 16 * s], [x + 16 * s, y]]); g.fillStyle = col; g.fill(); ink(g, 1.3); poly(g, [[x + 1 * s, y], [x - 3 * s, y - 21 * s], [x + 9 * s, y - 16 * s], [x + 16 * s, y]]); g.fillStyle = alpha(INK, .22); g.fill(); g.beginPath(); for (let i = 0; i < 4; i++) { g.moveTo(x + (3 + i * 3) * s, y - (14 - i * 2) * s); g.lineTo(x + (5 + i * 3) * s, y - 4 * s); } ink(g, .7, alpha(INK, .5)); }
function tuft(g, x, y, s, col) { g.beginPath(); for (let i = -2; i <= 2; i++) { g.moveTo(x + i * 1.6 * s, y); g.quadraticCurveTo(x + i * 2 * s, y - 5 * s, x + i * 3.6 * s, y - (9 - Math.abs(i) * 2) * s); } ink(g, 1.3, col); }

function paintLand(g, w, h, li, o = {}) {
  const L = LANDS[li], r = rng(40 + li * 13), hz = h * (o.hz || .4);
  let s = g.createLinearGradient(0, 0, 0, hz * 1.1); s.addColorStop(0, L.sky[0]); s.addColorStop(1, L.sky[1]); g.fillStyle = s; g.fillRect(0, 0, w, h);
  const sx = w * [.74, .3, .68, .28, .62, .5][li], sy = hz * [.42, .5, .5, .42, .62, .72][li], sr = w * [.075, .1, .08, .06, .09, .13][li];
  for (let i = 3; i > 0; i--) { g.beginPath(); g.arc(sx, sy, sr * (1 + i * .75), 0, TAU); g.fillStyle = alpha(L.sun, .13); g.fill(); }
  g.beginPath(); g.arc(sx, sy, sr, 0, TAU); g.fillStyle = L.sun; g.fill(); ink(g, 1.1, alpha(INK, .45));
  g.beginPath(); for (let i = 0; i < 28; i++) { const a = i / 28 * TAU, q = sr * (1.2 + (i % 2) * .16); g.moveTo(sx + Math.cos(a) * q, sy + Math.sin(a) * q); g.lineTo(sx + Math.cos(a) * (q + sr * .26), sy + Math.sin(a) * (q + sr * .26)); } ink(g, 1, alpha(INK, .25));
  if (li === 5) for (let i = 0; i < 46; i++) star(g, r() * w, r() * hz * .7, 1 + r() * 2.4, alpha('#fff0c8', .9), 0, r());
  const cc = li === 1 ? '#f0a27c' : li === 4 ? '#7d6a93' : li === 5 ? '#8f5b86' : '#fffaf0';
  for (let i = 0; i < 4; i++) cloud(g, w * (.1 + i * .29 + r() * .08), hz * (.2 + r() * .36), .55 + r() * .55, alpha(cc, .92));

  if (li === 2) { // sea and stacks
    g.fillStyle = L.mid; g.fillRect(0, hz * .86, w, h); g.fillStyle = L.far; g.fillRect(0, hz * .86, w, h * .035);
    g.beginPath(); for (let i = 0; i < 46; i++) { const x = r() * w, y = hz * .9 + r() * h * .24, q = 5 + r() * 12; g.moveTo(x, y); g.quadraticCurveTo(x + q / 2, y - 2.5, x + q, y); } ink(g, 1, alpha('#eafff6', .75));
    g.beginPath(); g.moveTo(0, hz * .86); g.lineTo(w, hz * .86); ink(g, 1.2, alpha(INK, .6));
    for (const [x, q, z] of [[.12, 1, 0], [.3, .62, 0], [.86, 1.25, 1]]) { const X = w * x, Y = hz * (.98 + z * .08), H = h * .19 * q, V = w * .085 * q; poly(g, [[X - V, Y], [X - V * .72, Y - H * .5], [X - V * .9, Y - H * .86], [X - V * .3, Y - H], [X + V * .5, Y - H * .93], [X + V * .62, Y - H * .4], [X + V, Y]]); g.fillStyle = '#c9a27c'; g.fill(); ink(g, 1.5); poly(g, [[X + V * .1, Y], [X + V * .06, Y - H * .97], [X + V * .5, Y - H * .93], [X + V * .62, Y - H * .4], [X + V, Y]]); g.fillStyle = alpha(INK, .25); g.fill(); g.beginPath(); for (let i = 1; i < 6; i++) { g.moveTo(X - V * .74, Y - H * i * .15); g.lineTo(X + V * .1, Y - H * i * .15 + 3); } ink(g, .8, alpha(INK, .4)); g.beginPath(); g.ellipse(X - V * .2, Y - H * .97, V * .74, H * .07, .04, 0, TAU); g.fillStyle = '#7aa04f'; g.fill(); ink(g, 1.2); }
  } else {
    ridge(g, w, h, hz * .82, h * .085, 7 + li, L.far, li === 0 ? 0 : 1.1);
    if (li === 1) { const X = w * .72, Y = hz * 1.04, V = w * .36, H = hz * .66; poly(g, [[X - V, Y], [X - V * .42, Y - H * .5], [X - V * .15, Y - H], [X + V * .13, Y - H * .97], [X + V * .4, Y - H * .5], [X + V, Y]]); g.fillStyle = '#7a3b40'; g.fill(); ink(g, 1.6); poly(g, [[X, Y], [X + V * .02, Y - H * .97], [X + V * .13, Y - H * .97], [X + V * .4, Y - H * .5], [X + V, Y]]); g.fillStyle = alpha(INK, .28); g.fill(); g.beginPath(); g.moveTo(X - V * .06, Y - H * .99); g.quadraticCurveTo(X - V * .1, Y - H * .6, X + V * .02, Y - H * .5); g.quadraticCurveTo(X - V * .16, Y - H * .3, X - V * .1, Y); ink(g, 8, INK); ink(g, 5.5, '#ffb347'); ink(g, 2, '#fff0a8'); for (let i = 0; i < 3; i++) cloud(g, X + 10 + i * 18, Y - H - 12 - i * 15, .6 + i * .2, '#b9717a'); }
    if (li === 3 || li === 4) for (const [x, q] of li === 3 ? [[.2, 1], [.56, .72], [.88, 1.12]] : [[.14, 1.05], [.86, .86]]) { const X = w * x, Y = hz * 1.06, V = w * .24 * q, H = hz * .66 * q; const p = [[X - V, Y], [X - V * .5, Y - H * .46], [X - V * .32, Y - H * .52], [X, Y - H], [X + V * .26, Y - H * .6], [X + V * .42, Y - H * .56], [X + V, Y]]; poly(g, p); g.fillStyle = li === 3 ? '#93a9d6' : '#5a4668'; g.fill(); ink(g, 1.6); poly(g, [[X, Y - H], [X + V * .26, Y - H * .6], [X + V * .42, Y - H * .56], [X + V, Y], [X + V * .1, Y], [X - V * .04, Y - H * .5]]); g.fillStyle = alpha(INK, .22); g.fill(); poly(g, [[X - V * .2, Y - H * .69], [X, Y - H], [X + V * .18, Y - H * .72], [X + V * .06, Y - H * .64], [X - V * .02, Y - H * .74], [X - V * .1, Y - H * .6]]); g.fillStyle = li === 3 ? '#fff' : '#ffd98a'; g.fill(); ink(g, 1.1); }
    if (li === 5) { const X = w * .5, Y = hz * 1.1, V = w * .24; for (const k of [-1, 1]) { poly(g, [[X + k * V, Y], [X + k * V * .96, Y - hz * .5], [X + k * V * .7, Y - hz * .52], [X + k * V * .7, Y]]); g.fillStyle = '#8c5f86'; g.fill(); ink(g, 1.6); g.beginPath(); for (let i = 1; i < 6; i++) { g.moveTo(X + k * V * .72, Y - hz * i * .09); g.lineTo(X + k * V * .97, Y - hz * i * .088); } ink(g, .9, alpha(INK, .5)); } g.beginPath(); g.arc(X, Y - hz * .5, V, Math.PI, TAU * .86); g.arc(X, Y - hz * .5, V * .72, TAU * .86, Math.PI, true); g.closePath(); g.fillStyle = '#a3708f'; g.fill(); ink(g, 1.6); }
    ridge(g, w, h, hz * .98, h * .05, 17 + li, L.mid, li === 0 || li === 3 ? 0 : .7);
    if (li === 0) { g.beginPath(); g.moveTo(w * .42, hz * .96); g.bezierCurveTo(w * .6, hz * 1.04, w * .2, hz * 1.12, w * .5, hz * 1.24); g.lineTo(w * .78, hz * 1.24); g.bezierCurveTo(w * .5, hz * 1.1, w * .72, hz * 1.04, w * .47, hz * .96); g.closePath(); g.fillStyle = '#9fd6d8'; g.fill(); ink(g, 1.2, alpha(INK, .7)); }
  }
  // tree line
  const ty = hz * 1.12; ridge(g, w, h, ty, h * .02, 27 + li, L.near, 0);
  if (li === 0) for (const [x, q] of [[.04, 1.15], [.17, .85], [.29, .6], [.93, 1.25], [.8, .8]]) tree(g, w * x, ty + 8, q * w / 390, mix('#6d9440', '#c0b848', r() * .5));
  if (li === 3) for (let i = 0; i < 9; i++) pine(g, w * (i / 8.2 + .02), ty + 6 + r() * 6, (.7 + r() * .6) * w / 390, '#54779c', true);
  if (li === 4 || li === 1) for (const x of [.05, .22, .82, .95]) rock(g, w * x, ty + 10, (1 + r() * .9) * w / 390, mix(L.near, L.ground, .4));
  if (li === 5) for (const [x, q] of [[.07, 1.3], [.92, 1.5]]) rock(g, w * x, ty + 10, q * w / 390, '#6d4a72');
  // ground
  const gy = hz * 1.2; s = g.createLinearGradient(0, gy, 0, h); s.addColorStop(0, mix(L.ground, '#fff0c0', .2)); s.addColorStop(1, mix(L.ground, L.gdark, .55)); ridge(g, w, h, gy, h * .012, 37 + li, s, 0, 1.6);
  g.beginPath(); for (let i = 0; i < 70; i++) { const x = r() * w, y = gy + 12 + r() * (h - gy), q = 6 + r() * 18; g.moveTo(x, y); g.lineTo(x + q, y + r() * 2); } ink(g, .9, alpha(INK, .2));
  if (li === 0) for (let i = 0; i < 26; i++) { const y = gy + 12 + r() * (h - gy); tuft(g, r() * w, y, .7 + (y - gy) / h * 1.6, mix(L.gdark, INK, .2)); }
  if (li === 1) for (let i = 0; i < 5; i++) { const x = r() * w, y = gy + 30 + r() * (h - gy - 40); g.beginPath(); g.moveTo(x, y); g.lineTo(x + 14, y + 6); g.lineTo(x + 24, y + 2); g.lineTo(x + 42, y + 9); ink(g, 4, INK); ink(g, 2.2, '#ffad42'); }
  if (li === 2) for (let i = 0; i < 9; i++) { const x = r() * w, y = gy + 20 + r() * (h - gy); star(g, x, y, 3 + r() * 3, '#f08a6a', 1, r() * 3); }
  if (li === 3) for (let i = 0; i < 12; i++) { const x = r() * w, y = gy + 14 + r() * (h - gy); g.beginPath(); g.ellipse(x, y, 16 + r() * 22, 3.5, 0, 0, TAU); g.fillStyle = alpha('#9fb4dc', .5); g.fill(); }
  if (li === 5) for (let i = 0; i < 16; i++) { const y = gy + 14 + r() * (h - gy); tuft(g, r() * w, y, .7 + (y - gy) / h * 1.4, '#e8a98a'); }
}
// Small moving bits in the air, on top of a cached painting
function drift(g, w, h, li, t) {
  const L = LANDS[li], n = calm() ? 0 : { rain: 26, snow: 22, gull: 3 }[L.bit] || 11;
  for (let i = 0; i < n; i++) {
    const r = rng(i * 31 + 5), a = r(), b = r(), c = r();
    if (L.bit === 'leaf') { const x = (a * w + t * (12 + b * 14)) % (w + 20) - 10, y = (b * h * .7 + Math.sin(t + c * 9) * 14 + t * 7) % (h * .75); shard(g, x, y, t * (1 + c) + c * 6, 8, 2.6, L.bits, .8, 'leaf'); }
    else if (L.bit === 'ember') { const y = h * .8 - (b * h + t * (16 + a * 20)) % (h * .8), x = a * w + Math.sin(t * 1.4 + c * 9) * 12; g.beginPath(); g.arc(x, y, 1.2 + c * 1.6, 0, TAU); g.fillStyle = alpha(L.bits, clamp(y / (h * .3), 0, 1)); g.fill(); }
    else if (L.bit === 'gull') { const x = (a * w + t * (14 + b * 9)) % (w + 50) - 25, y = h * (.07 + b * .16) + Math.sin(t * .8 + c * 5) * 7, f = Math.sin(t * 5 + c * 9) * 4; g.beginPath(); g.moveTo(x - 11, y - 3 - f); g.quadraticCurveTo(x - 4, y - 5, x, y); g.quadraticCurveTo(x + 4, y - 5, x + 11, y - 3 - f); ink(g, 3); ink(g, 1.4, '#fff'); }
    else if (L.bit === 'snow') { const y = (b * h + t * (18 + a * 22)) % (h * .85), x = (a * w + Math.sin(t + c * 9) * 14 + w) % w; g.beginPath(); g.arc(x, y, 1.2 + c * 2, 0, TAU); g.fillStyle = alpha('#ffffff', .92); g.fill(); }
    else if (L.bit === 'rain') { const y = (b * h + t * (260 + a * 120)) % (h * .85), x = (a * (w + 60) - y * .18 + w) % w; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 3, y + 15); ink(g, 1, alpha(L.bits, .5)); }
    else { const p = .5 + .5 * Math.sin(t * 2 + c * 9); star(g, a * w, h * .05 + b * h * .5 + Math.sin(t * .5 + c * 8) * 8, 1.5 + p * 3.2, alpha(L.bits, .35 + p * .6), 0, t * .4, 4, .3); }
  }
  if (L.bit === 'rain' && !calm()) { const q = t % 7; if (q < .5) { const x = w * (.3 + .4 * rng(Math.floor(t / 7))()); g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 14, h * .1); g.lineTo(x - 2, h * .13); g.lineTo(x + 18, h * .26); ink(g, 6, alpha(INK, .6 - q)); ink(g, 3.4, alpha('#fff3b0', 1 - q * 2)); } }
}

// ---------- Paper, panels, words ----------
const PAPER = '#f5e8c9', PAPER2 = '#e6d1a3', RED = '#b8432e', HEAD = '"Grenze Gotisch", "Palatino Linotype", Georgia, serif', BODY = '"Alegreya Sans", "Trebuchet MS", system-ui, sans-serif';
let G, W = 390, H = 780, hits = [], press = null, clock = 0;
function rr(x, y, w, h, r) { r = Math.min(r, w / 2, h / 2); G.beginPath(); G.moveTo(x + r, y); G.arcTo(x + w, y, x + w, y + h, r); G.arcTo(x + w, y + h, x, y + h, r); G.arcTo(x, y + h, x, y, r); G.arcTo(x, y, x + w, y, r); G.closePath(); }
function text(s, x, y, size = 16, o = {}) {
  G.font = `${o.w || (o.head ? 700 : 700)} ${size}px ${o.head ? HEAD : BODY}`; G.textAlign = o.a || 'left'; G.textBaseline = 'alphabetic';
  if (o.max) { let m = G.measureText(s).width; if (m > o.max) { size *= o.max / m; G.font = `${o.w || 700} ${size}px ${o.head ? HEAD : BODY}`; } }
  if (o.line) { G.lineJoin = 'round'; G.strokeStyle = o.line; G.lineWidth = o.lw || 5; G.strokeText(s, x, y); }
  G.fillStyle = o.c || INK; G.fillText(s, x, y); return G.measureText(s).width;
}
function wrap(s, w, size, weight = 500) { G.font = `${weight} ${size}px ${BODY}`; const out = []; let l = ''; for (const q of s.split(' ')) { const n = l ? l + ' ' + q : q; if (G.measureText(n).width > w && l) { out.push(l); l = q; } else l = n; } if (l) out.push(l); return out; }
function para(s, x, y, w, size = 16, o = {}) { const ls = wrap(s, w, size, o.w || 500); ls.forEach((l, i) => text(l, x, y + i * size * 1.28, size, { w: 500, ...o })); return ls.length * size * 1.28; }
function panel(x, y, w, h, o = {}) {
  rr(x + 1, y + 4, w, h, o.r ?? 14); G.fillStyle = alpha(INK, .45); G.fill();
  rr(x, y, w, h, o.r ?? 14); const s = G.createLinearGradient(0, y, 0, y + h); s.addColorStop(0, o.c || PAPER); s.addColorStop(1, o.c2 || o.c || PAPER2); G.fillStyle = s; G.fill(); ink(G, 2.2);
  if (!o.plain) { rr(x + 4.5, y + 4.5, w - 9, h - 9, (o.r ?? 14) - 4); ink(G, .8, alpha(INK, .28)); }
}
function hit(id, x, y, w, h, fn) { hits.push({ id, x, y, w, h, fn }); return press && press.id === id && !press.drag; }
function btn(id, label, x, y, w, h, fn, o = {}) {
  const off = o.off, dn = !off && hit(id, x, y - 2, w, h + 6, fn) ? 3 : 0, col = off ? '#cdbb95' : o.c || RED, ic = off ? alpha(INK, .5) : o.ic || '#fff6df';
  rr(x, y + 4, w, h, o.r ?? 13); G.fillStyle = off ? '#a8966f' : mix(col, INK, .55); G.fill(); ink(G, 2);
  rr(x, y + dn, w, h, o.r ?? 13); const s = G.createLinearGradient(0, y, 0, y + h); s.addColorStop(0, off ? col : mix(col, '#fff0c0', .2)); s.addColorStop(1, col); G.fillStyle = s; G.fill(); ink(G, 2);
  if (o.pulse && !calm()) { rr(x - 3, y - 3 + dn, w + 6, h + 6, (o.r ?? 13) + 3); ink(G, 2.4, alpha('#ffe9a0', .45 + .45 * Math.sin(clock * 5))); }
  const m = o.icon ? 28 : 0, sz = o.size || 19;
  if (o.icon) { G.save(); G.translate(x + (o.sub !== undefined || o.left ? 22 : w / 2 - (measure(label, sz) / 2) - 6), y + dn + h / 2); o.icon(ic, off); G.restore(); }
  if (o.sub !== undefined || o.left) { text(label, x + 14 + m, y + dn + (o.sub ? h / 2 - 1 : h / 2 + sz * .33), sz, { c: ic, w: 800, max: w - 22 - m }); if (o.sub) text(o.sub, x + 14 + m, y + dn + h / 2 + 15, 13.5, { c: off ? ic : alpha(ic, .92), w: 500, max: w - 22 - m }); }
  else text(label, x + w / 2 + (o.icon ? 14 : 0), y + dn + h / 2 + sz * .33, sz, { a: 'center', c: ic, w: 800, max: w - 16 - m });
}
function measure(s, size, w = 800) { G.font = `${w} ${size}px ${BODY}`; return G.measureText(s).width; }
function bar(x, y, w, h, v, col, o = {}) {
  rr(x, y, w, h, h / 2); G.fillStyle = o.bg || '#4a3038'; G.fill(); G.save(); rr(x, y, w, h, h / 2); G.clip();
  if (o.ghost > v) { G.fillStyle = '#fff2c8'; G.fillRect(x, y, w * clamp(o.ghost, 0, 1), h); }
  G.fillStyle = col; G.fillRect(x, y, w * clamp(v, 0, 1), h); G.fillStyle = 'rgba(255,255,255,.28)'; G.fillRect(x, y, w * clamp(v, 0, 1), h * .36); G.restore(); rr(x, y, w, h, h / 2); ink(G, 1.8);
}
// Element badges: a coloured seal with its own shape
function seal(g, e, x, y, r) {
  g.beginPath(); g.arc(x, y, r, 0, TAU); g.fillStyle = EL[e].col; g.fill(); ink(g, Math.max(1.2, r * .14)); const c = EL[e].lite, l = r * .1;
  if (e === 'ember') { shard(g, x, y + r * .62, -Math.PI / 2, r * 1.3, r * .42, c, l, 'flame'); }
  if (e === 'tide') { g.beginPath(); g.moveTo(x, y - r * .72); g.bezierCurveTo(x + r * .3, y - r * .2, x + r * .55, y, x + r * .5, y + r * .24); g.arc(x, y + r * .2, r * .5, .08, Math.PI - .08); g.bezierCurveTo(x - r * .55, y, x - r * .3, y - r * .2, x, y - r * .72); g.fillStyle = c; g.fill(); ink(g, l); }
  if (e === 'grove') shard(g, x - r * .45, y + r * .5, -.85, r * 1.35, r * .36, c, l, 'leaf');
  if (e === 'storm') shard(g, x + r * .2, y - r * .72, 1.85, r * 1.45, r * .3, c, l, 'bolt');
  if (e === 'frost') { g.beginPath(); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3, dx = Math.cos(a), dy = Math.sin(a); g.moveTo(x, y); g.lineTo(x + dx * r * .7, y + dy * r * .7); for (const s of [.6, -.6]) { g.moveTo(x + dx * r * .42, y + dy * r * .42); g.lineTo(x + dx * r * .42 + Math.cos(a + s) * r * .24, y + dy * r * .42 + Math.sin(a + s) * r * .24); } } ink(g, r * .15, c); }
  if (e === 'star') star(g, x, y, r * .7, c, l, -Math.PI / 2);
  if (e === 'stone') { poly(g, [[x - r * .72, y + r * .42], [x - r * .2, y - r * .5], [x + r * .08, y - r * .08], [x + r * .3, y - r * .34], [x + r * .72, y + r * .42]]); g.fillStyle = c; g.fill(); ink(g, l); }
  if (e === 'iron') { g.save(); g.translate(x, y); g.rotate(-.8); poly(g, [[-r * .3, -r * .15], [r * .5, -r * .15], [r * .78, 0], [r * .5, r * .15], [-r * .3, r * .15]]); g.fillStyle = c; g.fill(); ink(g, l); g.beginPath(); g.moveTo(-r * .32, -r * .36); g.lineTo(-r * .32, r * .36); g.moveTo(-r * .32, 0); g.lineTo(-r * .72, 0); ink(g, r * .2, c); g.restore(); }
  if (e === 'venom') { shard(g, x - r * .34, y - r * .5, 1.45, r * 1.1, r * .17, c, l, 'spike'); shard(g, x + r * .34, y - r * .5, 1.7, r * 1.1, r * .17, c, l, 'spike'); g.beginPath(); g.moveTo(x - r * .6, y - r * .46); g.quadraticCurveTo(x, y - r * .72, x + r * .6, y - r * .46); ink(g, r * .17, c); }
  if (e === 'gale') { g.beginPath(); for (const [dy, w] of [[-.3, .62], [.04, .74], [.38, .46]]) { g.moveTo(x - r * .66, y + r * dy); g.lineTo(x + r * (w - .3), y + r * dy); g.arc(x + r * (w - .3), y + r * (dy - .15), r * .15, Math.PI / 2, -Math.PI * .7, true); } ink(g, r * .15, c); }
  if (e === 'shade') { g.beginPath(); g.arc(x - r * .05, y, r * .62, .9, 5.4); g.arc(x + r * .2, y - r * .05, r * .5, 5.1, 1.2, true); g.closePath(); g.fillStyle = c; g.fill(); ink(g, l); }
}
function seals(els, x, y, r) { els.forEach((e, i) => seal(G, e, x + i * r * 2.15, y, r)); }
function cake(g, x, y, r) { g.beginPath(); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 + Math.PI / 6; g[i ? 'lineTo' : 'moveTo'](x + Math.cos(a) * r, y + Math.sin(a) * r); } g.closePath(); g.fillStyle = '#e9a63a'; g.fill(); ink(g, r * .16); g.beginPath(); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 + Math.PI / 6; g[i ? 'lineTo' : 'moveTo'](x + Math.cos(a) * r * .52, y + Math.sin(a) * r * .52); } g.closePath(); g.fillStyle = '#ffd985'; g.fill(); ink(g, r * .1); }
function heart(g, x, y, r, fill, lw = 1.6) { g.beginPath(); g.moveTo(x, y + r * .85); g.bezierCurveTo(x - r * 1.5, y - r * .1, x - r * .8, y - r * 1.1, x, y - r * .35); g.bezierCurveTo(x + r * .8, y - r * 1.1, x + r * 1.5, y - r * .1, x, y + r * .85); g.closePath(); g.fillStyle = fill; g.fill(); ink(g, lw); }
const ICON = {
  claw: c => { for (let i = -1; i <= 1; i++) { G.beginPath(); G.moveTo(i * 5 + 3, -9); G.quadraticCurveTo(i * 5 + 1, 0, i * 5 - 4, 9); ink(G, 3, c); } },
  guard: c => { G.beginPath(); G.moveTo(0, -10); G.lineTo(9, -6); G.quadraticCurveTo(9, 5, 0, 11); G.quadraticCurveTo(-9, 5, -9, -6); G.closePath(); ink(G, 2.6, c); G.beginPath(); G.moveTo(0, -5); G.lineTo(0, 5); ink(G, 2.2, c); },
  swap: c => { G.beginPath(); G.moveTo(-8, -4); G.lineTo(7, -4); G.lineTo(3, -8); G.moveTo(8, 4); G.lineTo(-7, 4); G.lineTo(-3, 8); ink(G, 2.6, c); },
  run: c => { G.beginPath(); G.moveTo(-8, 0); G.lineTo(7, 0); G.moveTo(2, -6); G.lineTo(8, 0); G.lineTo(2, 6); ink(G, 2.6, c); },
  map: c => { poly(G, [[-9, -7], [-3, -9], [3, -7], [9, -9], [9, 7], [3, 9], [-3, 7], [-9, 9]]); ink(G, 2, c); G.beginPath(); G.moveTo(-3, -9); G.lineTo(-3, 7); G.moveTo(3, -7); G.lineTo(3, 9); ink(G, 1.6, c); },
  roost: c => { G.beginPath(); G.ellipse(0, -2, 6, 8, 0, 0, TAU); ink(G, 2, c); G.beginPath(); G.moveTo(-10, 4); G.quadraticCurveTo(0, 14, 10, 4); ink(G, 2.4, c); },
  book: c => { G.beginPath(); G.moveTo(0, -6); G.quadraticCurveTo(-5, -10, -10, -7); G.lineTo(-10, 7); G.quadraticCurveTo(-5, 4, 0, 8); G.quadraticCurveTo(5, 4, 10, 7); G.lineTo(10, -7); G.quadraticCurveTo(5, -10, 0, -6); G.lineTo(0, 8); ink(G, 2, c); },
  gear: c => { G.beginPath(); for (let i = 0; i < 16; i++) { const a = i / 16 * TAU, r = i % 4 < 2 ? 10 : 7.2; G[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r, Math.sin(a) * r); } G.closePath(); ink(G, 2, c); G.beginPath(); G.arc(0, 0, 3, 0, TAU); ink(G, 2, c); },
};

// ---------- Cached pictures ----------
const cache = new Map();
function pic(key, w, h, paint) { // a painted-once picture at screen resolution
  let c = cache.get(key); if (c && c.res === RES) { cache.delete(key); cache.set(key, c); return c; }
  c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w * RES)); c.height = Math.max(1, Math.round(h * RES)); c.res = RES; c.lw = w; c.lh = h;
  const g = c.getContext('2d'); g.scale(RES, RES); paint(g, w, h); cache.set(key, c); if (key.startsWith('land')) [...cache.keys()].filter(k => k.startsWith('land')).slice(0, -3).forEach(k => cache.delete(k)); if (cache.size > 160) cache.delete(cache.keys().next().value); return c;
}
let RES = 2;
const Z = [1.62, 1.14, .86, .88]; // battle size of each form
function land(li, w, h, hz) { G.drawImage(pic(`land${li}:${w | 0}x${h | 0}:${hz || ''}`, w, h, g => paintLand(g, w, h, li, { hz })), 0, 0, w, h); }
const boxes = {}; // where a dragon's drawing begins and ends, measured once from its pixels, so no wing or tail is ever cut off
function box(sp, st) {
  const key = sp.id + st; if (boxes[key]) return boxes[key]; const c = document.createElement('canvas'), n = 120, z = .2; c.width = c.height = n; const g = c.getContext('2d', { willReadFrequently: true }); g.translate(70, 104); g.scale(z, z); drawDragon(g, sp, st, { t: 1.2, lw: 5 });
  let px = null; try { px = g.getImageData(0, 0, n, n).data; } catch {} let x0 = n, x1 = 0, y0 = n, y1 = 0; if (px && px.length) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (px[(y * n + x) * 4 + 3] > 40) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  if (x1 <= x0) { const w = [122, 208, 330, 345][st]; return boxes[key] = { x: 0, y: 0, w, h: w }; } return boxes[key] = { x: ((x0 + x1 + 1) / 2 - 70) / z, y: (y1 + 1 - 104) / z, w: (x1 - x0 + 1) / z, h: (y1 - y0 + 1) / z };
}
const fits = (sp, st) => { const b = box(sp, st); return Math.max(b.w, b.h) * 1.06; }; // how many drawing units fit across a thumbnail
function thumb(sp, st, size, o = {}) { // whole dragon in a square; o.dark for an unknown shape, o.white for the evolving glow
  return pic(`t:${sp.id}:${st}:${size}:${o.gild ? 1 : 0}${o.dark || ''}${o.white ? 'w' : ''}`, size, size, g => {
    const b = box(sp, st), z = size / fits(sp, st); g.save(); g.translate(size / 2 - b.x * z, size * .96 - b.y * z); g.scale(z, z); drawDragon(g, sp, st, { t: 1.2, gild: o.gild, lw: 1.5 / z * (size > 100 ? 1 : .62) }); g.restore();
    if (o.dark || o.white) { g.globalCompositeOperation = 'source-atop'; g.fillStyle = o.white ? '#fff8e0' : o.dark; g.fillRect(0, 0, size, size); g.globalCompositeOperation = 'source-over'; }
  });
}
function putThumb(sp, st, x, y, size, o = {}) { G.drawImage(thumb(sp, st, o.res || size, o), x, y, size, size); }
function putDragon(sp, st, x, y, z, flip, o = {}) { G.save(); G.translate(x, y); if (!o.noshade) { G.beginPath(); G.ellipse(0, 2, [44, 62, 100, 104][st] * z, [7, 10, 15, 15][st] * z, 0, 0, TAU); G.fillStyle = alpha(INK, .3); G.fill(); } if (sp.plan === 'wyv' && st > 1) z *= .92; G.scale(flip ? -z : z, z * (o.squash || 1)); if (o.rot) G.rotate(o.rot); drawDragon(G, sp, st, { t: clock + (o.ph || 0), ...o }); G.restore(); }
function starsRow(n, x, y, r = 6) { for (let i = 0; i < 5; i++) star(G, x + i * r * 2.3, y, r, i < n ? '#f2b632' : '#d9c79c', 1.1, -Math.PI / 2); }
