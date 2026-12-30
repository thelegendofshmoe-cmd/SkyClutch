// ---------- Drawing: a small WebGL 1 renderer made for this game ----------
// One pass for shadows, one for the world, then blur (soft near and far edges), glow and colour.
let gl, PLAT; // PLAT holds what the page gives us: { gl, ui, pixels(img), images, w, h }
const STRETCH = 1.2; // upright cut-outs are drawn a little taller, since the camera looks down on them
const PX = 1 / 32; // one art pixel in world steps
const R = { q: 2, tex: {}, texSize: {}, prog: {}, fbo: {}, t: 0 };
const SH = {
  mv: `attribute vec3 aP;attribute vec3 aN;attribute vec2 aU;attribute vec4 aC;attribute float aS;uniform mat4 uVP;uniform vec3 uEye;uniform float uT;uniform float uWind;varying vec3 vW;varying vec3 vN;varying vec2 vU;varying vec4 vC;varying float vD;varying float vR;
void main(){vec3 p=aP;vR=aS<0.?.06:aS>.5?.35:1.;float aS_=aS>1.5?0.:max(aS,0.);p.x+=aS_*uWind*(sin(uT*1.6+aP.x*.8+aP.z*.6)+.5*sin(uT*3.7+aP.x*2.3));p.y+=aS_*uWind*.3*sin(uT*2.1+aP.z);vW=p;vN=aN;vU=aU;vC=vec4(aC.rgb*1.9921875,aC.a);gl_Position=uVP*vec4(p,1.);vD=gl_Position.w;}`,
  light: `precision highp float;uniform sampler2D uTex,uSM,uLM;uniform mat4 uSVP;uniform vec3 uL,uSun,uSky,uGnd,uFog;uniform vec4 uFogR,uHero,uDof;uniform vec3 uHeroC;uniform vec2 uSize;uniform float uLamp,uTexel,uSoft,uT,uCloud;uniform sampler2D uNo;
float cloud(vec2 p){if(uCloud<.01)return 1.;float n=texture2D(uNo,p*.0085+vec2(uT*.0042,uT*.0016)).r*.72+texture2D(uNo,p*.021+vec2(uT*.0061,-uT*.002)).g*.28;return 1.-uCloud*smoothstep(.47,.60,n);}
float unp(vec4 c){return dot(c,vec4(1.,1./255.,1./65025.,1./16581375.));}
float sh1(vec2 u,float z){return step(z,unp(texture2D(uSM,u)));}
float shadow(vec3 p){vec4 q=uSVP*vec4(p,1.);vec3 s=q.xyz*.5+.5;if(s.x<.01||s.x>.99||s.y<.01||s.y>.99)return 1.;float z=s.z-.0016;if(uSoft<.5)return sh1(s.xy,z);float t=uTexel;return (sh1(s.xy+vec2(-t,-t)*.6,z)+sh1(s.xy+vec2(t,-t)*.6,z)+sh1(s.xy+vec2(-t,t)*.6,z)+sh1(s.xy+vec2(t,t)*.6,z))*.25;}
vec3 lit(vec3 alb,vec3 N,vec3 W,float shd,float em,float rf){vec4 lm=texture2D(uLM,(W.xz+N.xz*.35)/uSize);float nl=max(dot(N,uL),0.);float up=N.y*.5+.5;
vec3 l=uSun*nl*shd+mix(uGnd,uSky,up)*mix(1.,lm.a,clamp(1.2-.5*max(0.,W.y-floor(W.y/40.)),.0,1.));l*=mix(.68,1.,lm.a);l+=(1.-exp(-lm.rgb*uLamp*2.7))*1.15*(.55+.45*up)*rf;
vec3 h=uHero.xyz-W;float d=length(h);l+=rf*uHeroC*pow(clamp(1.-d/uHero.w,0.,1.),2.)*(.4+.6*max(dot(N,h/d),0.));l/=1.+max(0.,dot(l,vec3(.34))-.82)*dot(alb,vec3(.34))*2.1;return mix(alb*l,alb*1.5,em);}
vec4 fin(vec3 c,float d){float f=clamp((d-uFogR.x)/(uFogR.y-uFogR.x),0.,1.);c=mix(c,uFog,f*f*uFogR.z);float b=clamp(max((d-uDof.x-uDof.y)/uDof.z,(uDof.x-uDof.y-d)/uDof.w),0.,1.);return vec4(sqrt(max(c,0.)),b);}`,
  mf: `varying vec3 vW;varying vec3 vN;varying vec2 vU;varying vec4 vC;varying float vD;varying float vR;uniform vec4 uFoot;uniform vec4 uTint;uniform float uGround;uniform vec4 uSee;uniform vec2 uSeeR;
void main(){if(uFoot.w<.5&&vD<uSee.z&&vW.y>uSee.w){vec2 q=(gl_FragCoord.xy-uSee.xy)/uSeeR.x;float k=dot(q,q);vec2 g=mod(floor(gl_FragCoord.xy/uSeeR.y),2.);if(k<.62||(k<1.&&g.x==g.y))discard;}if(vR<.5&&vR>.2&&uFoot.w<.5){float nr=uDof.x-5.2-vD;if(nr>0.){vec2 g=mod(floor(gl_FragCoord.xy/uSeeR.y),2.);if(nr>2.2||(g.x==g.y)||(nr>1.1&&g.x<.5))discard;}}vec4 t=texture2D(uTex,vU);if(t.a<.45)discard;float em=max(vC.a,step(.965,t.a)*step(t.a,.995));vec3 a=t.rgb*t.rgb*vC.rgb;a=mix(a,uTint.rgb,uTint.a);vec3 N=normalize(vN);
vec3 p=uFoot.w>.5?uFoot.xyz:vW;if(uGround>.5)p=floor(p*32.)/32.;float s=shadow(p+uL*.09+(uFoot.w>.5?vec3(0.):N*.05))*cloud(p.xz);vec3 c=lit(a,N,uFoot.w>.5?uFoot.xyz:vW,s,em,vR);if(uFoot.w>.5)c*=mix(.72,1.,clamp((vW.y-uFoot.y)*2.2,0.,1.))+em*.28;gl_FragColor=fin(c,vD);}`,
  wf: `varying vec3 vW;varying vec3 vN;varying vec2 vU;varying vec4 vC;varying float vD;uniform vec3 uDeep,uShal;uniform vec2 uFlow;
void main(){vec2 q=floor(vW.xz*20.)/20.;vec2 fl=uFlow*uT;float n1=texture2D(uNo,q*.09+fl*.09+vec2(uT*.011,uT*.007)).r;float n2=texture2D(uNo,q*.17+fl*.17-vec2(uT*.013,-uT*.017)).g;float w=n1*.6+n2*.4;float shore=vC.r;
vec3 c=mix(uDeep*uDeep,uShal*uShal,clamp(shore*.75+(w-.5)*.9,0.,1.));float s=shadow(floor(vW*20.)/20.+uL*.1)*cloud(q);float band=step(.5,fract(w*7.+shore*.6))*.5+.5;c*=mix(.86,1.16,band);
float e_=shore+(n2-.5)*.34+.05*sin(uT*1.6+q.x*2.+q.y*3.);float br=texture2D(uNo,q*.55+fl*.2+vec2(uT*.01,0.)).g;float foam=smoothstep(.86,1.02,e_)*(.25+.45*step(.47,br))+step(.93,e_)*step(e_,.965)*.35+step(.70,e_)*step(e_,.735)*step(.44,br)*.5;c=mix(c,vec3(.72,.88,.88),min(1.,foam)*.75);
vec4 lm=texture2D(uLM,vW.xz/uSize);float n3=texture2D(uNo,q*.33-fl*.2+vec2(uT*.02,-uT*.013)).r;float gl=step(.72,n3*.55+w*.5)*step(.62,fract(n3*11.+q.y*1.3))*(1.-min(1.,foam));vec3 l=uSun*(.55*s+.12)+uSky*.9+lm.rgb*uLamp*2.6;c*=l;c+=(uSun*s*.75+uSky*.3+lm.rgb*uLamp*5.)*gl*.55;gl_FragColor=fin(c,vD);}`,
  sf: `precision highp float;varying vec3 vW;varying vec3 vN;varying vec2 vU;varying vec4 vC;varying float vD;uniform sampler2D uTex;void main(){if(texture2D(uTex,vU).a<.45)discard;vec4 e=fract(gl_FragCoord.z*vec4(1.,255.,65025.,16581375.));gl_FragColor=e-e.yzww*vec4(1./255.,1./255.,1./255.,0.);}`,
  gv: `attribute vec3 aP;attribute vec2 aU;attribute vec4 aC;uniform mat4 uVP;varying vec2 vU;varying vec4 vC;varying float vD;void main(){vU=aU;vC=aC;gl_Position=uVP*vec4(aP,1.);vD=gl_Position.w;}`,
  gf: `precision highp float;varying vec2 vU;varying vec4 vC;uniform sampler2D uTex;uniform float uMode;void main(){float a;if(uMode<.5){vec2 q=(floor(vU*24.)+.5)/24.-.5;a=clamp(1.-length(q)*2.,0.,1.);a=a*a;}else a=texture2D(uTex,vU).a;if(a<.01)discard;gl_FragColor=vec4(vC.rgb*vC.a*a,0.);}`,
  pf: `precision highp float;varying vec2 vU;varying vec4 vC;varying float vD;uniform sampler2D uTex;uniform float uMode;void main(){vec4 t=uMode<.5?vec4(1.):texture2D(uTex,vU);if(uMode<.5){vec2 q=(floor(vU*9.)+.5)/9.-.5;if(dot(q,q)>.24)discard;}if(t.a<.3)discard;gl_FragColor=vec4(t.rgb*vC.rgb,vC.a*t.a);}`,
  qv: `attribute vec2 aP;varying vec2 vU;void main(){vU=aP*.5+.5;gl_Position=vec4(aP,0.,1.);}`,
  bake: `precision highp float;varying vec2 vU;uniform sampler2D uSp,uA,uB,uCt,uD,uNo;uniform vec2 uSize;uniform vec4 uVary;
void main(){vec2 W=vU*uSize;vec2 u=W/4.;vec4 no=texture2D(uNo,W/16.);vec2 px=(floor(W*32.)+.5)/32.;vec4 fin_=texture2D(uNo,px*32./256.);vec2 wob=(vec2(texture2D(uNo,W/5.3).r,texture2D(uNo,W/5.3+.37).g)-.5)*.7;vec4 s=texture2D(uSp,(W+wob)/uSize);
vec3 g=texture2D(uA,u).rgb;float gl=dot(g,vec3(.4,.5,.1));vec3 g2=texture2D(uA,u*.93+.31).rgb;float lo=texture2D(uNo,W/41.).r,lo2=texture2D(uNo,W/23.+.5).g;g=mix(g,g2,step(.5,no.b));g*=mix(vec3(1.-uVary.x),vec3(1.+uVary.x),lo)*mix(vec3(1.),vec3(1.16,1.05,.72),step(.56,lo2)*uVary.y);vec3 c=g;
float r=(fin_.b-.5)*.24+(gl-.42)*.35;float d=s.r-r;if(d>.5){c=texture2D(uB,u).rgb*mix(.92,1.08,lo);c*=mix(.62,1.,clamp((d-.5)*9.,0.,1.));}
float k=s.g-r*.8-(no.a-.5)*.3;if(k>.5){vec3 st=texture2D(uCt,u).rgb;c=st*mix(.9,1.08,lo2);c*=mix(.6,1.,clamp((k-.5)*10.,0.,1.));}
float e=s.b-r;if(e>.5){c=texture2D(uD,u).rgb*mix(.92,1.08,lo);c*=mix(.62,1.,clamp((e-.5)*9.,0.,1.));}
c*=mix(1.,.72,s.a);gl_FragColor=vec4(c,1.);}`,
  down: `precision highp float;varying vec2 vU;uniform sampler2D uTex;uniform vec2 uPx;uniform float uThr;void main(){vec4 a=texture2D(uTex,vU+uPx*vec2(-1.,-1.)),b=texture2D(uTex,vU+uPx*vec2(1.,-1.)),c=texture2D(uTex,vU+uPx*vec2(-1.,1.)),d=texture2D(uTex,vU+uPx*vec2(1.,1.));vec3 s=(a.rgb+b.rgb+c.rgb+d.rgb)*.25;if(uThr>0.){float m=max(s.r,max(s.g,s.b));s*=smoothstep(uThr,1.,m);}gl_FragColor=vec4(s,1.);}`,
  blur: `precision highp float;varying vec2 vU;uniform sampler2D uTex;uniform vec2 uPx;void main(){vec3 s=texture2D(uTex,vU).rgb*.227;s+=(texture2D(uTex,vU+uPx*1.385).rgb+texture2D(uTex,vU-uPx*1.385).rgb)*.316;s+=(texture2D(uTex,vU+uPx*3.231).rgb+texture2D(uTex,vU-uPx*3.231).rgb)*.0703;gl_FragColor=vec4(s,1.);}`,
  comp: `precision highp float;varying vec2 vU;uniform sampler2D uTex,uBl,uGl;uniform float uOn,uVig,uFade,uFlash,uBloom,uAsp,uSat;uniform vec3 uFadeC,uWarm,uCool;uniform vec4 uWipe;
void main(){vec4 s=texture2D(uTex,vU);vec3 c=s.rgb;if(uOn>.5){float y=abs(vU.y-.46);float k=max(s.a,smoothstep(.34,.60,y)*.8);c=mix(c,texture2D(uBl,vU).rgb,smoothstep(.05,.75,k));c+=texture2D(uGl,vU).rgb*uBloom*(1.-c*.6);}
float l=dot(c,vec3(.3,.55,.15));c=mix(vec3(l),c,uSat);c*=mix(uCool,uWarm,smoothstep(.12,.75,l));c=clamp(c,0.,1.);c=mix(c,c*c*(3.-2.*c),.38);vec2 q=vU-.5;q.x*=mix(1.,uAsp,.25);float v=1.-smoothstep(.28,.95,length(q))*uVig;c*=mix(vec3(.42,.30,.46),vec3(1.),v);
c+=uFlash;if(uWipe.w>0.){vec2 w=(vU-uWipe.xy)*vec2(uAsp,1.);float a=length(w);c*=smoothstep(0.,.02,uWipe.z-a);}gl_FragColor=vec4(mix(c,uFadeC,uFade),1.);}`,
};
function program(name, vs, fs, bind = ['aP', 'aN', 'aU', 'aC', 'aS']) {
  const mk = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS) && !gl.isContextLost()) throw new Error(name + ': ' + gl.getShaderInfoLog(o)); return o; };
  const p = gl.createProgram(); gl.attachShader(p, mk(gl.VERTEX_SHADER, vs)); gl.attachShader(p, mk(gl.FRAGMENT_SHADER, fs)); bind.forEach((b, i) => gl.bindAttribLocation(p, i, b)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS) && !gl.isContextLost()) throw new Error(name + ': ' + gl.getProgramInfoLog(p));
  const u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name] = [gl.getUniformLocation(p, a.name), a.type]; } return { p, u, name };
}
let unit = 0;
function use(pr, o) { gl.useProgram(pr.p); unit = 0; if (o) set(pr, o); }
function set(pr, o) { // uniforms by name; textures are given as texture objects
  for (const k in o) { const u = pr.u[k]; if (!u) continue; const v = o[k]; switch (u[1]) { case gl.SAMPLER_2D: if (u[2] === undefined) u[2] = pr.nt = (pr.nt ?? -1) + 1; gl.activeTexture(gl.TEXTURE0 + u[2]); gl.bindTexture(gl.TEXTURE_2D, v); gl.uniform1i(u[0], u[2]); break; case gl.FLOAT: gl.uniform1f(u[0], v); break; case gl.FLOAT_VEC2: gl.uniform2f(u[0], v[0], v[1]); break; case gl.FLOAT_VEC3: gl.uniform3f(u[0], v[0], v[1], v[2]); break; case gl.FLOAT_VEC4: gl.uniform4f(u[0], v[0], v[1], v[2], v[3]); break; case gl.FLOAT_MAT4: gl.uniformMatrix4fv(u[0], false, v); } }
}
function texture(w, h, data, { rep = false, mip = false, lin = false } = {}) {
  const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, data); texMode({ rep, mip, lin }); return t;
}
function texMode({ rep, mip, lin }) { const W = rep ? gl.REPEAT : gl.CLAMP_TO_EDGE; gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, W); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, W); if (mip) gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, lin ? gl.LINEAR : gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : lin ? gl.LINEAR : gl.NEAREST); }
function target(w, h, depth, o) { const f = gl.createFramebuffer(), t = texture(w, h, null, o); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); let d = null; if (depth) { d = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, d); gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT16, w, h); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, d); } return { f, t, d, w, h }; }
function drop(o) { if (!o) return; gl.deleteFramebuffer(o.f); gl.deleteTexture(o.t); if (o.d) gl.deleteRenderbuffer(o.d); }
const has = n => { if (!PLAT.has || PLAT.has(n)) return true; PLAT.need(n); return false; }, need_ = l => Promise.all(l.map(n => PLAT.need?.(n))); // merged creatures' pictures open when first needed
function sheetTex(name) { // a picture by name, made into a texture the first time it is needed
  if (R.tex[name]) return R.tex[name]; if (!has(name)) { R.texSize[name] = [1, 1]; return R.clear; } const im = PLAT.pixels(name); R.texSize[name] = [im.w, im.h]; return R.tex[name] = texture(im.w, im.h, im.data, name.startsWith('t_') ? { rep: true, mip: true } : {});
}
function noiseTex() { const n = 256, d = new Uint8Array(n * n * 4), per = (x, y, p, s) => { const i = Math.floor(x), j = Math.floor(y), u = smooth(x - i), v = smooth(y - j), h = (a, b) => hash((a % p + p) % p, (b % p + p) % p, s); return lerp(lerp(h(i, j), h(i + 1, j), u), lerp(h(i, j + 1), h(i + 1, j + 1), u), v); };
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const o = (y * n + x) * 4, f = (p, s) => per(x / n * p, y / n * p, p, s); d[o] = 255 * clamp((f(8, 1) * .5 + f(16, 2) * .3 + f(32, 3) * .2 - .5) * 1.7 + .5); d[o + 1] = 255 * clamp((f(8, 4) * .5 + f(16, 5) * .3 + f(32, 6) * .2 - .5) * 1.7 + .5); d[o + 2] = 255 * hash(x, y, 7); d[o + 3] = 255 * f(64, 8); } return texture(n, n, d, { rep: true, mip: true, lin: true }); }
function initGL(plat) {
  PLAT = plat; gl = plat.gl; R.tex = {}; R.fbo = {}; gl.getExtension('OES_element_index_uint'); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
  R.prog = { main: program('main', SH.mv, SH.light + SH.mf), water: program('water', SH.mv, SH.light + SH.wf), shadow: program('shadow', SH.mv, SH.sf), glow: program('glow', SH.gv, SH.gf, ['aP', 'aN', 'aU', 'aC']), part: program('part', SH.gv, SH.pf, ['aP', 'aN', 'aU', 'aC']), bake: program('bake', SH.qv, SH.bake), down: program('down', SH.qv, SH.down), blur: program('blur', SH.qv, SH.blur), comp: program('comp', SH.qv, SH.comp) };
  R.quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, R.quad); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW); R.dyn = gl.createBuffer(); R.noise = noiseTex(); R.white = texture(1, 1, new Uint8Array([255, 255, 255, 255])); R.clear = texture(1, 1, new Uint8Array([0, 0, 0, 0])); R.size = null;
}
const QUAL = [{ scale: 1, sm: 1024, post: 0, soft: 0, maxDpr: 1 }, { scale: 1, sm: 1024, post: 1, soft: 1, maxDpr: 1.5 }, { scale: 1, sm: 2048, post: 1, soft: 1, maxDpr: 2 }];
function resize() { // buffers that follow the screen size and the picture setting
  const Q = QUAL[R.q], w = PLAT.w, h = PLAT.h, k = w + 'x' + h + 'q' + R.q; if (R.size === k) return; R.size = k; for (const n in R.fbo) drop(R.fbo[n]); const q4 = [Math.max(2, w >> 2), Math.max(2, h >> 2)], q8 = [Math.max(2, w >> 3), Math.max(2, h >> 3)], l = { lin: true };
  R.fbo = { sm: target(Q.sm, Q.sm, true), scene: target(w, h, true, l) }; if (Q.post) Object.assign(R.fbo, { b1: target(...q4, false, l), b2: target(...q4, false, l), g1: target(...q8, false, l), g2: target(...q8, false, l) });
}
const STRIDE = 32; // position 3f, normal 4b, uv 2f, colour 4b, sway 1f
function attribs(sway = true) { gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, STRIDE, 0); gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.BYTE, true, STRIDE, 12); gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 2, gl.FLOAT, false, STRIDE, 16); gl.enableVertexAttribArray(3); gl.vertexAttribPointer(3, 4, gl.UNSIGNED_BYTE, true, STRIDE, 24); if (sway) { gl.enableVertexAttribArray(4); gl.vertexAttribPointer(4, 1, gl.FLOAT, false, STRIDE, 28); } else gl.disableVertexAttribArray(4); }
function fullscreen(to, pr, o) { gl.bindFramebuffer(gl.FRAMEBUFFER, to ? to.f : null); gl.viewport(0, 0, to ? to.w : PLAT.w, to ? to.h : PLAT.h); gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); use(pr, o); gl.bindBuffer(gl.ARRAY_BUFFER, R.quad); for (let i = 1; i < 5; i++) gl.disableVertexAttribArray(i); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); }
// ---------- A mesh collects triangles by texture, cut into strips from north to south so far ones can be skipped ----------
class Mesh {
  constructor() { this.g = {}; this.o = { x: 0, y: 0, z: 0, c: 1, s: 0, k: 1 }; this.stack = []; this.tris = 0; }
  at(x, y, z, turn, k, fn) { const o = this.o, c = Math.cos(turn), s = Math.sin(turn), [X, Y, Z] = this.p(x, y, z); this.stack.push(o); this.o = { x: X, y: Y, z: Z, c: o.c * c - o.s * s, s: o.s * c + o.c * s, k: o.k * k }; fn(this); this.o = this.stack.pop(); }
  p(x, y, z) { const o = this.o; return [o.x + (x * o.c + z * o.s) * o.k, o.y + y * o.k, o.z + (z * o.c - x * o.s) * o.k]; }
  poly(tex, pts, uvs, { n, c = [1, 1, 1], e = 0, s = 0, cs, ns } = {}) { // a flat piece with 3 or 4 corners, given counter-clockwise
    const P = pts.map(p => this.p(...p)), o = this.o; const nn = v => { const q = V3.norm([v[0] * o.c + v[2] * o.s, v[1], v[2] * o.c - v[0] * o.s]); return q; }; const N = n ? nn(n) : V3.norm(V3.cross(V3.sub(P[1], P[0]), V3.sub(P[2], P[0])));
    let zc = 0; for (const p of P) zc += p[2] / P.length; let key = tex + '|' + Math.floor(zc / 10), g = this.g[key]; if (!g || g.n > 60000) { if (g) this.g[key + '|' + this.tris] = g; g = this.g[key] = { tex, f: [], i: [], n: 0, z0: 1e9, z1: -1e9 }; }
    const b = g.n; P.forEach((p, i) => { const q = ns ? nn(ns[i]) : N, k = cs ? cs[i] : c, w = Array.isArray(s) ? s[i] : s; g.f.push(p[0], p[1], p[2], q[0], q[1], q[2], uvs[i][0], uvs[i][1], k[0], k[1], k[2], k[3] ?? e, w); g.z0 = Math.min(g.z0, p[2]); g.z1 = Math.max(g.z1, p[2]); }); g.n += P.length; g.i.push(b, b + 1, b + 2); if (P.length === 4) g.i.push(b, b + 2, b + 3); this.tris += P.length - 2;
  }
  done() { this.parts = Object.values(this.g).map(g => { const n = g.n, buf = new ArrayBuffer(n * STRIDE), F = new Float32Array(buf), B = new Int8Array(buf), U = new Uint8Array(buf), f = g.f; for (let i = 0; i < n; i++) { const o = i * 13, w = i * 8, b = i * 32, c = x => clamp(Math.round(x * 128), 0, 255); F[w] = f[o]; F[w + 1] = f[o + 1]; F[w + 2] = f[o + 2]; B[b + 12] = f[o + 3] * 127; B[b + 13] = f[o + 4] * 127; B[b + 14] = f[o + 5] * 127; F[w + 4] = f[o + 6]; F[w + 5] = f[o + 7]; U[b + 24] = c(f[o + 8]); U[b + 25] = c(f[o + 9]); U[b + 26] = c(f[o + 10]); U[b + 27] = clamp(f[o + 11] * 255, 0, 255); F[w + 7] = f[o + 12]; }
      const v = gl.createBuffer(), x = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, v); gl.bufferData(gl.ARRAY_BUFFER, buf, gl.STATIC_DRAW); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, x); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(g.i), gl.STATIC_DRAW); return { tex: g.tex, v, x, n: g.i.length, z0: g.z0, z1: g.z1 }; }); this.parts.sort((a, b) => a.tex < b.tex ? -1 : 1); this.g = null; return this; }
  draw(pr, z0, z1, pick) { let last = null; for (const p of this.parts) { if (p.z1 < z0 || p.z0 > z1 || pick && !pick(p.tex)) continue; if (p.tex !== last) { set(pr, { uTex: p.tex === 'ground' ? this.ground : sheetTex(p.tex), uGround: p.tex === 'ground' ? 1 : 0 }); last = p.tex; } gl.bindBuffer(gl.ARRAY_BUFFER, p.v); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, p.x); attribs(); gl.drawElements(gl.TRIANGLES, p.n, gl.UNSIGNED_SHORT, 0); } }
  free() { for (const p of this.parts || []) { gl.deleteBuffer(p.v); gl.deleteBuffer(p.x); } }
}
