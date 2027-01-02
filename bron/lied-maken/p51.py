# Vliegeiland, luchtballon, drie nieuwe luchtbeestjes en dansmoves
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p50.py').read())
# ================= nieuwe beestjes =================
b=b[:b.rindex("\n];")]+""",
/* bewoners van het Vliegeiland; op Ballonamon kun je ook vliegen */
{n:'Ballonamon',jona:1,w:6,auto:1,vlieg:1,zit:[.3,0],roep:'Zweef zweef! ',m:'Ballonnenaanval',p:'ballon',o:[[0,2.0,1.0],[-.8,2.2,.6],[.8,2.2,.6]],h:1.6,t:[0,3.12,0],b(g){const Y='#ffd23f',P='#ff5d8f',W='#fff6ea',B='#3fb8f0',M='#b9804a',D='#8a5a34',u=g.userData;u.auto=1;u.wissel=0;u.float=.22;
 rb(g,M,0,.36,0,.86,.56,.86,.12);for(const y of[.2,.36,.52])tor(g,D,0,y,0,.47,.025,PI*2,[PI/2,0,0]);tor(g,P,0,.66,0,.5,.07,PI*2,[PI/2,0,0],'g');flip2(q=>{s(g,Y,q*.5,.36,.2,.12,.16,.12);s(g,Y,q*.5,.36,-.2,.12,.16,.12)});
 const R=sub(g),T=sub(g,0,.66,0),L=[[.3,1.05],[.34,1.18],[.62,1.45],[.9,1.85],[.98,2.25],[.9,2.62],[.62,2.93],[.3,3.06],[.01,3.1]].map(a=>new TH.Vector2(...a));
 for(let i=0;i<6;i++)mk(R,new TH.LatheGeometry(L,8,i*PI/3-PI/6,PI/3),[Y,P,W,B,W,P][i],0,0,0,'g');tor(R,D,0,1.06,0,.3,.05,PI*2,[PI/2,0,0]);
 ey(R,2.32,.92,.24,.145);mouth(R,0,2.08,.95,.13);blush(R,2.12,.88,.4);flip2(q=>arm(R,q,.86,2.05,.1,q>0?P:B));
 for(const[x,z]of[[1,1],[1,-1],[-1,1],[-1,-1]])cy(T,D,x*.32,.22,z*.32,.018,.018,.46,[-z*.12,0,x*.12]);
 const F=sub(g,0,.95,0);s(F,'#ff7a1f',0,0,0,.09,.16,.09,0,'e');s(F,'#ffe04a',0,-.02,.03,.055,.1,.055,0,'e');
 let k=0;u.an=t=>{k+=((u.rij?1:0)-k)*.12;R.position.y=k*1.45;T.scale.y=1+k*3.4;F.position.y=.95+k*1.5;F.scale.y=1+Math.sin(t*17)*.2;R.rotation.z=Math.sin(t*1.7)*.05;R.rotation.x=u.mv?.08:0}}},
{n:'Vliegeramon',jona:1,w:6,roep:'Wapper wapper! ',m:'Lintenaanval',p:'strik',o:[[0,1.5,.6],[-.8,1.3,.6],[.8,1.3,.6]],h:1.3,t:[0,2.62,.05],b(g){const K=['#ff5d6e','#ffcf33','#3fb8f0','#6fd05a'],u=g.userData;u.float=.45;u.wissel=0;const V=sub(g,0,1.55,0),vl=(p,c)=>{const e=new TH.Shape(p.map(a=>new TH.Vector2(...a)));plak(e,.1,c,V,[0,0,-.05],0,'g',.035)};
 vl([[-.01,.02],[-.01,1.02],[-.86,.02]],K[0]);vl([[.01,.02],[.86,.02],[.01,1.02]],K[1]);vl([[-.01,-.02],[-.86,-.02],[-.01,-1.16]],K[2]);vl([[.01,-.02],[.01,-1.16],[.86,-.02]],K[3]);
 rb(V,'#fff6ea',0,-.07,.05,.07,2.2,.1,.03);rb(V,'#fff6ea',0,0,.05,1.74,.07,.1,.03);s(V,'#fff6ea',0,.02,.06,.5,.44,.12);
 ey(V,.1,.19,.19,.125);mouth(V,0,-.12,.2,.12);blush(V,-.06,.17,.35);flip2(q=>arm(V,q,.72,-.02,.05,q>0?K[1]:K[0]));
 const S=[];for(let i=0;i<9;i++){const o=sub(g);s(o,'#fff6ea',0,0,0,.045,.09,.045);if(i%2==0){const c=K[i/2%4];flip2(q=>{const e=new TH.ConeGeometry(.12,.24,14);mk(o,e,c,[q*.12,0,0],[1,1,.55],[0,0,q*PI/2],'g')});s(o,c,0,0,0,.065,.065,.06,0,'g')}S.push(o)}
 u.an=t=>{V.rotation.z=Math.sin(t*1.9)*.1;V.rotation.x=-.08+Math.sin(t*1.4)*.05;S.forEach((o,i)=>{const w=.05+i*.035;o.position.set(i*.15+Math.sin(t*3-i*.75)*w*.7,.34+Math.sin(i*.55)*-.16+Math.pow(i/8,2)*.75+Math.cos(t*3-i*.75)*w*.4,-.05-i*.06);o.rotation.z=Math.sin(t*3-i*.75)*.5})}}},
{n:'Uilamon',jona:1,w:6,roep:'Oehoe! ',m:'Verenaanval',p:'veer',o:[[0,1.2,.8],[-1,1.3,.3],[1,1.3,.3]],h:1.4,t:[0,2.36,.05],b(g){const K='#7d5bd0',L='#efe4ff',D='#5c3fa8',O='#ff9f2e',u=g.userData;u.float=.3;u.wissel=0;
 s(g,K,0,1.05,0,.72,.8,.64,0,'g');s(g,L,0,.88,.2,.53,.56,.5);for(let r=0;r<3;r++)for(let i=0;i<4-r%2;i++)s(g,'#cbb4f5',(i-(3-r%2)/2)*.23,.68+r*.2,.67-Math.abs(r-1)*.03-Math.abs(i-(3-r%2)/2)*.06,.07,.09,.03,[0,0,0]);
 s(g,K,0,1.72,.02,.66,.52,.58,0,'g');flip2(q=>{s(g,'#ffffff',q*.27,1.74,.42,.3,.31,.2,[0,q*.25,0]);tor(g,O,q*.27,1.74,.55,.26,.035,PI*2,[0,q*.25,0],'g');mk(g,new TH.ConeGeometry(.17,.46,14),D,[q*.42,2.2,0],[1,1,.6],[0,0,-q*.42]);s(g,O,q*.24,.2,.22,.17,.09,.24);for(const x of[-.09,0,.09])s(g,O,q*.24+x,.17,.42,.05,.05,.08)});
 ey(g,1.75,.6,.25,.15);mk(g,new TH.ConeGeometry(.1,.24,14),O,[0,1.57,.68],0,[2.3,0,0],'g');blush(g,1.48,.56,.42);for(let i=-1;i<2;i++)mk(g,blad(.13,.6,.1),i?D:K,[i*.16,.72,-.55],0,[-2.2,0,i*.25]);
 const W=[];flip2(q=>{const o=sub(g,q*.62,1.35,-.05);for(let i=0;i<5;i++)mk(o,blad(.17,.98-i*.12,-.12),i%2?D:K,[q*i*.02,-i*.09,-i*.035],0,[-.1,0,-q*(1.25+i*.24)],'g');W.push([o,q])});
 u.an=t=>W.forEach(([o,q])=>{o.rotation.z=q*(Math.sin(t*(u.mv?11:5))*.38-.05);o.rotation.y=q*Math.sin(t*5+1)*.12})}}
"""+b[b.rindex("\n];")+1:]
B("Badeendamon:{n:'Zwaanamon'","""Ballonamon:{n:'Luchtschipamon',c:{'#ffd23f':'#ff9a2e','#ff5d8f':'#8b5cf6','#3fb8f0':'#19c2b0'},t:[0,3.16,0],o:[[0,2.0,1.0],[-1.1,2.2,.4],[1.1,2.2,.4]],b(g){const R=sub(g),P=[];flip2(q=>{const o=sub(R,q*1.12,2.35,-.35);rb(R,'#ffcf33',q*1.0,2.35,-.35,.34,.1,.1,.03);cy(o,'#ffcf33',0,0,0,.13,.13,.34,[PI/2,0,0],'g');const p=sub(o,0,0,.2);for(let i=0;i<3;i++){const a=i*PI*2/3;s(p,'#ffffff',Math.cos(a)*.2,Math.sin(a)*.2,0,.2,.085,.03,[0,0,a],'g')}s(p,'#ff5a4d',0,0,.03,.08,.08,.08,0,'g');P.push(p);mk(R,blad(.2,.7,-.1),'#ff5a4d',[q*.45,2.6,-.72],0,[-1.1,0,-q*.7],'g')});for(let i=0;i<14;i++){const a=i*PI/7;mk(R,new TH.ConeGeometry(.1,.2,3),['#ff5d6e','#ffcf33','#6fd05a','#3fa9f5'][i%4],[Math.sin(a)*.99,1.78,Math.cos(a)*.99*(Math.cos(a)>.7?1.02:1)],[1,1,.3],[PI,a,0],'g')}let k=0,r=0;meer(g,t=>{const u=g.userData;k+=((u.rij?1:0)-k)*.12;R.position.y=k*1.45;R.rotation.z=Math.sin(t*1.7)*.05;r+=u.lucht||u.mv?.6:.1;P.forEach((p,i)=>p.rotation.z=(i?1:-1)*r)})}},
Vliegeramon:{n:'Drakenvliegeramon',c:{'#ff5d6e':'#17a673','#ffcf33':'#7fe05a','#3fb8f0':'#0f8f8a','#6fd05a':'#2fc79a'},t:[0,2.7,.05],o:[[0,1.5,.6],[-1.2,1.5,.4],[1.2,1.5,.4]],b(g){const W=[],S=[];flip2(q=>{tu(g,'#ffcf33',[[q*.2,2.3,.02],[q*.34,2.66,0],[q*.24,2.92,-.05],[q*.4,3.02,-.08]],.06,'g');const o=sub(g,q*.7,1.62,-.08);[[1.25,'#ff9a2e'],[1.05,'#ffcf33'],[.82,'#ff5d6e']].forEach(([l,c],i)=>mk(o,blad(.26,l,-.1,2),c,[0,-i*.1,-i*.04],0,[-.15,0,-q*(1.0+i*.42)],'g'));W.push([o,q]);for(let i=0;i<8;i++){const e=sub(g);s(e,['#ff9a2e','#ffcf33','#ff5d6e'][i%3],0,0,0,.1-i*.006,.1-i*.006,.12,0,'g');S.push([e,q,i])}});meer(g,t=>{W.forEach(([o,q])=>{o.rotation.z=q*Math.sin(t*4)*.22;o.rotation.y=q*Math.sin(t*4+1)*.15});S.forEach(([e,q,i])=>e.position.set(q*(.3+i*.05)+Math.sin(t*3.2-i*.7+q)*.1,.85-i*.05,-.15-i*.18))})}},
Uilamon:{n:'Sterrenuilamon',c:{'#7d5bd0':'#2b3f8f','#5c3fa8':'#1c2a66','#efe4ff':'#dff0ff','#cbb4f5':'#9fc4ff'},t:[0,2.36,.05],o:[[0,1.2,.8],[-1.2,1.4,.2],[1.2,1.4,.2]],b(g){const S=[];flip2(q=>{for(const[x,y,z,r]of[[.5,1.25,.52,.09],[.62,.85,.3,.08],[.36,2.05,.4,.07]])mk(g,star3(r),'#ffe45c',[q*x,y,z],0,[0,q*.7,0],'e')});mk(g,star3(.16),'#ffe45c',[0,2.02,.5],0,[-.35,0,0],'e');const m=new TH.Shape();m.absarc(0,0,.3,.9,PI*2-.9,false);m.absarc(.14,0,.24,PI*2-1.15,1.15,true);const M=sub(g,0,1.75,-.75);mk(M,new TH.ExtrudeGeometry(m,{depth:.08,bevelEnabled:false}),'#fff3a8',[0,.75,0],[1.5,1.5,1],0,'e');for(let i=0;i<8;i++){const o=sub(g);mk(o,star3(i%2?.1:.14),i%2?'#ffffff':'#ffe45c',0,0,0,'e');S.push(o)}meer(g,t=>S.forEach((o,i)=>{const a=t*.8+i*PI/4;o.position.set(Math.cos(a)*1.45,1.25+Math.sin(t*1.7+i*1.3)*.45,Math.sin(a)*1.35);o.rotation.y=t*2+i}))}},
Badeendamon:{n:'Zwaanamon'""")
B("SOORT.puzzel=[","SOORT.lucht[1]+=' Ballonamon Vliegeramon Uilamon';SOORT.puzzel=[")
i=b.index("const SOORT=");b=b[:i]+"/* deze beestjes komen ook op het Vliegeiland */\n['Vliegmon','Flying Kiwi','Wolkamon','Taartbij'].forEach(n=>C.find(c=>c.n==n).w2??=6);\n"+b[i:]
open(O+'beestjes.js','w').write(b)
E("const SH={papier:","const SH={ballon:P('M100 16C62 16 38 44 38 78c0 36 34 60 62 66 28-6 62-30 62-66 0-34-24-62-62-62z','#ff5d8f',9)+P('M88 144h24l-12-14z','#ff5d8f',7)+L('M100 146c-12 14 12 22 0 40',K,8),strik:P('M100 100L32 58v84zM100 100l68-42v84z','#ff5d6e',9)+P(el(100,100,20),'#ffcf33',8),veer:P('M150 24C86 30 46 76 44 142c66-2 112-50 106-118z','#a98bf0',9)+L('M34 172L122 66',K,8),"
 "salto:L('M52 128A58 58 0 1 1 116 158',K,30)+L('M52 128A58 58 0 1 1 116 158','#fff',14)+P('M26 112h54l-24 42z','#fff',8),tol:P(el(100,34,20),'#ffe9c4',8)+L('M100 56v58M100 72L52 48M100 72l48-24M100 114L64 84M100 114l36-30',K,24)+L('M100 56v58M100 72L52 48M100 72l48-24','#fff',10)+L('M40 160c20 22 100 22 120 0',K,12),robot:P('M44 60h112v88H44z','#cfe0f2',9)+L('M100 60V30',K,10)+P(el(100,26,12),'#ff5a4d',7)+P(el(74,98,13)+el(126,98,13),'#ffe04a',7)+L('M74 128h52',K,10),golf:P('M14 138c30 0 34-74 88-74 44 0 58 40 34 52-12 6-24-4-20-16-34 0-22 62 70 62v22H14z','#5fd0ff',9),maan:P('M120 22a80 80 0 1 0 58 118A66 66 0 0 1 120 22z','#ffe45c',9),papier:")
