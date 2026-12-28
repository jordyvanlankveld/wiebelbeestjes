/* Bewaart het spel op het apparaat, zodat het ook zonder internet werkt.
   Opent altijd meteen de bewaarde versie en kijkt dan of er een nieuwe is; de pagina laat dat zien en start opnieuw. */
const DOOS='wiebelbeestjes-3',KERN=['./','manifest.webmanifest','icoon-180.png','icoon-192.png','icoon-512.png'];
const merk=r=>(r.headers.get('etag')||r.headers.get('last-modified')||'').replace(/^W\//,'');
const roep=async(s,p)=>{for(const c of await self.clients.matchAll({type:'window'}))c.postMessage({s,p})};
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(DOOS).then(c=>c.addAll(KERN.map(u=>new Request(u,{cache:'reload'})))))});
self.addEventListener('activate',e=>e.waitUntil((async()=>{const k=await caches.keys(),oud=k.filter(x=>x.startsWith('wiebelbeestjes-')&&x!=DOOS);for(const x of oud)await caches.delete(x);await self.clients.claim();})()));
/* de geluidsbestanden die bij een pagina horen */
const lijst=t=>{const m=t.match(/window\.NAAST=(\{[^}]*\})/);return m?Object.values(JSON.parse(m[1])):[]};
const lees=async(r,op)=>{const l=r.body.getReader(),d=[];for(;;){const{done,value}=await l.read();if(done)break;d.push(value);op?.(value.length)}return new Blob(d,{type:r.headers.get('content-type')||''})};
const kopje=r=>{const H=new Headers;for(const k of['content-type','etag','last-modified'])if(r.headers.get(k))H.set(k,r.headers.get(k));return{headers:H}};
let loopt=null;
async function haal(){try{const c=await caches.open(DOOS),oud=await c.match('./'),kop=await fetch('./',{method:'HEAD',cache:'no-store'});if(!kop.ok)return roep('mis');
 if(oud&&merk(oud)==merk(kop)){/* zelfde versie: geluid dat nog mist stilletjes bewaren en oud geluid opruimen */
  const L=lijst(await oud.text());roep('zelfde');for(const f of L)if(!await c.match(f)){const r=await fetch(f);if(r.status==200)await c.put(f,r)}
  for(const q of await c.keys()){const n=q.url.split('/').pop();if(n.endsWith('.mp3')&&!L.includes(n))await c.delete(q)}return}
 roep('bezig',0);const r=await fetch('./',{cache:'reload'});if(!r.ok)return roep('mis');const b=await lees(r),mis=[];for(const f of lijst(await b.text()))if(!await c.match(f))mis.push(f);
 /* eerst het nieuwe geluid, dan pas de nieuwe pagina: zo passen ze altijd bij elkaar */
 const R=[];let maat=1,n=0,t=0;for(const f of mis){const q=await fetch(f);if(!q.ok)return roep('mis');maat+=+q.headers.get('content-length')||3e6;R.push([f,q])}
 for(const[f,q]of R)await c.put(f,new Response(await lees(q,k=>{n+=k;if(Date.now()-t>300){t=Date.now();roep('bezig',Math.min(.99,n/maat))}}),kopje(q)));
 await c.put('./',new Response(b,kopje(r)));await roep('nieuw')}catch(e){roep('mis')}}
const ververs=()=>loopt||(loopt=haal().finally(()=>loopt=null));
self.addEventListener('message',e=>{if(e.data=='kijk')e.waitUntil(ververs())});
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;
 if(e.request.mode=='navigate')e.respondWith(caches.match('./').then(r=>r||fetch(e.request)));
 else e.respondWith((async()=>{const r=await caches.match(u.pathname);if(!r)return fetch(e.request);
  /* Safari vraagt een liedje in stukjes op */
  const m=/^bytes=(\d+)-(\d*)/.exec(e.request.headers.get('range')||'');if(!m)return r;const b=await r.blob(),a=+m[1],z=Math.min(b.size-1,m[2]?+m[2]:b.size-1);
  return new Response(b.slice(a,z+1),{status:206,headers:{'content-type':r.headers.get('content-type')||'audio/mpeg','content-range':'bytes '+a+'-'+z+'/'+b.size,'content-length':String(z-a+1),'accept-ranges':'bytes'}})})())});
