# kleurplaten in het hoofdmenu
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p48.py').read())
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,c)
h=open(O+'index.html').read()
E('<script src="beestjes.js"></script>','<script src="beestjes.js"></script>\n<script src="tekenen.js"></script>')
h=h.replace('#plist',':is(#plist,#tlist)')
E("getElementById(':is(#plist,#tlist)","getElementById('#plist",0)
E('<button class="btn" id="lgo" style="display:none"></button>','<button class="btn" id="lgo" style="display:none"></button><button class="btn" id="tgo" style="display:none"></button>')
E('<section class="s kies" id="lied">','''<section class="s" id="plaat"><h2 class="nm">Kies een kleurplaat!</h2><div id="tlist"></div></section>
<section class="s" id="tek"><h2 class="nm" id="tnm"></h2><div id="tvel"><div id="tbezig"><span>Ik teken…</span><i></i></div><div id="tblad"></div></div><button class="btn" id="tdl"></button></section>
<section class="s kies" id="lied">''')
i=h.index('/* telefoon en tablet rechtop')
h=h[:i]+'''/* kleurplaten */
#tgo{background:#7fe39a}#tlist .btn{width:auto;height:auto;aspect-ratio:auto;min-height:64px;padding:6px 20px;border-radius:22px;background:#fff;font-size:clamp(17px,3vh,26px)}#tlist .btn svg{width:34px;height:34px}#tlist .alle{background:var(--y)}#tlist .tgr{flex:0 0 100%;grid-column:1/-1;display:flex;flex-wrap:wrap;gap:16px;justify-content:center;padding-bottom:6px}
#tlist{align-content:start;overflow-y:auto;overscroll-behavior:contain;inset:12vh 0 0;padding-top:18px}
#tvel{position:absolute;inset:14vh 3vw calc(13vh + 28px);display:flex;align-items:center;justify-content:center}#tblad{display:flex;gap:2vw;height:100%;width:100%;align-items:center;justify-content:center}#tblad canvas{min-width:0;max-width:100%;max-height:100%;border:5px solid var(--k);border-radius:14px;background:#fff;box-shadow:0 10px 0 #2a1f3d55}#tblad.twee canvas{max-width:49%}
#tbezig{position:absolute;background:var(--w);border:5px solid var(--k);border-radius:28px;padding:18px 30px;font-size:30px;font-weight:900;text-align:center;width:min(80vw,360px)}#tbezig i{display:block;height:18px;margin-top:12px;border-radius:9px;background:linear-gradient(90deg,#3dc46a var(--v,0%),#e3dcea 0)}#tek:not(.bezig) #tbezig,#tek.bezig #tblad{display:none}
#tdl{position:absolute;left:50%;bottom:3vh;transform:translateX(-50%);height:12vh;min-height:62px;max-height:96px;padding:6px 34px;font-size:clamp(22px,4vh,34px);background:#7fe39a;white-space:nowrap}#tek.bezig #tdl{opacity:.45;pointer-events:none}
'''+h[i:]
E('@media(prefers-reduced-motion:reduce){#mz','''@media(max-aspect-ratio:1/1){#tlist{align-content:start}#tlist .btn{width:auto}#tlist .tgr{gap:10px}#tlist .btn{min-height:54px;padding:4px 14px;font-size:min(4.6vw,24px)}#tlist .btn svg{width:28px;height:28px}#tvel{inset:calc(90px + min(12vw,78px)) 14px 124px}#tblad.twee{flex-direction:column}#tblad.twee canvas{max-width:100%;max-height:49%}.low{flex-wrap:wrap}}
@media(max-aspect-ratio:1/1){#lgo,#tgo{font-size:min(5.4vw,28px);padding:8px 16px}}
@media(max-height:480px) and (min-aspect-ratio:1/1){#tlist .btn{width:auto;min-height:44px;font-size:17px;border-radius:16px}#tvel{inset:62px 90px 74px}#tdl{height:56px;min-height:0;bottom:8px}.low{gap:14px}#title .btn:not(#go){font-size:18px;padding:6px 14px}}
@media(prefers-reduced-motion:reduce){#mz''')
# plaatje van een potlood op papier
E("lamp:P('M62 34h76","plaat:P('M30 28h110l30 30v116H30z','#fff',9)+P('M60 150l10-34 62-62 24 24-62 62z','#ffb02e',8)+P('M60 150l10-34 24 24z','#ffe9c4',7),pijl:P('M82 24h36v66h34l-52 58-52-58h34z','#fff',9)+P('M36 160h128v20H36z','#fff',8),lamp:P('M62 34h76")
E("$('mz').innerHTML=sh('note');","""/* ---------- kleurplaten: het spel tekent ze zelf (tekenen.js), dus elk nieuw beestje staat er vanzelf bij ---------- */
const TM=Tekenmachine({R,icoon:i=>{icon(i);return icons[i+'-0']}}),SRT={water:'Waterbeestjes',vuur:'Vuurbeestjes',plant:'Plantenbeestjes',lekkers:'Lekkere beestjes',dieren:'Dierenbeestjes',kerst:'Kerstbeestjes',springen:'Springbeestjes',muziek:'Muziekbeestjes'};
let tnr=0,tpdf=null,tfoc=null;
/* een groep komt erbij zodra er vier beestjes van die soort zijn */
const tgroepen=()=>{const g={};C.forEach((c,i)=>(g[c.s]??=[]).push(i));return[['Alle beestjes','ster',C.map((_,i)=>i)],...Object.entries(g).filter(e=>e[1].length>3).sort((a,b)=>b[1].length-a[1].length).map(([s,I])=>[SRT[s]||s[0].toUpperCase()+s.slice(1),SOORT[s][0],I])]};
function toPlaat(){FX.ok();const G=tgroepen(),vol=C.map((_,i)=>i).reverse();if(!$('tlist').children.length){$('tlist').innerHTML='<div class="tgr">'+G.map((g,j)=>`<button class="btn ${j?'':'alle'}">${sh(j?g[1]:'star')}<span>${g[0]}</span></button>`).join('')+'</div>'+vol.map(i=>`<button aria-label="Kleurplaat ${C[i].n}">${icon(i)}</button>`).join('');[...$('tlist').querySelectorAll('.btn')].forEach((b,j)=>b.onclick=()=>teken(b,G[j][0],G[j][2]));[...$('tlist').children].slice(1).forEach((b,j)=>b.onclick=()=>teken(b,C[vol[j]].n,[vol[j]]))}
 show('plaat',$('tlist').querySelector('button'));say('Kies een kleurplaat!')}
async function teken(b,naam,I){tfoc=b;const n=++tnr;tpdf=null;FX.ok();$('tnm').textContent=naam;$('tblad').innerHTML='';$('tbezig').style.setProperty('--v','0%');$('tek').classList.add('bezig');show('tek',$('tdl'));if(I.length==1)say(naam);
 await even(120);try{const stap=v=>{if(n!=tnr)throw 0;$('tbezig').style.setProperty('--v',Math.round(v*100)+'%')};await document.fonts?.load('900 40px Grandstander').catch(()=>{});
  const B=I.length>1?await TM.veel(naam,I,stap):await TM.een(I[0]);if(n!=tnr)return;$('tblad').className=B.length>1?'twee':'';B.slice(0,2).forEach(p=>$('tblad').append(p.k));
  tpdf={naam:'Kleurplaat '+naam+'.pdf',blob:await TM.pdf(B,'Kleurplaat '+naam)};if(n!=tnr)return;$('tek').classList.remove('bezig');FX.win();$('tdl').focus({preventScroll:true})}
 catch(e){if(n==tnr){console.error(e);$('tnm').textContent='Dat lukte niet. Probeer het nog eens!';$('tek').classList.remove('bezig')}}}
const APPEL=/iP(hone|ad|od)/.test(navigator.userAgent)||/Mac/.test(navigator.platform||'')&&navigator.maxTouchPoints>1;
$('tdl').onclick=async()=>{const p=tpdf;if(!p)return;try{const dl=window.claude?.use&&await window.claude.use('downloads');if(dl)await dl.save({filename:p.naam,data:p.blob});
  else{const f=new File([p.blob],p.naam,{type:'application/pdf'});if(APPEL&&navigator.canShare?.({files:[f]}))await navigator.share({files:[f]});else{const a=document.createElement('a');a.href=URL.createObjectURL(p.blob);a.download=p.naam;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),60000)}}
  FX.win();burst(innerWidth/2,innerHeight*.7,['star','heart'],14)}catch(e){if(e?.name!='AbortError')console.warn(e)}};
$('tgo').onclick=toPlaat;$('tgo').innerHTML=sh('plaat')+'<span>Kleurplaten</span>';$('tdl').innerHTML=sh('pijl')+'<span>Download</span>';
$('mz').innerHTML=sh('note');""")
E("else if(scr=='enc')leave();","else if(scr=='tek'){tnr++;show('plaat',tfoc);tfoc?.scrollIntoView({block:'nearest'})}else if(scr=='plaat')toTitle();else if(scr=='enc')leave();")
E("$('go').style.display=$('lgo').style.display='';","$('go').style.display=$('lgo').style.display=$('tgo').style.display='';")
open(O+'index.html','w').write(h)
# --- wasd ook in de menu's, en een springknop voor aanraakschermen ---
E("ArrowDown:[0,1]};","ArrowDown:[0,1],a:[-1,0],d:[1,0],w:[0,-1],s:[0,1]};")
E('<section class="s" id="world"></section>','<section class="s" id="world"></section><button class="btn" id="spring" aria-label="Springen"></button>')
E("/* kleurplaten */\n","/* springknop: alleen na aanraken met een vinger */\n#spring{position:fixed;right:max(20px,env(safe-area-inset-right));bottom:max(22px,env(safe-area-inset-bottom));z-index:4;width:92px;height:92px;border-radius:50%;padding:0;background:#7fe39a;display:none;touch-action:manipulation}#spring svg{width:52px;height:52px}body.vinger:has(#world.on) #spring{display:flex;align-items:center;justify-content:center}\n/* kleurplaten */\n")
E("$('stoei').onclick=daag;","""$('stoei').onclick=daag;
addEventListener('pointerdown',e=>document.body.classList.toggle('vinger',e.pointerType=='touch'),true);
$('spring').innerHTML=V(L('M100 168V44M52 88l48-48 48 48',K,30)+L('M100 168V44M52 88l48-48 48 48','#fff',14));$('spring').onpointerdown=e=>{e.preventDefault();if(scr=='world'&&!dk&&!jy){jv=onder()?6.2:8.4;if(zee)spetter(H.position.x,H.position.z,8,1.3);jy=.01;FX.jump()}};""")
open(O+'index.html','w').write(h)
E("#tdl{position:absolute;","#tdl svg{flex:none;width:44px;height:44px}#tdl{position:absolute;")
E("#tlist .tgr{gap:10px}","#tlist .tgr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}#tlist .alle{grid-column:1/-1}")
E("#title .btn:not(#go){font-size:18px;padding:6px 14px}","#title .low{flex-wrap:nowrap}#title .who{gap:6px}#title .who button{width:46px}#title .btn:not(#go){font-size:17px;padding:4px 10px}#go{font-size:26px;padding:8px 26px}")
E("loop in third person over vier eilanden","loop in third person over zes eilanden");E("Zesenzeventig beestjes die elk","Tientallen beestjes die elk");E("Werkt met controller, toetsenbord en muis.","Kleurplaten van elk beestje als pdf. Werkt met controller, toetsenbord, muis en touch.")
E("4.6vw,24px)","4.2vw,24px)")
open(O+'index.html','w').write(h)
