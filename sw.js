// PUNCH TOWER service worker: the game opens and plays offline.
// Game files: network first (so updates show up), falling back to the cached copy.
// Fonts: cache first. The ranking server (Supabase) is never cached.
const CACHE = 'punch-tower-v403';
const MUSIC = 'punch-tower-music';   // bought LPs (v365): written by the page, kept across versions
const CORE = ['/', '/index.html', '/manifest.webmanifest', '/icons/icon-192.png', '/icons/icon-512.png', '/icons/apple-touch-icon.png', '/art/sfx/extinguisher.mp3', '/art/sfx/breaker.mp3', '/art/sfx/boss_down.mp3', '/art/sfx/coin.mp3', '/art/smash_fist.png?v=364', '/art/rocket_fist_fly.png?v=242', '/art/rocket_fist_up.png?v=242', '/art/drill_up.png?v=242', '/art/drill_spin.png?v=242', '/art/launch.png?v=229', '/art/title_fire.png?v=390', '/art/title_ko.png?v=394'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== MUSIC).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.hostname.endsWith('supabase.co')) return;            // live ranking: always network
  const isFont = /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if (isFont) {
    e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(res => {
      const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res;
    })));
    return;
  }
  if (url.origin !== location.origin) return;
  if (url.pathname.startsWith('/art/bgm/')) return;            // LP tunes: the page keeps the bought ones itself
  e.respondWith(fetch(req).then(res => {
    const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res;
  }).catch(() => caches.match(req).then(hit => hit || caches.match('/index.html'))));
});
