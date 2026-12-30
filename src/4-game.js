// ---------- The save ----------
const KEY = 'skyclutch.save.v1';
let S = null; // the player's game, or null before the first egg
const calm = () => !!(S && S.opts.calm) || reduced;
let reduced = false; try { reduced = matchMedia('(prefers-reduced-motion: reduce)').matches; } catch {}
const roll = n => Math.floor(Math.random() * n), pick = a => a[roll(a.length)];

function newSave(egg) { const s = { v: 1, at: Date.now(), next: 1, dragons: [], team: [], cakes: 5, wins: LANDS.map(() => 0), beat: LANDS.map(() => 0), here: 0, book: {}, tips: {}, opts: { snd: 1, calm: 0 }, won: 0, tamed: 0, dry: 0 }; S = s; addDragon({ sp: egg, st: 0, lv: 3, xp: 0, spirit: 4, gild: 0 }); return s; }
function tidy(s) { // accept only a save this version understands
  if (!s || s.v !== 1 || !Array.isArray(s.dragons)) return null;
  const base = { next: 1, team: [], cakes: 5, wins: [], beat: [], here: 0, book: {}, tips: {}, opts: { snd: 1, calm: 0 }, won: 0, tamed: 0, dry: 0 }; s = { ...base, ...s }; s.opts = { ...base.opts, ...s.opts };
  s.wins = LANDS.map((_, i) => +s.wins[i] || 0); s.beat = LANDS.map((_, i) => +s.beat[i] || 0);
  s.dragons = s.dragons.filter(d => { try { return !!spOf(d.sp); } catch { return false; } }).map(d => ({ ...d, st: clamp(d.st | 0, 0, 3), lv: clamp(d.lv | 0, 1, CAP), xp: +d.xp || 0, spirit: clamp(d.spirit | 0, 1, 5), gild: d.gild ? 1 : 0 }));
  if (!s.dragons.length) return null;
  s.team = s.team.filter(id => s.dragons.some(d => d.id === id)).slice(0, 3); if (!s.team.length) s.team = [s.dragons[0].id];
  for (const k of ['cakes', 'won', 'tamed', 'dry']) s[k] = Math.max(0, Math.floor(+s[k]) || 0); if (!s.book || typeof s.book !== 'object') s.book = {}; s.next = Math.max(Math.floor(+s.next) || 1, ...s.dragons.map(d => (parseInt(String(d.id).slice(1)) || 0) + 1));
  s.here = clamp(s.here | 0, 0, LANDS.length - 1); return s;
}
function loadLocal() { try { return tidy(JSON.parse(localStorage.getItem(KEY))); } catch { return null; } }
function save() { if (!S) return; S.at = Date.now(); try { localStorage.setItem(KEY, JSON.stringify(S)); } catch {} Cloud.push(); }

// On the Claude link the game also keeps a private copy with the page, so clearing the browser doesn't lose it.
// Anywhere else (such as GitHub Pages) this does nothing and the phone's own storage is used.
const Cloud = {
  state: 'off', doc: null, busy: false, again: false,
  async start() {
    if (!window.claude || !window.claude.use) return; this.state = 'looking'; setTimeout(() => { if (this.state === 'looking') this.state = 'slow'; }, 9000);
    try {
      const [db, user] = await Promise.all([claude.use('db'), claude.use('user')]), id = db && user && await user.id(); if (!id) { this.state = 'off'; return; }
      const doc = db.doc('data/users/' + id + '/save'); let snap = await doc.get();
      if (snap.metadata && snap.metadata.fromCache) { await new Promise(r => setTimeout(r, 2500)); snap = await doc.get(); }
      if (snap.metadata && snap.metadata.fromCache) { this.state = 'off'; return; } // not sure what is stored, so don't write over it
      let far = null; if (snap.exists) try { far = tidy(JSON.parse(snap.data().json)); } catch {}
      if (far && S && S.early) { Dialog.ask('Two saved games', `You started a new game before your older one loaded. The older one has ${far.dragons.length} dragon${far.dragons.length > 1 ? 's' : ''}. Which one do you want to keep?`, [['Older game', () => { S = far; this.ready(doc); go('map'); }], ['This new one', () => { delete S.early; this.ready(doc); }]]); return; }
      if (far && (!S || (far.at > S.at && scene === Title))) S = far;
      this.ready(doc);
    } catch { this.state = 'off'; }
  },
  ready(doc) { this.doc = doc; this.state = 'on'; if (S) save(); },
  push() { if (this.state !== 'on') return; clearTimeout(this.timer); this.timer = setTimeout(() => this.write(), 1200); },
  async write() { if (this.busy) { this.again = true; return; } this.busy = true; try { await this.doc.set({ json: JSON.stringify(S), at: S.at }); } catch {} this.busy = false; if (this.again) { this.again = false; this.write(); } },
};

