// ---------- Carrying a saved game to another copy of Skyclutch ----------
// Each copy (the web link, the installed app, the Claude page) keeps its own save. A code of plain text moves one across.
const BACKUP = KEY + '.before'; // the game that a loaded code replaced, kept so it can be brought back
const SaveCode = {
  sum(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return (h >>> 0).toString(36); },
  make(s) { const { early, ...rest } = s, b = btoa(unescape(encodeURIComponent(JSON.stringify(rest)))).replace(/=+$/, ''); return `SKY1.${b}.${this.sum(b)}`; },
  read(t) { // returns { save } or { why }, and never changes anything
    t = String(t || '').replace(/\s+/g, ''); if (!t) return { why: 'Paste your code in the box first.' };
    const at = t.indexOf('SKY1.'); if (at < 0) return { why: 'That isn’t a Skyclutch code. A code starts with SKY1.' };
    const m = /^SKY1\.([A-Za-z0-9+/]+)\.([a-z0-9]+)/.exec(t.slice(at)); if (!m || this.sum(m[1]) !== m[2]) return { why: 'Part of the code is missing. Copy the whole code again and paste it here.' };
    try { const s = tidy(JSON.parse(decodeURIComponent(escape(atob(m[1]))))); if (s) return { save: s }; } catch {} return { why: 'This code is from a version this copy can’t read. Open both copies while online so they update, then try again.' };
  },
};
const count = s => `${s.dragons.length} dragon${s.dragons.length === 1 ? '' : 's'}, best level ${Math.max(...s.dragons.map(d => d.lv))}`;
const Move = {
  el: null,
  open() {
    if (this.el) return; const box = this.el = document.createElement('div'); box.id = 'move'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-labelledby', 'moveT'); let old = null; try { old = tidy(JSON.parse(localStorage.getItem(BACKUP))); } catch {}
    box.innerHTML = `<div class="card"><h1 id="moveT">Move a saved game</h1>
      <section id="moveOut"><h2>Take this game somewhere else</h2><p id="moveHas"></p><button id="moveCopy">Copy my code</button><textarea id="moveMine" readonly rows="3" aria-label="Your code" hidden></textarea><p id="moveSaid" role="status"></p></section>
      <section><h2>Bring a game here</h2><p>Copy the code in the other Skyclutch, then paste it here.</p><textarea id="moveIn" rows="3" aria-label="Paste a code" placeholder="SKY1…" autocomplete="off" autocapitalize="none" spellcheck="false"></textarea><button id="moveLoad">Load this game</button><p id="moveNote" role="status"></p></section>
      <button id="moveBack" class="quiet">Bring back the game I had before</button><button id="moveShut" class="quiet">Close</button></div>`;
    document.body.append(box); const $ = id => box.querySelector('#' + id), note = $('moveNote'), load = $('moveLoad'), inn = $('moveIn'); let sure = '';
    $('moveOut').hidden = !S; if (S) $('moveHas').textContent = `This copy has ${count(S)}. It stays here too.`; $('moveBack').hidden = !old;
    $('moveCopy').onclick = () => { const c = SaveCode.make(S), t = $('moveMine'); t.hidden = false; t.value = c; t.focus(); t.select(); const said = $('moveSaid'), no = () => { said.textContent = 'Hold your finger on the code above, pick Select all, then Copy.'; }; try { navigator.clipboard.writeText(c).then(() => { said.textContent = 'Copied. Open the other Skyclutch and paste it under Bring a game here.'; }, no); } catch { no(); } };
    inn.oninput = () => { sure = ''; load.textContent = 'Load this game'; note.textContent = ''; };
    load.onclick = () => { const r = SaveCode.read(inn.value); if (r.why) { note.textContent = r.why; return; } if (S && sure !== inn.value) { sure = inn.value; note.textContent = `The code holds ${count(r.save)}. It takes the place of the game here, with ${count(S)}.`; load.textContent = 'Yes, load it'; return; } this.take(r.save); };
    $('moveBack').onclick = () => this.take(old); $('moveShut').onclick = () => this.shut(); box.onkeydown = e => { if (e.key === 'Escape') this.shut(); e.stopPropagation(); }; (S ? $('moveCopy') : inn).focus({ preventScroll: true });
  },
  shut() { if (this.el) this.el.remove(); this.el = null; canvas.focus?.({ preventScroll: true }); },
  take(s) {
    try { if (S) localStorage.setItem(BACKUP, JSON.stringify(S)); else localStorage.removeItem(BACKUP); } catch {}
    S = s; if (Cloud.state === 'looking' || Cloud.state === 'slow') S.early = true; save(); this.shut(); go('map'); Sound.play('win'); Dialog.ask('Welcome back', `Your game is here, with ${count(S)}.`, [['Play', () => {}]]);
  },
};
