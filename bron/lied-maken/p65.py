# samen spelen: kies een coole naam uit een lijst; de rapstem zegt hem
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p64.py').read())
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a);h=h.replace(a,c)
E("""<button class="btn" id="savon"></button></div></section>""","""<button class="btn" id="savon"></button></div><div id="snamen"><button class="btn" id="snm0"></button><button class="btn" id="snm1"></button></div></section>
<section class="s" id="naam"><h2 class="nm" id="ntit"></h2><div id="nlist"></div></section>""")
# --- namen ---
E("const toSamen=()=>{duo=null;show('samen',$('sstoei'))};","""const NAMEN=[['Jona','star'],['Papa','kop'],['Mama','heart'],['Opa','teen'],['Oma','petal'],['Kapitein Vuur','flame'],['Ninja Bliksem','bolt'],['Turbo Tijger','klauw'],['Koning Kiwi','kiwi'],['Dino Donder','grr'],['Ridder Raket','vuurwerk'],['Super Banaan','banaan'],['Drakenbaas','schild'],['Piraat Pindakaas','boot'],['Prinses Glitter','gem'],['Professor Pannenkoek','toast'],['Robot Ronnie','robot'],['DJ Wiebel','note'],['Coole Krokodil','krok'],['Sterrenheld','moon'],['Meester Magneet','magneet'],['Koningin Konfetti','pop'],['Turbo Toetje','toetje']];
/* spn: de gekozen naam van speler w, of gewoon Speler 1 / Speler 2 */
const eigen=w=>{const n=S.spn?.[w];return NAMEN.some(x=>x[0]==n)?n:''},spn=w=>eigen(w)||(w?'Speler 2':'Speler 1');
function naamKnop(){[0,1].forEach(w=>{$('snm'+w).innerHTML=kop(w?ander(S.hero):S.hero)+'<span>'+(eigen(w)||'Kies een naam')+'</span>';$('snm'+w).setAttribute('aria-label',spn(w)+': kies een naam');$('snm'+w).onclick=()=>{FX.ok();toNaam(w)}})}
const toSamen=f=>{duo=null;naamKnop();show('samen',f||$('sstoei'))};
function toNaam(w){$('ntit').innerHTML=kop(w?ander(S.hero):S.hero)+'Kies je naam!';const nu=eigen(w),bezet=eigen(1-w),L=[...NAMEN.filter(x=>x[0]!=bezet),['','star']];$('nlist').innerHTML=L.map(([n,p])=>`<button class="btn${n&&n==nu?' nu':''}">${n?sh(p):''}<span>${n||'Geen naam'}</span></button>`).join('');const B=[...$('nlist').children];B.forEach((b,j)=>b.onclick=()=>{const n=L[j][0];S.spn=[eigen(0),eigen(1)];S.spn[w]=n;save();FX.win();burst(...mid(b),['star','heart'],16);toSamen($('snm'+w));if(n)say(n+'!')});const f=B.find(b=>b.classList.contains('nu'))||B[0];show('naam',f);$('nlist').scrollTop=0;f.scrollIntoView({block:'nearest'});say('Kies je naam!')}""")
E("+(w?'Speler 2, kies!':'Speler 1, kies!')","""+(eigen(w).length>9?'<span class="lang">'+spn(w)+', kies!</span>':spn(w)+', kies!')""")
E("say(w?'Speler 2, kies een beestje!':'Speler 1, kies een beestje!')","say(spn(w)+', kies een beestje!')")
E("say(me.wie?'Speler 2 is aan de beurt!':'Speler 1 is aan de beurt!',1)","say(spn(me.wie)+' is aan de beurt!',1)")
E("say(w?'Speler 2 wint! Goed gespeeld, allebei!':'Speler 1 wint! Goed gespeeld, allebei!',1)","say(spn(w)+' wint! Goed gespeeld, allebei!',1)")
E("'<span>'+(w?'Speler 2':'Speler 1')+'</span>'","'<span>'+spn(w)+'</span>'")
E("say(w?'Nu mag speler 2!':'Nu mag speler 1!',1)","say(spn(w)+' is aan de beurt!',1)")
E("else if(scr=='samen')toTitle();","else if(scr=='samen')toTitle();else if(scr=='naam')toSamen();")
# naamplaatje bij het stoeien
E("$(q).insertAdjacentHTML('afterbegin',kop(duo.held[w]))","""$(q).insertAdjacentHTML('afterbegin',kop(duo.held[w])+'<b class="spn">'+spn(w)+'</b>')""")
E("$(q).querySelector('.kop')?.remove();$(q).insert","$(q).querySelectorAll('.kop,.spn').forEach(e=>e.remove());$(q).insert")
E("$(q).querySelector('.kop')?.remove()}$('won')","$(q).querySelectorAll('.kop,.spn').forEach(e=>e.remove())}$('won')")
i=h.index("</style></head><body>")
h=h[:i]+"""#snamen{position:absolute;left:0;right:0;bottom:max(16px,3vh);display:flex;justify-content:center;gap:3vw}#snamen .btn{background:var(--w);font-size:clamp(17px,3.2vh,26px);padding:6px 22px 6px 8px;gap:10px;min-height:56px}#snamen .kop{width:44px;height:44px}#skies{padding-bottom:110px}#skies .btn{height:min(50vh,400px)}
#naam{background:#2a1f3d99}#ntit .kop{width:1.25em;height:1.25em;vertical-align:-.28em;margin-right:.25em}#nlist{position:absolute;inset:max(13vh,96px) 0 0;padding:18px max(24px,calc(50vw - 520px)) 34px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;align-content:start;overflow-y:auto;overscroll-behavior:contain}#nlist .btn{width:100%;min-height:76px;justify-content:flex-start;background:var(--w);font-size:clamp(18px,2.3vw,27px);line-height:1.05;padding:8px 14px;gap:12px;white-space:normal;text-align:left}#nlist .btn:nth-child(4n+2){background:#ffe08a}#nlist .btn:nth-child(4n+3){background:#bdeaff}#nlist .btn:nth-child(4n){background:#d9c2ff}#nlist svg{width:46px;height:46px;flex:none}#nlist .nu{outline:6px solid #ff5a4f}
.lang{font-size:.6em;-webkit-text-stroke-width:.3em}.spn{position:absolute;right:10px;bottom:-14px;white-space:nowrap;background:var(--k);color:var(--w);border-radius:99px;padding:2px 10px;font-size:15px;line-height:1.3}
@media(max-aspect-ratio:1/1){#snamen{flex-direction:column;align-items:center;gap:12px}#skies{padding-bottom:170px}#skies .btn{height:auto;flex:0 1 200px}#nlist{inset:150px 0 0;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;padding:14px 14px 30px}#nlist .btn{min-height:70px;font-size:17px;padding:6px 10px;gap:8px}#nlist svg{width:34px;height:34px}}
@media(max-height:480px) and (min-aspect-ratio:1/1){#nlist{inset:62px 84px 0;padding:10px 10px 22px;gap:10px}#nlist .btn{min-height:54px;font-size:17px;padding:4px 10px}#nlist svg{width:32px;height:32px}#skies{padding:62px 90px 78px}#skies .btn{height:100%;gap:2px;padding:6px}#snamen{bottom:10px}#snamen .btn{min-height:48px;font-size:17px;padding:3px 16px 3px 6px}#snamen .kop{width:36px;height:36px}}
"""+h[i:]
open(O+'index.html','w').write(h)
