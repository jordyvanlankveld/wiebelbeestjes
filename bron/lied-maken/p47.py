D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/';h=open(D+'v46.html').read()
def E(a,c):
    global h
    assert h.count(a)==1,(h.count(a),a[:90]);h=h.replace(a,c)
E('<script src="liedjes.js"></script>','<script src="liedjes.js"></script>\n<script src="stem.js"></script>')
E("a=new Audio(L.f);","a=new Audio(bron(L.f));");E("await(await fetch(L.f)).blob()","new Blob([await haal(L.f)],{type:'audio/mpeg'})")
a=h.index("if(S.mute||!vo)return;zacht=");e=h.index("\nfunction rumble",a)
h=h[:a]+"if(S.mute||praat(t)||!vo)return;zacht=performance.now()+500+t.length*75;try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t.replace('-',' '));u.voice=vo;u.lang=vo.lang;u.rate=.95;u.pitch=1.2;speechSynthesis.speak(u)}catch(e){}}"+h[e:]
E("let mt,zacht=0;","""let mt,zacht=0;
/* De spelstem: elke zin wordt gelegd met ingesproken stukjes uit stem.mp3. Lukt dat niet, dan leest de stem van de computer voor. */
let stemB=null,stemWeg=0,spr=0,klinkt=[];const SK=Object.keys(STEM).sort((a,b)=>b.length-a.length),stuk=new Map(),even=ms=>new Promise(r=>setTimeout(r,ms));
const stemP=haal('stem.mp3').then(b=>{stemB=b},()=>{stemWeg=1});
function zin(t){const o=[];let i=0;while(i<t.length){if(' !?.,'.includes(t[i])){i++;continue}const k=SK.find(x=>t.startsWith(x,i));if(!k)return null;o.push(k);i+=k.length}return o}
function laad(k){if(!stuk.has(k)){const[a,l,d]=STEM[k];stuk.set(k,ac.decodeAudioData(stemB.slice(a,a+l)).then(b=>{const x=b.getChannelData(0),n=x.length;let i=0;while(i<n&&Math.abs(x[i])<.004)i++;const s=Math.min(.09,Math.max(0,i/b.sampleRate-.004));return{b,s,d:Math.min(d,b.duration-s)}}))}return stuk.get(k)}
function stil(){spr++;for(const n of klinkt)try{n.stop()}catch(e){}klinkt=[]}
function praat(t){if(stemWeg)return 0;const k=zin(t);if(!k)return 0;stil();const n=spr,rust=x=>/[!?.]$/.test(x)?.12:x=='Super-'?0:.025;
 (async()=>{try{if(!stemB)await Promise.race([stemP,even(1800)]);wake();if(ac.state!='running')await Promise.race([ac.resume(),even(500)]);if(!stemB||n!=spr||ac.state!='running')return;
  const L=await Promise.all(k.map(laad));if(n!=spr||S.mute)return;let w=ac.currentTime+.02;L.forEach((b,j)=>{const s=ac.createBufferSource();s.buffer=b.b;s.connect(mg);s.start(w,b.s,b.d);klinkt.push(s);w+=b.d+rust(k[j])});zacht=performance.now()+(w-ac.currentTime)*1000+150}catch(e){}})();return 1}""")
E("let mus=null,lk='';","""/* in de versie van een bestand zitten de geluiden als tekst in BIJ; anders staan ze ernaast */
const haal=async f=>{if(window.BIJ&&BIJ[f])return Uint8Array.from(atob(BIJ[f]),c=>c.charCodeAt(0)).buffer;const r=await fetch(f);if(!r.ok)throw Error(f);return r.arrayBuffer()},bronnen={},bron=f=>window.BIJ&&BIJ[f]?bronnen[f]??=URL.createObjectURL(new Blob([Uint8Array.from(atob(BIJ[f]),c=>c.charCodeAt(0))],{type:'audio/mpeg'})):f;
let mus=null,lk='';""")
E("if(S.mute)try{speechSynthesis.cancel()}catch(e){}","if(S.mute){stil();try{speechSynthesis.cancel()}catch(e){}}")
open(O+'index.html','w').write(h)
