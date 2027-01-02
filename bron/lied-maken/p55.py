# kleurplaten ook van de evoluties: vorm 0 gewoon, 1 geevolueerd, 2 super (in de tekenmachine: nummer + 1000 x vorm)
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p54.py').read())
t=open(D+'v54t.js').read()
def TT(a,c):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,c)
TT("o=beast(i,0),an=","o=beast(i%1000,i/1000|0),an=")
TT("const kap=(v,a,b)","/* een nummer is het beestje + 1000 keer de vorm: 0 gewoon, 1 geëvolueerd, 2 super */\nconst kap=(v,a,b)")
TT("const nat=C[i].s=='water',kou=C[i].s=='kerst'||C[i].s=='sneeuw';","const c=C[i%1000],nat=c.s=='water',kou=c.s=='kerst'||c.s=='sneeuw';")
TT("({R,icoon})=>","({R,icoon,naam})=>")
TT("titel(x,C[i].n,","titel(x,naam(i%1000,i/1000|0),")
open(O+'tekenen.js','w').write(t)
E("icoon:i=>{icon(i);return icons[i+'-0']}","naam,icoon:n=>{const i=n%1000,u=n/1000|0;icon(i,u);return icons[i+'-'+u]}")
i=h.index("async function teken(b,naam,I){");j=h.index("$('tek').classList.add('bezig')",i)
h=h[:i]+"""async function teken(b,groep,I,u=0){tfoc=b;const n=++tnr,een=I.length==1,naamP=een?naam(I[0],u):groep+['',' evolutie',' super'][u];tpdf=null;FX.ok();$('tnm').textContent=een?naamP:groep;$('tblad').innerHTML='';$('tbezig').style.setProperty('--v','0%');
 $('tvorm').innerHTML=['Gewoon','Evolutie','Super'].map((t,k)=>`<button aria-pressed="${k==u}">${icon(I[0],k)}<span>${t}</span></button>`).join('');[...$('tvorm').children].forEach((q,k)=>q.onclick=()=>{if(k!=u)teken(b,groep,I,k)});
 """+h[j:]
i=h.index("async function teken(");j=h.index("catch(e){if(n==tnr)",i);q=h[i:j]
for a,c in[("if(I.length==1)say(naam);","if(een)say(naamP+'!');else if(u)$('tvorm').children[u].focus({preventScroll:true});"),("const B=I.length>1?await TM.veel(naam,I,stap):await TM.een(I[0]);","const L=I.map(i=>i+1000*u),B=een?await TM.een(L[0]):await TM.veel(groep,L,stap);"),("'Kleurplaat '+naam+'.pdf'","'Kleurplaat '+naamP+'.pdf'"),("'Kleurplaat '+naam)","'Kleurplaat '+naamP)")]:
    assert q.count(a)==1,(q.count(a),a);q=q.replace(a,c)
h=h[:i]+q+h[j:]
E('<button class="btn" id="tdl"></button>','<div id="tvorm"></div><button class="btn" id="tdl"></button>')
i=h.index('</style>');h=h[:i]+"""#tvorm{position:absolute;left:max(14px,env(safe-area-inset-left));top:54%;transform:translateY(-50%);display:flex;flex-direction:column;gap:12px}#tvorm button{width:min(17vh,118px);padding:4px 4px 6px;border:4px solid var(--k);border-radius:22px;background:var(--w);font-weight:800;font-size:clamp(13px,2.2vh,17px);line-height:1.1;display:flex;flex-direction:column;align-items:center}#tvorm button[aria-pressed=true]{background:var(--y)}#tvorm img{width:78%;aspect-ratio:1;object-fit:contain}
@media(min-aspect-ratio:1/1){#tvel{left:calc(min(17vh,118px) + 34px)}}
@media(max-height:480px) and (min-aspect-ratio:1/1){#tvorm{gap:6px;top:calc(50% + 34px)}#tvorm button{width:78px;height:78px;padding:2px;border-width:3px;border-radius:16px;font-size:12px}#tvorm img{width:52px}#tvel{left:110px!important;right:90px!important}}
@media(max-aspect-ratio:1/1){#tvorm{left:12px;right:12px;top:auto;bottom:116px;transform:none;flex-direction:row;justify-content:center}#tvorm button{width:min(27vw,130px)}#tvorm img{width:min(15vw,90px)}#tvel{bottom:calc(132px + min(15vw,90px) + 46px)!important}}
"""+h[i:]
open(O+'index.html','w').write(h)
