// ---------- Drawing helpers ----------
const INK = '#2b1a22';
const TAU = Math.PI * 2;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const ease = t => 1 - Math.pow(1 - clamp(t, 0, 1), 3);
const inOut = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
function rgb(h) { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; }
function hex(r, g, b) { return '#' + [r, g, b].map(v => clamp(Math.round(v), 0, 255).toString(16).padStart(2, '0')).join(''); }
function mix(a, b, t) { const x = rgb(a), y = rgb(b); return hex(lerp(x[0], y[0], t), lerp(x[1], y[1], t), lerp(x[2], y[2], t)); }
function alpha(h, a) { const c = rgb(h); return `rgba(${c[0]},${c[1]},${c[2]},${a})`; }
function spin(h, deg) { // turn a colour round the wheel, for gilded dragons
  let [r, g, b] = rgb(h).map(v => v / 255); const M = Math.max(r, g, b), m = Math.min(r, g, b), d = M - m, l = (M + m) / 2;
  let H = 0; if (d) H = M === r ? ((g - b) / d) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4;
  const S = d ? d / (1 - Math.abs(2 * l - 1)) : 0; H = ((H * 60 + deg) % 360 + 360) % 360;
  const C = (1 - Math.abs(2 * l - 1)) * S, X = C * (1 - Math.abs((H / 60) % 2 - 1)), o = l - C / 2;
  const q = [[C, X, 0], [X, C, 0], [0, C, X], [0, X, C], [X, 0, C], [C, 0, X]][Math.floor(H / 60) % 6];
  return hex((q[0] + o) * 255, (q[1] + o) * 255, (q[2] + o) * 255);
}
function rng(seed) { let s = seed >>> 0 || 1; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// A tapered tube through [x, y, halfWidth] points. Bodies, tails, legs and horns are all made of these.
function tube(p, steps = 7, thin = .01) {
  const c = [];
  for (let i = 0; i < p.length - 1; i++) {
    const a = p[Math.max(0, i - 1)], b = p[i], d = p[i + 1], e = p[Math.min(p.length - 1, i + 2)];
    for (let s = 0; s < steps; s++) {
      const t = s / steps, t2 = t * t, t3 = t2 * t;
      const f = k => .5 * (2 * b[k] + (d[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * d[k] - e[k]) * t2 + (3 * b[k] - a[k] - 3 * d[k] + e[k]) * t3);
      c.push([f(0), f(1), Math.max(thin, f(2))]);
    }
  }
  c.push(p[p.length - 1].slice());
  const L = [], R = [], N = [];
  c.forEach((q, i) => {
    const a = c[Math.max(0, i - 1)], b = c[Math.min(c.length - 1, i + 1)];
    let dx = b[0] - a[0], dy = b[1] - a[1]; const m = Math.hypot(dx, dy) || 1; dx /= m; dy /= m;
    N.push([dy, -dx]); L.push([q[0] + dy * q[2], q[1] - dx * q[2]]); R.push([q[0] - dy * q[2], q[1] + dx * q[2]]);
  });
  return { c, L, R, N };
}
function poly(g, pts, close = true) { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); if (close) g.closePath(); }
function tubePath(g, t) { poly(g, t.L.concat(t.R.slice().reverse())); }
function ink(g, w, col = INK) { g.strokeStyle = col; g.lineWidth = w; g.lineJoin = g.lineCap = 'round'; g.stroke(); }

// ---------- Dragon skeletons: tail tip to neck, for each body plan and stage ----------
// hip and neck are the spine points where the tail ends and where the neck begins. Attacks bend the spine around them.
const RIG = {
  quad: [
    { s: [[-54, -26, 2], [-44, -13, 5], [-27, -17, 11], [-9, -23, 17], [8, -25, 17], [18, -38, 12], [21, -48, 11]], h: [24, -57, 22], hip: 3, neck: 4, legs: [[-13, 13], [12, 12]], wing: [2, -36, 24], H: 92 },
    { s: [[-98, -44, 1.5], [-80, -20, 4], [-54, -25, 8], [-30, -45, 15], [-4, -50, 18], [20, -54, 19], [38, -74, 12], [46, -94, 9.5]], h: [50, -106, 25], hip: 3, neck: 5, legs: [[-30, 30], [22, 30]], wing: [8, -66, 62], H: 150 },
    { s: [[-140, -78, 2], [-124, -34, 5], [-88, -24, 10], [-48, -54, 21], [-8, -66, 26], [30, -70, 29], [58, -98, 19], [66, -128, 13.5], [73, -148, 12]], h: [80, -163, 38], hip: 3, neck: 5, legs: [[-48, 42], [34, 44]], wing: [12, -92, 108], H: 222 }],
  wyv: [
    { s: [[-50, -20, 1.5], [-38, -8, 4], [-18, -14, 10], [0, -25, 15.5], [9, -39, 12], [13, -49, 10]], h: [17, -58, 21], hip: 3, neck: 3, legs: [[0, 13]], wing: [4, -34, 32], H: 92 },
    { s: [[-94, -54, 1.5], [-76, -26, 4], [-46, -30, 8], [-14, -51, 15], [12, -68, 16], [30, -88, 10], [38, -108, 8]], h: [44, -119, 23], hip: 3, neck: 4, legs: [[-8, 32]], wing: [12, -78, 84], H: 160 },
    { s: [[-134, -96, 1.5], [-112, -48, 5], [-66, -42, 10], [-22, -68, 21], [18, -90, 24], [44, -116, 15], [54, -146, 10.5], [63, -167, 10]], h: [71, -181, 34], hip: 3, neck: 4, legs: [[-14, 50]], wing: [18, -108, 138], H: 240 }],
  serp: [
    { s: [[-52, -22, 1.5], [-42, -9, 4], [-22, -9, 8], [0, -11, 12], [12, -22, 12.5], [8, -38, 11], [12, -50, 10]], h: [17, -58, 21], hip: 3, neck: 4, legs: [], wing: [4, -36, 22], H: 92 },
    { s: [[-86, -52, 1.5], [-84, -22, 4], [-56, -9, 7], [-20, -12, 11], [16, -16, 14], [32, -38, 14], [18, -64, 12.5], [15, -88, 10], [28, -106, 9]], h: [34, -117, 24], hip: 3, neck: 5, legs: [], wing: [14, -76, 50], H: 156 },
    { s: [[-118, -102, 2], [-132, -58, 5], [-102, -18, 10], [-46, -17, 16], [12, -22, 20], [54, -46, 21], [50, -86, 19], [24, -116, 15.5], [22, -148, 12.5], [42, -172, 11.5]], h: [52, -184, 35], hip: 3, neck: 6, legs: [], wing: [26, -118, 88], H: 236 }],
  // low and heavy, with the head held out in front
  low: [
    { s: [[-52, -34, 2], [-50, -19, 5], [-32, -16, 11], [-10, -20, 17], [12, -22, 16], [25, -30, 11.5]], h: [33, -38, 21], hip: 3, neck: 4, legs: [[-14, 10], [14, 10]], wing: [4, -32, 22], H: 74 },
    { s: [[-86, -76, 2], [-98, -44, 5], [-72, -24, 10], [-34, -36, 18], [0, -41, 22], [30, -42, 18], [52, -56, 13]], h: [62, -64, 26], hip: 3, neck: 5, legs: [[-36, 20], [26, 20]], wing: [4, -56, 56], H: 112 },
    { s: [[-118, -146, 2.5], [-152, -104, 6], [-136, -54, 11], [-92, -36, 18], [-42, -56, 28], [10, -62, 32], [50, -66, 25], [76, -86, 18]], h: [92, -98, 38], hip: 3, neck: 6, legs: [[-58, 28], [38, 30]], wing: [8, -84, 92], H: 172 }],
  // a long ribbon of a dragon that never quite touches the ground
  sky: [
    { s: [[-58, -30, 1.5], [-46, -42, 3.5], [-30, -36, 7], [-12, -26, 10.5], [6, -30, 11.5], [16, -42, 10]], h: [23, -50, 20], hip: 2, neck: 4, legs: [[-12, 9], [8, 9]], air: 13, wing: [2, -36, 22], H: 86 },
    { s: [[-106, -52, 1.5], [-90, -74, 3.5], [-66, -70, 6], [-44, -46, 9], [-18, -38, 12], [10, -52, 12.5], [22, -78, 10.5], [32, -98, 9]], h: [39, -109, 23], hip: 3, neck: 5, legs: [[-34, 15], [10, 16]], air: 20, wing: [6, -62, 48], H: 152 },
    { s: [[-150, -70, 2], [-138, -112, 4.5], [-104, -128, 7.5], [-78, -94, 11], [-52, -58, 14.5], [-10, -50, 18], [28, -72, 18.5], [34, -112, 15], [38, -144, 12.5], [54, -166, 11.5]], h: [64, -178, 34], hip: 4, neck: 6, legs: [[-46, 24], [20, 25]], air: 28, wing: [14, -88, 84], H: 232 }],
};

// ---------- Wings: every type has its own kind ----------
function wingEdge(g, W, a, b, type, i, t) { // the trailing edge between two finger tips
  const out = (p, d) => { const x = p[0] - W[0], y = p[1] - W[1], m = Math.hypot(x, y) || 1; return [p[0] + x / m * d, p[1] + y / m * d]; }, at = u => [lerp(a[0], b[0], u), lerp(a[1], b[1], u)];
  if (type === 'flame') { for (let s = 0; s < 2; s++) { const m = out(at((s + .55) / 2), .24 + .07 * Math.sin(t * 7 + i * 2.1 + s * 1.7)), e = s ? b : out(at(.5), -.1), c = out(at((s + .1) / 2), .06); g.quadraticCurveTo(c[0], c[1], m[0], m[1]); const c2 = out(at((s + .72) / 2), -.03); g.quadraticCurveTo(c2[0], c2[1], e[0], e[1]); } }
  else if (type === 'bolt') { [[.16, .03], [.3, -.16], [.46, .13], [.58, -.15], [.8, .06]].forEach(([u, d]) => g.lineTo(...out(at(u), d))); g.lineTo(...b); }
  else if (type === 'ice') { [[.28, -.05], [.5, .12], [.7, -.06]].forEach(([u, d]) => g.lineTo(...out(at(u), d))); g.lineTo(...b); }
  else if (type === 'smoke') { for (let s = 0; s < 2; s++) { const w = Math.sin(t * 2.4 + i * 1.3 + s * 2) * .07, m = out(at((s + .6) / 2), .3 + w), c = out(at((s + .05) / 2), .2), e = s ? b : out(at(.5), -.26); g.bezierCurveTo(c[0] - .06, c[1] + .04, m[0] + .1, m[1] - .06, m[0] + w, m[1]); const c2 = out(at((s + .7) / 2), .02); g.quadraticCurveTo(c2[0], c2[1], e[0], e[1]); } }
  else { const pull = type === 'fin' ? -.06 : type === 'moth' ? -.16 : type === 'astral' ? .16 : .3, mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2; g.quadraticCurveTo(lerp(mx, W[0], pull), lerp(my, W[1] + .2, pull), ...b); }
}
function drawWing(g, k, x, y, size, flap, far, st, t = 0) {
  const P = k.pal, type = k.wings, col = far ? mix(P.wing, INK, .34) : P.wing, col2 = far ? mix(P.wing2, INK, .32) : P.wing2, bone = far ? mix(P.body, INK, .38) : mix(P.body, INK, .08);
  g.save(); g.translate(x, y); g.rotate((far ? .06 : -.24) + flap * (flap > 0 ? .3 : .75)); g.scale(size, size * (1 - Math.max(0, flap) * .16 - Math.max(0, -flap) * .12)); const lw = k.lw / size, S = [0, 0], E = [-.3, -.42], W = [.02, -.92];
  let tips = [[-.42, -1.42], [-1.0, -1.18], [-1.32, -.68], [-1.22, -.16], [-.5, .1]];
  if (type === 'fin') tips = [[-.2, -1.25], [-.72, -1.12], [-1.02, -.7], [-.98, -.24], [-.44, .08]];
  if (type === 'ice') tips = [[-.36, -1.5], [-1.05, -1.22], [-1.3, -.6], [-1.02, -.04], [-.42, .1]];
  if (type === 'moth') tips = [[-.3, -1.3], [-1.12, -1.3], [-1.14, -.56], [-.98, .1], [-.36, .16]];
  if (st === 0) tips = type === 'moth' ? [[-.24, -1.1], [-.92, -.98], [-.86, -.2], [-.36, .1]] : [[-.3, -1.2], [-.86, -.92], [-.98, -.38], [-.4, .1]];
  if (['leaf', 'feather', 'blade', 'plume'].includes(type)) { // separate pieces fanned from the arm
    const n = type === 'plume' ? [3, 4, 6][st] : type === 'blade' ? [3, 5, 7][st] : [4, 6, 8][st];
    for (let i = n - 1; i >= 0; i--) {
      const u = i / (n - 1), a = lerp(-2.0, -3.25, u) + (type === 'plume' ? Math.sin(t * 1.8 - i * .7) * .07 : 0), len = lerp(1.02, .62, u) * { leaf: 1, feather: 1.12, blade: 1.06, plume: 1.3 }[type], ox = lerp(W[0], E[0], u * .9), oy = lerp(W[1], E[1] + .2, u), ca = Math.cos(a), sa = Math.sin(a) * .8, ex = ox + ca * len, ey = oy + sa * len, nx = -Math.sin(a), ny = Math.cos(a) * .8, f = mix(col, i % 2 ? col2 : col, .55);
      if (type === 'blade') { const w = .105, P1 = (v, s) => [lerp(ox, ex, v) + nx * w * s, lerp(oy, ey, v) + ny * w * s]; poly(g, [P1(0, .5), P1(.12, 1), P1(.78, .95), [ex, ey], P1(.62, -.9), P1(.1, -.75), P1(0, -.4)]); g.fillStyle = f; g.fill(); ink(g, lw * .85); poly(g, [P1(.06, .1), P1(.7, .1), [ex, ey], P1(.62, -.9), P1(.1, -.75)]); g.fillStyle = alpha(INK, .22); g.fill(); g.beginPath(); g.moveTo(...P1(.14, .55)); g.lineTo(...P1(.72, .5)); ink(g, lw * .7, alpha('#ffffff', far ? .25 : .75)); continue; }
      if (type === 'plume') { const sw = Math.sin(t * 2.2 - i * .8) * .12, mx = lerp(ox, ex, .55), my = lerp(oy, ey, .55), tx = ex + nx * (.2 + sw), ty = ey + ny * (.2 + sw), w = .1; g.beginPath(); g.moveTo(ox, oy); g.bezierCurveTo(mx + nx * w * 1.4, my + ny * w * 1.4, ex + nx * w * 1.5, ey + ny * w * 1.5, tx, ty); g.bezierCurveTo(ex - nx * w * .4, ey - ny * w * .4, mx - nx * w * 1.5, my - ny * w * 1.5, ox, oy); g.fillStyle = f; g.fill(); ink(g, lw * .8); g.beginPath(); g.moveTo(ox, oy); g.quadraticCurveTo(mx, my, lerp(ex, tx, .5), lerp(ey, ty, .5)); ink(g, lw * .4, alpha(INK, .55)); if (st) { g.beginPath(); g.arc(tx - ca * .06, ty - sa * .06, .055, 0, TAU); g.fillStyle = far ? mix(P.glow, INK, .3) : P.glow; g.fill(); ink(g, lw * .6); } continue; }
      const w = type === 'leaf' ? .23 : .15; g.beginPath(); g.moveTo(ox, oy); g.quadraticCurveTo(lerp(ox, ex, .5) + nx * w, lerp(oy, ey, .5) + ny * w, ex, ey); g.quadraticCurveTo(lerp(ox, ex, .55) - nx * w, lerp(oy, ey, .55) - ny * w, ox, oy); g.fillStyle = f; g.fill(); ink(g, lw * .8);
      g.beginPath(); g.moveTo(ox, oy); g.quadraticCurveTo(lerp(ox, ex, .55) - nx * w, lerp(oy, ey, .55) - ny * w, ex, ey); g.lineTo(ox, oy); g.fillStyle = alpha(INK, .13); g.fill();
      g.beginPath(); g.moveTo(ox, oy); g.lineTo(lerp(ox, ex, .82), lerp(oy, ey, .82)); if (type === 'leaf') for (let v = .3; v < .8; v += .22) { const vx = lerp(ox, ex, v), vy = lerp(oy, ey, v); g.moveTo(vx, vy); g.lineTo(vx + ca * .1 + nx * .09, vy + sa * .12 + ny * .09); g.moveTo(vx, vy); g.lineTo(vx + ca * .1 - nx * .09, vy + sa * .12 - ny * .09); } ink(g, lw * .4, alpha(INK, .6));
      if (type === 'leaf' && st && !far && i % 2 === (st === 1 ? 1 : 0)) blossom(g, lerp(ox, ex, .9), lerp(oy, ey, .9), .085, P.glow, P.accent, lw * .6);
    }
  } else {
    const path = () => { g.beginPath(); g.moveTo(...S); g.quadraticCurveTo(E[0] - .02, E[1] + .1, ...E); g.lineTo(...W); g.lineTo(...tips[0]); for (let i = 1; i < tips.length; i++) wingEdge(g, W, tips[i - 1], tips[i], type, i, t); g.closePath(); };
    path(); const gr = g.createRadialGradient(-.1, -.7, .1, -.3, -.6, 1.25); gr.addColorStop(0, mix(col, col2, .35)); gr.addColorStop(.45, col); gr.addColorStop(.78, col2); gr.addColorStop(1, type === 'flame' ? (far ? mix(P.glow, INK, .25) : P.glow) : type === 'smoke' ? mix(col2, INK, .35) : mix(col2, INK, .12)); g.fillStyle = gr; if (type === 'smoke') g.globalAlpha = .93; g.fill(); g.globalAlpha = 1;
    g.save(); path(); g.clip();
    for (let i = 0; i < tips.length - 1; i++) { const a = tips[i], b = tips[i + 1], o = 1.3; const q = p => [W[0] + (p[0] - W[0]) * o, W[1] + (p[1] - W[1]) * o]; poly(g, [W, q(a), q([lerp(a[0], b[0], .4), lerp(a[1], b[1], .4)])]); g.fillStyle = alpha(INK, .16); g.fill(); poly(g, [W, q([lerp(a[0], b[0], .62), lerp(a[1], b[1], .62)]), q([lerp(a[0], b[0], .86), lerp(a[1], b[1], .86)])]); g.fillStyle = alpha('#fff3cf', far ? .06 : .15); g.fill(); }
    if (type === 'ice') { g.beginPath(); for (let i = 0; i < tips.length - 1; i++) { const a = tips[i], b = tips[i + 1], m = [lerp(a[0], b[0], .5), lerp(a[1], b[1], .5)], n = [lerp(W[0], m[0], .55), lerp(W[1], m[1], .55)]; g.moveTo(lerp(W[0], a[0], .7), lerp(W[1], a[1], .7)); g.lineTo(...n); g.lineTo(lerp(W[0], b[0], .7), lerp(W[1], b[1], .7)); g.moveTo(...n); g.lineTo(...m); } ink(g, lw * .7, alpha('#ffffff', far ? .3 : .85)); }
    else if (type === 'astral') { const r = rng(7 + st), pts = []; for (let i = 0; i < 5 + st * 3; i++) { const q = tips[Math.floor(r() * (tips.length - 1))], v = .35 + r() * .55; pts.push([lerp(W[0], q[0], v) + r() * -.2, lerp(W[1], q[1], v) + r() * .3]); } poly(g, pts.slice(0, 4 + st), false); ink(g, lw * .6, alpha(P.glow, .7)); pts.forEach((p, i) => star(g, p[0], p[1], .045 + .025 * Math.sin(t * 3 + i * 2), P.glow, 0, 0, 4, .35)); }
    else if (type === 'moth' && !far) { for (const [mx, my, r] of st ? [[-.72, -.96, .2], [-.72, -.22, .13]] : [[-.6, -.72, .17]]) { for (const [q, c] of [[1, P.accent], [.62, INK], [.34, P.glow]]) { g.beginPath(); g.ellipse(mx, my, r * q, r * q * 1.15, .3, 0, TAU); g.fillStyle = c; g.fill(); if (q === 1) ink(g, lw * .7); } } }
    else if (type === 'fin') { g.beginPath(); for (let j = 1; j < 4; j++) for (let i = 0; i < tips.length - 1; i++) { const a = tips[i], b = tips[i + 1], v = .3 + j * .19; g.moveTo(lerp(W[0], a[0], v), lerp(W[1], a[1], v)); g.quadraticCurveTo(lerp(W[0], (a[0] + b[0]) / 2, v + .1), lerp(W[1], (a[1] + b[1]) / 2, v + .1), lerp(W[0], b[0], v), lerp(W[1], b[1], v)); } ink(g, lw * .5, alpha('#ffffff', .4)); }
    else if (type === 'flame' && !far) { g.beginPath(); for (let i = 0; i < tips.length - 1; i++) { const m = [lerp(tips[i][0], tips[i + 1][0], .5), lerp(tips[i][1], tips[i + 1][1], .5)]; g.moveTo(lerp(W[0], m[0], .62), lerp(W[1], m[1], .62)); g.quadraticCurveTo(lerp(W[0], m[0], .8) + .06, lerp(W[1], m[1], .8), lerp(W[0], m[0], .98), lerp(W[1], m[1], .98) + Math.sin(t * 6 + i) * .03); } ink(g, lw * 1.6, alpha('#fff3b8', .8)); }
    else if (st && !far) for (let i = 0; i < tips.length - 1; i++) { const m = [lerp(tips[i][0], tips[i + 1][0], .6), lerp(tips[i][1], tips[i + 1][1], .6)]; g.beginPath(); for (let v = .5; v < 1; v += .13) { const x = lerp(W[0], m[0], v), y = lerp(W[1], m[1], v); g.moveTo(x - .035, y + .025); g.lineTo(x + .035, y - .02); } ink(g, lw * .4, alpha(INK, .42)); }
    g.restore(); path(); ink(g, lw * .95, type === 'smoke' ? mix(P.wing2, INK, .7) : INK);
    tips.slice(0, -1).forEach(q => { g.beginPath(); g.moveTo(...W); g.quadraticCurveTo(lerp(W[0], q[0], .5) - .02, lerp(W[1], q[1], .5) - .06, ...q); ink(g, lw * 1.9, INK); ink(g, lw * .9, type === 'bolt' ? (far ? mix(P.glow, INK, .3) : P.glow) : bone); });
  }
  const arm = tube([[.1, .16, .03], [S[0] + .02, S[1] + .02, .09], [E[0], E[1], .062], [W[0], W[1], .045]]); tubePath(g, arm); g.fillStyle = bone; g.fill(); if (!far) { g.save(); tubePath(g, arm); g.clip(); poly(g, arm.L.map(p => [p[0] + .012, p[1] + .02]), false); ink(g, lw * 1.8, alpha('#fff3d0', .4)); g.restore(); } poly(g, arm.L.slice(far ? 0 : 8), false); ink(g, lw); poly(g, arm.R.slice(far ? 0 : 8), false); ink(g, lw);
  if (st > 0) { g.beginPath(); g.moveTo(W[0] - .03, W[1] - .02); g.quadraticCurveTo(W[0] + .08, W[1] - .05, W[0] + .13, W[1] - .19); g.quadraticCurveTo(W[0] + .14, W[1], W[0] + .03, W[1] + .06); g.closePath(); g.fillStyle = P.horn; g.fill(); ink(g, lw * .8); }
  g.restore();
}
function blossom(g, x, y, r, c, mid, lw) { for (let i = 0; i < 5; i++) { const a = i / 5 * TAU - 1.57; g.beginPath(); g.ellipse(x + Math.cos(a) * r * .75, y + Math.sin(a) * r * .75, r * .62, r * .48, a, 0, TAU); g.fillStyle = c; g.fill(); ink(g, lw); } g.beginPath(); g.arc(x, y, r * .42, 0, TAU); g.fillStyle = mid; g.fill(); ink(g, lw * .8); }

// A leg from where it joins the body to its foot. The foot can leave the ground, reach or strike.
function drawLeg(g, k, x, hy, fx, fy, st, far, front, skin) {
  const P = k.pal, col = far ? mix(P.body, INK, .36) : skin, th = [8, 11, 17][st] * k.bulk * (k.thin || 1), dx = fx - x, dy = fy - hy, kx = x + dx * .42 + (front ? -th * .5 : th * .85), ky = hy + dy * .48, ax = fx + (front ? -th * .12 : -th * .85), ay = fy - Math.max(th * .9, Math.abs(dy) * .2);
  const t = tube([[x, hy, th], [kx, ky, th * .74], [ax, ay, th * .4], [fx, fy - th * .22, th * .42]]); tubePath(g, t); let fill = col; if (!far) { fill = g.createLinearGradient(0, hy - th * .2, 0, hy + th * 1.5); fill.addColorStop(0, alpha(skin, 0)); fill.addColorStop(1, skin); } g.fillStyle = fill; g.fill();
  if (!far) { // muscle: a shaded back edge, a lit front edge and a contour line on the thigh
    g.save(); tubePath(g, t); g.clip(); poly(g, t.R.map(p => [p[0] - th * .1, p[1]]).concat(t.c.map(p => [p[0] - p[2] * .25, p[1]]).reverse())); g.fillStyle = alpha(INK, .17); g.fill(); poly(g, t.L.map(p => [p[0] - th * .12, p[1]]).slice(5), false); ink(g, th * .2, alpha('#fff3d0', .3)); g.beginPath(); g.moveTo(x + th * .3, hy + th * .4); g.quadraticCurveTo(x + (front ? -th * .5 : th * .9), hy + th * 1.2, kx + (front ? th * .1 : -th * .2), ky - th * .1); ink(g, k.lw * .5, alpha(INK, .45)); g.restore(); }
  poly(g, t.L.slice(far ? 0 : 7), false); ink(g, k.lw); poly(g, t.R.slice(far ? 0 : 7), false); ink(g, k.lw);
  const fw = th * .95; g.beginPath(); g.moveTo(fx - fw * .5, fy); g.quadraticCurveTo(fx - fw * .55, fy - th * .55, fx + fw * .1, fy - th * .58); g.quadraticCurveTo(fx + fw * .95, fy - th * .5, fx + fw, fy); g.closePath(); g.fillStyle = col; g.fill(); ink(g, k.lw); if (st && !far) { g.beginPath(); for (let i = 0; i < 2; i++) { g.moveTo(fx + fw * (.12 + i * .36), fy - th * .08); g.lineTo(fx + fw * (.05 + i * .34), fy - th * .32); } ink(g, k.lw * .5, alpha(INK, .5)); }
  for (let i = 0; i < 3; i++) { const cx = fx + fw * (.25 + i * .34), c = th * .33; g.beginPath(); g.moveTo(cx - c * .55, fy - c * .8); g.quadraticCurveTo(cx + c * .8, fy - c * .9, cx + c * .75, fy + c * .22); g.quadraticCurveTo(cx, fy + c * .1, cx - c * .55, fy - c * .8); g.fillStyle = far ? mix(P.horn, INK, .35) : P.horn; g.fill(); ink(g, k.lw * .6); }
}

// Small shapes grown along the back, at the tail tip or on the head
function shard(g, x, y, a, len, w, fill, lw, type, seed = 0) {
  g.save(); g.translate(x, y); g.rotate(a); g.beginPath();
  if (type === 'leaf') { g.moveTo(0, 0); g.quadraticCurveTo(len * .45, -w * 1.25, len, 0); g.quadraticCurveTo(len * .45, w * 1.25, 0, 0); }
  else if (type === 'flame') { g.moveTo(0, -w); g.quadraticCurveTo(len * .55, -w * 1.5, len, -w * .4); g.quadraticCurveTo(len * .66, w * .1, len * .72, w * .8); g.quadraticCurveTo(len * .4, w * .5, 0, w); }
  else if (type === 'crystal') { g.moveTo(0, -w * .8); g.lineTo(len * .72, -w * .75); g.lineTo(len, 0); g.lineTo(len * .62, w * .7); g.lineTo(0, w * .8); }
  else if (type === 'fin') { g.moveTo(0, -w * 1.3); g.quadraticCurveTo(len * .8, -w, len, w * .5); g.quadraticCurveTo(len * .5, w * .4, 0, w * 1.3); }
  else if (type === 'bolt') { g.moveTo(0, -w * .7); g.lineTo(len * .5, -w * .9); g.lineTo(len * .42, -w * .1); g.lineTo(len, -w * .2); g.lineTo(len * .3, w * .9); g.lineTo(len * .38, w * .2); g.lineTo(0, w * .7); }
  else if (type === 'bolt2') { g.moveTo(0, -w); g.lineTo(len * .78, -w * .8); g.lineTo(len, w * .4); g.lineTo(len * .55, w * .75); g.lineTo(0, w); }
  else if (type === 'plate') { g.moveTo(0, -w * 1.1); g.quadraticCurveTo(len * .9, -w * .9, len, 0); g.quadraticCurveTo(len * .9, w * .9, 0, w * 1.1); }
  else { g.moveTo(0, -w); g.quadraticCurveTo(len * .45, -w * .7, len, w * .35); g.quadraticCurveTo(len * .4, w * .6, 0, w); }
  g.closePath(); g.fillStyle = fill; g.fill(); ink(g, lw);
  if (type === 'crystal') { g.beginPath(); g.moveTo(0, -w * .1); g.lineTo(len * .66, -w * .15); g.lineTo(len, 0); g.moveTo(len * .66, -w * .15); g.lineTo(len * .72, -w * .75); ink(g, lw * .5, alpha(INK, .5)); }
  if (type === 'leaf') { g.beginPath(); g.moveTo(0, 0); g.lineTo(len * .8, 0); ink(g, lw * .5, alpha(INK, .6)); }
  if (type === 'fin') { g.beginPath(); g.moveTo(0, -w * .4); g.lineTo(len * .7, -w * .2); g.moveTo(0, w * .3); g.lineTo(len * .7, w * .15); ink(g, lw * .5, alpha(INK, .5)); }
  g.restore();
}

function drawTailTip(g, k, x, y, a, st, t, o = {}) {
  const P = k.pal, z = [9, 15, 25][st] * (k.tailSize || 1), w = z * .42, lw = k.lw;
  if (k.tail === 'spade') { shard(g, x, y, a - .5, z * 1.05, w * .8, P.accent, lw, 'leaf'); shard(g, x, y, a + .5, z * 1.05, w * .8, P.accent, lw, 'leaf'); shard(g, x, y, a, z * 1.4, w * .8, P.accent, lw, 'leaf'); }
  else if (k.tail === 'flame') { const q = 1 + (o.power || 0) * .5; for (const [d, l] of [[-.5, 1.3], [.42, 1.2], [0, 2]]) flame(g, x, y, a + d + Math.sin(t * 5 + d * 4) * .1, z * l * q, w * (d ? .8 : 1.05), P.accent, P.glow, lw, Math.sin(t * 7 + d * 3) * .3); }
  else if (k.tail === 'fin') { shard(g, x, y, a - .75, z * 1.7, w * .8, P.accent, lw, 'fin'); g.save(); g.translate(x, y); g.scale(1, 1); shard(g, 0, 0, a + .75, z * 1.5, -w * .8, P.accent, lw, 'fin'); g.restore(); }
  else if (k.tail === 'leaf') { for (const [o, l] of [[-.9, 1], [.9, 1], [-.42, 1.35], [.42, 1.35], [0, 1.65]]) if (st || Math.abs(o) > .8 || !o) shard(g, x, y, a + o, z * l, w * .62, o ? P.accent : P.wing2, lw * .9, 'leaf'); }
  else if (k.tail === 'crystal') { for (const [o, l] of [[-.6, 1.05], [.6, 1], [0, 1.6]]) shard(g, x, y, a + o, z * l, w * .55, o ? P.accent : P.glow, lw, 'crystal'); }
  else if (k.tail === 'bolt') shard(g, x, y, a, z * 2.1, w * 1.05, P.accent, lw, 'bolt');
  else if (k.tail === 'club') { boulder(g, x + Math.cos(a) * z * .5, y + Math.sin(a) * z * .5, z * .95, a, k.rock || '#8f8478', lw, 3); for (const q of [-1.1, 0, 1.1]) shard(g, x + Math.cos(a) * z * .5 + Math.cos(a + q) * z * .75, y + Math.sin(a) * z * .5 + Math.sin(a + q) * z * .75, a + q, z * .55, z * .2, P.horn, lw * .8, 'spike'); }
  else if (k.tail === 'sword') { g.save(); g.translate(x, y); g.rotate(a); poly(g, [[-2, -w * .4], [z * .3, -w * .95], [z * 2.1, -w * .75], [z * 2.8, 0], [z * 2.1, w * .75], [z * .3, w * .95], [-2, w * .4]]); g.fillStyle = P.accent; g.fill(); ink(g, lw); poly(g, [[0, 0], [z * 2.8, 0], [z * 2.1, w * .75], [z * .3, w * .95]]); g.fillStyle = alpha(INK, .25); g.fill(); g.beginPath(); g.moveTo(z * .3, -w * .4); g.lineTo(z * 2, -w * .35); ink(g, lw * .7, alpha('#ffffff', .85)); g.restore(); }
  else if (k.tail === 'sting') { const q = z * 1.05; g.beginPath(); g.ellipse(x + Math.cos(a) * q * .55, y + Math.sin(a) * q * .55, q * .85, q * .62, a, 0, TAU); g.fillStyle = P.accent; g.fill(); ink(g, lw); g.beginPath(); g.ellipse(x + Math.cos(a) * q * .45 - q * .15, y + Math.sin(a) * q * .5 - q * .18, q * .28, q * .16, a, 0, TAU); g.fillStyle = alpha('#ffffff', .5); g.fill(); g.save(); g.translate(x + Math.cos(a) * q * 1.2, y + Math.sin(a) * q * 1.2); g.rotate(a); g.beginPath(); g.moveTo(-q * .1, -q * .36); g.quadraticCurveTo(q * 1.1, -q * .4, q * 1.35, q * .75); g.quadraticCurveTo(q * .6, q * .14, -q * .1, q * .34); g.closePath(); g.fillStyle = P.horn; g.fill(); ink(g, lw); const dr = (t * .55) % 1; if (st) { const px = q * 1.35, py = q * .75; g.rotate(-a); const ca = Math.cos(a), sa = Math.sin(a), dx = px * ca - py * sa, dy = px * sa + py * ca; g.beginPath(); g.arc(dx, dy + dr * dr * 46, 1.4 + z * .09 * (1 - dr), 0, TAU); g.fillStyle = P.glow; g.fill(); ink(g, lw * .5); } g.restore(); }
  else if (k.tail === 'wisp') { for (const q of [-.5, .4, 0]) flame(g, x, y, a + q + Math.sin(t * 2 + q * 5) * .15, z * (q ? 1.7 : 2.4), w * .75, q ? P.accent : mix(P.body, INK, .3), alpha(P.glow, .6), lw * .8, Math.sin(t * 2.4 + q * 3) * .6); }
  else if (k.tail === 'plume') { for (const q of [-.42, .42, 0]) { const l = z * (q ? 1.8 : 2.4), sw = Math.sin(t * 2 + q * 4) * .12; shard(g, x, y, a + q + sw, l, w * .75, q ? P.accent : P.wing2, lw * .85, 'leaf'); g.beginPath(); g.arc(x + Math.cos(a + q + sw) * l * .72, y + Math.sin(a + q + sw) * l * .72, w * .34, 0, TAU); g.fillStyle = P.glow; g.fill(); ink(g, lw * .6); } }
  else if (k.tail === 'star') star(g, x + Math.cos(a) * z * .7, y + Math.sin(a) * z * .7, z, P.glow, lw, a);
}
function star(g, x, y, r, fill, lw, rot = 0, n = 5, inner = .45) { g.beginPath(); for (let i = 0; i < n * 2; i++) { const a = rot + i * Math.PI / n, q = i % 2 ? r * inner : r; g[i ? 'lineTo' : 'moveTo'](x + Math.cos(a) * q, y + Math.sin(a) * q); } g.closePath(); g.fillStyle = fill; g.fill(); if (lw) ink(g, lw); }


// ---------- Type features: what tells you a dragon's type from its outline alone ----------
// Each has parts behind the body, on it, and over everything. c holds the posed dragon: tube, head, colours, stage and time.
function flame(g, x, y, a, len, w, c1, c2, lw, wob = 0) { // one tongue of fire, with a hot core
  g.save(); g.translate(x, y); g.rotate(a); for (const [q, c, l] of [[1, c1, lw], [.58, c2, 0]]) { const L = len * q, V = w * q; g.beginPath(); g.moveTo(0, -V); g.bezierCurveTo(L * .3, -V * 1.7, L * .62, -V * .5 + wob * L * .3, L, wob * L * .5); g.bezierCurveTo(L * .7, V * .5 + wob * L * .3, L * .35, V * 1.6, 0, V); g.closePath(); g.fillStyle = c; g.fill(); if (l) ink(g, l); } g.restore();
}
function boulder(g, x, y, r, a, fill, lw, seed) { const q = rng(seed), n = 7, p = []; for (let i = 0; i < n; i++) { const u = a + i / n * TAU, m = r * (.82 + q() * .3); p.push([x + Math.cos(u) * m, y + Math.sin(u) * m * .92]); } poly(g, p); g.fillStyle = fill; g.fill(); g.save(); g.clip(); poly(g, [p[0], p[1], p[2], [x, y + r * .1], p[6]].map(v => [v[0] + r * .16, v[1] + r * .3])); g.fillStyle = alpha(INK, .24); g.fill(); g.beginPath(); g.moveTo(...p[4]); g.lineTo(x - r * .1, y - r * .1); g.lineTo(...p[2]); g.moveTo(x - r * .1, y - r * .1); g.lineTo(...p[6]); ink(g, lw * .6, alpha(INK, .5)); poly(g, [p[3], p[4], p[5]].map(v => [v[0] + r * .1, v[1] + r * .12]), false); ink(g, lw * .9, alpha('#fff6dc', .55)); g.restore(); poly(g, p); ink(g, lw); }
function ribbon(g, x, y, a, len, w, col, lw, t, ph) { const p = []; for (let i = 0; i <= 9; i++) { const u = i / 9; p.push([x + Math.cos(a) * len * u - Math.sin(a) * Math.sin(u * 7 - t * 3.4 + ph) * len * .13 * u, y + Math.sin(a) * len * u + Math.cos(a) * Math.sin(u * 7 - t * 3.4 + ph) * len * .13 * u, w * (1 - u * .82) * (.75 + .25 * Math.cos(u * 7 - t * 3.4 + ph))]); } const T = tube(p, 3); tubePath(g, T); g.fillStyle = col; g.fill(); ink(g, lw); poly(g, T.c.slice(1, -4), false); ink(g, lw * .5, alpha('#ffffff', .55)); }
function puff(g, x, y, r, c, lw) { g.beginPath(); for (let i = 0; i < 6; i++) { const a = i / 6 * TAU; g.moveTo(x + Math.cos(a) * r * .55 + r * .6, y + Math.sin(a) * r * .5); g.arc(x + Math.cos(a) * r * .55, y + Math.sin(a) * r * .5, r * .6, 0, TAU); } ink(g, lw * 2); g.fillStyle = c; g.fill(); }
function zig(g, x1, y1, x2, y2, seed, amp, lw, c, n = 5) { const r = rng(seed), p = [[x1, y1]]; for (let i = 1; i < n; i++) { const u = i / n; p.push([lerp(x1, x2, u) + (r() - .5) * amp, lerp(y1, y2, u) + (r() - .5) * amp]); } p.push([x2, y2]); poly(g, p, false); ink(g, lw * 3); poly(g, p, false); ink(g, lw * 1.7, c); poly(g, p, false); ink(g, lw * .7, '#ffffff'); return p; }

const FEATURE = {
  ember: { // a mane of living fire and a furnace under the skin
    back(g, c) { const { T, k, z, t, n8 } = c, from = n8(c.hip) - (c.st ? 4 : 0), to = T.c.length - 1; for (let i = from; i <= to; i += c.st === 2 ? 2 : 3) { const u = (i - from) / (to - from), p = T.L[i], a = Math.atan2(T.N[i][1], T.N[i][0]) - .5, len = (15 + 44 * z) * (.5 + .75 * Math.pow(u, 1.3)) * (u > .93 ? .75 : 1) * (1 + .13 * Math.sin(t * 8 + i) + c.power * .5) * (k.flame || 1) * .72; flame(g, p[0] - T.N[i][0] * 4, p[1] - T.N[i][1] * 4, a, len * (i % 4 ? 1 : .78), len * .19 + 1.4, i % 4 ? c.P.accent : mix(c.P.accent, '#d9482b', .45), c.P.glow, k.lw * .8, Math.sin(t * 6 + i * 1.1) * .3); } },
    front(g, c) { if (!c.st) return; const { T, n8, k, t } = c, a = .6 + .4 * Math.sin(t * 3) + c.power * .4; for (let j = 0; j < 3 + c.st * 2; j++) { const i = Math.min(T.c.length - 3, n8(c.hip) + 1 + j * 3), q = T.c[i], w = q[2], N = T.N[i]; poly(g, [[q[0] + N[0] * w * .55, q[1] + N[1] * w * .55], [q[0] + N[0] * w * .3 + w * .16, q[1] + N[1] * w * .3], [q[0] + N[0] * w * .16 - w * .1, q[1] + N[1] * w * .16], [q[0] - N[0] * w * .14 + w * .1, q[1] - N[1] * w * .14]], false); ink(g, k.lw * 1.5, mix(c.P.body, INK, .55)); ink(g, k.lw * .75, alpha(c.P.glow, clamp(a, 0, 1))); } } },
  frost: { // a ridge of ice breaking out of its shoulders, and icicles below
    back(g, c) { const { T, k, z, n8 } = c, m = n8((c.hip + c.neck) / 2), n = [3, 5, 7][c.st]; for (const s of [-1, 1]) for (let j = n - 1; j >= 0; j--) { const i = clamp(Math.round(m + s * j * (c.st ? 1.7 : 2.2)), 1, T.c.length - 2), p = T.L[i], a = Math.atan2(T.N[i][1], T.N[i][0]) + s * j * .13 - .16, len = (12 + 58 * z) * (1 - j / n * .62) * (j % 2 ? .78 : 1) * (k.crystal || 1); shard(g, p[0] - T.N[i][0] * 5, p[1] - T.N[i][1] * 5, a, len, len * .15 + 2.2, j % 2 ? c.P.accent : mix(c.P.accent, c.E.lite, .6), k.lw * .85, 'crystal'); } },
    front(g, c) { const { T, k, n8 } = c; if (!c.st) return; for (let i = n8(c.hip) + 2; i < n8(c.neck) + 4; i += 3) { const p = T.R[i]; shard(g, p[0] + T.N[i][0] * 2, p[1] + T.N[i][1] * 2, Math.PI / 2, (6 + 13 * c.z) * (i % 2 ? 1 : .65), 1.6 + 2 * c.z, c.P.glow, k.lw * .6, 'crystal'); } } },
  grove: { // something grows on its back: a sprout, a flowering bush, then a whole tree
    over(g, c) { const { T, k, t, n8, st } = c; if (k.wings === 'leaf') { for (let j = 0; j < st * 3; j++) { const i = n8(c.hip) - 5 + j * 6, p = T.L[clamp(i, 0, T.c.length - 1)]; if (p) blossom(g, p[0], p[1], 2.4 + 3 * c.z, c.P.glow, c.P.accent, k.lw * .5); } return; }
      const i = n8(c.hip + .9), p = T.L[i], sw = Math.sin(t * 1.4) * .035 + c.shake * .1; g.save(); g.translate(p[0], p[1] + 3); g.rotate(sw); const s = [.34, .66, 1.16][st];
      if (!st) { for (const q of [-1, 1]) shard(g, 0, -9, -Math.PI / 2 + q * .75, 17, 5, c.P.accent, k.lw * .8, 'leaf'); g.beginPath(); g.moveTo(0, 2); g.lineTo(0, -10); ink(g, k.lw * 2); ink(g, k.lw, '#8bab45'); g.restore(); return; }
      const bark = c.P.bark || c.P.horn, tr = tube([[-4 * s, 4, 13 * s], [0, -20 * s, 7.5 * s], [-7 * s, -44 * s, 6 * s], [2 * s, -68 * s, 4 * s]]); tubePath(g, tr); g.fillStyle = bark; g.fill(); ink(g, k.lw); g.beginPath(); for (let j = 0; j < 4; j++) { g.moveTo((j * 3 - 6) * s, 0); g.quadraticCurveTo((j * 2 - 3) * s, -20 * s, (j * 2 - 10) * s, -42 * s); } ink(g, k.lw * .4, alpha(INK, .5));
      for (const [x, y, r] of [[-34, -60, 21], [30, -58, 21], [-16, -86, 25], [18, -84, 24], [0, -64, 23], [2, -106, 17]].slice(0, st === 1 ? 5 : 6)) { const X = x * s, Y = y * s + Math.sin(t * 1.7 + x) * 1.2, R = r * s; g.beginPath(); for (let q = 0; q < 10; q++) { const a = q / 10 * TAU, m = R * (q % 2 ? 1.12 : .95), a2 = a - TAU / 20; q ? g.quadraticCurveTo(X + Math.cos(a2) * R * 1.24, Y + Math.sin(a2) * R * 1.24, X + Math.cos(a) * m, Y + Math.sin(a) * m) : g.moveTo(X + Math.cos(a) * m, Y + Math.sin(a) * m); } g.closePath(); g.fillStyle = mix(c.P.tree || c.P.wing, c.P.tree2 || c.P.wing2, (x + 40) / 120); g.fill(); ink(g, k.lw * .9); g.beginPath(); g.arc(X - R * .15, Y - R * .2, R * .62, 3.4, 5.4); ink(g, k.lw * .9, alpha('#fffbd0', .55)); g.beginPath(); g.arc(X + R * .1, Y + R * .1, R * .7, .3, 1.7); ink(g, k.lw * .6, alpha(INK, .4)); }
      for (const [x, y] of [[-38, -70], [-8, -96], [26, -74], [6, -60], [-22, -52], [38, -52]].slice(0, 2 + st * 2)) blossom(g, x * s, y * s, 5.6 * s, c.P.glow, '#e8687c', k.lw * .5); g.restore(); } },
  storm: { // it wears a thundercloud
    front(g, c) { const { T, k, z, t, n8, st } = c, b = n8(c.neck) + (st ? 4 : 3), q = T.c[Math.min(b, T.c.length - 2)], r = (7 + 19 * z) * (k.cloud || 1), col = mix('#8d8fa8', c.P.body, .25), hot = c.power > .1 || (t * 1.3 + 7) % 3 < .16; for (const [dx, dy, s, m] of [[-1.35, -.35, .72, .28], [1.05, .35, .6, .1], [-.7, .55, .8, .18], [.45, -.5, .84, 0], [-.15, .1, 1, 0]].slice(st ? 0 : 1)) puff(g, q[0] + dx * r, q[1] + dy * r + Math.sin(t * 1.6 + dx * 3) * 1.4, r * s, mix(hot ? mix(col, c.P.glow, .5) : col, INK, m), k.lw * .8); g.beginPath(); for (let i = 0; i < 3; i++) { g.moveTo(q[0] - r * (.9 - i * .7), q[1] + r * (.25 - (i % 2) * .4)); g.quadraticCurveTo(q[0] - r * (.7 - i * .7), q[1] + r * (.02 - (i % 2) * .4), q[0] - r * (.42 - i * .7), q[1] + r * (.2 - (i % 2) * .4)); } ink(g, k.lw * .7, alpha('#ffffff', .6));
      for (let i = 0; i < 1 + st; i++) { const s = Math.floor(t * 5 + i * 3.7), on = c.power > .1 || rng(s * 13 + i)() < .5; const x = q[0] + (i - st / 2) * r * .9, y = q[1] + r * .8; if (on) zig(g, x, y, x + (i - 1) * 6 - 3, y + r * (.9 + .5 * c.power), s * 3 + i, r * .45, k.lw * .62, c.P.accent, 4); } } },
  tide: { // a great sail like a breaking wave, and water that circles it
    back(g, c) { const { T, k, z, t, n8, st } = c, from = n8(c.hip) - (st ? 6 : 7), to = n8(c.neck) + (st ? 8 : 6), top = [], h = (4 + 66 * z) * (k.sail || 1), N = 7 + st; for (let j = 0; j <= N; j++) { const u = j / N, i = Math.round(lerp(from, Math.min(to, T.c.length - 2), u)), p = T.L[i], n = T.N[i], q = h * Math.pow(Math.sin(clamp(u * .92 + .06, 0, 1) * Math.PI), .75) * (.72 + .5 * (1 - u)); top.push([p[0] + n[0] * q - q * .34 + Math.sin(t * 2.2 - j * .7) * 2.2 * z, p[1] + n[1] * q, p, i]); }
      const path = () => { g.beginPath(); g.moveTo(...T.c[from]); top.forEach((p, j) => { if (!j) return g.lineTo(p[0], p[1]); const a = top[j - 1], mx = (a[0] + p[0]) / 2, my = (a[1] + p[1]) / 2; g.quadraticCurveTo(lerp(mx, (a[2][0] + p[2][0]) / 2, .2), lerp(my, (a[2][1] + p[2][1]) / 2, .2), p[0], p[1]); }); for (let i = Math.min(to, T.c.length - 2); i >= from; i -= 2) g.lineTo(T.c[i][0], T.c[i][1]); g.closePath(); }; path(); const ys = top.map(p => p[1]), gr = g.createLinearGradient(0, Math.min(...ys), 0, Math.max(...ys)); gr.addColorStop(0, mix(c.P.accent, '#ffffff', .35)); gr.addColorStop(.35, c.P.accent); gr.addColorStop(1, c.P.wing2); g.fillStyle = gr; g.fill(); ink(g, k.lw); g.save(); path(); g.clip(); g.beginPath(); for (const p of top) { g.moveTo(p[0], p[1]); g.lineTo(p[2][0], p[2][1]); } ink(g, k.lw * 1.1, alpha(INK, .65)); g.beginPath(); top.forEach((p, j) => { const x = lerp(p[0], p[2][0], .3), y = lerp(p[1], p[2][1], .3); j ? g.lineTo(x, y) : g.moveTo(x, y); }); ink(g, k.lw * 1.5, alpha('#ffffff', .55)); g.restore(); },
    over(g, c) { const { T, k, t, n8, st } = c; if (!st) return; const q = T.c[n8(c.neck)], R = [0, 32, 56][st] * (1 + c.power * .4); for (let i = 0; i < 2 + st * 2; i++) { const a = t * (1.1 + c.power * 3) + i / (2 + st * 2) * TAU, x = q[0] + Math.cos(a) * R, y = q[1] + Math.sin(a) * R * .38, r = (2.4 + 2.6 * c.z) * (1 + .2 * Math.sin(a)); if (Math.sin(a) < -.35) continue; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fillStyle = c.E.lite; g.fill(); ink(g, k.lw * .6); g.beginPath(); g.arc(x - r * .3, y - r * .3, r * .3, 0, TAU); g.fillStyle = '#fff'; g.fill(); } } },
  stone: { // it carries a mountain
    back(g, c) { const { T, k, z, n8, st } = c, from = n8(c.hip) - (st ? 5 : 2), to = n8(c.neck) + (c.long ? -7 : 1), n = [3, 4, 6][st], col = k.rock || '#8f8478'; for (let j = 0; j < n; j++) { const u = j / (n - 1), i = Math.round(lerp(from, to, u)), p = T.L[clamp(i, 1, T.c.length - 2)], hgt = (13 + 78 * z) * (k.peak || 1) * [.5, .82, 1.1, .72, .92, .5][n === 6 ? j : j + (n === 3 ? 1 : 1)], w = (13 + 40 * z) * (n === 6 ? .78 : .74) * (k.peak || 1); g.save(); g.translate(p[0], p[1] + 5); g.rotate(Math.atan2(T.N[i][1], T.N[i][0]) * .35 + Math.PI / 2 * .35); const r = rng(j * 9 + 5), L = -w * (.75 + r() * .2), Rr = w * (.75 + r() * .2), tx = (r() - .5) * w * .4 - w * .12, pts = [[L, 6], [L * .82, -hgt * .34], [L * .4, -hgt * .52], [tx - w * .1, -hgt], [tx + w * .16, -hgt * .93], [Rr * .5, -hgt * .5], [Rr * .86, -hgt * .3], [Rr, 6]]; poly(g, pts); g.fillStyle = mix(col, '#fff0d0', .12 + (j % 2) * .1); g.fill(); ink(g, k.lw); poly(g, [[tx + w * .16, -hgt * .93], [Rr * .5, -hgt * .5], [Rr * .86, -hgt * .3], [Rr, 6], [w * .1, 6], [tx + w * .1, -hgt * .45]]); g.fillStyle = alpha(INK, .27); g.fill(); g.beginPath(); g.moveTo(L * .5, -hgt * .3); g.lineTo(tx, -hgt * .42); g.lineTo(tx + w * .1, -hgt * .2); g.moveTo(L * .7, -hgt * .12); g.lineTo(-w * .1, -hgt * .16); ink(g, k.lw * .55, alpha(INK, .5)); if (st) { poly(g, [[L * .28 + tx * .4, -hgt * .7], [tx - w * .1, -hgt], [tx + w * .16, -hgt * .93], [Rr * .32, -hgt * .66], [tx + w * .06, -hgt * .74], [tx - w * .04, -hgt * .64]]); g.fillStyle = k.cap || '#8fae55'; g.fill(); ink(g, k.lw * .7); } g.restore(); } },
    over(g, c) { if (c.st < 2) return; const { T, t, n8 } = c, q = T.c[n8((c.hip + c.neck) / 2)]; for (let i = 0; i < 4; i++) { const a = t * .5 + i * 1.57, x = q[0] + Math.cos(a) * 92, y = q[1] - 62 + Math.sin(a) * 22 + Math.sin(t * 2 + i) * 4 - c.power * 26; if (Math.sin(a) < -.2) continue; boulder(g, x, y, 6 + (i % 3) * 2.6, t * .3 + i, c.k.rock || '#8f8478', c.k.lw * .7, i + 2); } } },
  iron: { // a row of blades down its back and a lance on its nose
    back(g, c) { const { T, k, z, n8, st, t } = c, from = n8(c.hip) - (st ? 7 : 3), to = n8(c.neck) + (st ? 7 : 4), n = [4, 6, 8][st]; for (let j = 0; j < n; j++) { const u = j / (n - 1), i = clamp(Math.round(lerp(from, to, u)), 1, T.c.length - 2), p = T.L[i], a = Math.atan2(T.N[i][1], T.N[i][0]) - .62 + .18 * u + c.power * .3, len = (12 + 52 * z) * (.5 + .62 * Math.sin((u * .8 + .16) * Math.PI)) * (k.blade || 1), w = 2.2 + 5.4 * z; g.save(); g.translate(p[0] - T.N[i][0] * 4, p[1] - T.N[i][1] * 4); g.rotate(a); poly(g, [[0, -w], [len * .74, -w * .86], [len, w * .5], [len * .5, w * .8], [0, w]]); const s = g.createLinearGradient(0, -w, 0, w); s.addColorStop(0, '#eef2f2'); s.addColorStop(.5, c.P.accent); s.addColorStop(1, mix(c.P.accent, INK, .4)); g.fillStyle = s; g.fill(); ink(g, k.lw * .85); g.beginPath(); g.moveTo(1, 0); g.lineTo(len * .84, w * .16); ink(g, k.lw * .5, alpha(INK, .55)); const sh = (t * .5 + j * .09) % 2.4; if (sh < 1) { g.beginPath(); g.moveTo(len * sh, -w * .7); g.lineTo(len * sh - 3, w * .4); ink(g, k.lw * 1.1, alpha('#ffffff', .9)); } g.restore(); } },
    front(g, c) { if (!c.st) return; const { T, k, n8 } = c; for (let i = Math.min(T.c.length - 3, n8(c.neck) + 6); i > n8(c.neck) - 5; i -= 3) { const q = T.c[i], N = T.N[i], w = q[2], a = Math.atan2(N[1], N[0]); g.save(); g.translate(q[0] + N[0] * w * .16, q[1] + N[1] * w * .16); g.rotate(a); g.beginPath(); g.moveTo(w * .95, -w * .5); g.quadraticCurveTo(w * .5, -w * .1 - 4 * c.z, -w * .55, -w * .34); g.lineTo(-w * .5, w * .3); g.quadraticCurveTo(w * .4, w * .55, w * .95, w * .3); g.closePath(); g.fillStyle = mix(c.P.accent, i % 2 ? '#ffffff' : c.P.body, .16); g.fill(); ink(g, k.lw * .75); g.beginPath(); g.arc(w * .1, 0, 1 + c.z * 1.1, 0, TAU); g.fillStyle = INK; g.fill(); g.restore(); } } },
  venom: { // a spread hood with staring marks, and a sting that drips
    hood(g, c) { const { k, st, hr, hd, t } = c, z = [.72, 1.12, 1.42][st] * (k.hood || 1) * (1 + c.power * .22 + Math.sin(t * 1.6) * .015); g.save(); g.translate(hd[0], hd[1]); g.rotate(hr); g.scale(hd[2], hd[2]); const lw = k.lw / hd[2]; for (const far of [1, 0]) { g.beginPath(); const s = far ? 1.05 : 1, ox = far ? .16 : -.04; g.moveTo(ox + .02, -.44); g.bezierCurveTo(ox - .5 * z, -1.02 * z * s, ox - 1.16 * z, -.7 * z * s, ox - 1.1 * z, .02); g.bezierCurveTo(ox - 1.1 * z, .62 * z, ox - .72 * z, 1.05 * z, ox - .3, 1.18 * z); g.quadraticCurveTo(ox + .02, .7, ox - .05, .2); g.closePath(); const q = g.createRadialGradient(-.3, 0, .1, -.4, .1, 1.5); q.addColorStop(0, far ? mix(c.P.accent, INK, .4) : c.P.belly); q.addColorStop(.55, far ? mix(c.P.accent, INK, .5) : c.P.accent); q.addColorStop(1, mix(c.P.body, INK, far ? .5 : .15)); g.fillStyle = q; g.fill(); ink(g, lw); } g.beginPath(); for (let i = 0; i < 4; i++) { const a = 2.45 + i * .42; g.moveTo(-.2 + Math.cos(a) * .3, .08 - Math.sin(a) * .3); g.lineTo(-.2 + Math.cos(a) * .92 * z, .12 - Math.sin(a) * .92 * z); } ink(g, lw * .6, alpha(INK, .5)); const ex = -.68 * z, ey = .12; for (const [q, col] of [[.25, INK], [.19, c.P.glow], [.09, INK]]) { g.beginPath(); g.ellipse(ex, ey, q * z, q * z * 1.25, .1, 0, TAU); g.fillStyle = col; g.fill(); } g.restore(); },
    front(g, c) { if (!c.st) return; const { T, k, n8 } = c, r = rng(12); for (let j = 0; j < 4 + c.st * 3; j++) { const i = 6 + Math.floor(r() * (n8(c.neck) - 4)), q = T.c[i], w = q[2], v = .1 + r() * .5, x = q[0] + T.N[i][0] * w * v, y = q[1] + T.N[i][1] * w * v, m = 1.6 + r() * 3.4 * c.z; g.beginPath(); g.arc(x, y, m, 0, TAU); g.fillStyle = c.P.glow; g.fill(); ink(g, k.lw * .55); } } },
  gale: { // long streamers that never hang still, and a ring of wind
    back(g, c) { const { T, k, z, t, n8, st } = c, L = (30 + 104 * z) * (k.stream || 1) * (1 + c.power * .25), i = T.c.length - 2; for (let j = 0; j < 2 + st; j++) { const p = T.L[clamp(i - j * 5, 0, i)]; ribbon(g, p[0], p[1], Math.PI + .42 - j * .2 + c.shake * .2, L * (1 - j * .14), 2.2 + 4.4 * z, j % 2 ? c.P.wing2 : c.P.accent, k.lw * .75, t, j * 1.4); } if (st) for (let j = 0; j < st; j++) { const p = T.c[0]; ribbon(g, p[0], p[1], Math.PI + .5 - j * .8, L * .62, 1.6 + 3 * z, j ? c.P.accent : c.P.wing2, k.lw * .7, t, 3 + j); } },
    over(g, c) { const { T, k, t, n8, st } = c, q = T.c[n8((c.hip + c.neck) / 2)], R = [24, 50, 84][st] * (1 + c.power * .3); for (let j = 0; j < 1 + st; j++) { const a = t * (1.7 + c.power * 5) + j * 2.2; g.beginPath(); for (let i = 0; i <= 12; i++) { const u = a + i / 12 * 1.9, x = q[0] + Math.cos(u) * R * (1 - j * .1), y = q[1] + (j - st / 2) * 14 * c.z + Math.sin(u) * R * .27; i ? g.lineTo(x, y) : g.moveTo(x, y); } const o = Math.sin(a + 1) < -.5 ? .25 : 1; ink(g, k.lw * 2.1, alpha(INK, .45 * o)); ink(g, k.lw * 1.2, alpha('#ffffff', .95 * o)); } } },
  shade: { // its back comes apart into smoke, with small eyes watching from it
    back(g, c) { const { T, k, z, t, n8, st } = c, from = 4, to = n8(c.neck) + (st ? 6 : 3), n = [4, 7, 10][st]; for (let j = 0; j < n; j++) { const u = j / (n - 1), i = clamp(Math.round(lerp(from, to, u)), 0, T.c.length - 2), p = T.L[i], a = -1.9 - (1 - u) * .5 + Math.sin(t * 1.3 + j * 1.9) * .16, L = (16 + 62 * z) * (.55 + .5 * Math.sin(u * 2.6 + .3)) * (.85 + .2 * Math.sin(t * 1.9 + j * 2.3)) * (k.smoke || 1) * (1 + c.power * .5), w = 3 + 7.5 * z, q = []; for (let m = 0; m <= 5; m++) { const v = m / 5; q.push([p[0] + Math.cos(a) * L * v + Math.sin(v * 5 - t * 2 + j) * L * .13 * v, p[1] + 5 + Math.sin(a) * L * v, w * (1 - v) + .4]); } const s = tube(q, 4); tubePath(g, s); const gr = g.createLinearGradient(p[0], p[1], p[0], p[1] - L); gr.addColorStop(0, mix(c.P.body, INK, .3)); gr.addColorStop(1, c.P.accent); g.fillStyle = gr; g.fill(); ink(g, k.lw * .75); if (st && j % 3 === 1 && (t * .6 + j) % 3 > .16) for (const d of [-1, 1]) { g.beginPath(); g.ellipse(q[2][0] + d * 2.6 * z * 1.3, q[2][1], 1.3 + 1.2 * z, .9 + .7 * z, d * .4, 0, TAU); g.fillStyle = c.P.glow; g.fill(); } } } },
  star: { // a tilted ring of light with little worlds on it
    ring(g, c, front) { const { T, k, t, n8, st } = c, q = T.c[n8(c.neck) - (st ? 2 : 1)], R = [30, 58, 96][st] * (1 + c.power * .15), ry = R * .26; g.save(); g.translate(q[0], q[1] + 2); g.rotate(-.24 + Math.sin(t * .7) * .04); g.beginPath(); g.ellipse(0, 0, R, ry, 0, front ? 0 : Math.PI, front ? Math.PI : TAU); ink(g, 3 + 5.4 * c.z); ink(g, 1.2 + 3.6 * c.z, c.P.accent); g.beginPath(); g.ellipse(0, 0, R * .985, ry * .94, 0, front ? .1 : Math.PI, front ? Math.PI : TAU); ink(g, .6 + c.z, '#fffbe6'); for (let i = 0; i < 2 + st; i++) { const a = t * (.8 + c.power * 2) + i / (2 + st) * TAU; if (Math.sin(a) > 0 !== front) continue; const x = Math.cos(a) * R, y = Math.sin(a) * ry; if (i % 2) star(g, x, y, 4 + 6 * c.z, c.P.glow, k.lw * .7, t); else { g.beginPath(); g.arc(x, y, 3 + 4 * c.z, 0, TAU); g.fillStyle = i ? c.P.wing : '#f7d9a0'; g.fill(); ink(g, k.lw * .7); } } g.restore(); },
    back(g, c) { this.ring(g, c, false); }, over(g, c) { this.ring(g, c, true); const { t, T } = c; if (c.st) for (let i = 0; i < 5; i++) { const p = T.L[(i * 11 + 9) % T.c.length], v = (t * .4 + i * .2) % 1; star(g, p[0] + Math.sin(i * 4) * 16, p[1] - 10 - v * 30, 4.5 * Math.sin(v * Math.PI) * c.z + .1, c.P.glow, 0, 0, 4, .32); } } },
};

function hornTube(g, pts, fill, lw, rings) { const t = tube(pts, 8); tubePath(g, t); g.fillStyle = fill; g.fill(); ink(g, lw); if (rings) { g.beginPath(); for (let i = 4; i < t.c.length * .75; i += 4) { g.moveTo(...t.L[i]); g.lineTo(...t.R[i]); } ink(g, lw * .5, alpha(INK, .55)); } }
function drawHorns(g, k, st, far, t) { // in head units: skull radius about .5, facing right
  const P = k.pal, c = far ? mix(P.horn, INK, .35) : P.horn, lw = k.hlw, z = [.55, .92, 1.25][st], ox = far ? .16 : -.02, oy = far ? -.4 : -.36;
  g.save(); g.translate(ox, oy); const H = k.horns;
  if (H === 'swept') { hornTube(g, [[0, 0, .12], [-.3 * z, -.22 * z, .1], [-.75 * z, -.28 * z, .06], [-1.1 * z, -.12 * z, .015]], c, lw, st); if (st > 1) hornTube(g, [[-.18, .22, .09], [-.5, .2, .07], [-.95, .4, .012]], c, lw); }
  else if (H === 'ram') { const q = [[0, .02, .15]]; const turns = [1.2, 3.4, 5.2][st]; for (let i = 1; i < 9; i++) { const u = i / 8, a = -1.4 - u * turns, r = .42 * z * (1 - u * .5); q.push([-.3 * z + Math.cos(a) * r, .06 * z + Math.sin(a) * r, .15 * (1 - u * .85)]); } hornTube(g, q, c, lw, true); }
  else if (H === 'antler') { hornTube(g, [[0, .02, .08], [-.18 * z, -.35 * z, .07], [-.45 * z, -.75 * z, .05], [-.42 * z, -1.1 * z, .015]], c, lw); if (st) { hornTube(g, [[-.17 * z, -.33 * z, .055], [.08 * z, -.6 * z, .04], [.1 * z, -.85 * z, .012]], c, lw); hornTube(g, [[-.42 * z, -.7 * z, .05], [-.78 * z, -.8 * z, .035], [-.95 * z, -1.05 * z, .012]], c, lw); } for (const [lx, ly, a] of [[-.42, -1.1, -1.8], [-.95, -1.05, -2.2], [.1, -.85, -1.1], [-.3, -.5, -.6]]) if (st || lx === -.42) shard(g, lx * z, ly * z, a, .26, .12, far ? mix(P.accent, INK, .3) : P.accent, lw * .8, 'leaf'); }
  else if (H === 'candle') { const n = st + 1; for (let i = n - 1; i >= 0; i--) { const bx = -.26 * i, h = (.5 + .28 * st) * (1 - i * .16), tx = bx - .16 * z - i * .1; hornTube(g, [[bx, .03 + i * .08, .1], [bx - .1 * z, -h * .55, .085], [tx, -h, .07]], c, lw); const f = Math.sin(t * 8 + i) * .1; shard(g, tx, -h + .03, -1.6 + f, .34 + .08 * st, .1, P.accent, lw * .8, 'flame'); shard(g, tx, -h + .02, -1.6 + f, .18, .05, '#fff3b8', 0.001, 'flame'); } }
  else if (H === 'bolt') { shard(g, 0, .04, -2.3, .75 * z, .15, c, lw, 'bolt'); if (st) shard(g, -.2, .2, -2.8, .7 * z, .13, c, lw, 'bolt'); }
  else if (H === 'crystal') { shard(g, 0, .05, -2.0, .62 * z, .11, c, lw, 'crystal'); shard(g, -.2, .14, -2.5, .58 * z, .1, c, lw, 'crystal'); if (st > 1) shard(g, .2, 0, -1.6, .5 * z, .08, c, lw, 'crystal'); }
  else if (H === 'fins') { const n = 3 + (st > 1); for (let i = 0; i < n; i++) shard(g, -.12 - .04 * i, .1 + i * .14, -2.3 - i * .42, (.6 + .04 * st) * z * (1 - i * .08), .15, i % 2 ? P.wing2 : P.accent, lw, 'fin'); }
  else if (H === 'whisk') { hornTube(g, [[0, 0, .09], [-.35 * z, -.3 * z, .07], [-.45 * z, -.72 * z, .015]], c, lw); }
  else if (H === 'crescent') { hornTube(g, [[.04, .04, .13], [-.28 * z, -.3 * z, .11], [-.3 * z, -.78 * z, .075], [.12 * z, -1.12 * z, .015]], c, lw, st); if (st > 1) hornTube(g, [[-.2, .2, .08], [-.6, .02, .06], [-.72, -.36, .012]], c, lw); }
  else if (H === 'tusk') { hornTube(g, [[0, .02, .13], [-.3 * z, -.2 * z, .1], [-.34 * z, -.6 * z, .015]], c, lw, st); }
  else if (H === 'blade') { for (let i = 0; i < 1 + (st > 0) + (st > 1); i++) shard(g, .04 - i * .2, .02 + i * .1, -2.2 - i * .3, (.78 - i * .12) * z, .1, i ? mix(c, '#ffffff', .2) : c, lw, 'bolt2'); }
  else if (H === 'streams') { for (let i = 0; i < 2; i++) { const w = Math.sin(t * 2.6 + i * 2) * .09; hornTube(g, [[-i * .16, .02 + i * .1, .08], [-.4 * z, -.3 * z + i * .16, .075], [-.85 * z, -.3 * z + i * .2 + w, .05], [-1.25 * z, -.5 * z + i * .26 - w, .012]], i ? P.accent : c, lw); } }
  else if (H === 'crown') { for (let i = 2 + (st > 1); i >= 0; i--) shard(g, .1 - i * .2, -.03 + i * .09, -1.65 - i * .36, (.44 + .14 * (i % 2)) * z, .12, c, lw * .85, 'spike'); }
  g.restore();
}

function drawHead(g, k, st, o) {
  const P = k.pal, L = [.86, 1.1, 1.24][st] * k.snout, lw = k.hlw, open = o.mouth || 0, t = o.t;
  drawHorns(g, k, st, true, t);
  // lower jaw
  g.save(); g.translate(-.05, .2); g.rotate(open * .5);
  const jd = st ? .1 : 0; g.beginPath(); g.moveTo(-.28, -.04); g.lineTo(L - .06, -.06); g.quadraticCurveTo(L + .02, .08 + jd, L - .2, .13 + jd); g.quadraticCurveTo(.45, .2 + jd * .6, .16, .3 + jd + k.jaw * .1); g.quadraticCurveTo(-.24, .34 + jd, -.38, .1); g.closePath(); g.fillStyle = mix(P.belly, P.body, .35); g.fill(); ink(g, lw);
  if (st) { g.fillStyle = '#fff7e2'; for (let i = 0; i < 2 + st; i++) { const x = L - .2 - i * .17, s = .05; if (open < .1) break; g.beginPath(); g.moveTo(x - s, -.05); g.lineTo(x, -.05 - s * 2); g.lineTo(x + s, -.05); g.closePath(); g.fill(); ink(g, lw * .4); } }
  if (open > .05) { g.beginPath(); g.moveTo(.05, -.03); g.quadraticCurveTo(L * .5, .05, L - .14, -.04); g.closePath(); g.fillStyle = '#a8324a'; g.fill(); }
  if (k.beard && st) for (let i = 0; i < 2 + st; i++) shard(g, .1 + i * .15, .26 - i * .04, 1.9 - i * .1, .26 + .12 * st, .07, P.accent, lw * .8, k.beard);
  g.restore();
  if (open > .05) { g.beginPath(); g.moveTo(.08, .16); g.lineTo(L - .1, .1); g.lineTo(L * .6, .16 + open * .2); g.closePath(); g.fillStyle = '#5a1a2c'; g.fill(); }
  // skull and snout
  const top = () => {
    if (st) { g.beginPath(); g.moveTo(-.46, .36); g.bezierCurveTo(-.78, .02, -.52, -.54, .02, -.52); g.bezierCurveTo(.22, -.52, .34, -.5, .44, -.39); g.quadraticCurveTo(L * .64, -.24 - k.bump * .08, L - .2, -.31); g.quadraticCurveTo(L + .08, -.34, L + .1, -.08); g.quadraticCurveTo(L + .08, .12, L - .1, .13); g.quadraticCurveTo(L * .55, .2, .14, .2); g.quadraticCurveTo(-.05, .42, -.46, .36); g.closePath(); return; }
    const r = st === 0 ? .56 : .48; g.beginPath(); g.moveTo(-.42, .3); g.bezierCurveTo(-.72, 0, -.45, -r, .02, -r); g.bezierCurveTo(.24, -r, .38, -.36, .46, -.24); g.quadraticCurveTo(L * .62, -.15 - k.bump * .08, L - .16, -.19); g.quadraticCurveTo(L + .08, -.17, L + .06, .02); g.quadraticCurveTo(L + .03, .14, L - .1, .14); g.quadraticCurveTo(L * .55, .2, .14, .2); g.quadraticCurveTo(-.05, .36, -.42, .3); g.closePath(); };
  top(); const gr = g.createLinearGradient(0, -.55, .1, .35); gr.addColorStop(0, mix(P.body, '#fff3d0', .22)); gr.addColorStop(.55, P.body); gr.addColorStop(1, mix(P.body, INK, .16)); g.fillStyle = gr; g.fill();
  g.save(); top(); g.clip();
  if (k.mask) { g.beginPath(); g.ellipse(.2, -.52, .62, .3, .12, 0, TAU); g.fillStyle = P.pattern; g.fill(); }
  g.beginPath(); for (let i = 0; i < 5; i++) { g.moveTo(-.55 + i * .07, .36 - i * .02); g.lineTo(-.45 + i * .07, .16 - i * .03); } ink(g, lw * .5, alpha(INK, .5));
  if (st) { g.beginPath(); g.moveTo(.4, -.4); g.quadraticCurveTo(L * .64, -.17, L - .1, -.23); ink(g, lw * 2.4, alpha('#fff3d0', .4)); g.beginPath(); g.moveTo(.42, .02); g.quadraticCurveTo(L * .6, -.02, L - .12, -.02); g.lineTo(L, .2); g.lineTo(0, .3); g.closePath(); g.fillStyle = alpha('#3a1f4a', .2); g.fill(); g.beginPath(); for (let i = 0; i < 4; i++) { const x = .52 + i * .13; g.moveTo(x, -.2 + i * .012); g.quadraticCurveTo(x + .05, -.13, x + .1, -.19); } ink(g, lw * .45, alpha(INK, .4)); g.beginPath(); g.arc(-.12, .02, .22, 1.9, 4.2); ink(g, lw * .7, alpha(INK, .4)); }
  g.beginPath(); g.moveTo(-.4, -.22); g.quadraticCurveTo(-.2, -.46, .04, -.43); ink(g, lw * 2, alpha('#fffbe8', .4)); g.restore(); top(); ink(g, lw);
  if (k.lance) { const n = [.36, .72, 1.1][st]; poly(g, [[L - .2, -.27], [L - .02 + n * .5, -.42 - n * .34], [L + n * .78, -.5 - n * .52], [L + .02 + n * .32, -.26 - n * .14], [L + .02, -.14]]); g.fillStyle = P.horn; g.fill(); ink(g, lw); g.beginPath(); g.moveTo(L - .06, -.22); g.lineTo(L + n * .62, -.46 - n * .42); ink(g, lw * .55, alpha('#ffffff', .85)); }
  if (k.brow && st) for (let i = 0; i < 3; i++) boulder(g, .3 - i * .2, -.44 - (i === 1 ? .06 : 0), .15 + .02 * st, i, k.rock || '#8f8478', lw * .75, i + 4);
  g.beginPath(); g.moveTo(L - .02, .06); g.quadraticCurveTo(L * .55, .13, .16, .11 - open * .04); g.quadraticCurveTo(.05, .08, .0, .0); ink(g, lw * .8);
  // teeth
  if (st) { g.fillStyle = '#fff7e2'; for (let i = 0; i < 2 + st; i++) { const x = L - .14 - i * .19, s = i ? .06 : .1; g.beginPath(); g.moveTo(x - s * .6, .09); g.lineTo(x, .09 + s * 1.8); g.lineTo(x + s * .6, .09); g.closePath(); g.fill(); ink(g, lw * .45); } }
  g.beginPath(); g.ellipse(L - .08, st ? -.2 : -.09, st ? .055 : .045, .03, -.5, 0, TAU); g.fillStyle = INK; g.fill();
  // cheek frill
  if (k.cheek && st) for (let i = 0; i < 2 + st; i++) shard(g, -.3 + i * .03, .02 + i * .11, 2.75 - i * .22, .3 + .1 * st, .075, P.accent, lw * .8, k.cheek);
  if (k.horns === 'whisk') { for (const s of [0, 1]) { g.beginPath(); g.moveTo(L - .12, .02 + s * .06); const w = Math.sin(t * 2 + s) * .08, z = .5 + .45 * st; g.bezierCurveTo(L + .15 * z, .2, L - .1, .5 * z, L + .28 * z - s * .4, .62 * z + w); ink(g, lw * 1.9); ink(g, lw * .9, P.accent); } }
  drawHorns(g, k, st, false, t);
  // eye
  if (st > 1 && !o.faint && !o.blink) { const q = g.createRadialGradient(.2, -.2, 0, .2, -.2, .3 + (o.power || 0) * .3); q.addColorStop(0, alpha(P.eye, .5)); q.addColorStop(1, alpha(P.eye, 0)); g.fillStyle = q; g.beginPath(); g.arc(.2, -.2, .3 + (o.power || 0) * .3, 0, TAU); g.fill(); }
  const ex = st === 0 ? .2 : .2, ey = st === 0 ? -.1 : -.2, r = [.205, .135, .13][st];
  if (o.blink || o.faint) { g.beginPath(); g.moveTo(ex - r, ey); g.quadraticCurveTo(ex, ey + r * .8, ex + r, ey); ink(g, lw * 1.1); }
  else {
    g.beginPath(); if (st) { g.moveTo(ex - r * 1.25, ey - r * .55); g.quadraticCurveTo(ex + r * .4, ey - r * .9, ex + r * 1.3, ey + r * .35); g.quadraticCurveTo(ex, ey + r * 1.25, ex - r * 1.25, ey - r * .55); } else g.ellipse(ex, ey, r * .88, r, 0, 0, TAU);
    g.fillStyle = st ? P.eye : '#fffaf0'; g.fill(); g.save(); g.clip();
    if (!st) { g.beginPath(); g.ellipse(ex + r * .16, ey + r * .08, r * .66, r * .76, 0, 0, TAU); g.fillStyle = P.eye; g.fill(); }
    g.beginPath(); g.ellipse(ex + r * .18, ey, st ? r * .22 : r * .4, r * (st ? .9 : .54), 0, 0, TAU); g.fillStyle = INK; g.fill(); g.restore(); ink(g, lw * .9);
    g.beginPath(); g.arc(ex - r * .06, ey - r * .3, r * (st ? .2 : .25), 0, TAU); g.fillStyle = '#fff'; g.fill();
    if (st) { g.beginPath(); g.moveTo(ex - r * 2, ey - r * 1.3); g.quadraticCurveTo(ex + r * .3, ey - r * 1.7, ex + r * 1.9, ey - r * .1); g.quadraticCurveTo(ex + r * .3, ey - r * .9, ex - r * 2, ey - r * 1.3); g.fillStyle = mix(P.body, INK, .45); g.fill(); ink(g, lw * .7); }
    else { g.beginPath(); g.ellipse(ex + .34, .02, .09, .05, 0, 0, TAU); g.fillStyle = alpha('#ff6f6f', .4); g.fill(); }
  }
}

// ---------- Posing: every attack bends the same skeleton in its own way ----------
// rear lifts the front, crouch drops the body, neck bends and reach stretches it, head turns the head, tail and curl swing the tail,
// wave ripples a long body, fx/fy move the striking front foot, step runs the legs, hang lets them dangle, power lights the type feature.
const SZ = [.42, .68, 1];
function posed(b, st, o, t) {
  const s = b.s, n = s.length, h = b.hip, nk = b.neck, z = SZ[st], out = [], br = Math.sin(t * 2.1), rear = (o.rear || 0) + (o.lean < 0 ? -o.lean * .22 : 0), bend = (o.neck || 0) + (o.lean > 0 ? o.lean * .28 : 0) + Math.sin(t * .9) * .025, reach = (o.reach || 0) + (o.lean > 0 ? o.lean * .1 : 0);
  const rot = (x, y, a) => [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)], wd = i => s[i][2];
  out[h] = [s[h][0] + (o.bx || 0) * z, s[h][1] + (o.crouch || 0) * 24 * z - br * .5 * z + (b.air ? Math.sin(t * 1.5) * 5 * z : 0), wd(h)];
  let a = 0; for (let i = h + 1; i < n; i++) { a = -rear * Math.min(1, (i - h) / Math.max(1, nk - h)) + (i > nk ? bend * (i - nk) / (n - 1 - nk || 1) * 1.6 : 0) - br * .012 * (i - h); const q = rot(s[i][0] - s[i - 1][0], s[i][1] - s[i - 1][1], a), m = i > nk ? 1 + reach : 1; out[i] = [out[i - 1][0] + q[0] * m, out[i - 1][1] + q[1] * m, wd(i)]; }
  const q = rot(b.h[0] - s[n - 1][0], b.h[1] - s[n - 1][1], a), hd = [out[n - 1][0] + q[0], out[n - 1][1] + q[1]], hr = a * .72 + (o.head || 0) + br * .015 + Math.sin(t * .6) * .02;
  for (let i = h - 1; i >= 0; i--) { const k = h - i, r = (o.tail || 0) * .6 + (o.curl || 0) * k / h + Math.sin(t * 1.5 - k * .8) * .075 * k / h * (1 + (o.wag || 0) * 2.5), v = rot(s[i][0] - s[i + 1][0], s[i][1] - s[i + 1][1], r); out[i] = [out[i + 1][0] + v[0], out[i + 1][1] + v[1], wd(i)]; }
  const wv = (b.air ? 3.4 : b.legs.length ? 0 : 1.1) * z * (1 + (o.wave || 0) * 5); if (wv) out.forEach((p, i) => { const e = i > nk ? 1 - (i - nk) / (n - nk) : 1; p[1] += Math.sin(t * (2 + (o.wave || 0) * 9) - i * .95) * wv * e; if (o.wave) p[0] += Math.cos(t * 9 - i * .95) * wv * .5 * e; });
  out.forEach((p, i) => { const u = i / (n - 1); if (u > .2 && u < .85) p[2] *= 1 + br * .014 + (o.swell || 0) * .2 * Math.max(0, 1 - Math.abs(i - nk) / 2); });
  return { S: out, hd, hr, d: i => [out[i][0] - s[i][0], out[i][1] - s[i][1]] };
}

