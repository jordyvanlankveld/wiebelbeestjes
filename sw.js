/* Bewaart het spel op het apparaat, zodat het ook zonder internet werkt.
   Opent altijd meteen de bewaarde versie en kijkt dan of er een nieuwe is; de pagina laat dat zien en start opnieuw. */
const DOOS='wiebelbeestjes-2',KERN=['./','manifest.webmanifest','icoon-180.png','icoon-192.png','icoon-512.png'];
const merk=r=>(r.headers.get('etag')||r.headers.get('last-modified')||'').replace(/^W\//,'');
const roep=async(s,p)=>{for(const c of await self.clients.matchAll({type:'window'}))c.postMessage({s,p})};
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(DOOS).then(c=>c.addAll(KERN.map(u=>new Request(u,{cache:'reload'})))))});
self.addEventListener('activate',e=>e.waitUntil((async()=>{const k=await caches.keys(),oud=k.filter(x=>x.startsWith('wiebelbeestjes-')&&x!=DOOS);for(const x of oud)await caches.delete(x);await self.clients.claim();})()));
let loopt=null;
async function haal(){try{const c=await caches.open(DOOS),oud=await c.match('./'),kop=await fetch('./',{method:'HEAD',cache:'no-store'});if(!kop.ok)return roep('mis');if(oud&&merk(oud)==merk(kop))return roep('zelfde');
 roep('bezig',0);const maat=oud?(await oud.blob()).size:16e6,r=await fetch('./',{cache:'reload'});if(!r.ok)return roep('mis');const l=r.body.getReader(),d=[];let n=0,t=0;for(;;){const{done,value}=await l.read();if(done)break;d.push(value);n+=value.length;if(Date.now()-t>300){t=Date.now();roep('bezig',Math.min(.99,n/maat))}}
 const H=new Headers;for(const k of['content-type','etag','last-modified'])if(r.headers.get(k))H.set(k,r.headers.get(k));await c.put('./',new Response(new Blob(d),{headers:H}));await roep('nieuw')}catch(e){roep('mis')}}
const ververs=()=>loopt||(loopt=haal().finally(()=>loopt=null));
self.addEventListener('message',e=>{if(e.data=='kijk')e.waitUntil(ververs())});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;
 if(e.request.mode=='navigate')e.respondWith(caches.match('./').then(r=>r||fetch(e.request)));
 else e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});
