s=open('p56_giraf.py').read()
def r(a,c,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,c)
r("# Giraffe-eiland: giraffenbrug, Lola met de regenboogglijbaan, drie savannebeestjes","# Graseiland: alleen met de zeilboot of vliegend, Lola met de regenboogglijbaan, grasbeestjes, Viezeluier en de nieuwe Bekermon")
# --- grasgiraf
r("bewoners van het Giraffe-eiland; op Giraffamon kun je rijden","bewoners van het Graseiland, allemaal met een grasaanval; op Giraffamon kun je rijden")
r("m:'Vlekkenaanval',p:'vlek'","m:'Grasaanval',p:'gras'")
r("V=['#b5672f','#b5682f','#b4672f','#b5672e','#b66730']","V=['#5fae3a','#5fae3b','#5eae3a','#5fad3a','#60ae3a']")
r("for(let i=0;i<8;i++)s(N,H,0,.1+i*.19,-.16+i*.045,.055,.12,.09);","for(let i=0;i<20;i++)mk(N,blad(.055,.3+i%3*.05,-.2),['#4aa33a','#86d356','#6cc048'][i%3],[(i%2?.05:-.05),.02+i*.078,-.17+i*.019],0,[-.75-i%3*.2,0,(i%2?-.35:.35)]);")
r("s(S,H,0,-.58,-.26,.09,.16,.09);","for(let i=0;i<5;i++)mk(S,blad(.05,.3,0),i%2?'#4aa33a':'#86d356',[0,-.48,-.26],0,[PI+(i-2)*.16,0,(i%2?.25:-.25)]);")
r("s(Q,V[n++%5],q*.3,.36,.12,.08,.09,.1)});","s(Q,V[n++%5],q*.3,.36,.12,.08,.09,.1)});for(let i=0;i<5;i++)mk(Q,blad(.05,.26,0),i%2?'#4aa33a':'#86d356',[(i-2)*.05,.44,.05],0,[.1,0,-(i-2)*.3]);")
r("Giraffamon:{n:'Regenbooggiraffamon'","Giraffamon:{n:'Bloemengiraffamon'")
r("'#b5672f':'#ff5a6e','#b5682f':'#ff9a3c','#b4672f':'#4fc95f','#b5672e':'#3fa9f5','#b66730':'#9b6bff'","'#5fae3a':'#ff5a6e','#5fae3b':'#ff9a3c','#5eae3a':'#4fc95f','#5fad3a':'#3fa9f5','#60ae3a':'#9b6bff'")
r("for(let i=0;i<9;i++)s(N,K[i%6],0,.08+i*.18,-.2+i*.045,.09,.17,.13);","for(let i=0;i<7;i++)blossom(N,(i%2?.1:-.1),.12+i*.22,-.24+i*.055,.16,[K[i%6],'#ffffff'],[0,PI+(i%2?-.5:.5),0]);")
# --- graszebra
r("{n:'Zebramon',jona:1,w:7,roep:'Iehaaa! ',m:'Strepenaanval',p:'streep'","{n:'Graszebramon',jona:1,w:7,roep:'Iehaaa! ',m:'Grasstorm',p:'gras'")
r("V=['#2f2a3d','#2f2a3e','#302a3d']","V=['#3f9a3a','#3f9a3b','#409a3a']")
r("for(let i=0;i<9;i++){const a=i/8;s(g,V[i%3],0,2.3-a*a*.75,.55-a*.75,.075,.2,.14,[-.5-a*.9,0,0])}","for(let i=0;i<22;i++){const a=i/21;mk(g,blad(.07,.42+i%3*.06,-.2),['#4aa33a','#86d356','#6cc048'][i%3],[(i%2?.05:-.05),2.16-a*a*.75,.58-a*.8],0,[-.2-a*1.1,0,i%2?-.3:.3])}")
r("s(S,V[0],0,-.45,-.33,.1,.2,.1);","for(let i=0;i<5;i++)mk(S,blad(.06,.36,0),i%2?'#4aa33a':'#86d356',[0,-.32,-.32],0,[PI+(i-2)*.16,0,(i%2?.25:-.25)]);")
r("Zebramon:{n:'Discozebramon',c:{'#2f2a3d':'#ff4fa0','#2f2a3e':'#22a7f0','#302a3d':'#8b5cf6'","Graszebramon:{n:'Discozebramon',c:{'#3f9a3a':'#ff4fa0','#3f9a3b':'#22a7f0','#409a3a':'#8b5cf6'")
# --- grasleeuw
r("{n:'Leeuwamon',jona:1,w:7,sterk:1,roep:'Groaaar! ',m:'Brulaanval',p:'brul'","{n:'Grasleeuwamon',jona:1,w:7,sterk:1,roep:'Groaaar! ',m:'Grasbrul',p:'gras'")
r("M='#c8622a',M2='#e0813a'","M='#4f9f35',M2='#86cf4f'")
r("for(let i=0;i<14;i++){const a=i*PI/7;s(A,i%2?M:M2,Math.sin(a)*.66,Math.cos(a)*.6,-.05,.27,.27,.24)}for(let i=0;i<9;i++){const a=i*PI*2/9+.2;s(A,M,Math.sin(a)*.4,Math.cos(a)*.38,-.3,.3,.3,.24)}","for(let k=0;k<3;k++)for(let i=0;i<17;i++){const a=(i+k*.33)*PI*2/17;mk(A,blad(.17,.78-k*.06,k?.12:-.05),(i+k)%2?M:M2,[Math.sin(a)*.34,Math.cos(a)*.3,.04-k*.15],0,[0,0,-a])}")
r("s(S,M,.46,.98,-.4,.16,.2,.16);","for(let i=0;i<6;i++)mk(S,blad(.08,.4,0),i%2?M:M2,[.45,.82,-.4],0,[(i-2.5)*.15,0,(i%2?.35:-.35)]);")
r("Leeuwamon:{n:'Zonneleeuwamon'","Grasleeuwamon:{n:'Zonnebloemleeuwamon'")
r("'#c8622a':'#ff7a1f','#e0813a':'#ffb52e'","'#4f9f35':'#ff9f1a','#86cf4f':'#ffcf2e'")
r("for(let i=0;i<16;i++){const a=i*PI/8,l=i%2?.5:.72;mk(Z,new TH.ConeGeometry(.16,l,12),i%2?'#ffd93b':'#ff9a2e',[Math.sin(a)*(.86+l/2),Math.cos(a)*(.8+l/2),0],[1,1,.45],[0,0,-a],i%2?'e':'g')}","for(let i=0;i<16;i++){const a=i*PI/8;mk(Z,blad(.2,1.0+i%2*.18,.1),i%2?'#ffe04a':'#ffb52e',[Math.sin(a)*.45,Math.cos(a)*.42,0],0,[0,0,-a])}flip2(q=>{tu(g,'#4fae3f',[[q*.3,.25,-.42],[q*.8,.5,-.5],[q*1.0,.95,-.35]],.05);mk(g,blad(.2,.6,-.2),'#6cc048',[q*.95,.85,-.38],0,[.2,0,-q*.7]);mk(g,blad(.17,.5,-.2),'#86d356',[q*.75,.45,-.48],0,[.2,0,-q*1.3])});")
# --- nieuw: Graspolletje, Viezeluier
r('''u.poot.forEach(([a,q])=>a.rotation.x=Math.sin(t*3+q)*.2)}}}
"""''','''u.poot.forEach(([a,q])=>a.rotation.x=Math.sin(t*3+q)*.2)}}},
{n:'Graspolletje',jona:1,w:7,roep:'Ritsel ritsel! ',m:'Sprietjesaanval',p:'gras',o:[[0,.9,.5]],h:1.6,t:[0,1.35,0],b(g){const K='#a9744a',u=g.userData;u.wissel=0;s(g,K,0,.42,0,.72,.42,.6);for(const[x,z,r]of[[-.6,.2,.2],[.62,.1,.22],[.3,-.45,.24],[-.35,-.4,.22]])s(g,'#96633c',x,.16,z,r,r*.75,r);for(const[x,y,z]of[[.42,.3,.47],[-.5,.5,.38],[.55,.55,.25]])s(g,'#d2b48c',x,y,z,.05,.04,.03);const o=sub(g,0,.72,0);for(let i=0;i<34;i++){const a=i*2.4,r=Math.sqrt(i/34);mk(o,blad(.06,.46+i%4*.1,-.3),['#4aa33a','#86d356','#6cc048'][i%3],[Math.sin(a)*r*.5,-r*r*.16,Math.cos(a)*r*.36-.04],0,[r*.6*Math.cos(a),0,-r*.6*Math.sin(a)])}ey(g,.52,.53,.21,.11);mouth(g,0,.31,.585,.09);blush(g,.35,.52,.35);const wm=sub(g,.52,.5,-.1);tu(wm,'#ff9fb0',[[0,0,0],[.12,.2,0],[.05,.36,.04],[.16,.48,.08]],.055);flip2(q=>s(wm,INK,.16+q*.03,.52,.135,.017,.02,.012));u.an=t=>{const k=performance.now()<u.wissel?3:1;o.rotation.z=Math.sin(t*2.2*k)*.09*k;o.rotation.x=Math.sin(t*1.7)*.05}}},
/* een vieze luier met vliegjes eromheen */
{n:'Viezeluier',jona:1,w:0,roep:'Pfoe, stinkie! ',m:'Vieze luieraanval',p:'luier',na:'ruikt nu heel vies!',o:[[0,1.75,.2]],h:1.5,t:[0,2.05,0],b(g){const W='#fbfaf4',B='#8a5a34',u=g.userData;u.wissel=0;s(g,W,0,.78,0,.78,.56,.6);const e=new TH.LatheGeometry([[.62,.75],[.76,.9],[.8,1.12],[.77,1.24],[.7,1.22],[.66,1.05]].map(a=>new TH.Vector2(...a)),44);mk(g,e,W,[0,0,0],[1,1,.78]);tor(g,'#8fd0ff',0,1.2,0,.74,.05,PI*2,[PI/2,0,0]).scale.set(1,.78,1);flip2(q=>{tor(g,'#dfe9f2',q*.52,.46,.06,.3,.07,PI*2,[.2,q*1.05,0]);rb(g,'#ffd24a',q*.56,1.04,.46,.3,.17,.05,.04,[0,q*.75,0]);mk(g,star3(.07),'#ff7ab0',[q*.58,1.04,.5],0,[0,q*.75,0]);tu(g,'#ffd9b8',[[q*.36,.4,.05],[q*.38,.2,.1]],.13);s(g,'#ffd9b8',q*.4,.1,.18,.19,.1,.27)});
 s(g,B,0,1.18,0,.62,.16,.46);s(g,B,0,1.36,0,.46,.17,.36);s(g,B,0,1.55,-.02,.3,.15,.25);s(g,B,.03,1.72,-.02,.15,.13,.13);tu(g,B,[[.03,1.78,-.02],[.08,1.92,-.02],[-.02,1.96,0]],.05);s(g,'#c79a5a',.4,.62,.5,.15,.11,.04,[0,.6,0]);s(g,'#c79a5a',-.34,.5,.52,.1,.07,.04,[0,-.6,0]);
 ey(g,.9,.6,.22,.135);mouth(g,0,.64,.6,.11);blush(g,.7,.58,.38);const F=[],D=[];for(let i=0;i<3;i++){const o=sub(g);s(o,'#35264f',0,0,0,.07,.06,.09);flip2(q=>s(o,'#e8f6ff',q*.07,.06,-.02,.07,.02,.05,[0,0,q*.5],'t'));F.push(o)}for(let i=0;i<3;i++){const o=sub(g,(i-1)*.42,1.9,-.1);tu(o,'#9ac23f',[[0,0,0],[.09,.14,0],[-.07,.3,0],[.05,.46,0]],.035,'t');D.push(o)}
 u.an=t=>{F.forEach((o,i)=>{const a=t*(2.2+i*.4)+i*2.1;o.position.set(Math.cos(a)*1.0,1.6+Math.sin(t*3+i*2)*.3,Math.sin(a)*.95);o.rotation.y=-a});D.forEach((o,i)=>{const k=(t*.45+i/3)%1;o.position.y=1.8+k*.55;o.scale.setScalar(.6+k*.6)})}}}
"""''')
r('Ballonamon:{n:\'Luchtschipamon\'""")\nB(','''Graspolletje:{n:'Grasbolletjamon',c:{},t:[0,1.4,0],b(g){blossom(g,-.3,1.2,.3,.2,'#ff8fc4',[-.5,.4,0])}},
Viezeluier:{n:'Bloemenluier',c:{'#8a5a34':'#ffb3d6','#c79a5a':'#ffd1e6','#fbfaf4':'#ffffff','#8fd0ff':'#ff8fc4','#9ac23f':'#8fdcff'},t:[0,2.3,0],b(g){[[-.42,1.36,.36,.24,0],[.42,1.36,.36,.24,1],[0,1.42,.46,.27,2],[-.2,1.68,.2,.2,3],[.24,1.7,.18,.2,4],[0,1.98,.05,.22,0]].forEach(([x,y,z,q,k])=>blossom(g,x,y,z,q,['#ff6fae','#ffd23f','#ffffff','#9b8cff','#5fc8ff'][k],[-.35,x*.9,0],k==1?'#ff8a3c':'#ffd02e'));for(let i=0;i<9;i++){const a=i*PI*2/9;mk(g,blad(.1,.34,-.2),'#5fbf4a',[Math.sin(a)*.6,1.26,Math.cos(a)*.46],0,[1.0,a,0,'YXZ'])}blossom(g,.42,.62,.52,.15,'#ff8fc4',[0,.6,0]);blossom(g,-.36,.52,.54,.12,'#9b8cff',[0,-.6,0])}},
Ballonamon:{n:'Luchtschipamon'""")
i=b.index("{n:'Bekermon'");j=b.index("\\n",i);b=b[:i]+"""{n:'Bekermon',jona:1,w:1,m:'Potlodenaanval',p:'potlood',o:[[0,2.0,.3],[-.3,1.95,.2],[.3,1.95,.2]],h:1.3,t:[0,2.62,-.1],b(g){const u=g.userData;u.wissel=0;const e=new TH.LatheGeometry([[.02,.16],[.48,.16],[.54,.24],[.7,1.44],[.76,1.52],[.68,1.52],[.62,1.4],[.5,.4],[.02,.36]].map(a=>new TH.Vector2(...a)),40);mk(g,e,'#ff8a3c');for(let i=0;i<9;i++){const a=i*2.4,y=.45+(i*.37)%.8;if(Math.sin(a)>.55)continue;s(g,'#fff3d6',Math.cos(a)*(.5+y*.12),y,Math.sin(a)*(.5+y*.12),.1,.1,.1)}flip2(q=>{tor(g,'#e06a20',q*.68,.92,-.02,.27,.075,PI*1.1,[0,0,q>0?-PI*.55:PI*.45]);s(g,'#e06a20',q*.27,.1,.16,.23,.12,.32)});
 const P=[];[['#ff4d6d',-.4,.1,.3],['#ffcf33',-.2,-.3,.14],['#4fc95f',.02,.12,-.03],['#3fa9f5',.22,-.28,-.15],['#9b6bff',.42,.08,-.32]].forEach(([c,x,z,k],i)=>{const o=sub(g,x*.8,.75,z,[-.05,0,k]);cy(o,c,0,.62,0,.095,.095,1.1,0,'g',6);cy(o,'#ffe0b0',0,1.27,0,.012,.095,.2,0,'m',6);cy(o,c,0,1.35,0,.004,.034,.07,0,'g',6);P.push([o,k,i])});
 ey(g,1.03,.63,.23,.13);mouth(g,0,.76,.61,.12);blush(g,.8,.6,.4);u.an=t=>{const m=performance.now()<u.wissel;P.forEach(([o,k,i])=>{o.position.y=.75+(m?Math.abs(Math.sin(t*12+i))*.4:Math.max(0,Math.sin(t*2.2+i*1.3))*.09);o.rotation.z=k+Math.sin(t*1.8+i)*.03})}}},"""+b[j:]
i=b.index("Bekermon:{n:'Fonteinamon'");j=b.index("\\n",i);b=b[:i]+"""Bekermon:{n:'Kleurbekermon',c:{'#ff8a3c':'#7a4fe0','#e06a20':'#5a34b8','#fff3d6':'#ffe04a'},t:[0,3.0,-.15],b(g){tor(g,'#ffcf33',0,1.49,0,.72,.07,PI*2,[PI/2,0,0],'g');[['#ff9a2e',-.62,-.25,.62],['#ff7fc4',.62,-.25,-.62],['#22c7b8',-.1,-.45,.08]].forEach(([c,x,z,k])=>{const o=sub(g,x*.55,.9,z,[-.12,0,k]);cy(o,c,0,.75,0,.12,.12,1.3,0,'g',6);cy(o,'#ffe0b0',0,1.52,0,.014,.12,.25,0,'m',6);cy(o,c,0,1.62,0,.004,.042,.08,0,'g',6)});const k=sub(g,.36,1.1,-.42,[-.1,0,-.16]);cy(k,'#a9744a',0,.6,0,.05,.05,1.3);cy(k,'#cfd8e6',0,1.3,0,.09,.07,.2,0,'g');s(k,'#ff5a8a',0,1.52,0,.1,.2,.08);const S=[];['#ff4d6d','#ff9a2e','#ffe04a','#4fc95f','#3fa9f5','#9b6bff'].forEach((c,i)=>{tor(g,c,0,.95,-.62,1.36-i*.11,.06,PI,0,'g');const o=sub(g);s(o,c,0,0,0,.09,.09,.09,0,'g');S.push(o)});meer(g,t=>S.forEach((o,i)=>{const a=t*1.1+i*PI/3;o.position.set(Math.cos(a)*1.15,.5+Math.sin(t*2+i)*.25,Math.sin(a)*1.1)}))}},"""+b[j:]
B("Parakwal Sokvis Bekermon Plonshoorn","Parakwal Sokvis Plonshoorn")
B(''')
r("SOORT.dieren[1]+=' Giraffamon Zebramon Leeuwamon';","SOORT.gras=['gras','Giraffamon Graszebramon Grasleeuwamon Graspolletje'];SOORT.luier=['luier','Viezeluier'];SOORT.tekenen[1]+=' Bekermon';")
r("['Tijgeramon','Diramon','Paardamon'].forEach(n=>C.find(c=>c.n==n).w2??=7);/* en deze op het Giraffe-eiland */","['Stegobloem','Plantamon','Dommelbloem'].forEach(n=>C.find(c=>c.n==n).w2??=7);/* en deze op het Graseiland */")
# --- plaatjes van de aanvallen
i=s.index("E(\"const SH={\"");j=s.index("# ================= het eiland",i)
s=s[:i]+'''E("const SH={","const SH={gras:P('M20 178Q26 96 8 60Q52 92 56 150Q58 70 40 22Q92 74 94 146Q100 60 122 14Q134 84 126 148Q142 88 178 50Q160 110 176 178z','#5fbf3a',9)+L('M56 172Q60 130 54 96M96 172Q100 120 104 74M138 172Q140 140 152 112','#a6ec7c',8),luier:P('M18 62q82 26 164 0q4 40-26 66q-22 18-28 50h-56q-6-32-28-50q-30-26-26-66z','#ffffff',9)+P('M64 66q-4-22 18-26q-2-20 20-26q16 14 8 24q26 2 26 26q-36 10-72 2z','#8a5a34',7)+P('M18 62l34 9-2 24-30-6zM182 62l-34 9 2 24 30-6z','#8fd0ff',6)+F(el(100,120,16,11),'#c79a5a'),")
E("ballon:['#ff5d8f','#ffcf33'","""gras:[...['#4aa33a','#86d356','#6cc048'].map(c=>mini(g=>mk(g,blad(.11,.72,-.25).translate(0,-.36,0),c))),mini(g=>{for(let i=0;i<5;i++)mk(g,blad(.07,.5,0),i%2?'#4aa33a':'#86d356',[0,-.25,0],0,[0,0,(i-2)*.32]);s(g,'#a9744a',0,-.24,0,.14,.08,.1)})],luier:[mini(g=>{s(g,'#ffffff',0,0,0,.28,.2,.22);tor(g,'#8fd0ff',0,.13,0,.24,.035,PI*2,[PI/2,0,0]);s(g,'#8a5a34',0,.17,0,.17,.08,.13);s(g,'#8a5a34',0,.26,0,.09,.07,.08);s(g,'#c79a5a',.05,-.03,.21,.08,.05,.03)}),mini(g=>{s(g,'#8a5a34',0,-.1,0,.2,.09,.17);s(g,'#8a5a34',0,.02,0,.14,.08,.12);s(g,'#8a5a34',0,.13,0,.07,.08,.07)})],ballon:['#ff5d8f','#ffcf33'""")
E("const T2={","const T2={gras:[['Bladerstorm','vos'],['Bloemenregen','petal']],luier:[['Wolkjesregen','puff']],")
E("baas:'Bekermon'","baas:'Walvisamon'");E("['Bekermon','Plonshoorn','Bomamon'","['Plonshoorn','Bomamon'")
'''+s[j:]
# --- eiland
r("{n:'Giraffe-eiland',k:1,top:'#4aa6ee',bot:'#ffe6b0',g:'#d9b04a',g2:'#b99a3c',path:'#f6dfa8',baas:'Giraffamon'}","{n:'Graseiland',k:1,top:'#3f9cec',bot:'#e4ffd0',g:'#7cc443',g2:'#559f30',path:'#e8d79a',baas:'Giraffamon'}")
r("{x:26,z:-92,r:30},{x:-76,z:-42,r:33}],/* 6","{x:26,z:-92,r:30},{x:-124,z:-68,r:33}],/* 6")
r("GI={x:-76,z:-42,r:33}","GI={x:-124,z:-68,r:33}")
i=s.index('E("const BR=[0,1,2]');j=s.index('E("hyp(x-HEM.x,z-HEM.z)<65);"');s=s[:i]+s[j:]
r("hyp(x-GI.x,z-GI.z)<72);","hyp(x-GI.x,z-GI.z)<84);");r("hyp(x-GI.x,z-GI.z)>58||","hyp(x-GI.x,z-GI.z)>78||")
r("['#e8c25a','#d2a63e','#f2d67a','#b9a046'],3600,0,1.35","['#6fc93f','#4fa835','#a4e05a','#c8ea6a'],4600,0,1.9")
r("['#ff9a3c','#ffffff','#ff6f61','#ffe45c'],170","['#ff9a3c','#ffffff','#ff6fae','#ffe45c'],240")
r("['#c79a6a','#a87c50','#dcb888']","['#a9b0a0','#8c9684','#c4ccb8']")
r("lolaP=[0,0],brugH=-99;","lolaP=[0,0];")
i=s.index("# de giraffenbrug");j=s.index("[0,6],[1,6]].flatMap",i);s=s[:i]+'''E("const b=BR[w];return b?","if(w==7)return[GI.x+12,GI.z+10];const b=BR[w];return b?")
# ================= de zeilboot: een gewone boot die niet praat =================
E("const onSt=(x,z)=>Math.abs(x-7)<1.5&&z>25&&z<37;/* steiger */","""/* steigers: die van Bootamon, en twee voor de zeilboot (op het eerste eiland en op het Graseiland); u wijst naar zee, boot is de plek van de boot */
const STG=[[0,7],[7,0]].map(([v,n])=>{const a=ISL[v],b=ISL[n],d=hyp(b.x-a.x,b.z-a.z),ux=(b.x-a.x)/d,uz=(b.z-a.z)/d;let r=a.r*.6;while(land(a.x+ux*r,a.z+uz*r)>.75)r+=.25;return{w:v,x:a.x+ux*r,z:a.z+uz*r,ux,uz,L:11,boot:[a.x+ux*(r+9.4)-uz*3.1,a.z+uz*(r+9.4)+ux*3.1]}});
const opStg=(x,z)=>STG.some(s=>{const t=(x-s.x)*s.ux+(z-s.z)*s.uz;return t>-.4&&t<s.L&&Math.abs((x-s.x)*-s.uz+(z-s.z)*s.ux)<1.5});
const onSt=(x,z)=>Math.abs(x-7)<1.5&&z>25&&z<37||opStg(x,z);""")
E("return y>.16?y<3.6:!onSt(x,z)&&","return y>.16?y<3.6:roei&&T-inT>1.3&&onSt(x,z)||!onSt(x,z)&&")
E("const ZIT=.55,rijdt=()=>{","""/* de zeilboot. roei = de boot waar je nu in zit, anders 0 */
let roei=0,roeiD=0,zbVrij=1,zbT=0,zbH=-99;const ZB={boot:1,zit:[.5,-.75]};
const zeilboot=k=>{const g=new TH.Group(),w=sub(g),P=[];const H1='#a9683a',H2='#c98a4e',half=new TH.SphereGeometry(1,40,18,0,PI*2,PI/2,PI/2);mk(w,half,H1,[0,.62,0],[1.05,.8,1.95]);mk(w,half,H2,[0,.63,0],[.9,.62,1.75]);const rand=tor(w,'#fff3d9',0,.62,0,1,.075,PI*2,[PI/2,0,0]);rand.scale.set(1.04,1.94,1);for(const z of[-.75,.55])rb(w,'#e0b074',0,.5,z,1.75,.1,.42,.04);
 cy(w,'#8a5530',0,2.15,.05,.065,.08,3.4);const zl=(p,c,z)=>{const e=new TH.ExtrudeGeometry(new TH.Shape(p.map(a=>new TH.Vector2(...a))),{depth:.05,bevelEnabled:false});mk(w,e,c,[0,0,z],0,[0,-.62,0])};zl([[.08,1.75],[1.75,1.75],[.08,3.6]],k?'#fff6e0':'#ffffff',.05);zl([[-.08,1.75],[-1.35,1.75],[-.08,3.3]],k?'#6cc048':'#ff6f61',.05);cy(w,'#8a5530',.2,1.7,.2,.05,.05,3.0,[0,-.62,PI/2]);vlag(w,'#ffcf33',.02,3.72,.05);tor(w,'#ffffff',1.02,.72,-.2,.2,.07,PI*2,[0,PI/2,0]);
 bake(w,0);g.body=w;g.k=1;g.traverse(m=>{if(m.isMesh)m.castShadow=true});SC.add(g);return g};
const boten=STG.map((s,k)=>{const g=zeilboot(k),b={g,thuis:s,x:0,z:0,a:0};b.naarhuis=()=>{b.x=s.boot[0];b.z=s.boot[1];b.a=Math.atan2(s.ux,s.uz)};b.naarhuis();return b});
/* instappen: naast de boot stil blijven staan, of het water in lopen vlak bij de boot */
function bootIn(b){if(roei||dk)return;roei=b;zbVrij=0;zbT=0;const q=H.position;q.set(b.x,-.3,b.z);yaw=H.rotation.y=b.a;zee=1;inT=T;trail=[];aim=null;dicht=raak=null;spetter(b.x,b.z,10,1.4);FX.jump();rumble(200,.5);if(bud)bud.scale.setScalar(.7);say(isle(q.x,q.z)==7?'We gaan varen!':'We gaan varen! Volg de vlaggetjes naar het Graseiland!',1)}
function bootUit(){const b=roei,q=H.position;roei=0;zee=0;zbVrij=0;b.a=H.rotation.y;const t=[Math.sin(b.a),Math.cos(b.a)];const op=onSt(q.x,q.z);for(let i=0;i<14&&!(i>(op?5:0)&&nat(b.x,b.z)&&land(b.x,b.z)<-.35);i++){b.x-=t[0]*.3;b.z-=t[1]*.3}if(!free(q.x,q.z))for(let r=.5,ok=0;r<6&&!ok;r+=.5)for(let a=0;a<6.28;a+=.4){const x=q.x+Math.cos(a)*r,z=q.z+Math.sin(a)*r;if(free(x,z)){q.x=x;q.z=z;ok=1;break}}if(bud){bud.scale.setScalar(rijdt()?1:.8);bud.position.set(q.x+1,gy(q.x,q.z),q.z+1)}trail=[];FX.tik()}
anim.push((t,dt)=>{if(!H)return;const q=H.position;for(const b of boten){const vaart=roei==b&&scr!='enc';if(roei!=b&&hyp(b.x-q.x,b.z-q.z)>75)b.naarhuis();if(vaart){b.x=q.x;b.z=q.z;b.a=H.rotation.y}b.g.position.set(b.x,-.3+Math.sin(t*1.7+b.thuis.w)*.07,b.z);b.g.rotation.set(Math.sin(t*1.3)*.03,b.a,Math.sin(t*1.1)*.04+(vaart?bank:0));b.g.visible=hyp(b.x-cam.position.x,b.z-cam.position.z)<170}
 if(roei||scr!='world'||dk||lucht||dal||zee||onder()||rit||lola)return;let n=null,m=1e9;for(const b of boten){const d=hyp(b.x-q.x,b.z-q.z);if(d<m){m=d;n=b}}if(m>4.6)zbVrij=1;const st=q.x==zbP[0]&&q.z==zbP[1];zbP=[q.x,q.z];if(m<3.9&&zbVrij&&st&&!jy){if((zbT+=dt)>.55)bootIn(n)}else zbT=0;
 if(m<12&&m>3.9&&t>zbH+40){zbH=t;say('Kijk, een zeilboot! Ga er maar naast staan.',1)}});let zbP=[0,0];
/* de zeilsteigers, en vlaggetjes op zee die de weg wijzen */
for(const s of STG){const g=new TH.Group(),yw=Math.atan2(s.ux,s.uz);for(let k=0;k<Math.round(s.L/.6);k++){const t=k*.6+.2,x=s.x+s.ux*t,z=s.z+s.uz*t;rb(g,k%2?'#a9764a':'#b98455',x,.92,z,3,.14,.54,.04,[0,yw,0])}for(let k=0;k<5;k++)flip2(q=>{const t=k*2.6+.2,x=s.x+s.ux*t-s.uz*q*1.45,z=s.z+s.uz*t+s.ux*q*1.45;cy(g,'#7a5233',x,.2,z,.13,.15,3);mk(g,SG,s.w?'#6cc048':'#ff6f61',[x,1.75,z],[.15,.15,.15])});bake(g,0);G[s.w].add(g)}
{const a=STG[0],b=STG[1],d=hyp(b.x-a.x,b.z-a.z);for(let i=1;i<8;i++){const k=(16+(d-32)*(i-1)/6)/d,o=Math.sin(i*1.3)*4,x=a.x+a.ux*k*d-a.uz*o,z=a.z+a.uz*k*d+a.ux*o,g=new TH.Group(),c=['#ff6f61','#ffcf33','#6cc048'][i%3];s(g,c,0,.1,0,.55,.4,.55,0,'g');tor(g,'#ffffff',0,.16,0,.52,.09,PI*2,[PI/2,0,0]);cy(g,'#7a5233',0,1.2,0,.05,.06,2);const e=new TH.ExtrudeGeometry(new TH.Shape([[0,0],[1,.35],[0,.7]].map(a=>new TH.Vector2(...a))),{depth:.04,bevelEnabled:false});mk(g,e,c,[0,1.5,0]);bake(g,0);SC.add(g);anim.push(t=>{g.visible=hyp(x-cam.position.x,z-cam.position.z)<150;g.position.set(x,Math.sin(t*1.4+i)*.12,z);g.rotation.set(Math.sin(t*1.1+i)*.09,t*.1+i,Math.cos(t*1.3+i)*.09)})}}
/* je vriendje vaart voorin mee */
const vaarmee=(b,t)=>{const q=H.position,a=H.rotation.y,f=1.05;b.visible=true;b.position.set(q.x+Math.sin(a)*f,q.y+.42,q.z+Math.cos(a)*f);b.rotation.y=a;pose(b,t,false)};
const ZIT=.55,rijdt=()=>{if(roei)return ZB;""")
E("bud=beast(S.bud,stg(S.bud));bud.scale.setScalar(rijdt()?1:.8);","bud=beast(S.bud,stg(S.bud));bud.scale.setScalar(roei?.7:rijdt()?1:.8);")
E("if(bud)bud.userData.rij=rij;","if(bud)bud.userData.rij=rij&&!roei;const rk=roei?1:bud?.k;")
E("H.body.position.y=zit[0]*bud.k}","H.body.position.y=zit[0]*rk}");E("H.body.position.z=rij?zit[1]*bud.k:0;","H.body.position.z=rij?zit[1]*rk:0;")
E("if(rij){bud.position.copy(P0);","if(rij&&roei){if(bud)vaarmee(bud,T)}else if(rij){bud.position.copy(P0);")
E("inT=T}zee=w?1:0}","inT=T}zee=w?1:0;if(!w&&roei)bootUit()}")
E("const vl=lucht?15:rijdt()?13:8.2;","const vl=lucht?15:roei?11:rijdt()?13:8.2;")
E("else if(has(BI))instap(","else if(zbVrij&&boten.some(b=>hyp(b.x-q.x,b.z-q.z)<7))bootIn(boten.reduce((a,b)=>hyp(b.x-q.x,b.z-q.z)<hyp(a.x-q.x,a.z-q.z)?b:a));else if(has(BI))instap(")
E("say('Je hebt een bootje nodig! Bootamon wacht bij de steiger.',1)","say('Je hebt een bootje nodig! Zoek de zeilboot bij de steiger.',1)")
E("if(neer){if(vorig>=0){","if(neer){roeiD=roei;roei=0;if(vorig>=0){")
E("}else{if(S.bud!=BI){vorig=S.bud;S.bud=BI}zee=1;","}else{if(roeiD){roei=roeiD;roeiD=0}else if(S.bud!=BI){vorig=S.bud;S.bud=BI}zee=1;")
E("if(zee&&!C[i].boot){","if(zee&&!roei&&!C[i].boot){")
E("'''+s[j:]
r("E(\"lucht=dal=0;rit=auto=null;\",\"lucht=dal=0;rit=lola=auto=null;\")","E(\"lucht=dal=0;rit=auto=null;\",\"lucht=dal=0;roei=roeiD=0;zbVrij=1;boten.forEach(b=>b.naarhuis());rit=lola=auto=null;\")")
r("over acht eilanden","over acht eilanden")
open('p56.py','w').write(s)
