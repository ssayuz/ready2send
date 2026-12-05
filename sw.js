const V='r2s-2026-12-05';const F=["/", "/index.html", "/photo.html", "/shrink.html", "/hide.html", "/pdf.html", "/guide/index.html", "/guide/photo-size.html", "/guide/id-copy.html", "/guide/print-4x6.html", "/about.html", "/privacy.html", "/terms.html", "/contact.html", "/css/app.css", "/js/config.js", "/js/common.js", "/js/photo.js", "/js/shrink.js", "/js/hide.js", "/js/pdf.js", "/icon.svg"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(V).then(x=>x.put(r,c));return res}).catch(()=>caches.match(r,{ignoreSearch:true})))});
