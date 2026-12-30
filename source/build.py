"""Fabrique l'appli installable, à la racine du dépôt, à partir de source/index.html."""
import re,json,hashlib,pathlib
here=pathlib.Path(__file__).resolve().parent
s=(here/'index.html').read_text()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
s=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>\n','',s)
r('content="width=device-width,initial-scale=1">','''content="width=device-width,initial-scale=1,viewport-fit=cover">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
<meta name="theme-color" content="#2c0f4a">
<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black"><meta name="apple-mobile-web-app-title" content="KagikGymGirl">
<meta name="robots" content="noindex">''')
r('<style>','''<style>
@font-face{font-family:Outfit;src:url(fonts/outfit-latin-wght-normal.woff2) format("woff2");font-weight:100 900;font-display:swap}
@font-face{font-family:Unbounded;src:url(fonts/unbounded-latin-wght-normal.woff2) format("woff2");font-weight:200 900;font-display:swap}''')
r('.top{background:var(--field)}','.top{background:var(--field);padding-top:env(safe-area-inset-top,0px)}')
r('</script></body>',"if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});\n</script></body>")
d=here.parent;(d/'index.html').write_text(s)
(d/'manifest.webmanifest').write_text(json.dumps({"id":"./","name":"KagikGymGirl","short_name":"KagikGymGirl","description":"Mon carnet de musculation","lang":"fr","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#0a060e","theme_color":"#2c0f4a","icons":[{"src":f"icon-{n}.png","sizes":f"{n}x{n}","type":"image/png","purpose":p} for n in(192,512) for p in("any","maskable")]},ensure_ascii=False,indent=1))
v=hashlib.sha256(s.encode()).hexdigest()[:10]
(d/'sw.js').write_text('''// Garde l'appli sur le téléphone pour l'utiliser sans internet.
const C='kagik-%s',F=['./','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png','fonts/outfit-latin-wght-normal.woff2','fonts/unbounded-latin-wght-normal.woff2'];
addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('kagik-')&&n!==C).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  if(r.mode==='navigate')e.respondWith(caches.match('./').then(hit=>{const net=fetch(r).then(x=>{if(x.ok){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put('./',y)))}return x});if(hit){net.catch(()=>{});return hit}return net}));
  else e.respondWith(caches.match(r).then(h=>h||fetch(r)))});
'''%v)
(d/'.nojekyll').write_text('')
