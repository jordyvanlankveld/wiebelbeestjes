# maakt van de online versie een webapp: manifest, icoon, en spelen zonder internet
import json,re
O='/home/user/wiebelbeestjes/online/';h=open(O+'index.html').read()
def E(a,c):
    global h
    assert h.count(a)==1,(h.count(a),a[:80]);h=h.replace(a,c)
h,n=re.subn(r'<link rel="apple-touch-icon"[^>]*>','<link rel="apple-touch-icon" href="icoon-180.png">\n<link rel="manifest" href="manifest.webmanifest">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Wiebelbeestjes">\n<meta name="apple-mobile-web-app-status-bar-style" content="default">',h);assert n==1
E('html,body{height:100%;margin:0}','html,body{height:100%;margin:0;overscroll-behavior:none}')
from datetime import datetime
from zoneinfo import ZoneInfo
nu=datetime.now(ZoneInfo('Europe/Amsterdam'));VERSIE=f"{nu.day} {'jan feb mrt apr mei jun jul aug sep okt nov dec'.split()[nu.month-1]} {nu:%H.%M}"
h=h.replace('</style>','#versie{position:fixed;left:max(12px,env(safe-area-inset-left));top:max(70px,19.5vh);z-index:9;display:none;align-items:center;min-height:40px;max-width:calc(100vw - 110px);padding:4px 14px;border:3px solid #2a1f3d;border-radius:20px;background:#fffdf5;color:#2a1f3d;font-family:inherit;font-weight:700;font-size:15px;line-height:1.2;text-align:left}body:has(#title.on) #versie{display:flex}#versie.bezig{background:#ffcf33;font-size:18px}@media(max-aspect-ratio:1/1){#versie{top:max(12px,env(safe-area-inset-top))}}\n</style>',1)
assert '#versie{' in h
i=h.rindex('</body>');h=h[:i]+'''<button id="versie" tabindex="-1"></button>
<script>{/* webapp: haalt een nieuwe versie op, laat dat zien en start op het beginscherm vanzelf opnieuw */
const V='Versie '+'''+json.dumps(VERSIE)+''',e=document.getElementById('versie'),sw=navigator.serviceWorker,zeg=(t,b)=>{e.textContent=t;e.className=b?'bezig':''};let klaar=0,vraag=0;zeg(V);
const kijk=()=>sw?.controller?.postMessage('kijk'),start=()=>{try{sessionStorage.wbnieuw=1}catch(x){}location.reload()};
if(sw&&location.protocol!='file:'){sw.register('sw.js').then(r=>r.update()).catch(()=>{});sw.addEventListener('message',({data:d})=>{
 if(d.s=='bezig')zeg('Nieuwe versie ophalen… '+Math.round(d.p*100)+'%',1);
 if(d.s=='zelfde'&&!klaar){zeg(vraag?'Dit is de nieuwste versie':V);if(vraag)setTimeout(()=>klaar||zeg(V),4000);vraag=0}
 if(d.s=='mis'&&!klaar){zeg(vraag?'Geen internet':V);if(vraag)setTimeout(()=>klaar||zeg(V),4000);vraag=0}
 if(d.s=='nieuw'){klaar=1;zeg('Nieuwe versie! Tik hier',1);let al=0;try{al=sessionStorage.wbnieuw}catch(x){}if(!al){const i=setInterval(()=>{if(document.getElementById('title').classList.contains('on')){clearInterval(i);start()}},800)}}});
 kijk();document.addEventListener('visibilitychange',()=>document.hidden||kijk());setInterval(()=>document.hidden||kijk(),6e5)}
e.onclick=()=>{if(klaar)return start();vraag=1;zeg('Even kijken…');if(sw?.controller)kijk();else setTimeout(start,300)}}</script>
'''+h[i:]
open(O+'index.html','w').write(h)
json.dump({"id":"./","name":"Wiebelbeestjes","short_name":"Wiebelbeestjes","description":re.search('name="description" content="([^"]+)"',h).group(1),"lang":"nl","start_url":"./","scope":"./","display":"fullscreen","display_override":["fullscreen","standalone"],"orientation":"any","background_color":"#6fc4f0","theme_color":"#6fc4f0","categories":["games","kids"],"icons":[{"src":f"icoon-{n}.png","sizes":f"{n}x{n}","type":"image/png","purpose":p} for n in(192,512) for p in("any","maskable")]},open(O+'manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open(O+'sw.js','w').write('''/* Bewaart het spel op het apparaat, zodat het ook zonder internet werkt.
   Opent altijd meteen de bewaarde versie en kijkt dan of er een nieuwe is; de pagina laat dat zien en start opnieuw. */
const DOOS='wiebelbeestjes-3',KERN=['./','manifest.webmanifest','icoon-180.png','icoon-192.png','icoon-512.png'];
const merk=r=>(r.headers.get('etag')||r.headers.get('last-modified')||'').replace(/^W\\//,'');
const roep=async(s,p)=>{for(const c of await self.clients.matchAll({type:'window'}))c.postMessage({s,p})};
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(DOOS).then(c=>c.addAll(KERN.map(u=>new Request(u,{cache:'reload'})))))});
self.addEventListener('activate',e=>e.waitUntil((async()=>{const k=await caches.keys(),oud=k.filter(x=>x.startsWith('wiebelbeestjes-')&&x!=DOOS);for(const x of oud)await caches.delete(x);await self.clients.claim();})()));
/* de geluidsbestanden die bij een pagina horen */
const lijst=t=>{const m=t.match(/window\\.NAAST=(\\{[^}]*\\})/);return m?Object.values(JSON.parse(m[1])):[]};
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
  const m=/^bytes=(\\d+)-(\\d*)/.exec(e.request.headers.get('range')||'');if(!m)return r;const b=await r.blob(),a=+m[1],z=Math.min(b.size-1,m[2]?+m[2]:b.size-1);
  return new Response(b.slice(a,z+1),{status:206,headers:{'content-type':r.headers.get('content-type')||'audio/mpeg','content-range':'bytes '+a+'-'+z+'/'+b.size,'content-length':String(z-a+1),'accept-ranges':'bytes'}})})())});
''')