// ---------- Dragons you own ----------
const byId = id => S.dragons.find(d => d.id === id);
const team = () => S.team.map(byId).filter(Boolean);
function mark(spId, st, v) { const k = spId + ':' + st; if ((S.book[k] || 0) < v) S.book[k] = v; }
function addDragon(d) { d.id = 'd' + S.next++; S.dragons.push(d); for (let i = d.st === 3 ? 3 : 0; i <= d.st; i++) mark(d.sp, i, 2); if (S.team.length < 3) S.team.push(d.id); return d; }
const ready = d => d.st < 2 && d.lv >= EVO[d.st];
function gain(d, xp) { // returns levels gained
  const from = d.lv; if (d.lv >= CAP) return 0; d.xp += xp; while (d.lv < CAP && d.xp >= need(d.lv)) { d.xp -= need(d.lv); d.lv++; } if (d.lv >= CAP) d.xp = 0; return d.lv - from;
}
const formAt = lv => lv >= EVO[1] ? 2 : lv >= EVO[0] ? 1 : 0;

// ---------- Battle numbers ----------
const COST = { breath: 2, sig: 4 }, POW = { claw: .74, breath: 1.32, sig: 2.05, slam: 1.95 };
function unit(d) { const s = stats(d), sp = spOf(d.sp); return { d, sp, st: d.st, ...s, max: s.hp, show: s.hp, br: sp.els.includes('tide') ? 2 : 1, fresh: 1, shield: 0, burn: 0, poison: 0, weak: 0, blind: 0, dodge: 0, stun: 0, guard: 0, flash: 0, fid: 2 + Math.random() * 4, p: {}, idle: ghost(), ...WHOLE }; }
const byBody = m => m === 'claw'; // a strike with the body, as opposed to a breath
function damage(a, b, move, el) {
  let v = a.atk * POW[move] * Math.pow(a.atk / b.def, .6) * (.93 + Math.random() * .14); if (a.weak) v *= .7; const pierce = move === 'sig' && has(a, 'iron'), m = byBody(move) ? 1 : mult(el, b.sp.els), lucky = Math.random() < (has(a, 'star') ? .2 : .07); v *= m * (lucky ? 1.5 : 1);
  if (has(a, 'ember') && a.hp < a.max / 2) v *= 1.25; if (has(a, 'iron') && byBody(move)) v *= 1.2; if (has(b, 'stone') && (move === 'slam' || move === 'sig')) v *= .67; if (has(b, 'frost') && b.fresh) v *= .5; if (b.guard && !pierce) v *= .35;
  const miss = b.dodge ? 'Dodged' : a.blind && Math.random() < .45 ? 'Missed' : has(b, 'gale') && !b.guard && Math.random() < .1 ? 'Slipped past' : ''; return { v: Math.max(1, Math.round(v)), m, lucky, pierce, miss };
}
const winXp = d => Math.round(18 + d.lv * 8 * (1 + d.st * .08));

