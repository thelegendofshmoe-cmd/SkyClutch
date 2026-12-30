// The service worker of this site (Lanternkin, first called Skyclutch: the old name stays in saves and caches, so nothing is lost). build.py fills in the build name, so every release is a new one.
// One worker looks after the whole site. The battle game's page is left alone unless it is on the list (CORE), so it never mixes with the app.
// Online, the page is always asked for fresh. With no connection (or a very slow one) the saved copy opens.
const BUILD = '1cf0fece92', CACHE = 'skyclutch-' + BUILD;
const CORE = ["index.html", "manifest.webmanifest", "icons/icon-192.png", "icons/icon-512.png", "adventure/index.html"];
const EXTRA = ["adventure/art.js?b=f1ffc56bcd", "adventure/art2.js?b=bc2ceedc36"]; // big files, named by their contents (art.js?b=...), so an unchanged one is kept from release to release
const pageOf = url => { let p = url.pathname.slice(new URL('./', location).pathname.length); if (!p || p.endsWith('/')) p += 'index.html'; return CORE.includes(p) ? p : 'index.html'; };
const apart = url => !CORE.includes('battle/index.html') && url.pathname.startsWith(new URL('./battle', location).pathname);
const isExtra = url => EXTRA.some(u => new URL(u, new URL('./', location)).href === url.href);
const put = async (key, r) => { try { if ((await r.clone().text()).includes(BUILD)) await (await caches.open(CACHE)).put(key, r); } catch {} }; // only pages of this same release
const kept = (key, any) => caches.open(CACHE).then(k => k.match(key, { ignoreSearch: !!any }));
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE.map(u => new Request(u, { cache: 'reload' }))).then(() => Promise.all(EXTRA.map(async u => { try { const r = await caches.match(u) || await fetch(u); if (r.ok) await c.put(u, r); } catch {} })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('skyclutch-') && k !== CACHE) await caches.delete(k);
  await self.clients.claim(); for (const c of await self.clients.matchAll({ type: 'window' })) c.postMessage({ skyclutch: BUILD });
})()));
self.addEventListener('fetch', e => {
  const q = e.request, url = new URL(q.url); if (q.method !== 'GET' || url.origin !== location.origin || apart(url)) return;
  if (q.mode === 'navigate') {
    const key = pageOf(url), old = () => kept(key), net = fetch(q.url, { cache: 'no-cache' }).then(r => { if (r.ok) e.waitUntil(put(key, r.clone())); return r; });
    const late = new Promise(done => setTimeout(done, 5000)).then(old).then(r => r || net);
    e.respondWith(Promise.race([net, late]).then(r => r.ok ? r : old().then(k => k || r)).catch(() => old().then(k => k || Response.error()))); return;
  }
  e.respondWith(kept(q).then(k => k || fetch(q).then(r => { if (r.ok && isExtra(url)) { const c = r.clone(); e.waitUntil(caches.open(CACHE).then(k => k.put(q.url, c)).catch(() => {})); } return r; }).catch(() => kept(q, true).then(o => o || Response.error()))));
});
