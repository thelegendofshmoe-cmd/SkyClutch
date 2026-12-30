// ---------- Places: painted from commands into plain grids, then built into a mesh ----------
// cells: 4 to a step for paint and walls (block), 2 to a step for height. Everything a rule needs is plain data.
const STEP = 1.25; // height of one level
const AW = 1024, AH = 256; // the size of the plants sheet
class Place {
  constructor(def) {
    Object.assign(this, { id: def.id, w: def.w, h: def.h, def }); const W = this.pw = def.w * 4, H = this.ph = def.h * 4; this.sp = [0, 1, 2, 3].map(() => new Float32Array(W * H)); this.block = new Uint8Array(W * H); this.occ = new Float32Array(W * H);
    this.cw = def.w * 2; this.ch = def.h * 2; this.lev = new Float32Array(this.cw * this.ch); this.ramps = []; this.wat = new Uint8Array(this.cw * this.ch); this.lights = []; this.smoke = []; this.props = []; this.seed = def.seed || 1; this.m = new Mesh(); this.r = rng(this.seed); this.spots = {}; this.flat = [];
  }
  // painting: k is the paint layer: 0 dirt, 1 stone, 2 the fourth ground, 3 shade
  each(x0, z0, x1, z1, n, fn) { const a = Math.max(0, Math.floor(x0 * n)), b = Math.min(this.w * n, Math.ceil(x1 * n)), c = Math.max(0, Math.floor(z0 * n)), d = Math.min(this.h * n, Math.ceil(z1 * n)); for (let j = c; j < d; j++) for (let i = a; i < b; i++) fn((i + .5) / n, (j + .5) / n, j * this.w * n + i); }
  segd(pts, x, z) { let d = 1e9; for (let i = 0; i < pts.length - 1; i++) { const [ax, az] = pts[i], [bx, bz] = pts[i + 1], vx = bx - ax, vz = bz - az, t = clamp(((x - ax) * vx + (z - az) * vz) / (vx * vx + vz * vz || 1)); d = Math.min(d, Math.hypot(x - ax - vx * t, z - az - vz * t)); } return d; }
  curve(pts) { const o = []; for (let i = 0; i < pts.length - 1; i++) { const a = pts[Math.max(0, i - 1)], b = pts[i], c = pts[i + 1], d = pts[Math.min(pts.length - 1, i + 2)]; for (let k = 0; k < 8; k++) { const t = k / 8; o.push([0, 1].map(j => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t * t * t))); } } o.push(pts[pts.length - 1]); return o; }
  path(k, pts, wd = 1.6, soft = .8) { // each piece of the line only touches the squares near it
    const c = this.curve(pts), R0 = (wd + soft) / 2, S = this.sp[k]; for (let i = 0; i < c.length - 1; i++) { const [ax, az] = c[i], [bx, bz] = c[i + 1], vx = bx - ax, vz = bz - az, q = vx * vx + vz * vz || 1; this.each(Math.min(ax, bx) - R0, Math.min(az, bz) - R0, Math.max(ax, bx) + R0, Math.max(az, bz) + R0, 4, (x, z, o) => { const t = clamp(((x - ax) * vx + (z - az) * vz) / q), v = clamp(.5 - (Math.hypot(x - ax - vx * t, z - az - vz * t) - wd / 2) / soft); if (v > S[o]) S[o] = v; }); } return this; }
  within(c, r) { const B = c.slice(1).map((b, i) => { const a = c[i], vx = b[0] - a[0], vz = b[1] - a[1]; return [a[0], a[1], vx, vz, vx * vx + vz * vz || 1, Math.min(a[0], b[0]) - r, Math.max(a[0], b[0]) + r, Math.min(a[1], b[1]) - r, Math.max(a[1], b[1]) + r]; }); const rows = new Map(); for (const b of B) for (let k = Math.floor(b[7]); k <= Math.floor(b[8]); k++) rows.has(k) ? rows.get(k).push(b) : rows.set(k, [b]); return (x, z) => { const L = rows.get(Math.floor(z)); if (L) for (const [ax, az, vx, vz, q, x0, x1, z0, z1] of L) { if (x < x0 || x > x1 || z < z0 || z > z1) continue; const t = clamp(((x - ax) * vx + (z - az) * vz) / q); if (Math.hypot(x - ax - vx * t, z - az - vz * t) < r) return true; } return false; }; }
  blob(k, x, z, rx, rz = rx, soft = 1) { this.each(x - rx - 2, z - rz - 2, x + rx + 2, z + rz + 2, 4, (X, Z, i) => { const d = (Math.hypot((X - x) / rx, (Z - z) / rz) - 1) * Math.min(rx, rz); this.sp[k][i] = Math.max(this.sp[k][i], clamp(.5 - d / soft)); }); return this; }
  rect(k, x, z, w, h, soft = .6) { this.each(x - 1, z - 1, x + w + 1, z + h + 1, 4, (X, Z, i) => { const d = Math.max(x - X, X - x - w, z - Z, Z - z - h); this.sp[k][i] = Math.max(this.sp[k][i], clamp(.5 - d / soft)); }); return this; }
  wob(x, z) { return (noise2(x * .55, z * .55, this.seed) - .5) * 1.5 + (noise2(x * 1.7, z * 1.7, this.seed + 3) - .5) * .5; }
  hill(l, test) { this.each(0, 0, this.w, this.h, 2, (x, z, i) => { if (test(x + this.wob(x, z), z + this.wob(z + 40, x))) this.lev[i] = l; }); return this; } // sets a level wherever test says so
  mound(l, x, z, rx, rz = rx) { return this.hill(l, (X, Z) => Math.hypot((X - x) / rx, (Z - z) / rz) < 1); }
  shelf(l, x, z, w, h) { return this.hill(l, (X, Z) => X > x && X < x + w && Z > z && Z < z + h); }
  ramp(x, z, w, d, dir, lo, hi, stairs) { this.ramps.push({ x, z, w, d, dir, lo, hi, stairs }); return this; } // dir: the side that is high
  water(test) { this.each(0, 0, this.w, this.h, 2, (x, z, i) => { if (test(x + this.wob(x, z) * .5, z + this.wob(z + 40, x) * .5)) { this.wat[i] = 1; } }); return this; }
  river(pts, wd) { return this.water(this.within(this.curve(pts), wd / 2)); }
  noBlock(x, z, w, d) { this.flat.push([x, z, w, d]); return this; }
  rampAt(x, z) { for (const r of this.ramps) if (x > r.x && x < r.x + r.w && z > r.z && z < r.z + r.d) return r; return null; }
  level_(x, z) { const r = this.rampAt(x, z); return r ? this.rampY(r, x, z) : this.lev[this.cell(x, z)] * STEP; } // the height without the gentle rolling of the ground
  roll(x, z) { return (noise2(x * .16, z * .16, this.seed + 9) - .5) * (this.def.roll ?? .5); }
  rampY(r, x, z) { const t = r.dir === 'n' ? (r.z + r.d - z) / r.d : r.dir === 's' ? (z - r.z) / r.d : r.dir === 'e' ? (x - r.x) / r.w : (r.x + r.w - x) / r.w; return lerp(r.lo, r.hi, clamp(t)) * STEP; }
  cell(x, z) { const i = clamp(Math.floor(x * 2), 0, this.cw - 1), j = clamp(Math.floor(z * 2), 0, this.ch - 1); return j * this.cw + i; }
  y(x, z) { const r = this.rampAt(x, z); return (r ? this.rampY(r, x, z) : this.lev[this.cell(x, z)] * STEP) + this.roll(x, z); } // ground height, water ignored
  isWater(x, z) { return this.wat[this.cell(x, z)] && !this.rampAt(x, z) && !this.flat.some(f => x > f[0] && x < f[0] + f[2] && z > f[1] && z < f[1] + f[3]); }
  solid(x, z) { const i = Math.floor(x * 4), j = Math.floor(z * 4); if (i < 0 || j < 0 || i >= this.pw || j >= this.ph) return true; return !!this.block[j * this.pw + i] || !!this.isWater(x, z); }
  free(x, z, r, fromY) { for (let a = 0; a < 8; a++) { const X = x + Math.cos(a * TAU / 8) * r, Z = z + Math.sin(a * TAU / 8) * r; if (this.solid(X, Z) || Math.abs(this.y(X, Z) - fromY) > .62) return false; } return true; }
  wallRect(x, z, w, d, shade = 1) { this.each(x, z, x + w, z + d, 4, (X, Z, i) => { this.block[i] = 1; if (shade) this.occ[i] = Math.max(this.occ[i], shade); }); }
  wallRound(x, z, r, shade = 1) { this.each(x - r, z - r, x + r, z + r, 4, (X, Z, i) => { if (Math.hypot(X - x, Z - z) < r) { this.block[i] = 1; this.occ[i] = Math.max(this.occ[i], shade); } }); }
  light(x, y, z, r, c, k = 1, halo = 1) { const l = { x, y, z, r, c: hex(c).map(v => v * v * k), h: c, halo, on: true }; this.lights.push(l); return l; }
  sync() { if (this.def.sync?.(this, S?.flags || {})) { gl.deleteTexture(this.lm); this.lightmap(); } } // lamps that the story lights
  // ---------- ground mesh ----------
  corner(i, j) { const x = i / 2, z = j / 2; let v = null, edge = 0; for (const [a, b] of [[0, 0], [-1, 0], [0, -1], [-1, -1]]) { const I = clamp(i + a, 0, this.cw - 1), J = clamp(j + b, 0, this.ch - 1), l = this.lev[J * this.cw + I] - this.wat[J * this.cw + I] * .9; if (v === null) v = l; else if (l !== v) edge = 1; } if (!edge || this.ramps.some(r => x >= r.x - .01 && x <= r.x + r.w + .01 && z >= r.z - .01 && z <= r.z + r.d + .01)) return [x, z]; return [x + (hash(i, j, 1) - .5) * .34, z + (hash(i, j, 2) - .5) * .34]; }
  build() {
    const m = this.m, cw = this.cw, ch = this.ch, C = []; for (let j = 0; j <= ch; j++) for (let i = 0; i <= cw; i++) C.push(this.corner(i, j)); const at = (i, j) => C[j * (cw + 1) + i];
    const rp = []; for (let j = 0; j < ch; j++) for (let i = 0; i < cw; i++) rp.push(this.rampAt(i / 2 + .25, j / 2 + .25)); const base = (i, j) => { const k = j * cw + i; return this.lev[k] * STEP - (this.wat[k] ? .62 : 0); };
    const RO = new Map(), roll = (x, z) => { const k = x * 4096 + z; let v = RO.get(k); if (v === undefined) RO.set(k, v = this.roll(x, z)); return v; }; const hy = (i, j, x, z) => { const r = rp[j * cw + i]; return (r ? this.rampY(r, x, z) : base(i, j)) + roll(x, z); }; const NO = new Map(), nrm = (x, z) => { const k = x * 4096 + z; let v = NO.get(k); if (!v) { const e = .5; NO.set(k, v = V3.norm([this.roll(x - e, z) - this.roll(x + e, z), 2 * e, this.roll(x, z - e) - this.roll(x, z + e)])); } return v; };
    for (let j = 0; j < ch; j++) for (let i = 0; i < cw; i++) {
      const p = [at(i, j), at(i, j + 1), at(i + 1, j + 1), at(i + 1, j)], r = rp[j * cw + i]; const q = p.map(a => [a[0], hy(i, j, a[0], a[1]), a[1]]);
      if (!(r && r.stairs)) m.poly(this.def.floor || 'ground', q, p.map(a => this.def.floor ? [a[0] / 4, a[1] / 4] : [a[0] / this.w, a[1] / this.h]), r ? {} : { ns: p.map(a => nrm(...a)) });
      // walls down to lower neighbours
      for (const [di, dj, a, b, n] of [[0, 1, 1, 2, [0, .12, 1]], [1, 0, 2, 3, [1, .12, 0]], [-1, 0, 0, 1, [-1, .12, 0]], [0, -1, 3, 0, [0, .12, -1]]]) {
        const I = i + di, J = j + dj; if (I < 0 || J < 0 || I >= cw || J >= ch) continue; const A = p[a], B = p[b], ya = q[a][1], yb = q[b][1], la = hy(I, J, A[0], A[1]), lb = hy(I, J, B[0], B[1]); if (ya - la < .05 && yb - lb < .05) continue; const wet = this.wat[J * cw + I] && !this.wat[j * cw + i];
        const u = dj ? 0 : 1, t = wet && ya - la < .9 ? 'bank' : 'cliff', tex = this.def[t] || 't_rock', uv = (P, y) => [(u ? P[1] : P[0]) / 4 * (n[0] < 0 || n[2] < 0 ? -1 : 1), -y / 4 / 1.05]; const dk = [.72, .7, .78], up = [1.12, 1.1, 1.06];
        m.poly(tex, [[A[0], la, A[1]], [B[0], lb, B[1]], [B[0], yb, B[1]], [A[0], ya, A[1]]], [uv(A, la), uv(B, lb), uv(B, yb), uv(A, ya)], { n, cs: [dk, dk, up, up] });
        if (dj >= 0 && !r && !this.def.floor && this.def.fringe !== 0 && !(this.def.bareBank && t === 'bank')) { const f = PLAT.flora[this.def.fringe || 'fringe'], x0 = f[0], o = .035, U = P => (((u ? P[1] : P[0]) % 4) / 4); let ua = U(A), ub = U(B); if (Math.abs(ua - ub) > .5) ub = ua + .125; const k = f[3] * PX * (t === 'bank' ? .55 : .8), pu = v => (x0 + .5 + clamp(v) * (f[2] - 1)) / AW, off = [n[0] * o, n[2] * o], g = this.def.fringeC || [1.08, 1.08, 1];
          m.poly('flora', [[A[0] + off[0], ya - k, A[1] + off[1]], [B[0] + off[0], yb - k, B[1] + off[1]], [B[0] + off[0], yb + .02, B[1] + off[1]], [A[0] + off[0], ya + .02, A[1] + off[1]]], [[pu(ua), (f[1] + f[3]) / AH], [pu(ub), (f[1] + f[3]) / AH], [pu(ub), f[1] / AH], [pu(ua), f[1] / AH]], { n: [n[0] * .5, .8, n[2] * .5], c: g }); }
      }
      if (this.wat[j * cw + i]) { const k = j * cw + i, y = this.lev[k] * STEP - .3; m.poly('water', p.map(a => [a[0], y, a[1]]), p.map(a => a), { n: [0, 1, 0], cs: p.map((a, n) => [this.shore(i + (n > 1 ? 1 : 0), j + (n === 1 || n === 2 ? 1 : 0)), 0, 0]) }); }
    }
    for (const r of this.ramps) if (r.stairs) this.stairs(r);
    if (this.def.sea) { const W = this.w, H = this.h, q = 34, y = -.3; for (const [x0, z0, x1, z1] of [[-q, -q, W + q, 0], [-q, H, W + q, H + q], [-q, 0, 0, H], [W, 0, W + q, H]]) for (let z = z0; z < z1; z += 10) { const zb = Math.min(z1, z + 10); m.poly('water', [[x0, y, zb], [x1, y, zb], [x1, y, z], [x0, y, z]], [[x0, zb], [x1, zb], [x1, z], [x0, z]], { n: [0, 1, 0], c: [0, 0, 0] }); } }
    else if (!this.def.floor || this.def.skirt) { const W = this.w, H = this.h, q = 34, e = .02, k = this.def.skirtC || [.34, .40, .42]; for (const [x0, z0, x1, z1] of [[-q, -q, W + q, e], [-q, H - e, W + q, H + q], [-q, e, e, H - e], [W - e, e, W + q, H - e]]) for (let z = z0; z < z1; z += 10) { const zb = Math.min(z1, z + 10), xm = (x0 + x1) / 2, y = this.y(clamp(xm, .1, W - .1), clamp((z + zb) / 2, .1, H - .1)) - .06; m.poly((this.def.ground || ['t_grass'])[0], [[x0, y, zb], [x1, y, zb], [x1, y, z], [x0, y, z]], [[x0 / 4, zb / 4], [x1 / 4, zb / 4], [x1 / 4, z / 4], [x0 / 4, z / 4]], { n: [0, 1, 0], c: k }); } }
    m.done(); this.bake(); this.lightmap(); return this;
  }
  shore(i, j) { let n = 0; for (let b = -2; b < 2; b++) for (let a = -2; a < 2; a++) { const I = i + a, J = j + b; if (I < 0 || J < 0 || I >= this.cw || J >= this.ch) continue; if (!this.wat[J * this.cw + I]) n += (Math.abs(a + .5) < 1 && Math.abs(b + .5) < 1) ? 2.4 : .7; } return clamp(n / 7.2); }
  stairs(r) { // stone steps along a ramp
    const m = this.m, n = Math.round(Math.abs(r.hi - r.lo) * STEP / .21), along = r.dir === 'n' || r.dir === 's', L = along ? r.d : r.w; const tex = this.def.stair || 't_wall';
    for (let k = 0; k < n; k++) { const t0 = k / n, y = r.lo * STEP + (r.hi - r.lo) * STEP * (k + 1) / n + this.roll(r.x + r.w / 2, r.z + r.d / 2), len = L / n; let x = r.x, z = r.z, w = r.w, d = r.d; if (r.dir === 'n') { z = r.z + r.d - (k + 1) * len; d = len; } if (r.dir === 's') { z = r.z + k * len; d = len; } if (r.dir === 'e') { x = r.x + k * len; w = len; } if (r.dir === 'w') { x = r.x + r.w - (k + 1) * len; w = len; }
      const j = (hash(k, r.x) - .5) * .06; box(m, tex, x + w / 2 + (along ? j : 0), y - 1.6, z + d / 2, w + .08, 1.6, d + .06, { c: [1.12, 1.1, 1.12], top: [1.32, 1.3, 1.3], off: k * .37 }); }
    for (const s of [0, 1]) for (let k = 0; k <= 3; k++) { const t = k / 3; let X, Z; if (along) { X = r.x + s * r.w + (s ? .16 : -.16); Z = r.dir === 'n' ? r.z + r.d * (1 - t) : r.z + r.d * t; } else { Z = r.z + s * r.d + (s ? .16 : -.16); X = r.dir === 'e' ? r.x + r.w * t : r.x + r.w * (1 - t); } const y = lerp(r.lo, r.hi, t) * STEP + this.roll(X, Z); box(m, tex, X, y - 1, Z, .34, 1.42, .34, { c: [1.1, 1.05, 1.1], top: [1.4, 1.35, 1.35], off: k }); this.wallRect(X - .2, Z - .2, .4, .4, .6); }
    for (const s of [0, 1]) if (along) this.wallRect(r.x + s * r.w + (s ? 0 : -.3), r.z, .3, r.d, .4); else this.wallRect(r.x, r.z + s * r.d + (s ? 0 : -.3), r.w, .3, .4);
  }
  bake() { // paint the whole floor once, so walking around costs one picture lookup
    const def = this.def; if (def.floor) return; const W = this.pw, H = this.ph, d = new Uint8Array(W * H * 4); for (let i = 0; i < W * H; i++) for (let k = 0; k < 4; k++) d[i * 4 + k] = clamp(this.sp[k][i]) * 255; const sp = texture(W, H, d, { lin: true });
    const max = Math.min(gl.getParameter(gl.MAX_TEXTURE_SIZE), R.q ? 2048 : 1024), T = target(max, max, false, { lin: false }), G = def.ground || ['t_grass', 't_dirt', 't_cobble', 't_dirt']; for (const g of G) sheetTex(g);
    fullscreen(T, R.prog.bake, { uSp: sp, uA: sheetTex(G[0]), uB: sheetTex(G[1]), uCt: sheetTex(G[2]), uD: sheetTex(G[3]), uNo: R.noise, uSize: [this.w, this.h], uVary: def.vary || [.16, .55, 0, 0] }); gl.bindTexture(gl.TEXTURE_2D, T.t); texMode({ mip: true }); gl.deleteFramebuffer(T.f); gl.deleteTexture(sp); this.m.ground = T.t;
  }
  lightmap() {
    const n = 2, W = this.w * n, H = this.h * n, d = new Uint8Array(W * H * 4), pw = this.pw, ph = this.ph; const oc = this.occ.slice(); // shade also gathers at the foot of cliffs
    const LY = new Float32Array(pw * ph); for (let j = 0; j < ph; j++) for (let i = 0; i < pw; i++) LY[j * pw + i] = this.level_((i + .5) / 4, (j + .5) / 4);
    for (let j = 0; j < ph; j++) for (let i = 0; i < pw; i++) { const o = j * pw + i, y = LY[o] + .7; if (LY[j * pw + Math.min(pw - 1, i + 2)] > y || LY[j * pw + Math.max(0, i - 2)] > y || LY[Math.min(ph - 1, j + 2) * pw + i] > y || LY[Math.max(0, j - 2) * pw + i] > y || LY[Math.max(0, j - 2) * pw + Math.min(pw - 1, i + 1)] > y || LY[Math.max(0, j - 2) * pw + Math.max(0, i - 1)] > y) oc[o] = Math.max(oc[o], .9); }
    const blur = (a, r) => { const t = new Float32Array(a.length), w = 2 * r + 1; for (let j = 0; j < ph; j++) { const o = j * pw; let s = 0; for (let k = -r; k <= r; k++) s += a[o + clamp(k, 0, pw - 1)]; for (let i = 0; i < pw; i++) { t[o + i] = s / w; s += a[o + Math.min(pw - 1, i + r + 1)] - a[o + Math.max(0, i - r)]; } } for (let i = 0; i < pw; i++) { let s = 0; for (let k = -r; k <= r; k++) s += t[clamp(k, 0, ph - 1) * pw + i]; for (let j = 0; j < ph; j++) { a[j * pw + i] = s / w; s += t[Math.min(ph - 1, j + r + 1) * pw + i] - t[Math.max(0, j - r) * pw + i]; } } return a; }; blur(oc, 2); blur(oc, 1);
    const L = new Float32Array(W * H * 3); for (const l of this.lights) { if (!l.on) continue; const i0 = Math.max(0, Math.floor((l.x - l.r) * n)), i1 = Math.min(W, Math.ceil((l.x + l.r) * n)), j0 = Math.max(0, Math.floor((l.z - l.r) * n)), j1 = Math.min(H, Math.ceil((l.z + l.r) * n)); for (let j = j0; j < j1; j++) for (let i = i0; i < i1; i++) { const q = Math.hypot((i + .5) / n - l.x, (j + .5) / n - l.z); if (q >= l.r) continue; const k = (1 - q / l.r) ** 2, o = (j * W + i) * 3; L[o] += l.c[0] * k; L[o + 1] += l.c[1] * k; L[o + 2] += l.c[2] * k; } }
    for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const o = (j * W + i) * 4, p = (j * W + i) * 3; d[o] = clamp(L[p]) * 255; d[o + 1] = clamp(L[p + 1]) * 255; d[o + 2] = clamp(L[p + 2]) * 255; const X = Math.min(pw - 1, i * 2 + 1), Z = Math.min(ph - 1, j * 2 + 1); d[o + 3] = 255 * (1 - .72 * clamp(oc[Z * pw + X])); }
    this.lm = texture(W, H, d, { lin: true });
  }
  free_() { this.m.free(); gl.deleteTexture(this.m.ground); gl.deleteTexture(this.lm); }
}
