// Skyclutch service worker. build.py fills in the build name, so every release is a new one.
// One worker looks after the whole site: the main page and each game's own page.
// Online, the page is always asked for fresh. With no connection (or a very slow one) the saved copy opens.
const BUILD = 'f96f21ddc3', CACHE = 'skyclutch-' + BUILD;
const CORE = ["index.html", "battle/index.html", "manifest.webmanifest", "icons/icon-192.png", "icons/icon-512.png"];
const pageOf = url => { let p = url.pathname.slice(new URL('./', location).pathname.length); if (!p || p.endsWith('/')) p += 'index.html'; return CORE.includes(p) ? p : 'index.html'; };
const put = (key, r) => { const c = r.clone(); return caches.open(CACHE).then(k => k.put(key, c)).catch(() => {}); };
const kept = key => caches.open(CACHE).then(k => k.match(key));
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('skyclutch-') && k !== CACHE) await caches.delete(k);
  await self.clients.claim(); for (const c of await self.clients.matchAll({ type: 'window' })) c.postMessage({ skyclutch: BUILD });
})()));
self.addEventListener('fetch', e => {
  const q = e.request, url = new URL(q.url); if (q.method !== 'GET' || url.origin !== location.origin) return;
  if (q.mode === 'navigate') {
    const key = pageOf(url), old = () => kept(key), net = fetch(q.url, { cache: 'no-cache' }).then(r => { if (r.ok) e.waitUntil(put(key, r)); return r; });
    const late = new Promise(done => setTimeout(done, 5000)).then(old).then(r => r || net);
    e.respondWith(Promise.race([net, late]).then(r => r.ok ? r : old().then(k => k || r)).catch(() => old().then(k => k || Response.error()))); return;
  }
  e.respondWith(kept(q).then(k => k || fetch(q)));
});