E("papier:['#ffffff','#ffe27a','#ffb3d4','#a9e2ff'].map","ballon:['#ff5d8f','#ffcf33','#3fb8f0','#6fd05a','#9b7bea'].map(c=>mini(g=>{s(g,c,0,.05,0,.17,.2,.17,0,'g');mk(g,new TH.ConeGeometry(.04,.06,10),c,[0,-.16,0],0,0,'g');tu(g,'#ffffff',[[0,-.18,0],[.03,-.28,0],[-.03,-.38,0],[0,-.46,0]],.01,'g')})),strik:['#ff5d6e','#ffcf33','#3fb8f0','#6fd05a','#c77dff'].map(c=>mini(g=>{for(const q of[-1,1]){mk(g,new TH.ConeGeometry(.13,.24,14),c,[q*.13,0,0],[1,1,.5],[0,0,q*PI/2],'g');tu(g,c,[[0,0,0],[q*.08,-.15,.02],[q*.05,-.3,0]],.025,'g')}s(g,c,0,0,0,.07,.07,.06,0,'g')})),veer:['#7d5bd0','#b79bf5','#ffffff','#5c3fa8'].map(c=>mini(g=>{mk(g,blad(.1,.5,-.25,1),c,[0,-.2,0]);cy(g,'#efe4ff',0,-.26,.01,.012,.012,.2)})),papier:['#ffffff','#ffe27a','#ffb3d4','#a9e2ff'].map")
E("springen:'Springbeestjes',","springen:'Springbeestjes',lucht:'Luchtbeestjes',")
# ================= het eiland =================
E("while(S.boss.length<6)","while(S.boss.length<7)")
E("path:'#fff0c8',baas:'Inktvisamon'}];","path:'#fff0c8',baas:'Inktvisamon'},{n:'Vliegeiland',k:4,top:'#3a8df2',bot:'#ffe2f2',g:'#93e070',g2:'#58c48c',path:'#ffe9c4',baas:'Wolkamon'}];")
E("{x:-22,z:460,r:44}]","{x:-22,z:460,r:44},{x:26,z:-92,r:30}],/* 6 = Vliegeiland, zweeft op hoogte LH */LH=24,HEM={x:26,z:-92,r:30}")
E("if(i==5){y=1+.35","if(i==6){if(d<1)y=LH+.45+smooth(1,.82,d)*.6+smooth(1,.6,d)*(.3*Math.sin(x*.2)*Math.cos(z*.17)+.12*Math.sin(x*.5)*Math.sin(z*.43));return}if(i==5){y=1+.35")
E("const bridge=(x,z)=>","/* hoogte boven de voet van het eiland: het Vliegeiland zweeft, de rest begint bij de zee */\nconst lok=(x,z)=>{const y=land(x,z);return y>20?y-LH:y};\nconst bridge=(x,z)=>")
E("const y=land(x,z);return y>.16&&y<3.6||onSt(x,z)}","const y=lok(x,z);return y>.16&&y<3.6||onSt(x,z)}")
E("y=Math.max(y,HOOG+smooth(7,1,d)*9)}return y","y=Math.max(y,HOOG+smooth(7,1,d)*9+(hyp(o.x-HEM.x,o.z-HEM.z)<HEM.r?LH:0))}{const d=hyp(x-HEM.x,z-HEM.z)-HEM.r;if(d<38)y=Math.max(y,HOOG+smooth(38,6,d)*(LH+1))}return y")
E("if(lucht)return z<262&&hyp(x-60,z-50)<175;","if(lucht)return z<262&&(hyp(x-60,z-50)<175||hyp(x-HEM.x,z-HEM.z)<65);")
E("if(z<260&&hyp(x-60,z-50)>165)return false;","if(z<260&&hyp(x-60,z-50)>165||hyp(x-HEM.x,z-HEM.z)<HEM.r+6)return false;")
E("ISL.forEach((o,i)=>{const n=130,q=96,e=","ISL.forEach((o,i)=>{if(i==6)return;const n=130,q=96,e=")
E("const place=(g,x,z,q=1","PR.push(g=>{tu(g,'#fff3e6',[[0,0,0],[.1,1,0],[-.05,2.1,.05]],.2);for(let i=0;i<5;i++)tor(g,'#ff9ac8',.05,.35+i*.4,0,.2,.035,PI*2,[PI/2,.2,0]);for(const[x,y,z,r,c]of[[0,2.9,0,1.0,'#ffb8dd'],[.85,2.65,.2,.66,'#c9b3ff'],[-.8,2.6,.25,.7,'#a9e4ff'],[.1,2.6,-.8,.68,'#ffd3ea'],[.1,2.75,.8,.6,'#ffe3a8'],[.2,3.65,.05,.62,'#ffd3ea'],[-.35,3.4,-.2,.5,'#c9b3ff']])s(g,c,x,y,z,r,r*.85,r);for(const a of[[.75,3.2,.65],[-.6,3.15,.8],[.25,3.9,.55]])mk(g,star3(.17),'#ffe45c',a,0,[0,a[0],0],'e')});\nconst place=(g,x,z,q=1")
E("{x:ISL[5].x+14,z:ISL[5].z-6,r:1.5});","{x:ISL[5].x+14,z:ISL[5].z-6,r:1.5});\n/* Vliegeiland: wolkenkasteel, de twee plekken van de luchtballon en de springwolken */\nconst BA=[14,5],BB=[HEM.x+6,HEM.z+14],SW=[[.6,.5],[2.4,.55],[3.75,.62],[5.3,.6]].map(([a,d])=>[HEM.x+Math.cos(a)*d*HEM.r,HEM.z+Math.sin(a)*d*HEM.r]);\nobs.push({x:HEM.x-4,z:HEM.z-14,r:6},...[BA,BB].map(([x,z])=>({x,z,r:1.5})),...SW.map(([x,z])=>({x,z,r:1.9,tmp:1})));")
E("if(land(x,z)<.5||land(x,z)>2.4||(i==5","if(lok(x,z)<.5||lok(x,z)>2.4||(i==6&&hyp(x-o.x,z-o.z)>o.r*.72)||(i==5")
E("h=land(x,z);if(h<.55||onPath(x,z)","h=land(x,z);if(lok(x,z)<.55||onPath(x,z)")
E(" if(i==5){const F=(x,z)=>land(x,z)<9;"," if(i==6){sprinkle(tuft,['#7fdc6a','#b6f08a','#5fc99a'],2600,0,1.05,()=>1,{side:TH.DoubleSide});bake(fl,0);sprinkle(fl.children[0].geometry,['#ffffff','#ff9ad5','#c9a0ff','#ffe45c','#8fdcff'],420,0,1.4,()=>1,{vertexColors:true})}\n if(i==5){const F=(x,z)=>land(x,z)<9;")
E("/* het grote rad, voor Bubbeldraak en Ritsspook */","""for(let i=obs.length;i--;)if(obs[i].tmp)obs.splice(i,1);
/* Vliegeiland: de zwevende grond met rots eronder, waterval, wolken, kasteel en springwolken */
const veer=[];
{const g6=G[6],o=HEM,rd=a=>o.r*(1+.06*Math.sin(3*a+6)+.045*Math.sin(5*a+12)),nr=24,nu=11,n=108,P=[],Q=[],I=[],c=new TH.Color(),w=W[6];
 for(let i=0;i<=nr+nu;i++)for(let j=0;j<=n;j++){const a=j%n*PI*2/n,X=Math.cos(a),Z=Math.sin(a);let r,y;if(i<=nr){const d=Math.min(i/nr,.996);r=rd(a)*d;y=land(o.x+X*r,o.z+Z*r);const k=Math.sin((X*r)*.9+Z*r*.3)*Math.sin(Z*r*.8-X*r*.2)*.5+.5;c.set(w.g).lerp(new TH.Color(w.g2),k*.75).multiplyScalar(.95+sr()*.08)}
  else{const k=(i-nr)/nu,m=1+.09*Math.sin(a*9+i*1.7)+.05*Math.sin(a*17+i);r=k==1?.01:rd(a)*(k<.1?1.02:Math.pow(1-k,.62)*1.02*m);y=LH+.35-(k<.1?.55:k*17+Math.sin(a*7+i)*.7*(k<1));c.set(k<.1?'#6cc57a':'#b9855f').lerp(new TH.Color('#7a5aa0'),k<.1?0:k).multiplyScalar(.86+.14*Math.sin(a*11+i*2.3))}
  P.push(o.x+X*r,y,o.z+Z*r);Q.push(c.r,c.g,c.b);if(i<nr+nu&&j<n){const v=i*(n+1)+j;I.push(v,v+1,v+n+1,v+1,v+n+2,v+n+1)}}
 const e=new TH.BufferGeometry();e.setAttribute('position',new TH.Float32BufferAttribute(P,3));e.setAttribute('color',new TH.Float32BufferAttribute(Q,3));e.setIndex(I);e.computeVertexNormals();const m=new TH.Mesh(e,new TH.MeshStandardMaterial({vertexColors:true,roughness:.95}));m.receiveShadow=true;g6.add(m);
 const d=new TH.Group();/* wolkenrand, kristallen en zwevende rotsjes */
 for(let i=0;i<26;i++){const a=i*PI/13+sr()*.1,r=rd(a)*(1+sr()*.05);for(let k=0;k<3;k++)s(d,k?'#ffffff':'#f3ecff',Math.cos(a+k*.07)*(r+k*.5),LH-2.2-sr()*1.2,Math.sin(a+k*.07)*(r+k*.5),1.5+sr()*1.1,.9+sr()*.4,1.4+sr())}
 for(let i=0;i<9;i++){const a=i*2.4,r=4+i%4*3.4;mk(d,new TH.ConeGeometry(.7,3.4,6),['#c9a0ff','#8fe0ff','#ffb3dc'][i%3],[Math.cos(a)*r,LH-14.5+r*.62,Math.sin(a)*r],0,[PI+Math.cos(a)*.2,a,0],'g')}
 bake(d,0);d.position.set(o.x,0,o.z);d.traverse(q=>q.castShadow=false);g6.add(d);
 for(let i=0;i<7;i++){const q=new TH.Group(),a=i*.9+.35,r=o.r+5+i%3*2.6,h=LH-5+i%4*3;mk(q,new TH.DodecahedronGeometry(1.1,1),'#a77a62',[0,-.55,0],[1.2,1,1.1]);mk(q,new TH.ConeGeometry(1.05,1.7,8),'#7a5aa0',[0,-1.5,0],0,[PI,0,0]);s(q,'#86d86e',0,.1,0,1.38,.45,1.26);if(i%2)s(q,'#ffb8dd',.2,1.15,0,.55,.5,.55),cy(q,'#fff3e6',.2,.6,0,.08,.1,.8);else mk(q,star3(.36),'#ffe45c',[0,1,0],0,0,'e');bake(q,0);q.position.set(o.x+Math.cos(a)*r,h,o.z+Math.sin(a)*r);g6.add(q);anim.push(t=>{q.position.y=h+Math.sin(t*.7+i*1.9)*.7;q.rotation.y=t*.15+i})}
 /* waterval van het eiland af, de zee in */
 {const a=2.15,q=new TH.Group(),r=rd(a);cy(q,'#7fdcff',0,LH+1.12,r-6.5,2.7,2.7,.1,0,'g',36);tor(q,'#e8d5f5',0,LH+1.1,r-6.5,2.75,.22,PI*2,[PI/2,0,0]);for(let i=-2;i<3;i++)tu(q,i%2?'#d9f7ff':'#7fdcff',[[i*.36,LH+1.12,r-5],[i*.4,LH+1.05,r-2],[i*.42,LH+.75,r+.1],[i*.45,LH-1.2,r+1.5],[i*.5,LH-9,r+2.4],[i*.6,LH-17,r+2.8],[i*.7,-.4,r+3]],.33,'g',44);bake(q,0);q.position.set(o.x,0,o.z);q.rotation.y=PI/2-a;g6.add(q);
  const F=[];for(let i=0;i<20;i++){const m=new TH.Mesh(SG,new TH.MeshStandardMaterial({color:'#ffffff',transparent:true,opacity:.8}));q.add(m);F.push(m)}anim.push(t=>{if(g6.visible)F.forEach((m,i)=>{const k=(t*.4+i/20)%1;if(i<9){m.position.set((i%5-2)*.5,LH-1-k*(LH-1),r+1.9+k);m.scale.setScalar(.2)}else{const b=i*1.9;m.position.set(Math.cos(b)*2.4*(.5+k),.3+k*1.6,r+3+Math.sin(b)*2*(.5+k));m.scale.setScalar(1.1*(1-k)+.05)}})})}
 /* wolkenkasteel */
 {const g=new TH.Group(),T1=(x,z,h,r,c,d)=>{cy(g,c,x,h/2,z,r*.9,r,h,0,'m',26);tor(g,'#ffffff',x,h,z,r*.95,.16,PI*2,[PI/2,0,0]);mk(g,new TH.ConeGeometry(r*1.2,r*2.4,26),d,[x,h+r*1.2,z],0,0,'g');mk(g,star3(.42),'#ffe45c',[x,h+r*2.55,z-.06],0,0,'e');for(let i=-1;i<2;i++)s(g,'#fff3a8',x+Math.sin(i*.9)*r*.93,h*.7,z+Math.cos(i*.9)*r*.93,.24,.36,.14,[0,i*.9,0],'e')};
  T1(0,-.6,7.4,1.7,'#fff0fa','#8b7bf0');T1(-3.4,.3,5,1.2,'#e2f4ff','#3fb8f0');T1(3.4,.3,5.6,1.2,'#ffe3ef','#ff7fb5');rb(g,'#ffffff',0,1.5,.8,6.2,3,1.5,.25);mk(g,new TH.CylinderGeometry(.85,.85,.14,26),'#9b7bea',[0,1.35,1.58],0,[PI/2,0,0]);rb(g,'#9b7bea',0,.68,1.58,1.7,1.36,.14,.03);s(g,'#ffcf33',.45,.9,1.7,.09);
  for(let i=0;i<20;i++){const a=i*PI/10;s(g,i%3?'#ffffff':'#eadcff',Math.cos(a)*4.9,.35+i%2*.3,-.2+Math.sin(a)*3+(Math.sin(a)>.8?.4:0),1.15,.75,1)}
  ['#ff4d5e','#ff9a2e','#ffd93b','#4fd06a','#3fa9f5','#8b5cf6'].forEach((c,i)=>tor(g,c,0,3.6,-1.9,7.4-i*.34,.18,PI,0,'g'));bake(g,0);g.position.set(o.x-4,land(o.x-4,o.z-14)-.15,o.z-14);g6.add(g)}
 for(const[x,z]of SW){const g=new TH.Group();for(let i=0;i<7;i++){const a=i*PI*2/7;s(g,i%2?'#ffffff':'#ffe9f6',Math.cos(a)*.95,.3,Math.sin(a)*.95,.75,.42,.75)}s(g,'#ffffff',0,.42,0,1.1,.45,1.1);ey(g,.62,1.42,.24,.11);tor(g,INK,0,.5,1.5,.12,.025,PI,[0,0,PI]);bake(g,0);g.position.set(x,land(x,z)-.05,z);g6.add(g);veer.push({x,z,g,t:9})}
 anim.push((t,dt)=>veer.forEach(v=>{v.t+=dt;const k=v.t<1.4?Math.sin(v.t*16)*Math.exp(-v.t*3.4)*.6:Math.sin(t*2+v.x)*.04;v.g.scale.set(1-k*.4,1+k,1-k*.4)}))}
/* het grote rad, voor Bubbeldraak en Ritsspook */""")
# ================= de luchtballon =================
E("/* pijlen: bij de draaikolk","""/* luchtballon: brengt je zonder vliegend beestje naar het Vliegeiland en weer terug */
const balg=new TH.Group();{const g=balg,K=['#ff4d5e','#ff9a2e','#ffd93b','#4fd06a','#3fa9f5','#8b5cf6'],L=[[.75,3.5],[.85,3.7],[1.6,4.5],[2.3,5.6],[2.55,6.7],[2.35,7.8],[1.65,8.7],[.8,9.1],[.01,9.2]].map(a=>new TH.Vector2(...a));for(let i=0;i<12;i++)mk(g,new TH.LatheGeometry(L,4,i*PI/6,PI/6),i%2?'#fff8ee':K[i/2],0,0,0,'g');tor(g,'#8a5a34',0,3.52,0,.75,.08,PI*2,[PI/2,0,0]);
 for(let i=0;i<16;i++){const a=i*PI/8;cy(g,i%2?'#b9804a':'#a56f3c',Math.cos(a)*.85,.5,Math.sin(a)*.85,.19,.17,.9)}cy(g,'#8a5a34',0,.1,0,.85,.8,.16);tor(g,'#ffcf33',0,.96,0,.9,.11,PI*2,[PI/2,0,0],'g');for(let i=0;i<4;i++){const a=i*PI/2+PI/4;tu(g,'#8a5a34',[[Math.cos(a)*.88,1,Math.sin(a)*.88],[Math.cos(a)*.75,3.5,Math.sin(a)*.75]],.035,'m',4);s(g,'#ffcf33',Math.cos(a+.6)*1.05,.55,Math.sin(a+.6)*1.05,.18,.24,.18)}
 for(let i=0;i<12;i++){const a=i*PI/6;mk(g,star3(.3),'#ffe45c',[Math.sin(a)*2.56,6.7,Math.cos(a)*2.56],0,[0,a,0],'e')}bake(g,0);const f=sub(g,0,2.9,0);s(f,'#ff7a1f',0,0,0,.24,.5,.24,0,'e');s(f,'#ffe04a',0,-.08,.05,.15,.32,.17,0,'e');bake(f,0);g.userData.f=f;SC.add(g)}
let rit=null,balT=0,balVrij=1,balH=-99,balP=[0,0],vlH=-99;
const boven=()=>hyp(H.position.x-HEM.x,H.position.z-HEM.z)<HEM.r*1.25&&H.position.y>LH-4;
function ballonvaart(op){if(rit||dk)return;dk=1;aim=null;dicht=raak=null;jv=jy=0;rit={op,t:0,d:8.5};if(bud)bud.visible=false;FX.jump();[262,330,392,523,659].forEach((f,i)=>tone(f,i*.16,.4,.12,'sine'));rumble(400,.5);say(op?'Daar gaan we! Naar het Vliegeiland!':'Daar gaan we! Terug naar beneden!',1)}
anim.push((t,dt)=>{if(!H)return;const f=balg.userData.f,q=H.position;f.scale.set(1,(rit?1.25:.55)+Math.sin(t*19)*.15,1);
 if(rit&&(scr=='title'||scr=='pick')){rit=null}
 if(rit){if(scr!='world')return;rit.t+=dt;const k=Math.min(1,rit.t/rit.d),u=rit.op?k:1-k,h=smooth(.22,1,u),ya=gy(...BA),yb=gy(...BB),x=BA[0]+(BB[0]-BA[0])*h,z=BA[1]+(BB[1]-BA[1])*h,y=ya+(yb-ya)*smooth(0,.6,u)+Math.sin(u*PI)*3.2;balg.position.set(x,y,z);balg.rotation.y+=dt*.25;q.set(x,y+.18,z);const r=Math.atan2((BB[0]-BA[0])*(rit.op?1:-1),(BB[1]-BA[1])*(rit.op?1:-1));H.rotation.y=turn(H.rotation.y,r,dt*3);yaw=turn(yaw,r,dt*1.2);
  if(k==1){const op=rit.op,[X,Z]=op?BB:BA;rit=null;dk=0;q.set(X+(op?-1.5:-3),0,Z+(op?-4.4:3.4));q.y=gy(q.x,q.z);trail=[];calm=1.2;balVrij=0;balT=0;if(bud){bud.visible=true;bud.position.set(q.x+1.2,q.y,q.z+.8)}FX.win();burst(...proj(H),['star','heart'],16);rumble(200,.5)}return}
 const op=boven(),B=op?BB:BA;balg.position.set(B[0],gy(...B)+Math.sin(t*1.6)*.07+.05,B[1]);
 if(scr!='world'||dk||lucht||dal||zee||onder())return;
 const d=hyp(q.x-B[0],q.z-B[1]),st=hyp(q.x-balP[0],q.z-balP[1])<.004;balP=[q.x,q.z];if(d>4.1)balVrij=1;
 if(d<3.1&&balVrij&&st&&!jy){if((balT+=dt)>.55){balT=0;ballonvaart(op?0:1)}}else balT=0;
 if(d<9&&d>3.1&&t>balH+25){balH=t;say('Stap in de luchtballon!',1)}
 if(op)for(const v of veer)if(!jy&&hyp(v.x-q.x,v.z-q.z)<1.5){jv=16;jy=.01;v.t=0;FX.jump();tone(180,0,.35,.16,'sine',720);rumble(140,.5);burst(...proj(H,.2),['puff','star'],8)}});
/* pijlen: bij de draaikolk""")
E("bpijl=pijl(V3(10.3,0,35),3.9,0,G[0]);","bpijl=pijl(V3(10.3,0,35),3.9,0,G[0]);pijl(V3(BA[0],0,BA[1]),11.6,1,G[0]);")
E("rij=rijdt()&&scr!='enc'","rij=rijdt()&&!rit&&scr!='enc'")
E("let D=lucht?11:8.6;while(!lucht&&D>3.4","let D=rit?17:lucht?11:8.6;while(!lucht&&!rit&&D>3.4")
E("if(vliegt())opstijgen();else if(has(BI))instap","if(vliegt())opstijgen();else if(boven()){if(T>vlH+9){vlH=T;say('Ho, het randje! De luchtballon brengt je naar beneden.',1)}}else if(has(BI))instap")
E("if(boot()){const w=nat(","if(boot()&&!boven()){const w=nat(")
E("if(land(x,z)>.6&&land(x,z)<2.2&&(i<5","if(lok(x,z)>.6&&lok(x,z)<2.2&&(i!=6||SW.every(v=>hyp(v[0]-x,v[1]-z)>3))&&(i!=5")
E("land(nx,nz)>.5&&land(nx,nz)<2.4)","lok(nx,nz)>.5&&lok(nx,nz)<2.4)")
E("every(d=>land(m.x-x*d*z,m.z-y*d*z)>.2))v=-40;else if(land(cx,cz)>2.6)","every(d=>lok(m.x-x*d*z,m.z-y*d*z)>.2))v=-40;else if(lok(cx,cz)>2.6)")
E("if(w==5)return[ISL[5].x+4,ISL[5].z-9];","if(w==5)return[ISL[5].x+4,ISL[5].z-9];if(w==6)return[HEM.x-3.5,HEM.z-4.5];")
E("m(ISL[0],ISL[3],.5),...[1,2,3,4].map","m(ISL[0],ISL[3],.5),m(ISL[0],HEM,.42),m(ISL[0],HEM,.6),[HEM.x-14,HEM.z+6],...[1,2,3,4,6].map")
E("'#d9fbff','#e8fdff'][cw]","'#d9fbff','#e8fdff','#fff6c8'][cw]");E("[.06,.05,.12,.16,.07,.13][cw]","[.06,.05,.12,.16,.07,.13,.12][cw]");E("[-.15,-.1,1.3,-2,-.12,1.5][cw]","[-.15,-.1,1.3,-2,-.12,1.5,.35][cw]")
E("ISL[i].z-P0.z)<165)","ISL[i].z-P0.z)<(i==6?215:165))")
E("function unstage(){lucht=dal=0;","function unstage(){lucht=dal=0;rit=null;")
# ================= dansmoves =================
i=h.index(" const dans=(g,j,k=1)=>{");j=h.index(" plek.forEach((g,j)=>g&&dans(g,j));");h=h[:i]+""" lb=b;if(zet&&b>=zet.b+zet.d)zet=null;const bk=zet?Math.max(0,b-zet.b):b,mv=zet?zet.n:rust?['hop','golf','glij'][Math.floor(b/8)%3]:ZETTEN[Math.floor(b/8)%ZETTEN.length];
 const dans=(g,j,k=1)=>{const u=g.userData;pose(g,T,false,u.ds||0);if(u.reis)return;const c=C[u.nr??0],z=beweeg(mv,bk,j,(c.t[1]||2)*.5*g.k*g.scale.x,!!zet,Math.floor(b/80));g.rotation.order='YXZ';g.position.set(u.px[0]+(z.X==null?0:(LP.x+z.X-u.px[0])*z.m)+z.x,LP.y+z.y*k,u.px[1]+(z.X==null?0:(LP.z+z.Z-u.px[1])*z.m)+z.z);g.rotation.set(z.rx,z.ry-(u.px[0]-LP.x)*.05,z.rz)};
"""+h[j:]
i=h.index(" {const u=H.userData,y=Math.abs(Math.sin(b*PI));");j=h.index("if(jv||jy){jv-=22*dt;jy=Math.max(0,jy+jv*dt);if(!jy)jv=0}}\n vloer",i);h=h[:i]+""" {const u=H.userData,B=H.body,y=Math.abs(Math.sin(bk*PI)),z=beweeg(mv=='kring'?'glij':mv,bk,0,.98,1,0),q=bk%1,a=u.arm,l=u.leg;H.position.y=LP.y+jy;B.rotation.order='YXZ';B.position.set(z.x*(lk=='rap'?.4:1),z.y,z.z);B.rotation.set(z.rx,z.ry,z.rz);
  a[0].rotation.set(-2.5+Math.sin(b*PI*2)*.35,0,-.35);a[1].rotation.set(-1.35-y*.15,0,.35);l.forEach((e,i)=>e.rotation.x=Math.sin(b*PI+i*PI)*.45);
  if(mv=='salto'){a[0].rotation.x=a[1].rotation.x=-2.9;l.forEach(e=>e.rotation.x=z.y>.25?-1.5:0)}
  if(mv=='robot'){const n=Math.floor(bk)%4;a[0].rotation.set([-1.57,0,-3.1,-1.57][n],0,-.12);a[1].rotation.set([0,-1.57,-1.57,-3.1][n],0,.12);l.forEach((e,i)=>e.rotation.x=(n+i)%2?.5:0)}
  if(mv=='breek'){a[0].rotation.set(0,0,-1.5);a[1].rotation.set(0,0,1.5);l.forEach((e,i)=>e.rotation.x=(i?1:-1)*(.9+Math.sin(bk*PI)*.4))}
  if(mv=='golf'){a[0].rotation.set(0,0,-1.6+Math.sin(bk*PI)*.7);a[1].rotation.set(0,0,1.6+Math.sin(bk*PI)*.7)}
  if(mv=='maan')a[0].rotation.x=a[1].rotation.x=-.5+Math.sin(bk*PI)*.5;"""+h[j:]