// ---------- Sound: small synthesised notes, no files ----------
const Sound = {
  ac: null,
  on() { try { this.ac ||= new (window.AudioContext || window.webkitAudioContext)(); if (this.ac.state === 'suspended') this.ac.resume(); } catch {} },
  note(f, at = 0, len = .15, type = 'triangle', vol = .12, to) { if (!this.ac || !S || !S.opts.snd) return; const t = this.ac.currentTime + at, o = this.ac.createOscillator(), g = this.ac.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + len); g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + .012); g.gain.exponentialRampToValueAtTime(.0001, t + len); o.connect(g).connect(this.ac.destination); o.start(t); o.stop(t + len + .02); },
  noise(len = .25, vol = .16, f = 900, at = 0, kind = 'lowpass', to) { if (!this.ac || !S || !S.opts.snd) return; const n = this.ac.sampleRate * len | 0, b = this.ac.createBuffer(1, n, this.ac.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / n); const s = this.ac.createBufferSource(), q = this.ac.createBiquadFilter(), g = this.ac.createGain(); s.buffer = b; q.type = kind; const t0 = this.ac.currentTime + at; q.frequency.setValueAtTime(f, t0); if (to) q.frequency.exponentialRampToValueAtTime(to, t0 + len); if (kind === 'bandpass') q.Q.value = 3; g.gain.value = vol; s.connect(q).connect(g).connect(this.ac.destination); s.start(this.ac.currentTime + at); },
  play(k) { try { const n = (...a) => this.note(...a); ({
    tap: () => n(520, 0, .06, 'triangle', .06), claw: () => { this.noise(.12, .24, 2600); n(190, 0, .1, 'square', .05, 90); }, sig: () => { this.noise(.8, .28, 800); n(90, 0, .8, 'sawtooth', .08, 45); n(700, .1, .4, 'triangle', .06, 1300); }, whoosh: () => this.noise(.3, .3, 500, 0, 'bandpass', 2400), roar: () => { n(130, 0, .6, 'sawtooth', .09, 62); n(97, .03, .6, 'square', .05, 48); this.noise(.55, .16, 700); },
    'b-ember': () => { this.noise(.75, .32, 420, 0, 'lowpass', 1500); for (let i = 0; i < 6; i++) this.noise(.03, .2, 3000, .08 + i * .09); n(82, 0, .7, 'sawtooth', .05, 60); }, 'b-frost': () => { [1568, 2093, 1760, 2637, 2349].forEach((f, i) => n(f, i * .055, .32, 'sine', .06)); this.noise(.4, .12, 5200, 0, 'highpass'); }, 'b-grove': () => { for (let i = 0; i < 7; i++) this.noise(.08, .16, 1500 + i * 260, i * .06, 'bandpass'); [294, 370, 440].forEach((f, i) => n(f, .1 + i * .1, .4, 'triangle', .07)); }, 'b-storm': () => { this.noise(.07, .5, 6000, 0, 'highpass'); this.noise(1, .38, 260, .05); n(1200, 0, .09, 'square', .07, 180); n(56, .06, .8, 'sawtooth', .08, 38); }, 'b-tide': () => { this.noise(.9, .3, 350, 0, 'bandpass', 1500); this.noise(.5, .16, 2600, .3); n(210, 0, .5, 'sine', .08, 420); }, 'b-star': () => { [784, 988, 1175, 1568, 1976].forEach((f, i) => { n(f, i * .08, .6, 'sine', .06); n(f * 1.005, i * .08, .6, 'sine', .04); }); },
    'b-stone': () => { for (let i = 0; i < 4; i++) { this.noise(.18, .42, 240, i * .1); n(70 - i * 6, i * .1, .16, 'square', .07, 40); } }, 'b-iron': () => { for (let i = 0; i < 4; i++) { n(1900 + i * 370, i * .07, .34, 'square', .025); n(2870 + i * 210, i * .07, .4, 'triangle', .04); this.noise(.05, .2, 5000, i * .07, 'highpass'); } }, 'b-venom': () => { for (let i = 0; i < 6; i++) n(150 + (i % 3) * 70, i * .08, .11, 'sine', .11, 320); this.noise(.6, .12, 3600, 0, 'highpass'); }, 'b-gale': () => { this.noise(1.1, .34, 300, 0, 'bandpass', 1900); this.noise(.9, .2, 900, .25, 'bandpass', 420); n(620, .1, .7, 'sine', .03, 900); }, 'b-shade': () => { n(98, 0, 1, 'sine', .13, 52); n(103, 0, 1, 'sine', .11, 55); n(740, .2, .6, 'sine', .025, 330); this.noise(.8, .1, 380); },
    guard: () => { n(330, 0, .12, 'square', .04); n(440, .06, .16, 'triangle', .08); }, hurt: () => n(240, 0, .16, 'square', .06, 110), heart: () => { n(660, 0, .1); n(880, .08, .16); }, miss: () => n(200, 0, .18, 'triangle', .09, 140), faint: () => n(300, 0, .5, 'triangle', .1, 70),
    win: () => [523, 659, 784, 1047].forEach((f, i) => n(f, i * .11, .26)), level: () => [587, 740, 880].forEach((f, i) => n(f, i * .07, .2, 'triangle', .1)), lose: () => [392, 330, 262].forEach((f, i) => n(f, i * .2, .3)), crack: () => { this.noise(.07, .24, 3200); n(900, 0, .05, 'square', .03); },
    evolve: () => [262, 330, 392, 523, 659, 784].forEach((f, i) => n(f, i * .28, .5, 'triangle', .1)), born: () => { [523, 659, 784, 1047, 1319].forEach((f, i) => n(f, i * .09, .7, 'triangle', .11)); this.noise(.6, .12, 5000); }, wind: () => n(110, 0, .5, 'sawtooth', .06, 220),
  })[k]?.(); if (navigator.vibrate && S && S.opts.snd && { claw: 1, hurt: 1, sig: 1, born: 1, crack: 1, 'b-stone': 1, 'b-storm': 1 }[k]) navigator.vibrate(k === 'born' ? 60 : 18); } catch {} },
};

// ---------- Time: tweens advance with the frame clock ----------
let tweens = [];
const tween = (len, fn = () => {}) => new Promise(done => tweens.push({ t: 0, len: len * (calm() ? .7 : 1), fn, done }));
const wait = s => tween(s);
function runTweens(dt) { const now = tweens; tweens = []; for (const w of now) { w.t += dt; const u = Math.min(1, w.t / w.len); w.fn(u); if (u >= 1) w.done(); else tweens.push(w); } }
