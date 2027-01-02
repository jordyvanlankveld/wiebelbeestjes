# sterk en simpel, en nul tot drie evoluties
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p56.py').read())
def B(a,c,n=1):
    global b
    assert b.count(a)==n,(b.count(a),a);b=b.replace(a,c)
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a);h=h.replace(a,c)
# ---- Dozamon
B("/* een vieze luier met vliegjes eromheen */\n","""/* een kartonnen doos */
{n:'Dozamon',jona:1,w:0,roep:'Verrassing! ',m:'Dozenaanval',p:'doos',na:'zit onder de dozen!',o:[[0,1.7,.3],[-.8,1.2,.7],[.8,1.2,.7]],h:1.1,t:[0,2.3,0],b(g){const K='#c98f55',L='#e2b27a',D='#8f5f33',T='#f3dfae',u=g.userData;u.wissel=0;const J=sub(g,0,0,0);
 rb(J,K,0,1.02,0,1.36,1.1,1.1,.07);rb(J,D,0,1.55,0,1.2,.06,.94,.02);rb(J,T,0,.62,.555,1.3,.15,.02,.01);rb(J,T,0,.62,-.555,1.3,.15,.02,.01);flip2(q=>rb(J,T,q*.685,.62,0,.02,.15,1.0,.01));
 mk(J,new TH.ExtrudeGeometry(hart(.13),{depth:.02,bevelEnabled:false}),'#ff5a6e',[.5,.92,.56]);flip2(q=>{for(let i=0;i<2;i++)mk(J,new TH.ConeGeometry(.075,.13,3),D,[-.52+q*.075,.97,.565],[1,1,.12],0);rb(J,D,-.52+q*.075,.86,.56,.04,.1,.015,.005)});
 const F=[];flip2(q=>{const o=sub(J,q*.67,1.57,0);rb(o,L,q*.26,0,0,.54,.05,1.06,.02);rb(o,T,q*.26,.03,0,.5,.012,.15,.004);F.push([o,q,'z'])});for(const q of[1,-1]){const o=sub(J,0,1.57,q*.54);rb(o,L,0,0,q*.22,1.28,.05,.44,.02);F.push([o,q,'x'])}
 ey(J,1.2,.55,.26,.17);mouth(J,0,.93,.57,.15);blush(J,.97,.56,.42);
 flip2(q=>{tu(g,K,[[q*.36,.5,.02],[q*.38,.22,.05]],.1);rb(g,'#4f86d6',q*.38,.12,.12,.3,.2,.46,.08)});
 const A=[];flip2(q=>A.push([arm(J,q,.66,1.05,.1,L,'#fff3dc'),q]));
 const P=[];[['#ffd27a','#ff5a6e',.36],['#8fd0ff','#ffcf33',.3],['#b9f08a','#8b5cf6',.25]].forEach(([c,l,z],i)=>{const o=sub(g);rb(o,c,0,0,0,z,z,z,.04);rb(o,l,0,0,0,z*1.03,z*1.03,z*.24,.02);rb(o,l,0,0,0,z*.24,z*1.03,z*1.03,.02);flip2(q=>s(o,l,q*z*.2,z*.6,0,z*.2,z*.12,z*.08,[0,0,q*.5]));o.position.set((i-1)*.36,1.74+(i==1?.14:0),i==1?-.14:.06);P.push(o)});
 let v=0;u.an=t=>{const f=performance.now()<u.wissel;v+=((f?1:0)-v)*.15;F.forEach(([o,q,a],i)=>o.rotation[a]=(a=='z'?q:-q)*(.35+Math.sin(t*2.4+i)*.12+v*(.5+Math.sin(t*20+i)*.3)));J.position.y=Math.abs(Math.sin(t*2.6))*.05+v*Math.abs(Math.sin(t*14))*.1;J.rotation.z=Math.sin(t*2.6)*.03;A.forEach(([a,q])=>{a.rotation.z=q*(Math.sin(t*3+q)*.14+v*Math.abs(Math.sin(t*11))*.9)});P.forEach((o,i)=>{const h=Math.abs(Math.sin(t*2.6+i*1.05))*(.22+v*.6);if(u.raket){const a=t*1.1+i*2.1;o.position.set(Math.sin(a)*1.35,1.9+h,Math.cos(a)*1.2)}else o.position.set((i-1)*.36,1.74+h+(i==1?.12:0),i==1?-.14:.06);o.rotation.set(t*(.4+i*.1)*.5,t*.8+i,0)})}}},
/* een vieze luier met vliegjes eromheen */
""")
B("Viezeluier:{n:'Bloemenluier'","""Dozamon:{n:'Raketdozamon',c:{'#4f86d6':'#e8433f'},t:[0,3.75,0],b(g){const K='#c98f55',L='#e2b27a',R='#e8433f',Y='#ffcf33',T='#f3dfae';g.userData.raket=1;rb(g,K,0,1.8,0,.86,.6,.7,.06);rb(g,L,0,2.35,0,1.04,.78,.86,.06);rb(g,T,0,2.12,.435,1,.12,.02,.01);cy(g,Y,0,2.42,.42,.25,.25,.06,[PI/2,0,0],'g');cy(g,'#8fdcff',0,2.42,.45,.18,.18,.05,[PI/2,0,0],'g');s(g,'#ffffff',-.06,2.48,.48,.05,.04,.02,0,'e');mk(g,new TH.ConeGeometry(.74,.95,4),R,[0,3.2,0],[1,1,.84],[0,PI/4,0]);mk(g,star3(.17),Y,[0,3.72,0],0,0,'e');
 flip2(q=>{mk(g,star3(.1),q>0?R:'#4f86d6',[q*.39,2.62,.44],0,0);const S=new TH.Shape();S.moveTo(0,0);S.lineTo(.62,-.62);S.lineTo(.62,-1.0);S.lineTo(0,-.78);const e=new TH.ExtrudeGeometry(S,{depth:.09,bevelEnabled:true,bevelSize:.02,bevelThickness:.02,bevelSegments:1});mk(g,e,R,[q*.68,1.25,-.3],0,[0,q>0?0:PI,0]);cy(g,L,q*.42,.62,-.68,.17,.22,.46);cy(g,'#6b7180',q*.42,.36,-.68,.22,.17,.1);flame(g,q*.42,.2,-.68,.5)})}},
Viezeluier:{n:'Bloemenluier'""")
B("SOORT.luier=['luier','Viezeluier'];","SOORT.luier=['luier','Viezeluier'];SOORT.dozen=['doos','Dozamon'];")
E("const SH={","const SH={doos:P('M20 78l80-34 80 34v78l-80 34-80-34z','#c98f55',9)+F('M24 82l76 31v72l-76-32z','#dda66c')+L('M20 78l80 34 80-34M100 112v78',K,8)+P('M20 78l80 34-26 22-74-32zM180 78l-80 34 26 22 74-32z','#f0c590',7)+F('M48 150l26 11v12l-26-11z','#ff5a6e'),")
E("luier:[mini(g=>{s(g,'#ffffff'","doos:[['#c98f55','#f3dfae'],['#ffd27a','#ff5a6e'],['#8fd0ff','#ffcf33'],['#dda66c','#4f86d6']].map(([c,l])=>mini(g=>{rb(g,c,0,0,0,.42,.42,.42,.04);rb(g,l,0,0,0,.432,.432,.1,.02);rb(g,l,0,0,0,.1,.432,.432,.02)})),luier:[mini(g=>{s(g,'#ffffff'")
E("const T2={","const T2={dozen:[['Pakjesregen','cadeau'],['Verhuisstorm','doos']],")
# ================= beestjes: kracht, extra's voor de sterkste, en de derde evolutie =================
B("function beast(i,st=0){","""/* hoe sterk is een beestje (1 tot 5) en hoe vaak kan het evolueren (0 tot 3)? wat hier niet staat, heeft kracht 3 en twee evoluties */
const KR={5:'Zeilosaurus Vulcanomon Kasteelamon Inktvisamon Tijgeramon Grasleeuwamon Bubbeldraak Stroomamon Pandamon Walvisamon',4:'Ritsspook Puzzel Beramon Diplomon Trainamon Schroefmachinamon Gereedschapskistamon Raceautomon Vliegmon Giraffamon Vuurwerkamon Cadeaubonbon Gaapjak Magneetamon Paardamon Wolkamon',2:'Taartbij Parakwal Popkip Slaapschaap Sokkamon Slakkamon Bekermon Paddenstoelie Stickeramon Stiftamon Lampamon Huismon Plantamon Slabberieonio Plonshoorn Pietje_Pietje Poesje_Poesje Dartamon Uilamon Emmerkrab',1:'Graspolletje Pluisbol Toostie Kerstballetje Stuiterballamon Vliegeramon Viezeluier Toetjesmon Badeendamon Chipsamon Sokvis Bomamon Toetermol Banana'},
MX={0:'Graspolletje Pluisbol Toostie Kerstballetje Stuiterballamon Vliegeramon Bomamon Toetermol Slaapschaap',1:'Sokvis Taartbij Parakwal Popkip Viezeluier Banana Chipsamon Toetjesmon Badeendamon Stickeramon Stiftamon Lampamon Bekermon Sokkamon Slakkamon Huismon Paddenstoelie Plantamon Dartamon Plonshoorn Stokstaartie Uilamon Pietje_Pietje Poesje_Poesje Slabberieonio',3:'Zeilosaurus Vulcanomon Kasteelamon Inktvisamon Tijgeramon Grasleeuwamon Bubbeldraak Stroomamon Pandamon Ritsspook Puzzel Beramon'};
C.forEach(c=>{c.kr=3;c.mx=2});for(const[T,k]of[[KR,'kr'],[MX,'mx']])for(const v in T)for(const n of T[v].split(' ')){const c=C.find(c=>c.n==n.replace(/_/g,' '));if(!c)throw new Error('onbekend beestje: '+n);c[k]=+v}
/* sterke beestjes hebben net wat meer: klauwen, stekels, armbanden, medailles */
const klauw=(g,q,x,y,z,n=3,d=.1,r=.035,l=.15)=>{for(let i=0;i<n;i++)stek(g,'#fffaf0',q*x+(i-(n-1)/2)*d,y,z-Math.abs(i-(n-1)/2)*.03,r,l,[PI/2,0,0],'g')},
medaille=(g,x,y,z,r=.13,c='#ff4d6d')=>{cy(g,'#ffcf33',x,y,z,r,r,.05,[PI/2,0,0],'g');mk(g,star3(r*.62),c,[x,y,z+.03],0,0,'g')};
const POL={
Zeilosaurus(g){[[.93,-1.15,.2],[.74,-1.5,.17],[.76,-1.85,.14],[.88,-2.12,.12]].forEach(([y,z,r],i)=>stek(g,i%2?'#ffc02e':'#ff8a1f',0,y+.06,z,r*.55,r*1.7,[-.5,0,0]));flip2(q=>{klauw(g,q,.42,.07,.27);klauw(g,q,.4,1.0,1.1,3,.06,.022,.1);for(let i=0;i<3;i++)tu(g,'#8f1a1a',[[q*(.5-i*.02),1.25-i*.2,.1-i*.12],[q*.55,1.1-i*.2,-.05-i*.12],[q*.47,.92-i*.2,-.1-i*.12]],.035);s(g,'#ff8a1f',q*.53,.78,-.2,.05,.13,.14)})},
Vulcanomon(g){for(let i=0;i<11;i++){const a=i*PI*2/11+.2;if(Math.sin(a)>.75)continue;mk(g,new TH.DodecahedronGeometry(.13+i%3*.05),i%2?'#5a342b':'#7a4a3a',[Math.cos(a)*1.02,.13,Math.sin(a)*1.02],0,[i,i*2,0])}flip2(q=>{for(let i=0;i<3;i++)stek(g,'#5a342b',q*(.62+i*.13),1.55-i*.22,-.12,.09,.36,[0,0,-q*(.4+i*.2)]);s(g,'#ff7a1a',q*1.14,1.3,.8,.09,.09,.05,0,'e')});rb(g,'#5a342b',0,1.46,.53,.62,.09,.12,.04,[-.35,0,0])},
Inktvisamon(g){tor(g,'#ffcf33',0,.98,-.01,.7,.045,PI*2,[PI/2,0,0],'g');mk(g,star3(.15),'#ffcf33',[-.42,1.9,.42],0,[-.5,-.5,0],'g');for(let i=0;i<8;i++){const a=i*PI/4;s(g,'#ff9fd0',Math.sin(a)*.72,.98,Math.cos(a)*.7,.06,.06,.06,0,'g')}flip2(q=>tu(g,'#c9a0ff',[[q*.6,1.75,.32],[q*.72,1.5,.18],[q*.7,1.25,.2]],.035))},
Tijgeramon(g){flip2(q=>{klauw(g,q,.35,.1,.56,3,.11,.035,.13);tor(g,'#ffcf33',q*.35,.36,.12,.235,.035,PI*2,[PI/2,0,0],'g')});medaille(g,0,1.08,.58,.14,'#ffffff');stek(g,'#ffcf33',0,2.32,.18,.06,.2,[-.2,0,0],'g')},
Grasleeuwamon(g){flip2(q=>{klauw(g,q,.35,.1,.54,3,.11,.035,.13);tor(g,'#ffcf33',q*.35,.36,.1,.235,.035,PI*2,[PI/2,0,0],'g');blossom(g,q*.62,2.12,.24,.15,['#ff8fc4','#ffffff'],[0,q*.4,0])});medaille(g,0,1.02,.5,.14)},
Bubbeldraak(g){flip2(q=>{stek(g,'#fff6e0',q*.17,2.46,.3,.055,.28,[-.4,0,-q*.35],'g');klauw(g,q,.3,.08,.45,3,.1,.035,.13);s(g,'#ffa4cc',q*.34,1.3,.3,.09,.09,.06)});medaille(g,0,1.36,.33,.12,'#7fe3c8');for(let i=0;i<3;i++)stek(g,'#7fe3c8',.02+i*.12,.6-i*.06,-.75-i*.22,.07,.2,[-.5,0,-.2])},
Stroomamon(g){flip2(q=>{tor(g,'#5ff0ff',q*.22,.36,.02,.19,.035,PI*2,[PI/2,0,0],'e');s(g,'#ffcf33',q*.46,1.42,0,.2,.14,.24,0,'g');stek(g,'#fff04a',q*.6,1.52,0,.06,.24,[0,0,-q*1.0],'e');tu(g,'#5ff0ff',[[q*.36,1.3,.24],[q*.3,1.05,.27],[q*.36,.86,.24]],.022,'e')})},
Pandamon(g){const K=g.children[0];tor(K,'#e8433f',0,2.0,.1,.56,.065,PI*2,[PI/2-.12,0,0]);s(K,'#ffcf33',0,1.98,.66,.1,.1,.04,0,'g');flip2(q=>{tu(K,'#e8433f',[[q*.05,1.98,-.45],[q*.2,1.8,-.62],[q*.3,1.55,-.66]],.05);klauw(K,q,.33,.09,.36,3,.1,.032,.12)});tor(K,'#7f5029',0,.62,.02,.68,.055,PI*2,[PI/2,0,0])},
Ritsspook(g){for(let i=0;i<9;i++){const a=i*PI*2/9;s(g,'#8ff5dd',Math.sin(a)*.86,.62+i%2*.2,Math.cos(a)*.86,.055,.055,.055,0,'e')}flip2(q=>{tu(g,'#0c4a57',[[q*.4,2.18,.42],[q*.24,2.17,.56],[q*.1,2.1,.58]],.03);tor(g,'#ffcf33',q*.62,1.42,.08,.17,.03,PI*2,[0,q*1.2,0],'g')})},
Puzzel(g){for(const[x,y]of[[-.62,1.86],[.62,1.86],[-.62,.62],[.62,.62]])s(g,'#fff0a0',x,y,.32,.07,.07,.04,0,'g')},
Kasteelamon(g){flip2(q=>{rb(g,'#e8433f',q*.5,1.12,.53,.2,.46,.03,.01);s(g,'#ffcf33',q*.5,1.16,.55,.05,.05,.03,0,'g')})},
Beramon(g){flip2(q=>klauw(g,q,.4,.16,.55,3,.11,.035,.13));medaille(g,-.12,1.12,.57,.13,'#ffffff');tu(g,'#5e3b22',[[-.1,2.22,.3],[0,2.32,.2],[.1,2.2,.32]],.04)},
Walvisamon(g){mk(g,star3(.16),'#ffcf33',[0,1.5,.9],0,0,'g')}};
/* de allersterksten hebben sterretjes om zich heen */
const gloed=(g,K,n=5,R=1.35)=>{const S=[];for(let i=0;i<n;i++){const o=sub(g);o.userData.gl=1;mk(o,star3(.1),K[i%K.length],0,0,0,'e');S.push(o)}meer(g,t=>S.forEach((o,i)=>{const a=t*.8+i*PI*2/n;o.position.set(Math.cos(a)*R,.7+i%3*.6+Math.sin(t*1.6+i)*.2,Math.sin(a)*R);o.rotation.y=t*2+i}))};
/* onderdelen voor de derde evolutie */
const vleug=(g,x,y,z,L,K,n=6,up=.5,k='g')=>{const w=[];flip2(q=>{const o=sub(g,q*x,y,z);for(let i=0;i<n;i++)mk(o,blad(L*.13,L*(1-i*.1),-.12),K[i%K.length],[0,-i*.03,-i*.02],0,[0,0,-q*(up+i*.3)],k);s(o,K[0],0,0,0,L*.1,L*.13,L*.08,0,k);w.push([o,q])});meer(g,t=>w.forEach(([o,q])=>o.rotation.y=q*(.3+Math.sin(t*3.6)*.28)))},
wiel=(g,y,z,r,c,f,n=8)=>{const o=sub(g,0,y,z);tor(o,c,0,0,0,r,.05,PI*2,0,'e');for(let i=0;i<n;i++){const a=i*PI*2/n,k=sub(o,Math.cos(a)*r,Math.sin(a)*r,0,[0,0,a-PI/2]);f(k,i)}meer(g,t=>o.rotation.z=t*.5)},
kris=(g,R,K,n=9,H=.6)=>{for(let i=0;i<n;i++){const a=PI*.15+i*PI*1.7/n+PI*.5+.1,l=H*(.7+i%3*.35);mk(g,new TH.OctahedronGeometry(1),K[i%K.length],[Math.cos(a)*R,l*.7,Math.sin(a)*R],[.13,l,.13],[Math.sin(a)*.3,0,-Math.cos(a)*.3],'g')}};
const MEGA={
Zeilosaurus:{c:{'#c4261d':'#2a2f8f','#d6382a':'#3a44b8','#8f1a1a':'#171a5c','#ff7a1a':'#18c8ff','#ff8a1f':'#ffcf33','#ffc02e':'#7ff0ff','#ffe04a':'#ffffff'},b(g){vleug(g,.38,1.55,-.15,1.9,['#18c8ff','#7ff0ff','#ffffff'],6,.7);[[0,2.75,-.45],[.0,.9,-2.2]].forEach(a=>flame(g,...a,.6));flip2(q=>{stek(g,'#ffcf33',q*.34,2.3,.75,.11,.62,[-.6,0,-q*.5],'g')});kris(g,1.2,['#18c8ff','#8f7bff'],7,.45)}},
Vulcanomon:{c:{'#7a4a3a':'#2b1a52','#5a342b':'#160c33','#ff7a1a':'#ff3dbb','#ffb12e':'#ffe04a','#6fae45':'#ff3dbb'},b(g){wiel(g,1.35,-.75,1.65,'#ff9a2e',(o,i)=>stek(o,i%2?'#ff3dbb':'#ffcf33',0,.28,0,.14,.55,0,'e'),10);kris(g,1.2,['#ff3dbb','#ffcf33','#9b6bff'],9,.6);flip2(q=>flame(g,q*1.14,1.45,.55,.7));flame(g,0,2.1,0,1.25)}},
Kasteelamon:{c:{'#a9b0c9':'#fff1c9','#8c94b0':'#f0c060','#c5cbe0':'#ffcf33','#e8433f':'#ff4fa0','#7a4a2a':'#8b3fd6'},b(g){vleug(g,.7,1.35,-.75,1.9,['#ffffff','#ffe9f4','#c9e6ff'],6,.55);['#ff4d6d','#ff9a2e','#ffe04a','#4fc95f','#3fa9f5','#9b6bff'].forEach((c,i)=>tor(g,c,0,1.5,-1.0,2.0-i*.12,.065,PI,0,'g'));cy(g,'#f0c060',0,2.6,-.2,.26,.3,1.3);mk(g,new TH.ConeGeometry(.42,.7,18),'#ff4fa0',[0,3.6,-.2],0,0,'g');mk(g,star3(.2),'#ffe04a',[0,4.1,-.2],0,0,'e')}},
Inktvisamon:{c:{'#9b5de5':'#1f3fae','#c9a0ff':'#7fe9ff','#ff9fd0':'#ffe04a'},b(g){wiel(g,1.45,-.75,1.6,'#7fe9ff',(o,i)=>s(o,i%2?'#ffffff':'#7fe9ff',0,.02,0,.15,.15,.15,0,'t'),10);for(let i=0;i<7;i++){const a=(i-3)*.3;stek(g,i%2?'#ffe04a':'#ffcf33',Math.sin(a)*.62,2.2+Math.cos(a)*.18,.05,.09,.5-Math.abs(i-3)*.05,[0,0,-a],'g')}tor(g,'#ffcf33',0,2.12,.02,.5,.06,PI*2,[PI/2,0,0],'g');const T=sub(g,1.35,1.2,.55);cy(T,'#ffcf33',0,0,0,.05,.05,2.2,0,'g');for(let i=-1;i<2;i++){cy(T,'#ffcf33',i*.2,1.25,0,.045,.045,.4,0,'g');stek(T,'#ffcf33',i*.2,1.55,0,.09,.26,0,'g')}cy(T,'#ffcf33',0,1.06,0,.045,.045,.44,[0,0,PI/2],'g')}},
Tijgeramon:{c:{'#f29a2e':'#fff4d6','#3a2433':'#ff8a1f','#17a398':'#ff3d6e','#5fc46a':'#ffcf33','#2f9c56':'#ff9a2e'},b(g){vleug(g,.42,1.25,-.42,2.0,['#ffcf33','#ff9a2e','#fff3a0'],7,.45);wiel(g,1.5,-.8,1.45,'#ffcf33',(o,i)=>mk(o,star3(.17),i%2?'#ffffff':'#ffe04a',0,0,0,'e'),8);const e=new TH.CylinderGeometry(.44,.95,1.35,18,1,true,PI*.62,PI*.76);MAT.m.side=TH.DoubleSide;mk(g,e,'#ff3d6e',[0,.72,-.12])}},
Grasleeuwamon:{c:{'#f6b84a':'#fff0b8','#4f9f35':'#ff5fae','#86cf4f':'#ffcf2e','#5a3420':'#7a3fb8'},b(g){vleug(g,.4,1.15,-.45,2.0,['#4fae3f','#86d356','#c8ea6a'],7,.5);wiel(g,1.62,-.85,1.75,'#86d356',(o,i)=>blossom(o,0,0,0,.26,['#ff8fc4','#ffffff','#9b8cff','#ffd23f'][i%4]),9);flip2(q=>s(g,'#ffcf33',q*.5,1.2,.0,.24,.17,.26,0,'g'))}},
Bubbeldraak:{c:{'#ff82b8':'#6a35e8','#ffa4cc':'#9a6bff','#ff6aa8':'#4a1fb8','#7fe3c8':'#ffcf33','#5fcdb0':'#ff9a2e','#fff0c9':'#ffe0f4'},b(g){vleug(g,.3,1.5,-.4,2.3,['#ffcf33','#ff9ad5','#ffffff'],7,.45);flip2(q=>{stek(g,'#ffcf33',q*.36,2.55,.12,.1,.75,[-.35,0,-q*.45],'g');s(g,'#ffcf33',q*.48,1.32,.08,.19,.15,.22,0,'g')});flame(g,.5,1.15,-1.32,.75);kris(g,1.15,['#ff9ad5','#9a6bff','#7ff0ff'],7,.42)}},
Stroomamon:{c:{'#1f9bd1':'#ffffff','#1d6fb8':'#ffb81f','#ffcf33':'#ff9a1f','#30384f':'#3b1fa8','#fff04a':'#7ff6ff','#5ff0ff':'#ffffff'},b(g){const bl=new TH.Shape([[.06,.3],[-.17,-.02],[-.03,-.02],[-.09,-.32],[.19,.06],[.04,.06]].map(a=>new TH.Vector2(...a))),e=new TH.ExtrudeGeometry(bl,{depth:.06,bevelEnabled:false});wiel(g,1.5,-.75,1.75,'#fff04a',(o,i)=>mk(o,e,i%2?'#fff04a':'#7ff6ff',0,[1.25,1.25,1.25],0,'e'),10);vleug(g,.3,1.35,-.4,1.8,['#fff04a','#7ff6ff'],6,.6,'e');tor(g,'#ffcf33',0,.95,0,.48,.07,PI*2,[PI/2,0,0],'g')}},
Pandamon:{c:{'#33304a':'#3a2fa8','#e8433f':'#ffcf33','#a9713f':'#e8a21a','#7f5029':'#a86a10','#6fbf4a':'#7ff0ff'},b(g){const K=g.children[0];flip2(q=>{s(K,'#ffcf33',q*.6,1.32,.0,.27,.19,.32,0,'g');stek(K,'#ffcf33',q*.78,1.5,0,.09,.3,[0,0,-q*.7],'g')});cy(K,'#ffcf33',0,.94,.62,.27,.27,.08,[PI/2,0,0],'g');mk(K,star3(.19),'#ff4d6d',[0,.94,.68],0,0,'g');wiel(g,1.75,-.72,1.5,'#7ff0ff',(o,i)=>stek(o,i%2?'#7ff0ff':'#ffffff',0,.22,0,.11,.42,0,'e'),9)}},
Ritsspook:{c:{'#177e89':'#4a1f9c','#1b919d':'#6a35d0','#0c4a57':'#240b57','#8ff5dd':'#7ff6ff','#ffcf33':'#ff5fd0'},b(g){vleug(g,.55,1.6,-.45,2.1,['#240b57','#6a35d0','#ff5fd0'],6,.55);wiel(g,1.7,-.7,1.55,'#7ff6ff',(o,i)=>i%2?mk(o,star3(.16),'#fff04a',0,0,0,'e'):s(o,'#ffffff',0,0,0,.12,.12,.12,0,'e'),10);for(let i=0;i<5;i++){const a=(i-2)*.42;stek(g,'#fff04a',Math.sin(a)*.4,2.42+Math.cos(a)*.18,0,.08,.4,[0,0,-a],'e')}}},
Puzzel:{c:{'#8b5cf6':'#3a1fa8','#ff9a2e':'#ff4d6d','#ff5a7a':'#ff9a1f','#ffcf33':'#fff04a','#55c95a':'#18d0a0','#3fa9f5':'#18c8ff'},b(g){const K=['#ff4d6d','#ff9a1f','#fff04a','#18d0a0','#18c8ff','#9b6bff'];wiel(g,1.35,-.85,1.85,'#ffcf33',(o,i)=>mk(o,jig(.5,.16,[1,-1,1,-1],.03),K[i%6],0,0,0,'g'),9);kris(g,1.25,K,9,.4);tor(g,'#ffcf33',0,2.32,0,.42,.07,PI*2,[PI/2,0,0],'g');for(let i=0;i<6;i++){const a=i*PI/3;stek(g,'#ffcf33',Math.cos(a)*.42,2.5,Math.sin(a)*.42,.08,.32,0,'g')}}},
Beramon:{c:{'#8f5f3a':'#26357f','#e6c39a':'#cfe0ff','#5e3b22':'#111a4a','#3f9a5a':'#ffcf33','#ffe27a':'#ff5fae'},b(g){wiel(g,1.6,-.8,1.65,'#cfe0ff',(o,i)=>mk(o,star3(i%2?.14:.22),i%2?'#ffffff':'#ffe04a',0,0,0,'e'),10);for(let i=0;i<16;i++){const a=i*2.4,y=.5+i%5*.17;s(g,'#ffffff',Math.sin(a)*.73*Math.sqrt(Math.max(.1,1-((y-.86)/.75)**2)),y,Math.cos(a)*.63*Math.sqrt(Math.max(.1,1-((y-.86)/.75)**2)),.035,.035,.035,0,'e')}const m=sub(g,0,2.62,.05);tor(m,'#ffe04a',0,.08,0,.26,.08,PI*1.25,[0,0,PI*.88],'e');flip2(q=>s(g,'#ffcf33',q*.58,1.25,0,.23,.16,.26,0,'g'))}}};
C.forEach(c=>c.mg=MEGA[c.n]);
function beast(i,st=0){""")
B("if(st)RC=c.e.c;c.b(g);RC=null;if(st)c.e.b(g);bake(g);","if(st)RC=st>2?{...c.e.c,...c.mg.c}:c.e.c;c.b(g);POL[c.n]?.(g);RC=null;if(st)c.e.b(g);if(st>2)c.mg.b(g);if(c.kr>4||st>2)gloed(g,st>2?['#fff04a','#ffffff','#7ff6ff','#ff9ad5']:['#fff04a','#ffffff'],st>2?8:4,st>2?1.7:1.35);bake(g);")
B("sup=st>1;","sup=st==2;")
B("o.k=[1,1.14,1.26][st];","o.k=[1,1.14,1.26,1.4][st]*[.82,.92,1,1.06,1.12][c.kr-1];")
open(O+'beestjes.js','w').write(b)
# ================= spel =================
E("const SH={","const SH={halter:P('M52 88h96v24h-96z','#c9cfe0',9)+P('M26 48h22a8 8 0 0 1 8 8v88a8 8 0 0 1-8 8h-22a8 8 0 0 1-8-8v-88a8 8 0 0 1 8-8zM152 48h22a8 8 0 0 1 8 8v88a8 8 0 0 1-8 8h-22a8 8 0 0 1-8-8v-88a8 8 0 0 1 8-8z','#ff5a4f',9),")
E("stg=i=>S.b[i]>=5?2:S.b[i]>=3?1:0,","trap=n=>n>=8?3:n>=5?2:n>=3?1:0,stg=i=>Math.max(Math.min(C[i].mx,trap(S.b[i])),S.oud?.[i]||0),HM=i=>Math.max([3,3,5,8][C[i].mx],S.b[i]||0),hartje=i=>S.b[i]=Math.max(S.b[i]||0,Math.min([3,3,5,8][C[i].mx],(S.b[i]||0)+1)),krach=(k,m)=>'<span class=\"kr\" aria-label=\"Kracht '+k+'\">'+Array.from({length:m||k},(_,j)=>'<i class=\"'+(j<k?'':'uit')+'\">'+V(SH.halter)+'</i>').join('')+'</span>',")
E("naam=(i,k)=>k>1?","naam=(i,k)=>k>2?'Mega-'+C[i].e.n:k>1?")
# beestjes die al verder waren dan nu kan, houden hun vorm
E("while(S.boss.length<8)","/* wie voor deze versie al geëvolueerd was, houdt die vorm, ook als het beestje nu minder evoluties heeft */\nif(!S.oud){S.oud={};for(const i in S.b){const s=S.b[i]>=5?2:S.b[i]>=3?1:0;if(C[i]&&s>C[i].mx)S.oud[i]=s}}\nwhile(S.boss.length<8)")
E("const hearts=i=>[1,2,3,4,5].map(j=>","const hearts=i=>Array.from({length:HM(i)},(_,j)=>j+1).map(j=>")
E("S.b[i]=Math.min(5,(S.b[i]||0)+1);","hartje(i);");E("S.b[i]=Math.min(5,S.b[i]+1);","hartje(i);")
E("${[0,1,2].map(k=>`<span","${Array.from({length:Math.max(C[i].mx,stg(i))+1},(_,k)=>k).map(k=>`<span")
E("${C[i].s}</p><div class=\"big\" id=\"cb\">","${C[i].s}${krach(C[i].kr,5)}</p><div class=\"big\" id=\"cb\">")
E('<div class="hearts">${hearts(i)}</div>','<div class="hearts h${HM(i)}">${hearts(i)}</div>')
# stoeien
E("en:m.boss?10:5,mx:m.boss?10:5,hp:5,","en:m.boss?8+c.kr:2+c.kr,mx:m.boss?8+c.kr:2+c.kr,hp:[4,5,5,6,7][C[S.bud].kr-1],bm:[4,5,5,6,7][C[S.bud].kr-1],")
E("bar('wen',me.en,me.mx);bar('ben',5,5);huis","bar('wen',me.en,me.mx);bar('ben',me.hp,me.bm);for(const[q,i]of[['wbox',m.i],['bbox',S.bud]]){$(q).querySelector('.kr')?.remove();$(q).insertAdjacentHTML('beforeend',krach(C[i].kr))}huis")
E("n=((j==3?c.sterk?3:2:1)+(raak?1:0)+(sup(S.bud)?1:0))","n=((j==3?c.sterk||c.kr>3?3:2:1)+(raak?1:0)+Math.max(0,stg(S.bud)-1))")
E("me.hp=Math.min(5,me.hp+2);bar('ben',me.hp,5);","me.hp=Math.min(me.bm,me.hp+2);bar('ben',me.hp,me.bm);")
E("me.hp=Math.max(0,me.hp-(c.f?2:1));bar('ben',me.hp,5);","me.hp=Math.max(0,me.hp-(c.f||c.kr>4?2:1));bar('ben',me.hp,me.bm);")
E("me.hp=5;bar('ben',5,5);","me.hp=me.bm;bar('ben',me.hp,me.bm);")
E("[20,30,40][stg(S.bud)]","[20,30,40,50][stg(S.bud)]")
# samen stoeien
E("const me=E;bar('wen',8,8);bar('ben',8,8);","const me=E,HP=i=>[6,7,8,9,10][C[i].kr-1];bar('wen',HP(b),HP(b));bar('ben',HP(a),HP(a));")
E("({i,g,P,n,hp:8,","({i,g,P,n,hp:HP(i),bm:HP(i),")
E("a.hp=Math.min(8,a.hp+2);bar(a.box,a.hp,8);","a.hp=Math.min(a.bm,a.hp+2);bar(a.box,a.hp,a.bm);")
E("pijn=t<0?((j==3?2:1)+","pijn=t<0?((j==3?C[a.i].kr>3?3:2:1)+")
E("bar(d.box,d.hp,8);","bar(d.box,d.hp,d.bm);")
# kleurplaten: alleen de vormen die een beestje heeft
E("+['',' evolutie',' super'][u];","+['',' evolutie',' super',' mega'][u],VM=een?Math.max(C[I[0]].mx,stg(I[0])):3,VB=een?I[0]:I.find(i=>C[i].mx==3)??I[0];")
E("$('tvorm').innerHTML=['Gewoon','Evolutie','Super'].map((t,k)=>`<button aria-pressed=\"${k==u}\">${icon(I[0],k)}","$('tvorm').style.display=VM?'':'none';$('tvorm').className='v'+(VM+1);$('tvorm').innerHTML=['Gewoon','Evolutie','Super','Mega'].slice(0,VM+1).map((t,k)=>`<button aria-pressed=\"${k==u}\">${icon(VB,Math.min(k,Math.max(C[VB].mx,een?VM:0)))}")
E("L=I.map(i=>i+1000*u)","L=I.map(i=>i+1000*Math.min(u,een?VM:C[i].mx))")
# zeebodem, zodat je geen rand van het eiland onder water ziet
E("sea.receiveShadow=true;SC.add(sea);","sea.receiveShadow=true;SC.add(sea);const bodem=new TH.Mesh(new TH.PlaneGeometry(700,700).rotateX(-PI/2),new TH.MeshStandardMaterial({color:'#3fb7c9',roughness:.95}));bodem.position.set(75,-3.04,35);bodem.receiveShadow=true;SC.add(bodem);")
E('q.z*.8)*2.35;','q.z*.8)*2.48;')
E("sea.visible=!o;","sea.visible=bodem.visible=!o;")
i=h.index('</style>');h=h[:i]+""".kr{display:inline-flex;gap:3px;align-items:center}.kr i{display:block;width:22px;height:22px}.kr .uit{opacity:.18;filter:grayscale(1)}.kr svg{width:100%;height:100%;display:block}.srt .kr{margin-left:14px}.box .kr{display:flex;margin-top:5px;gap:2px}.box .kr i{width:19px;height:19px}
.hearts.h8{gap:2px;flex-wrap:wrap;justify-content:center}#card .hearts.h8 svg{width:min(26px,5.6vw);height:min(26px,5.6vw)}#tvorm.v4{gap:7px}#tvorm.v4 button{width:min(14.5vh,104px)}
@media(max-height:480px) and (min-aspect-ratio:1/1){.srt .kr i{width:15px;height:15px}#card .hearts.h8 svg{width:15px;height:15px}#tvorm.v4{gap:4px}#tvorm.v4 button{width:62px;height:61px;font-size:11px;border-radius:13px}#tvorm.v4 img{width:38px}.box .kr{margin-top:3px}.box .kr i{width:15px;height:15px}}
@media(max-aspect-ratio:1/1){#tvorm.v4{gap:6px}#tvorm.v4 button{width:min(22.4vw,130px)}#tvorm.v4 img{width:min(14vw,90px)}}
"""+h[i:]
open(O+'index.html','w').write(h)
