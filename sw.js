// Service worker mínimo: permite instalar el catálogo como app. No guarda nada en caché para que siempre se vea el stock real.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', () => {});
