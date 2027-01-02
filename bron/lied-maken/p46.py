D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
h=open(D+'v45.html').read()
def E(a,c):
    global h
    assert h.count(a)==1,(h.count(a),a[:110]);h=h.replace(a,c)
E("#duik{position:fixed;","""#lkies{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:4vw;padding:16vh 4vw 6vh;flex-wrap:wrap}
#lkies .btn{flex-direction:column;width:min(38vw,46vh);aspect-ratio:1;border-radius:44px;font-size:clamp(22px,5vh,42px);gap:2vh;line-height:1.05}#lkies svg{width:min(18vw,22vh);height:min(18vw,22vh)}#lkies .rap{background:#c9a0ff}
#ltekst{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(5vh + 84px);width:max-content;max-width:94vw;background:var(--w);border:5px solid var(--k);border-radius:30px;padding:8px 26px 10px;text-align:center;font-weight:900;font-size:clamp(20px,5.2vh,44px);line-height:1.2}
#ltekst span{color:#b9aecb;transition:color .12s}#ltekst span.nu{color:var(--k)}#ltekst span.top{color:#e0336b}#ltekst small{display:block;font-size:.55em;color:#8d80a3}
#lknop{position:absolute;left:0;right:0;bottom:3vh;display:flex;gap:16px;justify-content:center}#lknop .btn{min-height:64px;font-size:clamp(18px,3.4vh,28px);padding:6px 24px}#lknop svg{width:36px;height:36px}#lspring{background:var(--r);color:#fff}
#lied.kies #ltekst,#lied.kies #lknop,#lied:not(.kies) #lkies{display:none}#lied .nm.pop{animation:lpop .28s}@keyframes lpop{0%{transform:scale(.6)}60%{transform:scale(1.18)}}
#mz.speelt{animation:puls .24s infinite alternate}
#duik{position:fixed;""")
E('<span>Spelen</span></button></div>','<span>Spelen</span></button><button class="btn" id="lgo" style="display:none"></button></div>')
E('</main>','<section class="s kies" id="lied"><h2 class="nm" id="ltit"></h2><div id="lkies"></div><div id="ltekst"></div><div id="lknop"><button class="btn" id="lstop"></button><button class="btn" id="lspring"></button><button class="btn" id="lmee"></button></div></section>\n</main>')
E('<button class="btn" id="snd"','<button class="btn" id="mz" aria-label="Liedjes"></button><button class="btn" id="snd"')
E('<script src="beestjes.js"></script>','<script src="beestjes.js"></script>\n<script src="liedjes.js"></script>')
E("@media(prefers-reduced-motion:reduce){","@media(max-width:560px){#mz{display:none!important}#lknop .btn{padding:6px 12px}}\n@media(prefers-reduced-motion:reduce){#mz.speelt,#lied .nm.pop{animation:none}")
# geluid
E("if(document.hidden||scr=='title')return;const k=","if(document.hidden||scr=='title'||scr=='lied'||speelt())return;const k=")
E("let mt;\nfunction say(","let mt,zacht=0;\nfunction say(")
E("if(S.mute||!vo)return;try{speechSynthesis.cancel();","if(S.mute||!vo)return;zacht=performance.now()+500+t.length*75;try{speechSynthesis.cancel();")
E("const PEN=[0,2,4,7,9","""/* ---------- liedjes: een los mp3-bestand per lied; LIED (liedjes.js) weet wanneer elk woord klinkt ---------- */
let mus=null,lk='';
const speelt=()=>!!mus&&!mus.ended;
function lStop(){if(mus){mus.onended=null;mus.pause();mus=null}lk='';$('mz').classList.remove('speelt')}
async function lStart(k){lStop();const L=LIED[k],a=new Audio(L.f);mus=a;lk=k;a.muted=!!S.mute;a.volume=.9;a.onended=()=>{lStop();if(scr=='lied'){FX.win();burst(innerWidth/2,innerHeight*.4,['star','heart','note'],30);lKies()}};
 try{await a.play()}catch(e){if(mus!=a)return;if(e.name=='NotAllowedError'){lStop();lKies();return say('Klik één keer met de muis op het liedje!',1)}
  /* lukt rechtstreeks afspelen niet, dan eerst helemaal ophalen */
  try{const b=await(await fetch(L.f)).blob();if(mus!=a)return;a.src=URL.createObjectURL(b);await a.play()}catch(x){if(mus==a){lStop();lKies();say('Het liedje wil nog niet. Probeer het nog eens!',1)}}}}
document.addEventListener('visibilitychange',()=>{if(mus)document.hidden?mus.pause():mus.play().catch(()=>{})});
const PEN=[0,2,4,7,9""")
E("S.mute=S.mute?0:1;save();wake();","S.mute=S.mute?0:1;save();wake();if(mus)mus.muted=!!S.mute;")
E("$('bk').style.display=scr=='world'?'':'none';","$('bk').style.display=$('mz').style.display=scr=='world'?'':'none';")
# lus
E("rijdt()&&scr!='enc'&&scr!='title',","rijdt()&&scr!='enc'&&scr!='title'&&scr!='lied',")
E("for(const m of mobs){const far=hyp(m.x-P0.x,m.z-P0.z)>62;","for(const m of mobs){const far=hyp(m.x-P0.x,m.z-P0.z)>62||scr=='lied'&&hyp(m.x-LP.x,m.z-LP.z)<17;")
E(" camera(p,dt);\n"," lTik(dt);camera(p,dt);\n")
E("skyU.a.value.lerp(tA.set(w.top),kk);skyU.b.value.lerp(tA.set(w.bot),kk);","skyU.a.value.lerp(tA.set(scr=='lied'?'#35208f':w.top),scr=='lied'?dt*3:kk);skyU.b.value.lerp(tA.set(scr=='lied'?'#e58ad0':w.bot),scr=='lied'?dt*3:kk);")
E("sun.intensity+=((o?.6:.95)-sun.intensity)*k;","sun.intensity+=((o?.6:scr=='lied'?.72:.95)-sun.intensity)*k;")
E(" else if(scr=='enc'&&E.W){const e=E,d=e.dx,"," else if(scr=='lied'){const v=cam.aspect<1?1.5:1;tx=LP.x+Math.sin(T*.22)*4.2;tz=LP.z+15.5*v;ty=LP.y+3.9+Math.sin(T*.17)*.8;lx=LP.x;ly=LP.y+(lk?.9:3);lz=LP.z;k=3}\n else if(scr=='enc'&&E.W){const e=E,d=e.dx,")
E("function unstage(){","""/* ---------- het podium: hier dansen de beestjes op de maat ---------- */
const LP=V3(0,1.75,17),disco=new TH.Group(),LK=['#ff5d8f','#ffb62e','#ffe95c','#6fd05a','#3fb8f0','#9b7bea'],vloer=[],spots=[],boxen=[];
{const g=new TH.Group();cy(g,'#35264f',0,-.75,0,8.3,8.7,1.4);tor(g,'#ffcf33',0,-.06,0,8.3,.13,PI*2,[PI/2,0,0],'g');for(let i=0;i<36;i++){const a=i*PI/18;s(g,i%2?'#fff6c0':'#ffd0ee',Math.sin(a)*8.52,-.4,Math.cos(a)*8.52,.15,.15,.15,0,'e')}
 flip2(q=>{for(const[x,z,k]of[[7.1,-3.6,1],[5.6,-5.4,1.25]]){rb(g,'#2b2140',q*x,1.7*k,z,1.9*k,3.4*k,1.5,.12);for(const[y,r]of[[1.05,.62],[2.35,.42]]){tor(g,'#ffcf33',q*x,y*k,z+.78,r*k,.06,PI*2,0,'g')}}});
 for(let i=0;i<=30;i++){const a=i*PI/30;s(g,LK[i%6],Math.cos(a)*7.4,.4+Math.sin(a)*8.2,-6.2,.24,.24,.24,0,'e')}tu(g,'#35264f',Array.from({length:31},(_,i)=>[Math.cos(i*PI/30)*7.4,.4+Math.sin(i*PI/30)*8.2,-6.45]),.2,'g',60);cy(g,'#cfc6dd',0,7.75,-4,.03,.03,1.7);bake(g,0);disco.add(g);
 for(let r=0;r<3;r++)for(let i=0;i<12;i++){const m=new TH.Mesh(new TH.RingGeometry(r*2.55+.06,r*2.55+2.5,10,1,i*PI/6+.02,PI/6-.04).rotateX(-PI/2),new TH.MeshBasicMaterial({color:LK[(i+r)%6]}));m.position.y=.02;m.userData.n=i+r*2;disco.add(m);vloer.push(m)}
 flip2(q=>{for(const[x,z,k]of[[7.1,-3.6,1],[5.6,-5.4,1.25]])for(const[y,r]of[[1.05,.56],[2.35,.37]]){const m=new TH.Mesh(new TH.SphereGeometry(r*k,20,10),new TH.MeshStandardMaterial({color:'#4b3d6b',roughness:.4}));m.position.set(q*x,y*k,z+.72);m.scale.z=.3;disco.add(m);boxen.push(m)}});
 const bal=new TH.Mesh(new TH.IcosahedronGeometry(.95,3),new TH.MeshStandardMaterial({color:'#e9f3ff',emissive:'#8f7fd0',emissiveIntensity:.35,metalness:.55,roughness:.12,flatShading:true}));bal.position.set(0,6.3,-4);disco.add(bal);disco.userData.bal=bal;
 for(let i=0;i<6;i++){const c=new TH.Mesh(new TH.ConeGeometry(1.25,10,22,1,true).translate(0,-5,0),new TH.MeshBasicMaterial({color:LK[i],transparent:true,opacity:.09,depthWrite:false,side:TH.DoubleSide,blending:TH.AdditiveBlending,fog:false}));c.position.set((i-2.5)*2.3,8.4,-5.6);disco.add(c);spots.push(c)}
 const mic=new TH.Group();cy(mic,'#35264f',0,.02,0,.3,.34,.06);cy(mic,'#cfc6dd',0,.6,0,.03,.03,1.2);s(mic,'#35264f',0,1.28,.03,.12,.15,.12,0,'g');tor(mic,'#ffcf33',0,1.2,.02,.1,.025,PI*2,[PI/2,0,0],'g');bake(mic,0);disco.add(mic);disco.userData.mic=mic}
disco.position.copy(LP);disco.visible=false;SC.add(disco);
let lvan=null,plek=[],lster=null,wacht=[],lnr=0,lreg=-1;
const weg=g=>{SC.remove(g);g.traverse(m=>{if(m.geometry&&m.geometry!=SG)m.geometry.dispose()})},PLK=i=>{const a=(i-3.5)*.3;return[LP.x+Math.sin(a)*6.4,LP.z+1.6-Math.cos(a)*5-(i%2)*1.1]};
const danser=(i,p)=>{const g=beast(i,stg(i));g.scale.setScalar(.86);g.position.set(p[0],LP.y,p[1]);g.userData.px=p;g.userData.ds=rnd(6);SC.add(g);return g};
function lKies(){if(scr!='lied')return;$('lied').classList.add('kies');$('ltit').textContent='Kies een liedje!';$('lkies').innerHTML=`<button class="btn">${sh('note')}<span>Themalied</span></button><button class="btn rap">${sh('mic')}<span>Beestjesrap</span></button>`;[...$('lkies').children].forEach((b,i)=>b.onclick=()=>lSpeel(['thema','rap'][i]));if(lster){weg(lster);lster=null}lZet(0);if(scr=='lied')$('lkies').children[0].focus()}
/* kind en microfoon: midden vooraan bij het themalied, links bij de rap (daar is het midden voor het beestje dat genoemd wordt) */
function lZet(r){const x=r?-3.1:0,z=r?4.1:3.6;H.position.set(LP.x+x,LP.y,LP.z+z);H.rotation.y=r?.25:0;disco.userData.mic.position.set(x+(r?.17:0),0,z+.62)}
function lToon(){$('lied').classList.remove('kies');$('ltit').textContent='';$('ltekst').innerHTML='<small>♪ ♪ ♪</small>';$('lmee').style.display=lvan.scr=='world'?'':'none';lreg=-1;lZet(lk=='rap');lnr=lk=='rap'&&mus?LIED.rap.namen.filter(a=>a[0]<=mus.currentTime).length:0;wacht.forEach(a=>weg(a.g));wacht=[];$('lspring').focus()}
function lSpeel(k){FX.ok();lStart(k);lToon()}
function toLied(){if(dk||scr!='world'&&scr!='title')return;FX.ok();dicht=null;const q=H.position;lvan={scr,p:q.clone(),r:H.rotation.y,yaw};jv=jy=0;aim=null;crew.forEach(o=>SC.remove(o));crew=[];if(bud)bud.visible=false;disco.visible=true;
 const n=[...new Set([S.bud,...Object.keys(S.b).map(Number).sort(()=>rnd(1)-.5),...['Banana','Vossie','Bubbeldraak','Liedjesamon','Bootamon','Ritsspook','Badeendamon','Toetjesmon'].map(ix)])].filter(i=>C[i]).slice(0,8);plek=[3,4,2,5,1,6,0,7].reduce((a,s,j)=>(a[s]=danser(n[j],PLK(s)),a),[]);
 cp.set(0,0,0);show('lied');speelt()?lToon():lKies()}
function lUit(){disco.visible=false;plek.forEach(weg);plek=[];if(lster)weg(lster);lster=null;wacht.forEach(a=>weg(a.g));wacht=[];const v=lvan;lvan=null;H.position.y=0;if(!v||v.scr!='world'){lStop();return toTitle()}H.position.copy(v.p);H.rotation.y=v.r;yaw=v.yaw;cp.set(0,0,0);if(bud){bud.visible=true;bud.position.copy(v.p)}calm=1;show('world');$('mz').classList.toggle('speelt',speelt())}
/* een genoemd beestje springt naar voren; het vorige danst verder in de rij */
function lNaam(i){const o=lster;if(o){const s=lnr%8,u=o.userData,p=PLK(s),a=o.position.clone(),oud=plek[s];plek[s]=o;u.reis=1;tw(.45,k=>{if(!o.parent)return;o.position.set(a.x+(p[0]-a.x)*k,LP.y+Math.sin(k*PI)*2.6,a.z+(p[1]-a.z)*k);o.scale.setScalar(1.2-.34*k);if(oud){oud.scale.setScalar(Math.max(.01,.86*(1-k)));if(k==1)weg(oud)}if(k==1){u.reis=0;u.px=p}})}
 const w=wacht.find(a=>a.i==i);wacht=wacht.filter(a=>a!=w);const g=w?w.g:beast(i,stg(i));g.position.set(LP.x,LP.y,LP.z+3.2);g.rotation.y=0;g.userData.px=[LP.x,LP.z+3.2];g.userData.ds=0;SC.add(g);lster=g;tw(.26,k=>g.scale.setScalar(1.2*(k<.7?k/.7*1.15:1.15-(k-.7)*.5)));$('ltit').textContent=C[i].n;$('ltit').classList.remove('pop');void $('ltit').offsetWidth;$('ltit').classList.add('pop')}
function lTik(dt){if(mus){const v=(scr=='lied'?.95:scr=='enc'?.3:.5)*(performance.now()<zacht?.4:1);mus.volume+=(v-mus.volume)*Math.min(1,dt*5)}
 if(scr!='lied')return;const L=LIED[lk],t=mus?mus.currentTime:T,b=t*(L?L.bpm:96)/60,sl=Math.exp(-(b%1)*4.5),rust=matchMedia('(prefers-reduced-motion:reduce)').matches;
 if(L){let r=-1;while(r+1<L.regels.length&&L.regels[r+1][0][0]-.35<=t)r++;
  if(r!=lreg){lreg=r;const f=L.regels[r],n=L.regels[r+1];$('ltekst').innerHTML=(f||[]).map(()=>'<span></span>').join(' ')+'<small></small>';[...$('ltekst').querySelectorAll('span')].forEach((e,i)=>e.textContent=f[i][1]);$('ltekst').querySelector('small').textContent=n&&n[0][0]-t<9?n.map(a=>a[1]).join(' '):'♪ ♪ ♪'}
  if(r>=0){const f=L.regels[r];$('ltekst').querySelectorAll('span').forEach((e,i)=>e.className=t>=f[i][0]-.03?(i+1==f.length||t<f[i+1][0]-.03?'top':'nu'):'')}
  if(lk=='rap'){const N=L.namen;while(lnr<N.length&&t>=N[lnr][0]-.06){lNaam(ix(N[lnr][1]));lnr++}if(wacht.length<2&&lnr+wacht.length<N.length&&(!lnr||t<N[lnr]?.[0]-.25)){const i=ix(N[lnr+wacht.length][1]),g=beast(i,stg(i));wacht.push({i,g})}if(r>=0&&!N.some(a=>a[0]>=L.regels[r][0][0]-.3&&a[0]<(L.regels[r+1]?.[0][0]??1e9))){const jo=L.regels[r].some(a=>a[1].includes('Jona'));if(jo&&$('ltit').textContent!='Jona!')burst(innerWidth/2,innerHeight*.35,['star','heart','note','gem'],24);$('ltit').textContent=jo?'Jona!':lnr?lnr+' beestjes!':''}}}
 const dans=(g,j,k=1)=>{const u=g.userData,m=Math.floor(b/8)%4,q=j%2?1:-1;pose(g,T,false,u.ds||0);if(u.reis)return;const hp=Math.abs(Math.sin(b*PI+(m==1?j*PI/2:0)));g.position.y=LP.y+hp*(m==3?.75:.42)*k;g.rotation.z=m==0?Math.sin(b*PI)*.16:m==2?q*Math.sin(b*PI)*.2:0;g.position.x=u.px[0]+(m==2?Math.sin(b*PI/2)*.5:0);g.rotation.y=(m==1?Math.floor(b/2)*PI/2+smooth(0,.6,b/2%1)*PI/2:Math.sin(b*PI/2)*.35)-(u.px[0]-LP.x)*.05};
 plek.forEach((g,j)=>g&&dans(g,j));if(lster)dans(lster,0,1.2);
 {const u=H.userData,y=Math.abs(Math.sin(b*PI));H.position.y=LP.y+y*.22+jy;H.body.rotation.z=Math.sin(b*PI)*.08;u.arm[0].rotation.x=-2.5+Math.sin(b*PI*2)*.35;u.arm[1].rotation.x=-1.35-y*.15;u.leg.forEach((l,i)=>l.rotation.x=Math.sin(b*PI+i*PI)*.45);if(jv||jy){jv-=22*dt;jy=Math.max(0,jy+jv*dt);if(!jy)jv=0}}
 vloer.forEach(m=>{const n=(m.userData.n+(rust?0:Math.floor(b)))%6;m.material.color.set(LK[n]).multiplyScalar(rust?.6:.42+.4*sl*((m.userData.n+Math.floor(b))%2))});boxen.forEach(m=>m.scale.z=.3+sl*.28);spots.forEach((c,i)=>{c.rotation.z=Math.sin(b*PI/4+i*1.1)*.5;c.rotation.x=-.35+Math.sin(b*PI/8+i)*.25});disco.userData.bal.rotation.y=T*.9}
$('lgo').onclick=$('mz').onclick=toLied;$('lstop').onclick=()=>goBack();$('lmee').onclick=()=>{FX.ok();lUit();say('De muziek gaat met je mee!',1)};
$('lspring').onclick=()=>{if(!jy){jv=8.4;FX.jump()}plek.forEach((g,i)=>g&&setTimeout(()=>{if(scr=='lied'&&!g.userData.reis)g.userData.ds+=1.5},i*40));burst(innerWidth/2,innerHeight*.45,['note','star','heart'],16);rumble(120,.5)};
$('mz').innerHTML=sh('note');$('lgo').innerHTML=sh('note')+'<span>Liedjes</span>';$('lstop').innerHTML=V(IC.back)+'<span>Stop</span>';$('lspring').innerHTML='<span class="key">✕</span><span>Spring!</span>';$('lmee').innerHTML=sh('note')+'<span>Neem mee!</span>';
function unstage(){H.body.rotation.z=0;""")
E("else if(scr=='enc')leave();","else if(scr=='lied'){if($('lied').classList.contains('kies'))lUit();else{lStop();lKies()}}else if(scr=='enc')leave();")
E("function toTitle(){dicht=null;","function toTitle(){lStop();H.body.rotation.z=0;dicht=null;")
E("if(k=='b'&&scr=='world')return toBook();","if(k=='b'&&scr=='world')return toBook();if(k=='m'&&(scr=='world'||scr=='title'))return toLied();")
E("n=std?{a:d(0)||d(2),o:d(1),t:d(3)}:{a:d(0)||d(1),o:d(2),t:d(3)};","n=std?{a:d(0)||d(2),o:d(1),t:d(3)}:{a:d(0)||d(1),o:d(2),t:d(3)};n.l=d(4)||d(5);")
E(" const now=performance.now(),big="," if(n.l&&!was.l){wake();toLied()}\n const now=performance.now(),big=")
E("$('go').style.display='';","$('go').style.display=$('lgo').style.display='';")
E("note:P('M70 40l80","mic:P('M84 92l24 24l-62 62q-14 8-22-2q-8-10 0-20z','#35264f',8)+P(el(124,76,46),'#cfd6e6',9)+L('M92 50l58 56M112 36l50 50M86 76l46 46','#8b93ad',6),note:P('M70 40l80")
import re
a=h.index("cy(g,'#7a5233',5.4,2.4,25.2");e=h.index("bake(g,0);G[0].add(g)}",a)
h=h[:a]+"bake(g,0);G[0].add(g)}\nconst bord=new TH.Group();{const g=bord;"+h[a:e]+"bake(g,0);G[0].add(g)}"+h[e+len("bake(g,0);G[0].add(g)}"):]
E("disco.visible=true;","disco.visible=true;bord.visible=false;");E("function lUit(){disco.visible=false;","function lUit(){disco.visible=false;bord.visible=true;")
m=re.search(r'(claude:search" content="[^"]*)"',h);h=h.replace(m.group(1),m.group(1)+" Er is ook een podium met een themalied en een rap waarin elk beestje bij naam langskomt.",1)
open(O+'index.html','w').write(h)