E("const weg=g=>{SC.remove(g);","""/* ---------- dansmoves: het podium wisselt ze zelf af, en met de knoppen doet iedereen jouw move ---------- */
let zet=null,lb=0;const ZETTEN=['hop','golf','rond','salto','glij','robot','spring','kring','breek','maan'],KNOP=[['salto','salto','Salto',4],['breek','tol','Breakdance',8],['robot','robot','Robot',8],['golf','golf','Golf',8],['maan','maan','Moonwalk',8]];
/* n: move, b: tel in de muziek, j: plek in de rij, c: hoogte van het midden, al: iedereen doet mee. X/Z met m: naar een plek op het podium toe */
function beweeg(n,b,j,c,al,nr){const S=Math.sin,co=Math.cos,q=j%2?1:-1,f=b%8,hp=Math.abs(S(b*PI)),e=smooth(0,.6,f)*smooth(8,7.4,f),r={x:0,y:0,z:0,rx:0,ry:0,rz:0},om=(x,z)=>{/* om het midden draaien in plaats van om de voeten */r.rx+=x;r.rz+=z;if(x){r.y+=c-c*co(x);r.z-=c*S(x)}if(z){r.y+=c-c*co(z);r.x+=c*S(z)}};
 if(n=='rond'){r.y=Math.abs(S(b*PI+j*PI/2))*.42;r.ry=Math.floor(b/2)*PI/2+smooth(0,.6,b/2%1)*PI/2}
 else if(n=='glij'){r.y=hp*.42;r.rz=q*S(b*PI)*.2;r.x=S(b*PI/2)*.5;r.ry=S(b*PI/2)*.35}
 else if(n=='spring'){r.y=hp*.75;r.ry=S(b*PI/2)*.35}
 else if(n=='golf'){const w=Math.max(0,S((b/4-j/8)*PI*2));r.y=(w*w*1.7+hp*.1)*e;r.rz=co((b/4-j/8)*PI*2)*.22*e}
 else if(n=='salto'){const k=Math.max(0,Math.min(1,(b%4-.75-(j%4)*.12)/1.35)),d=Math.floor(b/4)%2?1:-1;r.y=S(k*PI)*1.9+(k?0:Math.min(0,-hp*.05));om(d*PI*2*k*(k<1),0);if(k==1)r.y+=hp*.3}
 else if(n=='robot'){const i=Math.floor(b)%8,p=(i+7)%8,k=smooth(0,.22,b%1),v=(a)=>a[p]+(a[i]-a[p])*k;r.ry=v([0,.8,.8,0,-.8,-.8,0,0])*e;r.rz=v([0,.18,-.18,0,.18,-.18,.25,0])*e;r.x=v([0,.45,.45,0,-.45,-.45,0,0])*e;r.y=Math.floor(b*2)%2*.12}
 else if(n=='kring'){const a=j*PI/4+b*PI/4;r.X=S(a)*5;r.Z=-.9+co(a)*2.3;r.m=smooth(0,1.4,f)*smooth(8,6.6,f);r.ry=(a+PI/2)%(PI*2)*r.m;if(r.ry>PI)r.ry-=PI*2;r.y=hp*.35}
 else if(n=='breek'&&(al||(j+nr)%2==0)){const k=smooth(0,1,f)*smooth(8,7,f);om(0,PI*k);r.ry=PI*2*5*smooth(.6,7.4,f)*(1);r.y+=.06*k}
 else if(n=='maan'){const v=co(f*PI/4);r.x=S(f*PI/4)*1.3;r.ry=-PI/2*Math.tanh(4*v)*e;r.rx=.13*e;r.y=Math.max(0,S(b*PI*2))*.05}
 else{r.y=hp*.42;r.rz=S(b*PI)*.16;r.ry=S(b*PI/2)*.35}return r}
function doeZet(i){if(scr!='lied'||$('lied').classList.contains('kies'))return;const[n,ic,,d]=KNOP[i];zet={n,b:Math.round(lb),d};const e=$('lzet').children[i];e.classList.remove('pop');void e.offsetWidth;e.classList.add('pop');[523,659,880].forEach((f,k)=>tone(f*(1+i*.06),k*.06,.16,.08));rumble(160,.5);burst(innerWidth/2,innerHeight*.42,[ic,'star','note'],14)}
$('lzet').innerHTML=KNOP.map(k=>`<button class="btn" aria-label="${k[2]}">${sh(k[1])}</button>`).join('');[...$('lzet').children].forEach((b,i)=>b.onclick=()=>doeZet(i));
const weg=g=>{SC.remove(g);""")
E("g.userData.px=p;g.userData.ds=rnd(6);SC.add(g);return g}","g.userData.px=p;g.userData.ds=rnd(6);g.userData.nr=i;SC.add(g);return g}")
E("g.userData.ds=0;SC.add(g);lster=g;","g.userData.ds=0;g.userData.nr=i;SC.add(g);lster=g;")
E("function lUit(){","function lUit(){zet=null;H.body.rotation.set(0,0,0);H.body.position.set(0,0,0);H.userData.arm.forEach((a,i)=>a.rotation.set(0,0,i?.35:-.35));")
E("function toTitle(){lStop();H.body.rotation.z=0;","function toTitle(){lStop();zet=null;H.body.rotation.set(0,0,0);H.body.position.x=0;")
E('<div id="ltekst"></div><div id="lknop">','<div id="lzet"></div><div id="ltekst"></div><div id="lknop">')
E("#lied.kies #ltekst,","#lzet{position:absolute;right:max(14px,env(safe-area-inset-right));top:50%;transform:translateY(-54%);display:flex;flex-direction:column;gap:10px}#lzet .btn{width:clamp(50px,10vh,84px);height:clamp(50px,10vh,84px);min-height:0;padding:0;border-radius:50%;justify-content:center;background:#ff9fc8}#lzet svg{width:64%;height:64%}#lzet .btn:nth-child(2){background:#ffcf33}#lzet .btn:nth-child(3){background:#8fe0ff}#lzet .btn:nth-child(4){background:#9be88a}#lzet .btn:nth-child(5){background:#c9a0ff}#lzet .btn.pop svg{animation:lzet .5s}@keyframes lzet{50%{transform:rotate(200deg) scale(1.35)}100%{transform:rotate(360deg)}}#lied.kies #lzet,#lied.kies #ltekst,")
E("if(k=='m'&&(scr=='world'","if(scr=='lied'&&k>='1'&&k<='5')return doeZet(k-1);if(k=='m'&&(scr=='world'")
open(O+'index.html','w').write(h)
E("else if(scr=='world')toBook()}","else if(scr=='world')toBook();else if(scr=='lied')doeZet(zetNr++%KNOP.length)}")
E("let zet=null,lb=0;","let zet=null,lb=0,zetNr=0;")
open(O+'index.html','w').write(h)
E("#lied.kies #lzet,#lied.kies #ltekst,","@media(max-height:560px){#lzet{display:grid;grid-template-columns:1fr 1fr;top:92px;transform:none;gap:8px}#lzet .btn{width:52px;height:52px}#lzet .btn:first-child{grid-column:2}}@media(max-aspect-ratio:4/5){#lzet{flex-direction:row;left:0;right:0;top:auto;bottom:196px;transform:none;justify-content:center;gap:min(2.4vw,16px)}#lzet .btn{width:min(16vw,92px);height:min(16vw,92px)}}#lied.kies #lzet,#lied.kies #ltekst,")
open(O+'index.html','w').write(h)
