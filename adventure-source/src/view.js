// ---------- The camera, the light and one frame ----------
const Cam = { x: 0, y: 0, z: 0, pitch: .64, dist: 17, fov: .5, shake: 0 };
const MOODS = { // sun direction is where the light comes from
  mere: { l: [-.62, .6, .5], sun: [.50, .52, .70], sky: [.19, .27, .44], gnd: [.10, .13, .20], fog: [.13, .21, .33], lamp: 1.35, warm: [1.08, 1.0, .88], cool: [.88, .95, 1.14], bloom: 1.15 },
  mire: { l: [-.55, .66, .45], sun: [.40, .50, .50], sky: [.17, .27, .33], gnd: [.09, .13, .15], fog: [.17, .28, .31], lamp: 1.3, warm: [1.08, 1.0, .86], cool: [.88, .99, 1.08], bloom: 1.1 },
  winter: { l: [-.6, .56, .5], sun: [.92, .92, 1.02], sky: [.40, .48, .66], gnd: [.34, .38, .50], fog: [.52, .62, .80], lamp: .8, warm: [1.06, 1, .93], cool: [.9, .96, 1.12], bloom: .8 },
  hearth: { l: [-.7, .5, .5], sun: [.62, .50, .60], sky: [.28, .32, .52], gnd: [.24, .22, .34], fog: [.24, .24, .40], lamp: 1.2, warm: [1.1, 1, .86], cool: [.9, .93, 1.14], bloom: 1.05 },
  autumn: { l: [-.72, .5, .48], sun: [1.45, .88, .48], sky: [.32, .30, .42], gnd: [.27, .17, .14], fog: [.76, .46, .28], lamp: .85, warm: [1.09, .99, .84], cool: [.96, .92, 1.05], bloom: .9 },
  ember: { l: [-.76, .44, .46], sun: [1.15, .52, .34], sky: [.27, .22, .38], gnd: [.20, .11, .13], fog: [.46, .22, .22], lamp: 1.1, warm: [1.1, .96, .84], cool: [.96, .90, 1.08], bloom: 1 },
  aurora: { l: [.42, .72, .52], sun: [.17, .24, .42], sky: [.08, .14, .27], gnd: [.06, .08, .16], fog: [.035, .06, .15], lamp: 1.25, warm: [1.07, 1.0, .9], cool: [.86, .97, 1.16], bloom: 1.2 },
  deep: { l: [.2, .9, .4], sun: [.13, .13, .26], sky: [.14, .18, .32], gnd: [.12, .10, .21], fog: [.05, .04, .12], lamp: 1.5, warm: [1.05, .98, .95], cool: [.86, .96, 1.18], bloom: 1.3 },
  crown: { l: [-.68, .46, .52], sun: [1.12, .66, .52], sky: [.33, .32, .52], gnd: [.28, .21, .30], fog: [.74, .50, .52], lamp: .8, warm: [1.06, .98, .94], cool: [.97, .94, 1.08], bloom: 1 },
  morn: { l: [-.62, .55, .5], sun: [1.42, 1.08, .78], sky: [.44, .46, .60], gnd: [.30, .25, .28], fog: [.86, .72, .64], lamp: .35, warm: [1.05, 1.01, .94], cool: [.95, .96, 1.06], bloom: .75 },
  skymorn: { l: [-.62, .52, .5], sun: [1.02, .76, .52], sky: [.36, .37, .52], gnd: [.26, .22, .28], fog: [.84, .68, .60], lamp: .5, warm: [1.06, 1.01, .92], cool: [.95, .95, 1.07], bloom: .8 },
  snowday: { l: [-.6, .62, .5], sun: [1.05, .98, .92], sky: [.40, .48, .64], gnd: [.32, .35, .46], fog: [.62, .72, .86], lamp: .35, warm: [1.05, 1.01, .95], cool: [.93, .97, 1.08], bloom: .6 },
  crownlow: { l: [-.72, .42, .5], sun: [.66, .27, .27], sky: [.21, .19, .38], gnd: [.17, .12, .22], fog: [.34, .19, .34], lamp: 1.05, warm: [1.08, .97, .9], cool: [.94, .92, 1.12], bloom: 1.05 },
  day: { l: [-.55, .74, .42], sun: [1.38, 1.26, 1.0], sky: [.42, .50, .60], gnd: [.26, .24, .22], fog: [.55, .68, .72], lamp: .25, warm: [1.04, 1.01, .95], cool: [.94, .97, 1.06], bloom: .55 },
  gold: { l: [-.66, .58, .46], sun: [1.42, .98, .60], sky: [.33, .34, .47], gnd: [.25, .19, .20], fog: [.72, .52, .38], lamp: .75, warm: [1.07, 1.0, .88], cool: [.95, .93, 1.07], bloom: .8 },
  dusk: { l: [-.7, .5, .5], sun: [.72, .42, .42], sky: [.25, .26, .46], gnd: [.16, .13, .22], fog: [.20, .16, .30], lamp: 1.15, warm: [1.08, .98, .88], cool: [.92, .92, 1.12], bloom: 1 },
  night: { l: [.45, .74, .5], sun: [.20, .28, .50], sky: [.12, .16, .32], gnd: [.06, .07, .14], fog: [.05, .07, .16], lamp: 1.3, warm: [1.06, 1.0, .9], cool: [.86, .94, 1.16], bloom: 1.1 },
};
const Light = { ...MOODS.gold }; const setMood = (a, b, t = 0) => { const A = typeof a === 'string' ? MOODS[a] : a, B = b ? typeof b === 'string' ? MOODS[b] : b : A; for (const k in A) Light[k] = Array.isArray(A[k]) ? V3.mix(A[k], B[k], t) : lerp(A[k], B[k], t); };
const Fx = { fade: 0, fadeC: [0, 0, 0], flash: 0, wipe: null, hero: null, sat: 1.03 }; // screen effects and the lantern the hero carries
let glowV = [], partV = [];
function quadV(list, x, y, z, w, h, u, c, a, turn = 0) { const s = Math.sin(turn), q = Math.cos(turn), V = (X, Y, U, W) => list.push(x + X * q - Y * s, y + (X * s + Y * q) * STRETCH, z, U, W, c[0], c[1], c[2], a); const [u0, v0, u1, v1] = u; V(-w, -h, u0, v1); V(w, -h, u1, v1); V(w, h, u1, v0); V(-w, -h, u0, v1); V(w, h, u1, v0); V(-w, h, u0, v0); }
const glowAt = (x, y, z, r, c, a = 1) => quadV(glowV, x, y, z, r, r, [0, 0, 1, 1], c, a); const dotAt = (x, y, z, r, c, a = 1, turn = 0) => quadV(partV, x, y, z, r, r, [0, 0, 1, 1], c, a, turn);
function viewSetup(place) {
  const asp = PLAT.w / PLAT.h, tall = clamp((1.25 - asp) / .8), wide = Cam.wide || lerp(18.5, 9.6, tall), dist = Cam.fixD || lerp(19, 25, tall), pitch = Cam.pitch + tall * .1; const hw = wide / 2 / dist, fov = 2 * Math.atan(hw / asp); Cam.vfov = fov;
  const f = Cam.free ? [Cam.x, Cam.y, Cam.z] : [clamp(Cam.x, wide * .46, Math.max(wide * .46, place.w - wide * .46)), Cam.y, Cam.z]; const sx = Cam.shake * (Math.sin(R.t * 71) * .12), sy = Cam.shake * Math.sin(R.t * 93) * .1; const yaw = Cam.yaw || 0; const e = [f[0] + sx + Math.sin(yaw) * Math.cos(pitch) * dist, f[1] + Math.sin(pitch) * dist + sy, f[2] + Math.cos(yaw) * Math.cos(pitch) * dist]; Cam.eye = e; Cam.at = f;
  Cam.vp = M4.mul(M4.persp(fov, asp, 2, 90), M4.look(e, [f[0] + sx, f[1] + sy, f[2]])); Cam.d = dist; const low = pitch - fov / 2, top = pitch + fov / 2; Cam.zNear = f[2] - e[2] + 0 ? e[2] - e[1] / Math.tan(Math.min(1.5, top)) + 3 : 99; Cam.zFar = low > .06 ? e[2] - (e[1] + 1) / Math.tan(low) - 1 : -99;
  const L = V3.norm(Light.l), r = Math.min(26, Math.max(wide * .8, (Cam.zNear - Cam.zFar) * .52)), c = [f[0] + 1, f[1], (Cam.zNear + Math.max(Cam.zFar, f[2] - 24)) / 2]; const ey = V3.add(c, V3.mul(L, 40)); Cam.svp = M4.mul(M4.ortho(r, r, 1, 90), M4.look(ey, c)); Cam.L = L; Cam.sr = r;
}
function drawWorld(place, sprites, t) {
  R.t = t; resize(); viewSetup(place); const Q = QUAL[R.q], F = R.fbo, m = place.m;
  gl.bindFramebuffer(gl.FRAMEBUFFER, F.sm.f); gl.viewport(0, 0, F.sm.w, F.sm.h); gl.clearColor(1, 1, 1, 1); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.disable(gl.BLEND); gl.disable(gl.CULL_FACE); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  const sway = { uT: t, uWind: .1 * (place.def.wind ?? 1) }, S = R.prog.shadow; use(S, { uVP: Cam.svp, ...sway }); m.draw(S, Cam.zFar - 2, Cam.zNear + 9, n => n !== 'water'); drawSprites(S, sprites, true);
  gl.bindFramebuffer(gl.FRAMEBUFFER, F.scene.f); gl.viewport(0, 0, F.scene.w, F.scene.h); gl.clearColor(...Light.fog.map(Math.sqrt), 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  const H = Fx.hero || { x: 0, y: -99, z: 0, r: 1, c: [0, 0, 0] }, fr = (typeof place.def.fogR === 'function' ? place.def.fogR(S?.flags || {}) : place.def.fogR) || [26, 46, .85]; const flick = 1 + .05 * Math.sin(t * 9.1) + .04 * Math.sin(t * 13.7);
  const U = { uVP: Cam.vp, ...sway, uSM: F.sm.t, uLM: place.lm, uSVP: Cam.svp, uL: Cam.L, uSun: Light.sun, uSky: Light.sky, uGnd: Light.gnd, uFog: Light.fog, uFogR: [fr[0] + Cam.d - 19, fr[1] + Cam.d - 19, fr[2], 0], uHero: [H.x, H.y, H.z, H.r], uHeroC: H.c, uDof: Cam.dof || [Cam.d, 2.6, 9, 6], uSize: [place.w, place.h], uLamp: Light.lamp * flick, uTexel: 1 / F.sm.w, uSoft: Q.soft, uFoot: [0, 0, 0, 0], uTint: [0, 0, 0, 0], uGround: 0, uSee: [0, 0, -1, 0], uSeeR: [1, 2] };
  if (Fx.see) { const s = Fx.see, q = M4.pt(Cam.vp, [s.x, s.y + .9, s.z]); U.uSee = [(q[0] * .5 + .5) * F.scene.w, (q[1] * .5 + .5) * F.scene.h, q[3] - .8, s.y + 1.75]; U.uSeeR = [F.scene.h * .15, Math.max(1, Math.round(F.scene.h / 360))]; }
  use(R.prog.main, U); m.draw(R.prog.main, Cam.zFar - 2, Cam.zNear, n => n !== 'water'); use(R.prog.water, { ...U, uDeep: place.def.deep || [.12, .30, .46], uShal: place.def.shal || [.26, .58, .66], uNo: R.noise, uFlow: place.def.flow || [.02, .05] }); for (const p of m.parts) if (p.tex === 'water') { gl.bindBuffer(gl.ARRAY_BUFFER, p.v); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, p.x); attribs(); gl.drawElements(gl.TRIANGLES, p.n, gl.UNSIGNED_SHORT, 0); }
  use(R.prog.main, U); drawSprites(R.prog.main, sprites, false);
  for (const l of place.lights) { if (!l.halo || !l.on || Math.abs(l.z - Cam.at[2]) > 26) continue; const c = hex(l.h), k = l.halo * clamp(Light.lamp, .2, 1.3) * (1 + .1 * Math.sin(t * 7 + l.x * 3)); glowAt(l.x, l.y, l.z + .1, 1.05 * Math.sqrt(l.halo) + .15, c, .34 * k); glowAt(l.x, l.y, l.z + .12, .3 * Math.sqrt(l.halo), c, .35 * k); }
  flushFx(); post(F, Q); glowV = []; partV = [];
}
function flushFx() { gl.depthMask(false); gl.enable(gl.BLEND); for (const [l, pr, a, b] of [[partV, R.prog.part, gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA], [glowV, R.prog.glow, gl.ONE, gl.ONE]]) { if (!l.length) continue; use(pr, { uVP: Cam.vp, uTex: R.white, uMode: 0 }); gl.blendFuncSeparate(a, b, gl.ZERO, gl.ONE); gl.bindBuffer(gl.ARRAY_BUFFER, R.dyn); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(l), gl.DYNAMIC_DRAW); gl.disableVertexAttribArray(1); gl.disableVertexAttribArray(4); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 36, 0); gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 2, gl.FLOAT, false, 36, 12); gl.enableVertexAttribArray(3); gl.vertexAttribPointer(3, 4, gl.FLOAT, false, 36, 20); gl.drawArrays(gl.TRIANGLES, 0, l.length / 9); } gl.disable(gl.BLEND); gl.depthMask(true); }
// a sprite is plain data: { sheet, cw, ch, col, row, flip, x, y, z, k, foot, tint, ghost }
const sBuf = new ArrayBuffer(6 * STRIDE), sF = new Float32Array(sBuf), sB = new Int8Array(sBuf), sU = new Uint8Array(sBuf);
function drawSprites(pr, list, shadow) {
  for (const s of list) {
    if (shadow && s.noShadow) continue; const T = sheetTex(s.sheet), [W, H] = R.texSize[s.sheet], rc = s.rect, k = (s.k || 1) * PX, w = (rc ? rc[2] : s.cw) * k / 2, h = (rc ? rc[3] : s.ch) * k * STRETCH * (s.sy ?? 1), ft = (s.foot ?? 5) * k * STRETCH, e = .02, u0 = ((rc ? rc[0] : s.col * s.cw) + e) / W, u1 = ((rc ? rc[0] + rc[2] : (s.col + 1) * s.cw) - e) / W, v0 = ((rc ? rc[1] : s.row * s.ch) + e) / H, v1 = ((rc ? rc[1] + rc[3] : (s.row + 1) * s.ch) - e) / H, a = s.flip ? u1 : u0, b = s.flip ? u0 : u1, wx = w * (s.sx ?? 1), ln = s.lean || 0;
    const y0 = s.y - ft, P = [[-wx, y0, a, v1], [wx, y0, b, v1], [wx, y0 + h, b, v0], [-wx, y0, a, v1], [wx, y0 + h, b, v0], [-wx, y0 + h, a, v0]]; P.forEach((p, i) => { const o = i * 8, q = i * 32; sF[o] = s.x + p[0] + (p[1] > y0 ? ln : 0); sF[o + 1] = p[1]; sF[o + 2] = s.z; sB[q + 12] = 0; sB[q + 13] = 90; sB[q + 14] = 90; sF[o + 4] = p[2]; sF[o + 5] = p[3]; const c = s.c || [1, 1, 1]; sU[q + 24] = clamp(c[0] * 128, 0, 255); sU[q + 25] = clamp(c[1] * 128, 0, 255); sU[q + 26] = clamp(c[2] * 128, 0, 255); sU[q + 27] = (s.em || 0) * 255; sF[o + 7] = 0; });
    gl.bindBuffer(gl.ARRAY_BUFFER, R.dyn); gl.bufferData(gl.ARRAY_BUFFER, sBuf, gl.DYNAMIC_DRAW); attribs(); set(pr, { uTex: T, uFoot: [s.x, s.y + .5, s.z + .25, 1], uTint: s.tint || [0, 0, 0, 0] }); gl.drawArrays(gl.TRIANGLES, 0, 6);
  }
}
function post(F, Q) {
  const pr = R.prog, sc = F.scene; if (Q.post) { fullscreen(F.b1, pr.down, { uTex: sc.t, uPx: [1 / sc.w, 1 / sc.h], uThr: 0 }); const b = F.b1; for (let i = 0; i < 2; i++) { fullscreen(F.b2, pr.blur, { uTex: F.b1.t, uPx: [(1 + i * .6) / b.w, 0] }); fullscreen(F.b1, pr.blur, { uTex: F.b2.t, uPx: [0, (1 + i * .6) / b.h] }); } fullscreen(F.g1, pr.down, { uTex: F.b1.t, uPx: [.5 / b.w, .5 / b.h], uThr: .62 }); const g = F.g1; for (let i = 0; i < 2; i++) { fullscreen(F.g2, pr.blur, { uTex: F.g1.t, uPx: [(1 + i) / g.w, 0] }); fullscreen(F.g1, pr.blur, { uTex: F.g2.t, uPx: [0, (1 + i) / g.h] }); } }
  const w = Fx.wipe; fullscreen(null, pr.comp, { uTex: sc.t, uBl: Q.post ? F.b1.t : R.white, uGl: Q.post ? F.g1.t : R.white, uOn: Q.post, uVig: .62, uFade: Fx.fade, uFadeC: Fx.fadeC, uFlash: Fx.flash, uBloom: Light.bloom, uAsp: PLAT.w / PLAT.h, uSat: Fx.sat, uWarm: Light.warm, uCool: Light.cool, uWipe: w ? [w.x, w.y, w.r, 1] : [0, 0, 0, 0] });
}
const project = (x, y, z) => { const q = M4.pt(Cam.vp, [x, y, z]); return [(q[0] * .5 + .5), (.5 - q[1] * .5), q[3]]; }; // to screen, 0..1
