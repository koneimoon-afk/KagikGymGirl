// Garde l'appli sur le téléphone pour l'utiliser sans internet.
const C='kagik-aaf71cca96',F=['./','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png','fonts/outfit-latin-wght-normal.woff2','fonts/unbounded-latin-wght-normal.woff2'];
addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('kagik-')&&n!==C).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  if(r.mode==='navigate')e.respondWith(caches.match('./').then(hit=>{const net=fetch(r).then(x=>{if(x.ok){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put('./',y)))}return x});if(hit){net.catch(()=>{});return hit}return net}));
  else e.respondWith(caches.match(r).then(h=>h||fetch(r)))});
