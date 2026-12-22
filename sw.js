const C="stats-morgan-v24",F=["./","index.html","manifest.webmanifest","icon-180.png","icon-192.png","icon-512.png"];
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:"reload"})))))});
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{
 if(e.request.method!=="GET"||new URL(e.request.url).origin!==location.origin)return;
 const cached=()=>caches.match(e.request,{ignoreSearch:true});
 const net=fetch(e.request,{cache:"no-cache"}).then(r=>{if(r.ok){const c=r.clone();caches.open(C).then(x=>x.put(e.request,c))}return r});
 // Réseau lent (gymnase) : après 3 s, on ouvre la copie enregistrée.
 const slow=new Promise(ok=>setTimeout(async()=>ok(await cached()||net),3000));
 e.respondWith(Promise.race([net,slow]).catch(async()=>await cached()||Response.error()));
});
