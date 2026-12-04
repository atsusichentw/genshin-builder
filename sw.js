// Service Worker：離線快取
// 更新網站內容時請把 VERSION 加一，舊快取會自動清除。
const VERSION = 'v4';
const CACHE = 'gtb-' + VERSION;

const CORE = [
  './',
  'index.html',
  'css/style.css',
  'js/i18n.js',
  'js/characters.js',
  'js/teams.js',
  'js/solver.js',
  'js/app.js',
  'manifest.webmanifest',
  'assets/icons/icon-192.png',
  'assets/icons/icon-512.png',
  'assets/icons/maskable-512.png',
  'assets/icons/apple-touch-icon.png',
  'assets/icons/favicon-48.png',
];

// 從角色資料取得所有頭像路徑，一起預先快取
self.window = self;
importScripts('js/characters.js');
const AVATARS = [...new Set((self.CHARACTERS || []).map((c) => c.img))];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await cache.addAll(CORE.map((u) => new Request(u, { cache: 'reload' })));
    // 頭像逐一加入，單張失敗不影響安裝
    await Promise.all(AVATARS.map((u) => cache.add(u).catch(() => {})));
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k.startsWith('gtb-') && k !== CACHE).map((k) => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // 圖片：快取優先
  if (url.pathname.includes('/assets/')) {
    event.respondWith((async () => {
      const hit = await caches.match(req, { ignoreSearch: true });
      if (hit) return hit;
      const res = await fetch(req);
      if (res.ok) (await caches.open(CACHE)).put(req, res.clone());
      return res;
    })());
    return;
  }

  // 頁面與程式：網路優先（保持最新），離線時用快取
  event.respondWith((async () => {
    try {
      const res = await fetch(req);
      if (res.ok) (await caches.open(CACHE)).put(req, res.clone());
      return res;
    } catch (e) {
      const hit = await caches.match(req, { ignoreSearch: true }) ||
        (req.mode === 'navigate' ? await caches.match('index.html') : undefined);
      if (hit) return hit;
      throw e;
    }
  })());
});
