# samen spelen op een apparaat, om de beurt: tegen elkaar stoeien of samen op avontuur
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p53.py').read())
E("const save=()=>{try{localStorage.setItem('wiebel3d',JSON.stringify(S))}","/* duo: samen spelen; duoB en duoH onthouden het eigen vriendje en poppetje, zodat die bewaard blijven */\nlet duo=null,duoB=null,duoH=null;\nconst save=()=>{try{localStorage.setItem('wiebel3d',JSON.stringify({...S,bud:duoB??S.bud,hero:duoH??S.hero}))}")
E('<button class="btn" id="lgo" style="display:none"></button>','<button class="btn" id="sgo" style="display:none"></button><button class="btn" id="lgo" style="display:none"></button>')
E('<section class="s" id="pick">','<section class="s" id="samen"><h2 class="nm">Samen spelen!</h2><div id="skies"><button class="btn" id="sstoei"></button><button class="btn" id="savon"></button></div></section>\n<section class="s" id="pick">')
E('<button class="btn" id="wok"><span class="key">✕</span><span>Verder</span></button>','<div class="wrij"><button class="btn" id="wok"><span class="key">✕</span><span id="wokt">Verder</span></button><button class="btn" id="wstop">Klaar</button></div>')
E('<button class="btn" id="vland" style="display:none"></button>','<button class="btn" id="vland" style="display:none"></button><button class="btn" id="wiep" tabindex="-1" aria-label="Geef de beurt aan de ander"></button>')
E("/* ---------- evolutie: in een regenboogbel ---------- */","""/* ---------- samen spelen, om de beurt ---------- */
const kop=k=>`<span class="kop"><img alt="" draggable="false" src="${icons['k'+k]??=shot(kid(k))}"></span>`,ander=k=>k==1?0:1;let H2=null;
$('sstoei').innerHTML=sh('kop')+'<span>Stoeien</span><small>Ieder kiest een beestje</small>';$('savon').innerHTML=sh('star')+'<span>Op avontuur</span><small>Vang een beestje, dan mag de ander</small>';
$('sgo').onclick=()=>{FX.ok();toSamen();say('Samen spelen! Om de beurt!')};
const toSamen=()=>{duo=null;show('samen',$('sstoei'))};
/* stoeien tegen elkaar: speler 1 kiest, dan speler 2 */
$('sstoei').onclick=()=>{FX.ok();duo={stoei:1,k:[],held:[S.hero,ander(S.hero)]};kiesDuo()};
function kiesDuo(){const w=duo.k.length;$('ptit').innerHTML=kop(duo.held[w])+(w?'Speler 2, kies!':'Speler 1, kies!');const L=C.map((_,i)=>i).sort((a,b)=>has(b)-has(a)||b-a);$('plist').innerHTML=L.map(i=>`<button aria-label="${nm(i)}">${icon(i,stg(i))}</button>`).join('');[...$('plist').children].forEach((b,j)=>b.onclick=()=>{FX.win();burst(...mid(b),['star','heart'],18);duo.k.push(L[j]);duo.k.length<2?kiesDuo():duel()});show('pick',$('plist').children[0]);$('plist').scrollTop=0;say(w?'Speler 2, kies een beestje!':'Speler 1, kies een beestje!')}
function duel(){const[a,b]=duo.k;unstage();duoB=S.bud;S.bud=a;setBud();const g=beast(b,stg(b)),x=START[0],z=START[1]-9,k=bud.scale.x;g.scale.setScalar(k);g.position.set(x,gy(x,z),z);SC.add(g);const m={i:b,w:0,x,z,hx:x,hz:z,tx:x,tz:z,wait:9,g,ph:2,k,duo:1};mobs.push(m);
 $('enc').classList.add('duo');for(const[q,w]of[['bbox',0],['wbox',1]]){$(q).querySelector('.kop')?.remove();$(q).insertAdjacentHTML('afterbegin',kop(duo.held[w]))}
 meet(m);$('ename').textContent=nm(b);const me=E;bar('wen',8,8);bar('ben',8,8);H2=kid(duo.held[1]);{const p=V3(me.W.x+me.dx*2.7-me.dz*1.7,0,me.W.z+me.dz*2.7+me.dx*1.7);p.y=gy(p.x,p.z);H2.position.copy(p);H2.rotation.y=Math.atan2(-me.dx,-me.dz)}SC.add(H2);
 me.zij=[[a,bud,me.B],[b,g,me.W]].map(([i,g,P],n)=>({i,g,P,n,hp:8,sp:0,tr:0,sl:zetten(i),box:n?'wen':'ben',bel:n?schildC:schildB}));me.wie=Math.random()<.5?0:1}
const schildC=schildB.clone();SC.add(schildC);
function duelBeurt(me){const a=me.zij[me.wie],c=beurt(C[a.i],a.tw,stg(a.i)),[x,y,t]=a.sl;me.busy=0;me.ph='fight';$('bbox').classList.toggle('aan',!me.wie);$('wbox').classList.toggle('aan',!!me.wie);const h=me.wie?H2:H,y0=h.position.y;tw(.6,k=>{h.position.y=y0+Math.abs(Math.sin(k*PI*2))*.7*(k<1?1:0)});FX.ok();
 say(me.wie?'Speler 2 is aan de beurt!':'Speler 1 is aan de beurt!',1);$('acts').innerHTML=[AV[x],AV[y],TR[t],[c.p,c.m]].map(([p,n],j)=>`<button class="btn ${['','','slim','kracht'][j]}" ${j==2&&a.tr||j==3&&a.sp?'disabled':''}>${sh(p)}<span${n.length>10?` style="font-size:${n.length>15?.68:.82}em"`:''}>${n}</span></button>`).join('');const B=[...$('acts').children];B.forEach((b,j)=>b.onclick=()=>duelAanval(j));const l=B[a.last||0];(l.disabled?B[0]:l).focus()}
async function duelAanval(j){const me=E;if(!live(me,'fight')||me.busy)return;me.busy=1;const a=me.zij[me.wie],d=me.zij[1-me.wie],c=beurt(C[a.i],a.tw,stg(a.i)),A=nm(a.i),B=nm(d.i),v=AV[a.sl[j]]||[],t=j==2?a.sl[2]:-1,maat=()=>{a.g.scale.setScalar(me.m.k);a.g.position.copy(a.P)};let pijn=0,over=0;
 if(j==3)a.tw=!a.tw;a.last=j;a.sp=j==3?2:Math.max(0,a.sp-1);a.tr=j==2?3:Math.max(0,a.tr-1);[...$('acts').children].forEach(b=>b.disabled=true);FX.jump();stil();praatTot=0;stralen.visible=false;
 if(j<2){doe(a.sl[j],a.g,a.P,d.P).then(maat);await wait(v[2])}
 else if(j==3){a.g.userData.wissel=performance.now()+1400;say((c.roep||(c.lach?'Hihihi! ':''))+A+' doet '+c.m+'!',1);if(c.spring)sprong(a.g,a.P,d.P).then(maat);else{tw(.7,k=>a.g.body.position.y+=Math.sin(k*PI)*.5);if(a.g.o)straal(a.g,c,d.P.clone().add(V3(0,1,0)),1+stg(a.i)*.25);else burst(...proj(a.g),c.p,24,...proj(d.P))}await wait(950)}
 else if(t==0){say(A+' kietelt '+B+'! Hihihi!',1);lunge(a.g,a.P,d.P,0,1.7).then(maat);await wait(600);if(!live(me))return;for(let i=0;i<3;i++)setTimeout(()=>live(me)&&FX.ha(),i*330);burst(...proj(d.P),['kietel','lol'],14);over=1}
 else if(t==1){say(A+' maakt een schild!',1);a.sch=1;const r=C[a.i].t[1]*.62*a.g.k*me.m.k+.55;a.bel.visible=true;tw(.5,k=>{a.bel.position.set(a.P.x,a.P.y+r*.72,a.P.z);a.bel.scale.setScalar(r*Math.min(1,k*1.15+.01))});[523,659,880].forEach((f,i)=>tone(f,i*.09,.3,.12,'sine'))}
 else if(t==2){say(A+' doet een dansje! De volgende aanval is dubbel zo sterk!',1);a.x2=1;[523,659,784,659,880,784].forEach((f,i)=>tone(f,i*.14,.13,.13));burst(...proj(a.g),['note','star'],14);tw(1.3,k=>{a.g.position.y=a.P.y+Math.abs(Math.sin(k*PI*4))*.6;a.g.body.rotation.y=k==1?0:Math.sin(k*PI*4)*.9})}
 else if(t==3){say(A+' krijgt nieuwe kracht!',1);a.hp=Math.min(8,a.hp+2);bar(a.box,a.hp,8);FX.apple();burst(...proj(a.g),'heart',18)}
 else{say('BOE! '+B+' schrikt!',1);tw(1.1,k=>{const q=Math.sin(Math.min(1,k*2.2)*PI*.5)*(k<.75?1:(1-k)*4);a.g.body.scale.multiplyScalar(1+q*.55)});await wait(260);if(!live(me))return;tone(110,0,.5,.3,'sawtooth',60);schok=.6;rumble(260,1);burst(...proj(d.P),['boe','bump'],8);over=1}
 if(!live(me))return;
 if(t<0||over){const raak=j<2&&!a.x2&&Math.random()<.22;pijn=t<0?((j==3?2:1)+(raak?1:0))*(a.x2?2:1):1;
  if(d.sch){d.sch=0;pijn=over=0;await uitgepraat(me);if(!live(me))return;say('Boing! Het schild houdt alles tegen!',1);FX.pop();const r=d.bel.scale.x;burst(...proj(d.P),['schild','star'],9);tw(.45,k=>{d.bel.scale.setScalar(r*(1+Math.sin(k*PI*3)*.14*(1-k)));d.bel.visible=k<1})}
  else{if(t<0&&(a.x2||raak)){schok=.5;burst(...proj(d.P),'star',14);await uitgepraat(me);if(!live(me))return;say(a.x2?'Dubbel zo sterk! Boem!':'Superraak!',1)}d.hp=Math.max(0,d.hp-pijn);bar(d.box,d.hp,8);tone(150,0,.2,.3,'square',60);rumble(220,.8);if(t<0)burst(...proj(d.P),j==3?c.mix||c.p:v[0],9);shake(d.g,d.P)}
  if(t<0)a.x2=0}
 await rustig(me,350);if(!live(me))return;a.g.position.copy(a.P);if(!d.hp)return duelWin(me);
 if(over){say(t?B+' durft even niets te doen!':B+' moet zo lachen, die slaat een beurt over!',1);await rustig(me,250);if(!live(me))return}else me.wie=1-me.wie;duelBeurt(me)}
async function duelWin(me){const w=me.wie;me.ph='done';$('acts').innerHTML='';for(const q of['bbox','wbox'])$(q).classList.toggle('aan',q==(w?'wbox':'bbox'));FX.win();rumble(700,1);for(let i=0;i<4;i++)setTimeout(()=>live(me)&&burst(rnd(innerWidth),innerHeight*.4,['star','heart','gem','note'],16),i*400);cheer(bud);cheer(me.m.g);cheer(w?H2:H);S.ap+=2;save();
 say(w?'Speler 2 wint! Goed gespeeld, allebei!':'Speler 1 wint! Goed gespeeld, allebei!',1);await wait(1800);if(!live(me))return;$('wh').innerHTML=kop(duo.held[w])+V(apple).repeat(2);$('wokt').textContent='Nog een keer!';$('won').classList.add('on');$('wok').focus()}
/* alles van het stoeien opruimen en het eigen vriendje terugzetten */
function duelUit(){if(duoB==null)return;const m=E.m;if(m?.duo){SC.remove(m.g);mobs.splice(mobs.indexOf(m),1)}if(H2)SC.remove(H2);H2=null;schildB.visible=schildC.visible=ring.visible=stralen.visible=false;schok=0;TW.length=0;E={};S.bud=duoB;duoB=null;setBud();$('enc').classList.remove('duo');for(const q of['bbox','wbox']){$(q).classList.remove('aan');$(q).querySelector('.kop')?.remove()}$('won').classList.remove('on');$('wokt').textContent='Verder'}
const nogEens=()=>{duelUit();duo={stoei:1,k:[],held:[S.hero,ander(S.hero)]};stage();cp.set(0,0,0);kiesDuo()};
/* samen op avontuur: na elk gevecht dat gewonnen is mag de ander; op het naamplaatje tikken geeft de beurt ook door */
$('savon').onclick=()=>{duo={wie:0,held:[S.hero,ander(S.hero)]};duoH=S.hero;$('go').onclick();if(scr=='world')wissel(0)};
function wissel(w){if(!duo||duo.stoei)return;duo.wie=w;S.hero=duo.held[w];setKid();$('wiep').innerHTML=kop(S.hero)+'<span>'+(w?'Speler 2':'Speler 1')+'</span>';document.body.classList.add('samen');FX.win();burst(innerWidth/2,innerHeight*.45,['star','heart'],14);say(w?'Nu mag speler 2!':'Nu mag speler 1!',1)}
$('wiep').onclick=()=>{if(scr=='world'&&!lucht&&!rit)wissel(1-duo.wie)};
function duoUit(){duelUit();if(duoH!=null){S.hero=duoH;duoH=null;setKid()}duo=null;document.body.classList.remove('samen')}
$('wstop').onclick=()=>goBack();
/* ---------- evolutie: in een regenboogbel ---------- */""")
E("$('wok').onclick=leave;","$('wok').onclick=()=>{if(duo?.stoei)return nogEens();const w=E.won||E.m.boss&&S.boss[E.m.w];leave();if(duo&&w)setTimeout(()=>scr=='world'&&wissel(1-duo.wie),700)};")
E("setTimeout(()=>{if(live(me)){me.busy=0;acts()}},950)}","setTimeout(()=>{if(live(me)){if(m.duo)return uitgepraat(me).then(()=>live(me)&&duelBeurt(me));me.busy=0;acts()}},950)}")
E("show('enc');say(m.boss?","show('enc');if(m.duo)say('Klaar voor het stoeien? Daar gaan we!',1);else say(m.boss?")
E("function toTitle(){lStop();","function toTitle(){duoUit();lStop();")
E("starting=0;S.b[i]=1;S.bud=i;","starting=0;S.b[i]=1;S.bud=i;setTimeout(()=>duo&&!duo.stoei&&scr=='world'&&wissel(0),3500);")
E("else if(scr=='enc')leave();","else if(scr=='enc')duo?.stoei?toTitle():leave();else if(scr=='samen')toTitle();else if(scr=='pick'&&duo?.stoei){if(duo.k.length){duo.k=[];kiesDuo()}else toSamen()}")
E("$('go').style.display=$('lgo').style.display=","$('go').style.display=$('sgo').style.display=$('lgo').style.display=")
# twee controllers: degene die iets doet telt
E("g=[...navigator.getGamepads()].find(p=>p&&p.connected&&p.buttons.length>5)","{const G=[...navigator.getGamepads()].filter(p=>p&&p.connected&&p.buttons.length>5);g=G.find(p=>p.buttons.some(b=>b.pressed)||p.axes.slice(0,4).some(a=>Math.abs(a)>.35))||G[0]}")
E("#lkies{position:absolute;inset:0;","""#sgo{background:#c9a0ff}.kop{width:1.7em;height:1.7em;border-radius:50%;border:3px solid var(--k);background:#bdeaff;overflow:hidden;display:inline-block;flex:none}.kop img{display:block;width:190%;max-width:none;margin:-2% 0 0 -45%}.duok{display:flex}.duok .kop+.kop{margin-left:-.6em}
#samen{background:#2a1f3d99}#skies{position:absolute;inset:0;display:flex;gap:4vw;align-items:center;justify-content:center;padding:90px 5vw 30px}#skies .btn{flex:0 1 400px;flex-direction:column;gap:8px;height:min(56vh,400px);justify-content:center;border-radius:40px;font-size:clamp(24px,5vh,42px);padding:14px;white-space:normal;line-height:1.1}#skies svg{width:min(24vh,150px);height:min(24vh,150px)}#skies small{font-size:max(15px,.52em);font-weight:700}#savon{background:#9be88a}
#ptit .kop{width:1.25em;height:1.25em;vertical-align:-.28em;margin-right:.25em}.wrij{display:flex;gap:14px}#wstop{display:none}.duo #wstop{display:inline-flex}.duo .box{transition:transform .25s;padding-right:44px}.duo:has(#won.on) .box{display:none}.duo .box .kop{position:absolute;right:-14px;top:-16px;width:58px;height:58px}.duo .box.aan{background:#ffe98a;transform:scale(1.07);box-shadow:0 0 0 6px #ff5a4f}.duo .box:not(.aan){opacity:.8}#wh .kop{width:64px;height:64px}
#wiep{display:none;position:fixed;left:max(14px,env(safe-area-inset-left));top:92px;z-index:4;min-height:50px;padding:3px 16px 3px 6px;font-size:20px;gap:8px;background:var(--w)}#wiep .kop{width:42px;height:42px}body.samen:has(#world.on) #wiep{display:inline-flex}
@media(max-aspect-ratio:1/1){#skies{flex-direction:column;gap:22px;padding-top:150px}#skies .btn{flex:0 1 230px;width:min(86vw,420px)}#skies svg{width:84px;height:84px}#sgo{font-size:min(5.4vw,28px);padding:8px 16px}}
#lkies{position:absolute;inset:0;""")
E("$('go').style.display=$('sgo').style.display=","$('sgo').innerHTML='<span class=\"duok\">'+kop(0)+kop(1)+'</span><span>Samen</span>';$('go').style.display=$('sgo').style.display=")
i=h.index('</style>');h=h[:i]+"@media(min-aspect-ratio:1/1){#title .low{flex-wrap:nowrap;gap:clamp(8px,1.2vw,18px)}#title .who{gap:clamp(5px,.8vw,14px)}#title .who button{width:clamp(44px,5.4vw,88px)}#title .btn:not(#go){font-size:clamp(16px,2vw,30px);padding:6px clamp(9px,1.3vw,26px);gap:7px}#title .btn:not(#go) svg{width:clamp(22px,2.8vw,42px);height:clamp(22px,2.8vw,42px)}}\n"+h[i:]
open(O+'index.html','w').write(h)
