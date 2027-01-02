# veel minder geheugen (iPhone), en niet meer inzoomen bij dubbeltikken
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p61.py').read())
def B(a,c,n=1):
    global b
    assert b.count(a)==n,(b.count(a),a);b=b.replace(a,c)
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a);h=h.replace(a,c)
i=b.index("function bake(g,ao=1.3){");j=b.index("/* ---------- de beestjes: allemaal zelf bedacht")
b=b[:i]+"""/* voegt alle vormen van een groep samen. Hoekpunten worden gedeeld en richting en kleur staan in bytes: dat scheelt ruim vier vijfde van het geheugen */
function bake(g,ao=1.3){const by={};for(const o of[...g.children]){if(o.isMesh&&o.userData.c){o.updateMatrix();(by[o.userData.k]??=[]).push(o);g.remove(o)}else if(o.isGroup)bake(o,0)}
 const v=V3(),nm=new TH.Matrix3();
 for(const k in by){let n=0,ni=0;for(const{geometry:e}of by[k]){const c=e.attributes.position.count;n+=c;ni+=e.index?e.index.count:c}
  const P=new Float32Array(n*3),N=new Int8Array(n*4),Q=new Uint8Array(n*4),I=n>65535?new Uint32Array(ni):new Uint16Array(ni);let i=0,ii=0;
  for(const o of by[k]){const e=o.geometry,p=e.attributes.position,q=e.attributes.normal,x=e.index,c=p.count;nm.getNormalMatrix(o.matrix);shade.set(o.userData.c);
   for(let j=0;j<c;j++){v.fromBufferAttribute(p,j).applyMatrix4(o.matrix);const a=i+j,f=(ao&&k=='m'?.72+.28*Math.min(1,Math.max(0,v.y/ao)):1)*255;P[a*3]=v.x;P[a*3+1]=v.y;P[a*3+2]=v.z;v.fromBufferAttribute(q,j).applyMatrix3(nm).normalize();N[a*4]=Math.round(v.x*127);N[a*4+1]=Math.round(v.y*127);N[a*4+2]=Math.round(v.z*127);Q[a*4]=Math.round(shade.r*f);Q[a*4+1]=Math.round(shade.g*f);Q[a*4+2]=Math.round(shade.b*f);Q[a*4+3]=255}
   if(x)for(let j=0;j<x.count;j++)I[ii++]=i+x.array[j];else for(let j=0;j<c;j++)I[ii++]=i+j;i+=c}
  const G=new TH.BufferGeometry();G.setAttribute('position',new TH.BufferAttribute(P,3));G.setAttribute('normal',new TH.BufferAttribute(N,4,true));G.setAttribute('color',new TH.BufferAttribute(Q,4,true));G.setIndex(new TH.BufferAttribute(I,1));const m=new TH.Mesh(G,MAT[k]);m.castShadow=k!='t'&&k!='e';m.receiveShadow=k=='m';g.add(m)}return g}
/* geeft het geheugen van een beestje dat weg is terug aan de videokaart */
const vrij=g=>g&&g.traverse(m=>{const e=m.geometry;if(e&&e!=SG&&e!=SM&&e!=SL)e.dispose();if(m.isInstancedMesh)m.dispose()});
"""+b[j:]
E("sc.remove(o);size();return k.toDataURL()","sc.remove(o);vrij(o);size();const u=k.toDataURL();k.width=k.height=0;return u")
E("const drop=m=>{SC.remove(m.g);","const drop=m=>{SC.remove(m.g);vrij(m.g);")
E("function setBud(){if(bud)SC.remove(bud);","function setBud(){if(bud){SC.remove(bud);vrij(bud)}")
# ingesproken stukjes: alleen de laatste tachtig blijven uitgepakt in het geheugen
E("function laad(k){if(!stuk.has(k)){","function laad(k){if(stuk.has(k)){const v=stuk.get(k);stuk.delete(k);stuk.set(k,v)}else{while(stuk.size>80)stuk.delete(stuk.keys().next().value);")
E("sun.shadow.mapSize.set(2048,2048);","{const q=Math.min(innerWidth,innerHeight)<500?1024:2048;sun.shadow.mapSize.set(q,q)}")
# niet inzoomen
E('<meta name="viewport" content="width=device-width,initial-scale=1">','<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">')
h=h.replace("touch-action:manipulation","touch-action:pan-x pan-y")
E("html,body{height:100%;margin:0}","html,body{height:100%;margin:0}:where(*){touch-action:pan-x pan-y}")
E("/* ---------- geluid en stem ---------- */","""/* nooit inzoomen: niet met dubbeltikken en niet met twee vingers */
for(const n of['gesturestart','gesturechange','dblclick'])document.addEventListener(n,e=>e.preventDefault(),{passive:false});
document.addEventListener('touchmove',e=>{if(e.touches.length>1&&e.cancelable)e.preventDefault()},{passive:false});
/* ---------- geluid en stem ---------- */""")
# online staan de geluiden in bestanden met de versie in de naam
E("const haal=async f=>{if(window.BIJ&&BIJ[f])return Uint8Array.from(atob(BIJ[f]),c=>c.charCodeAt(0)).buffer;const r=await fetch(f);","const haal=async f=>{if(window.BIJ&&BIJ[f])return Uint8Array.from(atob(BIJ[f]),c=>c.charCodeAt(0)).buffer;const r=await fetch(window.NAAST?.[f]||f);")
E("{type:'audio/mpeg'})):f;","{type:'audio/mpeg'})):window.NAAST?.[f]||f;")
open(O+'beestjes.js','w').write(b);open(O+'index.html','w').write(h)
