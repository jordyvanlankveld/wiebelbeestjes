D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/';h=open(D+'v47.html').read()
def E(a,c):
    global h
    assert h.count(a)==1,(h.count(a),a[:90]);h=h.replace(a,c)
E("@media(prefers-reduced-motion:reduce){#mz.speelt","""/* telefoon en tablet rechtop: lijsten schuiven, aanvallen twee aan twee */
#ename,#bname{display:block;white-space:nowrap}#acts .btn span{white-space:nowrap}
@media(max-aspect-ratio:1/1){
.nm{top:80px;padding:0 14px;font-size:min(8vw,56px);-webkit-text-stroke-width:min(2.6vw,12px)}
#title .in{padding:80px 12px 3vh}h1{font-size:min(12.6vw,110px);-webkit-text-stroke-width:min(3.2vw,18px)}
.low{gap:18px}.who{gap:3vw;width:100%;justify-content:center}.who button{width:min(18vw,88px)}
#plist{inset:calc(80px + min(12vw,78px)) 0 0;padding:16px 16px 28px;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:min(3vw,22px);align-content:start;overflow-y:auto;overscroll-behavior:contain;-webkit-mask:linear-gradient(#0000,#000 14px);mask:linear-gradient(#0000,#000 14px)}#plist button{width:100%}
#acts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;left:12px;right:12px;bottom:18px}#acts .btn{flex-direction:row;height:62px;min-height:0;max-width:none;padding:4px 10px;gap:8px;font-size:min(5vw,26px)}#acts .btn svg{width:34px;height:34px}#acts .fire{grid-column:1/-1;height:84px;font-size:28px}
#wbox{width:min(56vw,330px)}#bbox{width:min(62vw,330px);left:12px;bottom:174px}.box{font-size:min(5.6vw,28px)}
#lkies{flex-direction:column;flex-wrap:nowrap;gap:24px;padding:calc(90px + 10vw) 0 24px}#lkies .btn{aspect-ratio:auto;width:min(74vw,460px);height:min(29vh,300px);font-size:min(8vw,46px)}#lkies svg{width:min(13vh,130px);height:min(13vh,130px)}
#ltekst{font-size:min(6vw,40px);width:94vw;padding:8px 12px 10px;bottom:100px}#lknop{gap:10px;bottom:18px;padding:0 8px}#lknop .btn{padding:6px 14px;gap:6px;font-size:min(4.8vw,28px);white-space:nowrap}#lknop svg{width:26px;height:26px}
#book .in{padding:80px 12px 14px;grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1fr) auto;gap:10px}#grid{grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;align-content:start;overflow-y:auto;overscroll-behavior:contain;padding:10px 8px 16px}#grid button{width:100%;border-radius:min(5vw,30px)}
#card{gap:min(1.3vh,14px);padding:10px;border-radius:28px}#card .big{width:min(34vw,17vh)}#card h2{font-size:min(7vw,44px)}#card .evo span{width:min(11vw,7vh);border-radius:12px}#card .hearts{padding:4px 12px}#card .hearts svg{width:28px;height:28px}}
/* telefoon liggend */
@media(max-height:480px) and (min-aspect-ratio:1/1){#book .in{padding:74px 16px 10px;gap:14px}#grid{grid-template-columns:repeat(8,minmax(0,1fr));gap:8px;align-content:start;overflow-y:auto;overscroll-behavior:contain;padding:10px}#grid button{width:100%;border-radius:18px}
#card{padding:4px 8px;border-width:4px;border-radius:24px}#card .big{width:17vh}#card h2{font-size:22px}.srt{font-size:15px}.srt svg{width:18px;height:18px}#card .evo span{width:9vh;border-radius:8px}#card .hearts{padding:1px 10px;border-width:3px}#card .hearts svg{width:20px;height:20px}#card .btn{min-height:38px;padding:2px 12px;font-size:17px;box-shadow:0 4px 0 var(--k)}#card .btn svg{width:22px;height:22px}}
@media(prefers-reduced-motion:reduce){#mz.speelt""")
E("function acts(){","""/* te lange namen krimpen tot ze in hun vak passen */
const PAS=['ename','bname','ltit','ptit','etit','acts','lkies','card'],past=()=>{for(const e of document.querySelectorAll('#ename,#bname,.nm,#acts .btn span:not(.key),#lkies .btn span:not(.key),#card h2')){e.style.scale='';if(e.dataset.f!=null)e.style.fontSize=e.dataset.f;else e.dataset.f=e.style.fontSize;for(let i=0;i<4&&e.clientWidth&&e.scrollWidth>e.clientWidth+1;i++)e.style.fontSize=Math.floor(parseFloat(getComputedStyle(e).fontSize)*Math.max(.6,(e.clientWidth-1)/e.scrollWidth)*10)/10+'px'}},pasO=new MutationObserver(past);for(const k of PAS)pasO.observe($(k),{childList:true,characterData:true,subtree:true});addEventListener('resize',past);document.fonts?.ready.then(past);
function acts(){""")
h=h.replace("e.style.scale='';","")
open(O+'index.html','w').write(h)
# --- stoeien door stil te staan ---
E("let dicht=null;const daag=","let dicht=null,raak=null,mijd=null,stilT=0;const RUST=.65;const daag=")
E("/* een gevecht begint alleen als je er zelf voor kiest: met ✕, spatie of een tik op de knop */","/* een gevecht begint als je naar een beestje toe loopt en daar even stil blijft staan, of meteen met ✕, spatie of een tik op de knop.\n   Erlangs lopen start niets, en na weglopen uit een gevecht moet je eerst echt bij het beestje vandaan. */")
E("(bij.boss?'Reus uitdagen!':'Stoeien!')+'</span>'}}\n return m>.05}","""(bij.boss?'Reus uitdagen!':'Stoeien!')+'</span>'}}
 if(mijd&&calm<0&&dicht!=mijd)mijd=null;
 if(dicht&&dicht!=mijd&&bd<(dicht.boss?5:dicht.zee?4:2.9)){if(m>.05){raak=dicht;stilT=0}else if(raak==dicht&&!jy&&(stilT+=dt)>RUST){raak=null;stilT=0;setTimeout(daag)}}else{raak=null;stilT=0}
 $('stoei').style.setProperty('--v',Math.min(100,stilT/RUST*100)+'%');
 return m>.05}""")