// Draw one dragon with its feet on (0,0), facing right. st 0 to 2 are the three forms; 3 is merged. o: a pose, plus {t, mouth, blink, faint, flap, gild}
function drawDragon(g, sp, st, o = {}) {
  st = Math.min(st, 2); const base = RIG[sp.plan][st], t = o.t || 0, pal = o.gild ? gildPal(sp) : sp.pal, z = SZ[st];
  const k = Object.assign({ bulk: 1, snout: 1, jaw: 0, bump: 0 }, sp.look, sp.stage && sp.stage[st], { pal, lw: (o.lw || [1.5, 1.9, 2.4][st]) }), P = pal;
  const po = posed(base, st, o, t), S = po.S, n = S.length; if (k.bulk !== 1) S.forEach((p, i) => { if (i > 1 && i < n - 1) p[2] *= k.bulk; });
  const T = tube(S, 8), m = T.c.length, hd = [po.hd[0], po.hd[1], base.h[2] * (k.headSize || 1)], n8 = i => clamp(Math.round(i * 8), 0, m - 1);
  const flap = clamp((o.flap || 0) + Math.sin(t * 2.1 + .6) * .1, -1.2, 1.2), wd = po.d(base.neck), wx = base.wing[0] + wd[0] * .8, wy = base.wing[1] + wd[1] * .8, ws = base.wing[2] * (k.wingSize || 1);
  const feats = sp.els.map(e => ({ f: FEATURE[e], c: { T, S, k, P: P.of ? { ...P, ...P.of[e] } : P, E: EL[e], long: sp.plan === 'serp', z: [.3, .66, 1.12][st], st, t, n8, hip: base.hip, neck: base.neck, hd, hr: po.hr, power: o.power || 0, shake: o.shake || 0 } }));
  g.save(); if (base.air) g.translate(0, -base.air * 1.1);
  if (k.twin && k.twin !== 'none') { const tk = { ...k, wings: k.twin, pal: { ...P, wing: P.twin || P.wing, wing2: P.twin2 || P.wing2 } }; for (const far of [true, false]) { g.save(); g.translate(wx - ws * .16, wy + ws * .06); g.rotate(-.62); drawWing(g, tk, 0, 0, ws * .74, -flap * .7, far, st, t + 1); g.restore(); } }
  if (k.wings !== 'none') drawWing(g, k, wx + ws * .1, wy, ws * .94, flap, true, st, t + .4);
  // legs follow the hips and shoulders; feet stay planted unless the pose lifts them
  const leg = (l, i, far) => { const front = base.legs.length > 1 && i === 1, d = po.d(front ? base.neck : base.hip), up = clamp((o.rear || 0) * 2.4, 0, 1), hang = o.hang || 0, ph = (o.step || 0) + (far ? 2.2 : 0) + (front ? 1.6 : 0), x = l[0] + (far ? [7, 13, 19][st] : 0), len = l[1], hy = -len - [6, 12, 16][st] * (sp.plan === 'low' ? .7 : 1) + d[1] * (front ? .92 : 1); let fx = x + (front ? 3 : 2), fy = 0; if (base.air) { fy = hy + len * 1.15 + Math.sin(t * 2 + i + far) * 2 * z; fx += -6 * z + d[0]; } if (front && up) { fx += d[0] * up + 9 * z * up; fy += (d[1] - 4 * z) * up; } if (o.step) { fx += Math.sin(ph) * 17 * z; fy -= Math.max(0, Math.cos(ph)) * 13 * z; } if (hang) { fx -= hang * 7 * z; fy -= hang * 9 * z; } if (front && !far) { fx += (o.fx || 0) * 46 * z; fy -= (o.fy || 0) * 46 * z; } if (front && far) { fx += (o.fx2 || 0) * 46 * z; fy -= (o.fy2 || 0) * 46 * z; } if (!front && o.hx) { fx += o.hx * 46 * z; fy -= (o.hy || 0) * 46 * z; } drawLeg(g, k, x + d[0] - (far ? [4, 8, 13][st] : 0), hy, fx, fy, st, far, front, P.body2 && !front && base.legs.length > 1 ? mix(P.body2, P.body, .25) : mix(P.body, INK, .06)); };
  base.legs.forEach((l, i) => leg(l, i, true)); for (const { f, c } of feats) if (f.back) f.back(g, c);
  const spn = k.spikes; if (spn && spn !== 'none') { const step = [6, 5, 4][st]; for (let i = 5; i < m - 1; i += step) { const u = i / m, q = Math.sin(clamp(u * 1.05, 0, 1) * Math.PI) * [7, 12, 21][st] * (k.spikeSize || 1) + 3, a = Math.atan2(T.N[i][1], T.N[i][0]) - .55; shard(g, T.L[i][0] - T.N[i][0] * 2, T.L[i][1] - T.N[i][1] * 2, a, q, q * (spn === 'plate' ? .55 : .3) + 1.2, (i / step | 0) % 2 ? P.accent : mix(P.accent, P.glow, .35), k.lw * .85, spn); } }
  drawTailTip(g, k, S[0][0], S[0][1], Math.atan2(S[0][1] - T.c[4][1], S[0][0] - T.c[4][0]), st, t, o);
  const y0 = Math.min(...T.L.map(p => p[1])), skin = g.createLinearGradient(P.body2 ? S[0][0] : 0, y0 * (P.body2 ? .3 : 1), P.body2 ? S[n - 1][0] : 14, P.body2 ? y0 : 0);
  if (P.body2) { skin.addColorStop(0, P.body2); skin.addColorStop(.3, P.body2); skin.addColorStop(.72, P.body); skin.addColorStop(1, mix(P.body, '#fff0c8', .16)); } else { skin.addColorStop(0, mix(P.body, '#fff0c8', .2)); skin.addColorStop(.55, P.body); skin.addColorStop(1, mix(P.body, INK, .26)); }
  tubePath(g, T); g.fillStyle = skin; g.fill(); g.save(); tubePath(g, T); g.clip(); const r = rng(sp.i * 77 + st), pt = k.pattern, N = T.N; g.fillStyle = P.pattern;
  if (pt === 'stripe') for (let i = 6; i < m; i += 5) { const p = T.L[i], c = T.c[i], q = T.L[Math.min(m - 1, i + 2)]; g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.quadraticCurveTo(lerp(q[0], c[0], .7), lerp(q[1], c[1], .7), c[0], c[1]); g.closePath(); g.fill(); }
  if (pt === 'spot') for (let i = 4; i < m; i += 2) { const p = T.L[i], c = T.c[i], u = .15 + r() * .6, q = c[2] * (.12 + r() * .16); g.beginPath(); g.ellipse(lerp(p[0], c[0], u), lerp(p[1], c[1], u), q * 1.25, q, r() * 3, 0, TAU); g.fill(); }
  if (pt === 'saddle') { poly(g, T.L.concat(T.c.map((c, i) => [c[0] + N[i][0] * c[2] * (.28 + .14 * Math.sin(i * 1.4)), c[1] + N[i][1] * c[2] * (.28 + .14 * Math.sin(i * 1.4))]).reverse())); g.fill(); }
  if (pt === 'band') for (let i = 5; i < m - 2; i += 6) { poly(g, [T.L[i], T.L[i + 2], T.R[Math.min(m - 1, i + 3)], T.R[i + 1]]); g.fill(); }
  // light along the back, row on row of scales, belly plates, then a crisp shadow with pen strokes
  const off = v => T.c.map((c, i) => [c[0] + N[i][0] * c[2] * v, c[1] + N[i][1] * c[2] * v]);
  poly(g, T.L.concat(off(.62).reverse())); g.fillStyle = alpha('#fff3cf', .16); g.fill(); poly(g, off(.86).slice(4, -2), false); ink(g, k.lw * 1.15, alpha('#fffbe8', .42));
  if (st) { const a = [], b = []; for (let i = 7; i < m - 1; i += 2) { const c = T.c[i], w = c[2]; if (w < 6) continue; const tx = -N[i][1], ty = N[i][0]; for (const v of [.74, .46, .18]) { const j = v === .46 ? 1 : 0, x = c[0] + N[i][0] * w * v + tx * j * 2.4 * z, y = c[1] + N[i][1] * w * v + ty * j * 2.4 * z, q = w * .125; a.push([x, y, q, tx, ty, N[i]]); } } g.beginPath(); for (const [x, y, q, tx, ty, nn] of a) { g.moveTo(x - tx * q + nn[0] * q * .4, y - ty * q + nn[1] * q * .4); g.quadraticCurveTo(x - nn[0] * q, y - nn[1] * q, x + tx * q + nn[0] * q * .4, y + ty * q + nn[1] * q * .4); } ink(g, k.lw * .4, alpha(INK, .36)); }
  const B = off(-.36); poly(g, B.concat(T.R.map((p, i) => [p[0] - N[i][0] * 3, p[1] - N[i][1] * 3]).reverse())); g.fillStyle = P.belly; g.fill(); g.beginPath(); for (let i = 3; i < m; i += 2) { g.moveTo(...B[i]); g.quadraticCurveTo(T.R[i][0] + (T.c[i][0] - T.c[i - 1][0]) * .4, T.R[i][1], T.R[Math.max(0, i - 1)][0], T.R[Math.max(0, i - 1)][1]); } ink(g, k.lw * .45, alpha(INK, .5)); poly(g, B, false); ink(g, k.lw * .55, alpha(INK, .65));
  poly(g, off(-.62).concat(T.R.slice().reverse())); g.fillStyle = alpha('#3a1f4a', .26); g.fill();
  g.beginPath(); for (let i = 6; i < m - 3; i++) { const c = T.c[i], w = c[2]; if (w < 6) continue; g.moveTo(c[0] - N[i][0] * w * .3, c[1] - N[i][1] * w * .3); g.lineTo(c[0] - N[i][0] * w * (.04 + (i % 3) * .07) - 1.5, c[1] - N[i][1] * w * (.04 + (i % 3) * .07)); } ink(g, k.lw * .32, alpha(INK, .5));
  if (st) { for (const [i, q] of base.legs.length > 1 ? [[n8(base.hip), 1.15], [n8(base.neck) - 1, 1.05]] : [[n8(base.hip), 1.1]]) { const c = T.c[i], w = c[2] * q; g.beginPath(); g.ellipse(c[0] + w * .05, c[1] + w * .5, w * .95, w * 1.15, 0, 3.5, 5.7); ink(g, k.lw * .75, alpha(INK, .42)); g.beginPath(); g.ellipse(c[0] - w * .05, c[1] + w * .55, w * .72, w * .9, 0, 3.7, 4.9); ink(g, k.lw * 1.3, alpha('#fff3d0', .26)); } } // haunch and shoulder
  g.beginPath(); g.ellipse(hd[0] - hd[2] * .42, hd[1] + hd[2] * .62, hd[2] * .8, hd[2] * .55, .5, 0, TAU); g.fillStyle = alpha('#2b1030', .3); g.fill(); if (k.wings !== 'none') { g.beginPath(); g.ellipse(wx - ws * .2, wy + ws * .2, ws * .34, ws * .13, .5, 0, TAU); g.fillStyle = alpha('#2b1030', .2); g.fill(); } // shadows cast by the head and wing
  g.restore(); poly(g, T.L, false); ink(g, k.lw); poly(g, T.R, false); ink(g, k.lw * 1.3); base.legs.forEach((l, i) => leg(l, i, false));
  if (k.mane && st) { const from = Math.floor(m * .62); for (let i = m - 1; i >= from; i -= 3) { const c = T.c[i], a = Math.atan2(N[i][1], N[i][0]) - 1.0; for (const v of [.75, .1]) shard(g, c[0] + N[i][0] * c[2] * v, c[1] + N[i][1] * c[2] * v, a - (v < .5 ? .55 : 0), [0, 16, 27][st], [0, 4, 7][st], (i + (v < .5)) % 2 ? P.accent : mix(P.accent, P.wing2, .5), k.lw * .8, k.mane); } }
  for (const { f, c } of feats) if (f.front) f.front(g, c); for (const { f, c } of feats) if (f.hood) f.hood(g, c);
  g.save(); g.translate(hd[0], hd[1]); g.rotate(po.hr); g.scale(hd[2], hd[2]); k.hlw = k.lw * [1, .92, .85][st] / hd[2]; drawHead(g, k, st, { ...o, t, power: o.power || 0 }); g.restore();
  if (k.wings !== 'none') drawWing(g, k, wx - ws * .02, wy + ws * .04, ws, flap, false, st, t); for (const { f, c } of feats) if (f.over) f.over(g, c);
  g.restore(); return po;
}
const gildCache = {};
function gildPal(sp) { return gildCache[sp.id] ||= Object.assign({}, sp.pal, { body: spin(sp.pal.body, 165), pattern: spin(sp.pal.pattern, 165), wing: '#e9b53c', wing2: '#b9702a', accent: '#f2c84b', horn: '#ffe9a0', glow: '#fff3b0', belly: '#fbe9bd', eye: '#e8485a' }, sp.pal.body2 && { body2: spin(sp.pal.body2, 165), twin: '#f2c84b', twin2: '#a8582a' }); }
