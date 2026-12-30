// ---------- The installed app: install button and updates ----------
// BUILD is filled in by build.py for the web version. It is empty on the Claude page, where none of this runs.
const BUILD = '/*BUILD*/';
const App = {
  prompt: null, newer: false, ios: /iPhone|iPad|iPod/.test(navigator.userAgent) && !navigator.standalone,
  canInstall() { return !!BUILD && (!!this.prompt || this.ios); },
  install() { if (this.prompt) { const p = this.prompt; this.prompt = null; p.prompt(); return; } Dialog.ask('Put it on your phone', 'Tap the Share button in Safari, then Add to Home Screen.', [['Got it', () => {}]]); },
  // A new version only swaps in on the title or the map, where everything is already saved, never in a battle.
  calmMoment() { return (scene === SCENES.title || scene === SCENES.map) && !Dialog.d && !Move.el; },
  start() {
    if (!BUILD) return; addEventListener('beforeinstallprompt', e => { e.preventDefault(); this.prompt = e; }); addEventListener('appinstalled', () => { this.prompt = null; try { navigator.storage.persist(); } catch {} });
    try { if (matchMedia('(display-mode: standalone)').matches && navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {}); } catch {} // ask the phone not to clear the save
    const sw = navigator.serviceWorker; if (!sw || location.protocol !== 'https:') return;
    sw.addEventListener('message', e => { const b = e.data && e.data.skyclutch; if (typeof b === 'string' && b !== BUILD) this.newer = true; });
    setInterval(() => { if (this.newer && this.calmMoment()) { this.newer = false; location.reload(); } }, 700);
    sw.register('/*ROOT*/sw.js', { scope: '/*ROOT*/' }).then(r => { document.addEventListener('visibilitychange', () => { if (!document.hidden) r.update().catch(() => {}); }); return r.update(); }).catch(() => {});
  },
};