E("else{m.shy=1;","else{m.shy=1;mijd=m;")
E("#stoei svg{width:30px;height:30px}","#stoei svg{width:30px;height:30px}#stoei{background:linear-gradient(90deg,#7fe39a var(--v,0%),var(--y) 0)}")
# tikken op een beestje: er naartoe lopen
E("const tap=e=>{","const tap=e=>{let bm=null,bd=70;for(const m of mobs)if(m.g.visible&&hyp(m.x-H.position.x,m.z-H.position.z)<30){const[x,y]=proj(m.g,C[m.i].t[1]*.5*m.k),d=hyp(x-e.clientX,y-e.clientY);if(d<bd){bd=d;bm=m}}if(bm&&e.type=='pointerdown'){const dx=H.position.x-bm.x,dz=H.position.z-bm.z,d=hyp(dx,dz)||1,r=bm.boss?4.2:bm.zee?3.2:2.1;if(d>r+.5){aim=[bm.x+dx/d*r,bm.z+dz/d*r];return}if(bm==dicht){daag();return}}")
E("say(C[me.i].n+' is moe! Houd vast","if(innerWidth<innerHeight)$('bbox').style.display='none';say(C[me.i].n+' is moe! Houd vast")
E("font-size:min(4.8vw,28px);white-space:nowrap}","font-size:min(4.5vw,28px);white-space:nowrap}#lknop .btn span{flex:none}")
E("#lknop .btn{padding:6px 14px;gap:6px;","#lknop .btn{padding:6px 11px;gap:5px;")
E("/* telefoon liggend */\n@media(max-height:480px) and (min-aspect-ratio:1/1){","/* telefoon liggend */\n@media(max-height:480px) and (min-aspect-ratio:1/1){.nm{top:12px;font-size:32px;-webkit-text-stroke-width:9px}#plist{inset:58px 84px 0;padding:14px 12px 20px;display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:10px;align-content:start;overflow-y:auto;overscroll-behavior:contain;-webkit-mask:linear-gradient(#0000,#000 12px);mask:linear-gradient(#0000,#000 12px)}#plist button{width:100%;border-radius:20px}")
i=h.index("function toBook(");j=h.index("\n",i);L=h[i:j];assert "show('book'" in L;print(L[:400])
L2=L.rstrip();assert L2.endswith("}");h=h[:i]+L2[:-1]+";$('grid').children[sel]?.scrollIntoView({block:'center'})}"+h[j:]
open(O+'index.html','w').write(h)
# --- om de beurt: pas verder als de aanval en de zin klaar zijn ---
h=open(O+'index.html').read()
E("const live=(me,p)=>","""/* netjes om de beurt: uitgepraat = de zin is af; rustig = ook alle bewegingen en vliegende dingen zijn klaar, plus een korte adempauze */
let praatTot=0;const uitgepraat=async(me,max=4500)=>{const t=performance.now();while(live(me)&&performance.now()<Math.min(praatTot,t+max))await wait(60)},
 rustig=async(me,na=600,max=5500)=>{const t=performance.now();await wait(300);while(live(me)&&performance.now()<t+max&&(TW.length||performance.now()<praatTot||document.querySelector('.p')))await wait(60);if(live(me))await wait(na)};
const live=(me,p)=>""")
E("stil();const n=spr,rust=x=>/[!?.]$/.test(x)?.12:x=='Super-'?0:.025;","stil();const n=spr,rust=x=>/[!?.]$/.test(x)?.12:x=='Super-'?0:.025;praatTot=performance.now()+k.reduce((a,x)=>a+STEM[x][2]+rust(x),0)*1000+120;")
E("if(S.mute||praat(t)||!vo)return;","praatTot=0;if(S.mute||praat(t)||!vo)return;praatTot=performance.now()+500+t.length*75;")
# eigen aanval
E("if(me.x2||raak){say(me.x2?'Dubbel zo sterk! Boem!':'Superraak!',1);schok","const na=[];if(me.x2||raak){na.push(me.x2?'Dubbel zo sterk! Boem!':'Superraak!');schok")
E("if(j==3&&c.na)say(C[me.i].n+' '+c.na,1);\n await wait(850);if(!live(me))return;","if(j==3&&c.na)na.push(C[me.i].n+' '+c.na);\n for(const z of na){if(j==3)await uitgepraat(me);if(!live(me))return;say(z,1)}\n await rustig(me,me.en?700:300);if(!live(me))return;")
E("b.disabled=true);FX.jump();\n if(j==2)","b.disabled=true);FX.jump();stil();praatTot=0;\n if(j==2)")
# trucjes
E("await wait(1350);if(!live(me))return;if(!me.en)","await rustig(me,af||t==3?250:700);if(!live(me))return;if(!me.en)")
E("die doet even niets!',1);await wait(1300);","die doet even niets!',1);await rustig(me,250);")
# tegenaanval
E("if(sch){say('Boing!","if(sch){await uitgepraat(me);if(!live(me))return;say('Boing!")
E("schildB.visible=k<1});await wait(1200);","schildB.visible=k<1});await rustig(me,350);")
E("else if(safe){say('Goed zo! Het vuur","else if(safe){await uitgepraat(me);if(!live(me))return;say('Goed zo! Het vuur")
E("er niet door!',1);await wait(1200);","er niet door!',1);await rustig(me,250);")
E("'raam op!'),1);await wait(550);","'raam op!'),1);await rustig(me,400);")
E("is weer sterk!',1);await wait(900);","is weer sterk!',1);await rustig(me,300);")
open(O+'index.html','w').write(h)
E("#wbox{width:min(56vw,330px)}","#wbox{width:min(56vw,calc(100vw - 158px),330px)}")
E("/* telefoon liggend */","@media(max-width:350px){.hud .btn,.pill{height:46px;min-height:46px}.hud .btn{width:46px}.pill{font-size:16px;padding:2px 7px 2px 4px}.pill svg{width:20px;height:20px}.hud .btn svg{width:26px;height:26px}.hud{gap:4px}.l{left:8px}.rr{right:8px}}\n/* telefoon liggend */")
open(O+'index.html','w').write(h)
# --- browsers met een gedwongen donkere modus (Samsung) van de kleuren af laten blijven ---
E(":root{color-scheme:light;--k","/* 'light dark' betekent: dit spel regelt zijn kleuren zelf, ook in donkere modus. Dan kleurt de browser niets om. */\n:root{color-scheme:light dark;--k")
E('<meta name="viewport"','<meta name="color-scheme" content="light dark">\n<meta name="viewport"')
E("button{font:inherit;color:inherit;","button{font:inherit;color:inherit;forced-color-adjust:none;")
open(O+'index.html','w').write(h)
