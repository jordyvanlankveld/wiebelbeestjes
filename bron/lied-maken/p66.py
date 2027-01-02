# Coronamon (met mondkapje) en Croissantjesmon
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p65.py').read())
def B(a,c,n=1):
    global b
    assert b.count(a)==n,(b.count(a),a);b=b.replace(a,c)
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a);h=h.replace(a,c)
i=b.index("\n];",b.index("{n:'Schoenamon'"))
b=b[:i]+(""if b[:i].rstrip().endswith(",") else ",")+"""
/* een pluizig virusbolletje dat netjes een mondkapje draagt */
{n:'Coronamon',jona:1,w:0,roep:'Hatsjoe! ',m:'Corona-aanval',p:'virus',na:'moet niezen!',o:[[0,1.2,1.2],[-.9,1.3,.3],[.9,1.3,.3]],h:1.25,t:[0,2.35,0],b(g){const G='#7ed957',R='#f2453d',M='#a9dcff',W='#fffdf5',u=g.userData;u.wissel=0;const J=sub(g);
 s(J,G,0,1.25,0,.92,.9,.88);
 /* steeltjes met rode knopjes, rondom; voor het gezicht blijft het leeg */
 const K=[];for(let i=0;i<34;i++){const y=1-2*(i+.5)/34,r=Math.sqrt(1-y*y),a=i*2.39996,x=Math.cos(a)*r,z=Math.sin(a)*r;if(z>.42&&y<.72||y<-.78)continue;const o=sub(J,x*.88,1.25+y*.86,z*.84);o.quaternion.setFromUnitVectors(new TH.Vector3(0,1,0),new TH.Vector3(x,y,z).normalize());cy(o,'#4fae3a',0,.12,0,.05,.075,.28,0,'m',10);s(o,R,0,.31,0,.13,.1,.13);K.push([o,i])}
 for(const[x,y]of[[-.5,1.95],[.52,1.9],[.02,2.0]])s(J,'#a5ec83',x*.8,y*.98,.52,.09,.07,.05);
 ey(J,1.5,.76,.3,.2);blush(J,1.27,.76,.56);
 /* mondkapje met plooien, elastiekjes en een getekende glimlach */
 const m=sub(J,0,1.0,.68,[.12,0,0]);s(m,M,0,0,.02,.56,.36,.27);rb(m,W,0,.29,.13,.74,.07,.16,.03);rb(m,W,0,-.27,.14,.62,.07,.14,.03);for(const y of[.1,-.09])tu(m,'#7fbfee',[[-.46,y,.15],[-.2,y-.02,.27],[.2,y-.02,.27],[.46,y,.15]],.018);
 tu(m,'#3a2f55',[[-.17,.03,.29],[-.08,-.06,.31],[.08,-.06,.31],[.17,.03,.29]],.028);
 flip2(q=>tu(J,W,[[q*.5,1.2,.74],[q*.8,1.32,.5],[q*.95,1.2,.18],[q*.82,1.0,.5],[q*.5,.86,.72]],.03));
 flip2(q=>{s(J,'#4fae3a',q*.36,.26,.12,.24,.17,.33);cy(J,G,q*.34,.42,.04,.12,.13,.3)});
 const A=[];flip2(q=>A.push([arm(J,q,.8,1.05,.2,G,W),q]));
 let v=0;u.an=t=>{const f=performance.now()<u.wissel;v+=((f?1:0)-v)*.15;const n=Math.sin(t*3);J.scale.set(1+n*.02+v*.05*Math.sin(t*22),1-n*.025,1);J.rotation.x=-v*.16+v*Math.max(0,Math.sin(t*12))*.4;K.forEach(([o,i])=>o.scale.setScalar(1+Math.sin(t*3.4+i*1.3)*.1+v*Math.sin(t*18+i)*.2));A.forEach(([a,q])=>a.rotation.z=q*(Math.sin(t*3.1+q)*.18+v*.5))}}},
/* een knapperig croissantje met een sjaaltje en een krulsnor */
{n:'Croissantjesmon',jona:1,w:0,roep:'Oe la la! ',m:'Croissantjesaanval',p:'croissant',na:'zit vol kruimels!',o:[[0,1.3,1.1],[-1,1,.4],[1,1,.4]],h:1.25,t:[0,2.2,0],b(g){const C1='#eba650',C2='#c9782c',W='#fffdf5',R='#f2453d',u=g.userData;u.wissel=0;const J=sub(g);
 /* de lagen van het croissantje, in een boog met de puntjes naar voren en omlaag */
 const P=[];for(let i=-5;i<=5;i++){const a=i*.31,k=Math.abs(i),o=sub(J,Math.sin(a)*1.06,1.38-(1-Math.cos(a))*.78,-.1+(1-Math.cos(a))*.42,[0,-a*.35,-a*.92]),r=.68-k*.092;s(o,C1,0,0,0,.27-k*.014,r,r*.94);if(k<5)flip2(q=>{if(q*i>=0||!i)tor(o,C2,q*(.2-k*.01),0,0,r*.83,.045,PI*2,[0,PI/2,0])});P.push([o,i])}
 /* glanzende boterstreepjes */
 for(const[x,y,z]of[[-.42,1.93,.2],[.46,1.9,.2],[0,2.02,.12]])s(J,'#ffd98f',x,y,z,.12,.035,.09);
 ey(J,1.5,.52,.25,.17);blush(J,1.27,.53,.46);mouth(J,0,1.1,.6,.1);s(J,'#e08f3c',0,1.33,.6,.09,.075,.08);
 flip2(q=>tu(J,'#5b3420',[[0,1.22,.63],[q*.16,1.18,.64],[q*.31,1.22,.6],[q*.37,1.33,.56],[q*.3,1.36,.57]],.035));
 /* sjaaltje */
 tor(J,R,0,.82,.08,.5,.12,PI*2,[PI/2,0,0]);s(J,R,.24,.8,.6,.13,.12,.1);flip2(q=>rb(J,R,.24+q*.11,.58,.62,.15,.36,.06,.03,[0,0,q*.3]));for(const[x,y]of[[.1,.6],[.36,.54]])s(J,W,x,y,.66,.035,.035,.02);
 flip2(q=>{cy(J,C2,q*.27,.42,.02,.11,.12,.5);s(J,'#5b3420',q*.29,.15,.12,.2,.14,.3)});
 const A=[];flip2(q=>A.push([arm(J,q,.62,.98,.3,C1,W),q]));
 let v=0;u.an=t=>{const f=performance.now()<u.wissel;v+=((f?1:0)-v)*.15;J.position.y=Math.abs(Math.sin(t*2.6))*.06+v*Math.abs(Math.sin(t*12))*.2;J.rotation.z=Math.sin(t*2.6)*.045;J.rotation.y=v*Math.sin(t*14)*.3;P.forEach(([o,i])=>{o.position.z=-.1+(1-Math.cos(i*.31))*.42+Math.sin(t*2.6+i)*.012});A.forEach(([a,q])=>a.rotation.z=q*(Math.sin(t*2.6+q)*.2+v*Math.abs(Math.sin(t*11))*.8))}}},"""+b[i:]
