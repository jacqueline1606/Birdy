// Birdy Web-App: immer die neueste Version laden, offline die zuletzt geladene zeigen.
// Version wird beim Build eingesetzt; eine neue Version ersetzt den alten Zwischenspeicher.
const VERSION = '__BIRDY_VERSION__';
const CACHE = 'birdy-' + VERSION;
const SHELL = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('birdy-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return; // Wetter usw. immer direkt aus dem Netz
  if (url.pathname.endsWith('.apk') || url.pathname.endsWith('version.json')) return;
  // Netz zuerst (neueste Version), bei fehlender Verbindung aus dem Zwischenspeicher
  e.respondWith(
    fetch(req, {cache: 'no-store'})
      .then(res => { if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); } return res; })
      .catch(() => caches.match(req).then(r => r || caches.match('./index.html')))
  );
});

// Tipp auf eine Erinnerung: Birdy öffnen und zu den Medikamenten springen
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const data = e.notification.data || {};
  e.waitUntil(self.clients.matchAll({type: 'window', includeUncontrolled: true}).then(cs => {
    const c = cs[0];
    if (c) { c.focus(); c.postMessage({type: 'med', ...data}); return; }
    return self.clients.openWindow('./#medi');
  }));
});
