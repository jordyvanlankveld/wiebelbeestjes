/* Bewaart het spel op het apparaat, zodat het ook zonder internet werkt.
   Opent altijd meteen de bewaarde versie en kijkt daarna of er een nieuwe is; die zie je de volgende keer. */
const DOOS='wiebelbeestjes-1',KERN=['./','manifest.webmanifest','icoon-180.png','icoon-192.png','icoon-512.png'];
const merk=r=>(r.headers.get('etag')||r.headers.get('last-modified')||'').replace(/^W\//,'');
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(DOOS).then(c=>c.addAll(KERN)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('wiebelbeestjes-')&&x!=DOOS).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
async function ververs(){try{const c=await caches.open(DOOS),oud=await c.match('./'),kop=await fetch('./',{method:'HEAD',cache:'no-store'});if(!kop.ok||oud&&merk(oud)==merk(kop))return;const r=await fetch('./',{cache:'reload'});if(r.ok)await c.put('./',r)}catch(e){}}
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;
 if(e.request.mode=='navigate'){e.waitUntil(ververs());e.respondWith(caches.match('./').then(r=>r||fetch(e.request)))}
 else e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});