B("Schoenamon:{n:'Rolschaatsamon'","""Coronamon:{n:'Dokteramon',c:{'#7ed957':'#6fe0d2','#4fae3a':'#2fa99c','#a5ec83':'#b4f5ec','#a9dcff':'#fffdf5','#7fbfee':'#cfd8ea','#f2453d':'#ff7eb6'},o:[[0,1.2,1.2],[-1,1.4,.4],[1,1.4,.4]],t:[0,2.95,0],b(g){
 /* dokterspet met een hartje, stethoscoop, spiegeltje en een pleister */
 const p=sub(g,0,2.2,.05,[-.1,0,0]);cy(p,'#fffdf5',0,.1,0,.56,.5,.3,0,'m',30);s(p,'#fffdf5',0,.28,0,.6,.26,.56);tor(p,'#4aa8ff',0,-.02,0,.52,.06,PI*2,[PI/2,0,0]);flip2(q=>s(p,'#ff4f6d',q*.075,.18,.53,.1,.1,.05));mk(p,new TH.ConeGeometry(.15,.2,20),'#ff4f6d',[0,.07,.53],0,[PI,0,0]);
 tu(g,'#3a3f5c',[[-.5,.98,.78],[-.42,.62,.9],[0,.42,.98],[.42,.62,.9],[.5,.98,.78]],.045);const st=sub(g,0,.42,.98);tu(st,'#3a3f5c',[[0,0,0],[.05,-.12,.08],[.16,-.16,.12]],.045);cy(st,'#dfe6f2',.22,-.17,.14,.15,.15,.07,[PI/2,0,0],'g',24);cy(st,'#ff4f6d',.22,-.17,.18,.09,.09,.04,[PI/2,0,0],'m',20);
 const k=sub(g,-.52,1.86,.6,[-.55,-.45,.6]);rb(k,'#ffc9a0',0,0,0,.42,.16,.05,.05);rb(k,'#ffe3cc',0,0,.02,.14,.14,.05,.02);
 /* dokterstas */
 const t=sub(g,1.18,.55,.42,[0,-.3,0]);rb(t,'#ff4f6d',0,0,0,.62,.46,.3,.08);rb(t,'#fffdf5',0,.05,.16,.2,.2,.03,.04);s(t,'#ff4f6d',0,.05,.185,.06,.06,.02);tor(t,'#3a3f5c',0,.24,0,.14,.04,PI);
 meer(g,q=>{t.position.y=.55+Math.abs(Math.sin(q*3))*.08;t.rotation.z=Math.sin(q*3)*.1;st.rotation.z=Math.sin(q*2.4)*.12})}},
Croissantjesmon:{n:'Parijsamon',c:{'#eba650':'#f6bf5a','#c9782c':'#8a4a22','#f2453d':'#3f7fe0'},o:[[0,1.4,1.1],[-1.1,1.1,.4],[1.1,1.1,.4]],t:[-.34,2.75,.05],b(g){
 /* een baret, chocola, en achter hem een Eiffeltoren met lichtjes */
 const p=sub(g,-.3,2.06,.12,[.05,0,.22]);s(p,'#d8344f',0,.12,0,.6,.2,.56);cy(p,'#a8223c',0,-.02,0,.42,.44,.1,0,'m',28);cy(p,'#d8344f',0,.34,0,.03,.04,.14);
 const T=sub(g,.55,.0,-.95,[0,.2,0]),K='#7a6a8f';for(const x of[-1,1])for(const z of[-1,1])tu(T,K,[[x*.62,0,z*.62],[x*.36,.75,z*.36],[x*.2,1.5,z*.2],[x*.07,2.7,z*.07]],.075);
 rb(T,K,0,.86,0,.92,.1,.92,.03);rb(T,K,0,1.62,0,.56,.09,.56,.03);cy(T,K,0,2.75,0,.12,.16,.16);cy(T,'#ffcf33',0,3.05,0,.02,.05,.5,0,'g');const st=sub(T,0,3.4,0);mk(st,star3(.2),'#ffe45c',[0,0,0]);
 for(const y of[.3,1.2,2.05])for(const q of[-1,1]){const w=y<.5?.5:y<1.5?.27:.13;tu(T,K,[[-w,y-q*.18,w],[w,y+q*.18,w]],.035);tu(T,K,[[w,y-q*.18,-w],[w,y+q*.18,w]],.035);tu(T,K,[[-w,y-q*.18,-w],[-w,y+q*.18,w]],.035)}
 const L=[];for(let i=0;i<14;i++){const y=.35+i*.17,w=.52-y*.17,a=i*2.4;const o=sub(T,Math.sign(Math.cos(a))*w,y,Math.sign(Math.sin(a))*w);s(o,['#ffe45c','#ff8fc0','#8fe3ff'][i%3],0,0,0,.075,.075,.075,0,'e');L.push([o,i])}
 for(let i=-3;i<=3;i++)tu(g,'#5b3420',[[i*.24-.06,1.98-i*i*.045,-.25],[i*.24,2.06-i*i*.05,.05],[i*.24+.05,1.96-i*i*.05,.33]],.04);
 meer(g,q=>{L.forEach(([o,i])=>o.scale.setScalar(.7+Math.max(0,Math.sin(q*4+i*1.9))*.8));st.rotation.y=q*2;p.rotation.z=.22+Math.sin(q*2.6)*.06})}},
Schoenamon:{n:'Rolschaatsamon'""")
B("SOORT.schoenen=['schoen','Schoenamon'];","SOORT.schoenen=['schoen','Schoenamon'];SOORT.virus=['virus','Coronamon'];SOORT.croissant=['croissant','Croissantjesmon'];")
import math
kn=''.join('<path d="M%.0f %.0fL%.0f %.0f" stroke="#2a1f3d" stroke-width="9"/><circle cx="%.0f" cy="%.0f" r="13" fill="#f2453d" stroke="#2a1f3d" stroke-width="7"/>'%(100+52*math.cos(a),100+52*math.sin(a),100+76*math.cos(a),100+76*math.sin(a),100+80*math.cos(a),100+80*math.sin(a)) for a in [k*math.pi/4 for k in range(8)])
E("const SH={","const SH={virus:'"+kn+"<circle cx=\"100\" cy=\"100\" r=\"54\" fill=\"#7ed957\" stroke=\"#2a1f3d\" stroke-width=\"9\"/>'+'<circle cx=\"82\" cy=\"88\" r=\"9\" fill=\"#2a1f3d\"/><circle cx=\"118\" cy=\"88\" r=\"9\" fill=\"#2a1f3d\"/>'+P('M66 104h68q2 34-34 36q-36-2-34-36z','#a9dcff',7),croissant:P('M18 138q-4-86 82-96q86 10 82 96q-2 14-16 6q-22-40-66-42q-44 2-66 42q-14 8-16-6z','#eba650',10)+'<path d=\"M44 78l24 34M82 46l6 54M118 46l-6 54M156 78l-24 34\" stroke=\"#a85a1c\" stroke-width=\"9\" stroke-linecap=\"round\" fill=\"none\"/>',")
E("schoen:[mini(g=>{","""virus:[mini(g=>{s(g,'#7ed957',0,0,0,.17,.17,.17);for(let i=0;i<14;i++){const y=1-2*(i+.5)/14,r=Math.sqrt(1-y*y),a=i*2.4,x=Math.cos(a)*r,z=Math.sin(a)*r;s(g,'#4fae3a',x*.18,y*.18,z*.18,.03,.03,.03);s(g,'#f2453d',x*.23,y*.23,z*.23,.045,.045,.045)}flip2(q=>s(g,'#2a1f3d',q*.06,.04,.155,.026,.034,.02))}),mini(g=>{s(g,'#a9dcff',0,0,0,.24,.15,.1);rb(g,'#fffdf5',0,.12,.03,.32,.035,.07,.015);rb(g,'#fffdf5',0,-.11,.03,.28,.035,.07,.015);flip2(q=>tu(g,'#fffdf5',[[q*.19,.09,0],[q*.34,.04,-.04],[q*.34,-.04,-.04],[q*.19,-.09,0]],.016))})],croissant:[mini(g=>{for(let i=-3;i<=3;i++){const a=i*.42,k=Math.abs(i);s(g,i%2?'#d98a38':'#eba650',Math.sin(a)*.27,Math.cos(a)*.24-.16,0,.075,.15-k*.031,.13-k*.026,[0,0,-a])}}),mini(g=>{for(let i=-3;i<=3;i++){const a=i*.42,k=Math.abs(i);s(g,i%2?'#5b3420':'#f6bf5a',Math.sin(a)*.22,Math.cos(a)*.2-.13,0,.06,.12-k*.025,.105-k*.02,[0,0,-a])}})],schoen:[mini(g=>{""")
open(O+'beestjes.js','w').write(b);open(O+'index.html','w').write(h)
