D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p41.py').read())
b=open(O+'beestjes.js').read()
b=R(b,"for(let i=-2;i<3;i++)tu(g,'#bcdcf2',[[i*.17,.62,1.16-Math.abs(i)*.05],[i*.19,.36,.94-Math.abs(i)*.04],[i*.2,.17,.55]],.018);","")
open(O+'beestjes.js','w').write(b)
h=open(D+'v40.html').read()
def E(a,c):
    global h
    h=R(h,a,c)
# ---- css
E("#acts .btn{height:13vh;min-height:64px;flex:1;max-width:340px;font-size:clamp(17px,3.5vh,28px);padding:6px 12px;line-height:1.05}","#acts .btn{height:13vh;min-height:64px;flex:1;min-width:0;max-width:330px;font-size:clamp(16px,3.2vh,26px);padding:6px 10px;line-height:1.05}#acts .slim{background:#8fe0ff}#acts .kracht{background:#ff9fc8}\n#duik{position:fixed;inset:0;z-index:30;pointer-events:none;opacity:0;transition:opacity .55s;background:radial-gradient(circle at 20% 70%,#ffffff66 0 5vh,#0000 5.2vh),radial-gradient(circle at 70% 30%,#ffffff55 0 8vh,#0000 8.2vh),radial-gradient(circle at 50% 80%,#ffffff44 0 3vh,#0000 3.2vh),radial-gradient(circle at 85% 75%,#ffffff55 0 4vh,#0000 4.2vh),radial-gradient(circle at 35% 25%,#ffffff44 0 6vh,#0000 6.2vh),linear-gradient(#5fd3f5,#0a5fa8)}#duik.on{opacity:1}")
E("#acts{gap:8px}","#acts{gap:8px;left:8px;right:8px}")
E("grid-template-columns:repeat(12,","grid-template-columns:repeat(13,")
E("#plist button{width:min(5.9vw,12.6vh)","#plist button{width:min(5.4vw,12.6vh)")
E('<div id="msg" role="status"></div>','<div id="msg" role="status"></div><div id="duik"></div>')
E("Eenenzeventig beestjes","Zesenzeventig beestjes")
# ---- plaatjes
E("banaan:P('M52 26l20-8q8","""tol:L('M100 100q14-20 30-6q18 24-10 44q-40 18-62-18q-14-48 34-70q62-14 82 42','#30384f',26)+L('M100 100q14-20 30-6q18 24-10 44q-40 18-62-18q-14-48 34-70q62-14 82 42','#5fc3f5',12),stamp:P('M78 20h44v56h30l-52 56l-52-56h30z','#ff8a3c',9)+L('M24 160h152M44 182h112','#30384f',11),zig:L('M20 150l40-90l34 76l34-90l44 100','#30384f',30)+L('M20 150l40-90l34 76l34-90l44 100','#ffe04a',15),kop:P(el(84,104,56,52),'#ffb62e',9)+P(el(66,94,8,11)+el(100,94,8,11),'#30384f',2)+L('M150 60l30-20M156 100h34M150 140l30 20','#30384f',11),buik:P('M20 96q60-34 120 0q30 16 40 40H40q-30-6-20-40z','#7ed957',9)+P(el(142,112,8,10),'#30384f',2)+L('M20 164h70M110 164h60','#30384f',10),kietel:P('M40 172q0-90 116-146q20 92-70 118q-18 6-30 2z','#ff9fd0',9)+L('M34 178q36-78 96-116','#30384f',8),schild:P('M100 20l64 22q6 100-64 138q-70-38-64-138z','#5fc3f5',10)+P('M100 54l12 25l27 4l-20 19l5 27l-24-13l-24 13l5-27l-20-19l27-4z','#ffe04a',6),dans:P(el(62,146,26,20)+el(142,132,26,20),'#ff6fae',8)+L('M86 144V46l80-16v100','#30384f',13),boe:P('M44 172V92q0-66 56-66t56 66v80l-19-18l-19 18l-18-18l-18 18l-19-18z','#ffffff',9)+P(el(80,88,10,14)+el(120,88,10,14)+el(100,126,14,18),'#30384f',2),schuim:P(el(72,118,46),'#ffffff',8)+P(el(134,128,36),'#dff6ff',8)+P(el(116,66,30),'#ffe3f2',8),inkt:P('M100 24q18 34 40 40q46 20 30 64q-10 44-62 36q-54 22-76-18q-20-46 26-70q36-14 42-52z','#4a35a0',9)+P(el(76,108,12,15),'#8f7fe0',3),boot:P('M20 112h160l-30 50H50z','#ff5a4d',9)+P('M94 24v78H38z','#ffffff',8)+P('M106 40v62h48z','#ffcf33',8),banaan:P('M52 26l20-8q8""")
# ---- opslag, soorten, wereld
E("boss:[0,0,0,0]","boss:[0,0,0,0,0,0]")
E("const save=()=>","while(S.boss.length<6)S.boss.push(0);\nconst save=()=>")
E("ids=w=>C.map((_,i)=>i).filter(i=>C[i].w==w)","""ids=w=>C.map((_,i)=>i).filter(i=>{const c=C[i];return w==5?c.w==5||c.zee&&!c.drijf:c.zee!=2&&(c.w==w||c.w2==w)})""")
E("JONA=['Banana',","JONA=['Bootamon','Badeendamon','Walvisamon','Inktvisamon','Zeepaardamon','Banana',")
E("const hearts=i=>","""/* deze beestjes zwemmen ook in zee, en deze wonen ook op het Watereiland */
['Parakwal','Sokvis','Vissamon','Slangemon'].forEach(n=>C[ix(n)].zee=1);['Bekermon','Plonshoorn','Bomamon','Emmerkrab','Automon','Slangemon','Parakwal','Vissamon'].forEach(n=>C[ix(n)].w2=4);
const BI=ix('Bootamon'),woont=i=>C[i].kade&&!has(i)?'bij de steiger':C[i].zee==2?'in de zee':'op '+W[C[i].w].n;
const hearts=i=>""")
E("baas:'Gaapjak'}]","baas:'Gaapjak'},{n:'Watereiland',k:2,top:'#17a9dc',bot:'#d2faff',g:'#5cc795',g2:'#2fa384',path:'#f3dfa6',baas:'Bekermon'},{n:'Onderwatereiland',k:-4,top:'#1c8fd6',bot:'#0f6aa8',g:'#e9d6a0',g2:'#c9b98a',path:'#fff0c8',baas:'Inktvisamon'}]")
E("{x:68,z:84,r:36}]","{x:68,z:84,r:36},{x:-22,z:104,r:36},{x:-22,z:460,r:44}]")
E("const ISL=[","/* 4 = Watereiland met een lagune en een vaargeul (richting KX,KZ), 5 = de zeebodem, ver weg */\nconst KX=.402,KZ=-.915;\nconst ISL=[")
E("function land(x,z){let y=-3;ISL.forEach((o,i)=>{const dx=x-o.x,dz=z-o.z,a=Math.atan2(dz,dx),d=","function land(x,z){let y=-3;ISL.forEach((o,i)=>{const dx=x-o.x,dz=z-o.z;if(Math.abs(dx)>62||Math.abs(dz)>62)return;const a=Math.atan2(dz,dx),d=")
E("if(d<1.3){const e=smooth(1.06,.68,d);","if(i==5){y=1+.35*Math.sin(x*.21)*Math.cos(z*.18)+smooth(.76,1.04,d)*14+smooth(.8,1,d)*Math.sin(a*17)*1.1;return}if(d<1.3){let e=smooth(1.06,.68,d);if(i==4){e*=smooth(.36,.52,d);if(dx*KX+dz*KZ>0)e*=smooth(3.2,7.5,Math.abs(dx*KZ-dz*KX))}")
E("const deck=t=>1.12+Math.sin(Math.max(0,Math.min(1,t))*PI)*1.3;","const deck=t=>1.12+Math.sin(Math.max(0,Math.min(1,t))*PI)*3.3;/* hoog genoeg om onderdoor te varen */\nconst onSt=(x,z)=>Math.abs(x-7)<1.5&&z>25&&z<37;/* steiger */")
E("return b?Math.max(y,deck(b[1])):y};","return b?Math.max(y,deck(b[1])):Math.max(y,onSt(x,z)?1:0)};\nconst nat=(x,z)=>land(x,z)<.16&&!bridge(x,z)&&!onSt(x,z);")
E("return land(x,z)>.16};","const y=land(x,z);return y>.16&&y<3.6||onSt(x,z)};")
E("const G=ISL.map(","""/* varen: met Bootamon mag je ook over het water, en midden onder de bruggen door */
let zee=0,vorig=-1,inT=0,ins=0,hintT=-99,dk=0,dkT=0,schok=0;
const boot=()=>rijdt()?.boot;
const mag=(x,z)=>{if(!boot())return free(x,z);const q=H.position,b=bridge(x,z),y=land(x,z);if(z<260&&hyp(x-60,z-50)>165)return false;if(zee)return y>.16?y<3.6:!onSt(x,z)&&(!b||b[1]>.37&&b[1]<.63);if(b||onSt(x,z)||y>.16)return free(x,z);return !bridge(q.x,q.z)};
const hg=(x,z)=>zee?-.3+Math.sin(T*1.7)*.07:gy(x,z);
const G=ISL.map(""")
E("new TH.Color(i==2?'#5b4038':'#f0d79a')","new TH.Color(i==2?'#5b4038':'#f0d79a')");
E("if(y<0)a.lerp(new TH.Color('#3fb7c9'),Math.min(1,-y*.55))}","if(y<0)a.lerp(new TH.Color('#3fb7c9'),Math.min(1,-y*.55))}if(i==5&&y>2)a.lerp(new TH.Color('#2f6f94'),Math.min(1,(y-2)*.4));")
# bomen: 4 en 5
E("mk(g,new TH.ConeGeometry(r*.88,.8,14),'#ffffff',[0,y+.28,0])}}];","""mk(g,new TH.ConeGeometry(r*.88,.8,14),'#ffffff',[0,y+.28,0])}},
g=>{tu(g,'#2f8f9a',[[0,0,0],[.25,1,.05],[-.05,2,0],[.2,3,.05]],.2);for(const[x,y,z,r,c]of[[.2,3.5,0,.85,'#35c7c0'],[1,3,.3,.6,'#5fe0d0'],[-.65,3.1,.25,.65,'#2ab0b8'],[.2,3.1,-.85,.6,'#49d3c8'],[.25,4.3,.05,.5,'#8ff0e0'],[.4,2.9,.8,.5,'#5fe0d0']])s(g,c,x,y,z,r,r*.92,r,0,'g');for(const a of[[.9,3.5,.7],[-.7,3.6,.75],[.4,4.1,.5]])s(g,'#ffffff',...a,.09,.09,.09,0,'g')},
g=>{const tak=(c,x,z,q,n)=>{for(let i=0;i<n;i++){const a=i*PI*2/n+x,X=Math.cos(a),Z=Math.sin(a);tu(g,c,[[x,0,z],[x+X*.3*q,.8*q,z+Z*.3*q],[x+X*.75*q,1.6*q,z+Z*.7*q],[x+X*.7*q,2.3*q,z+Z*.8*q]],.13*q,'m',12);s(g,c,x+X*.7*q,2.35*q,z+Z*.8*q,.19*q);tu(g,c,[[x+X*.5*q,1.2*q,z+Z*.45*q],[x+X*1.05*q,1.5*q,z+Z*.3*q],[x+X*1.15*q,1.95*q,z+Z*.35*q]],.09*q,'m',10);s(g,c,x+X*1.15*q,1.98*q,z+Z*.35*q,.14*q)}};tak('#ff6f91',0,0,1.25,5);tak('#ffb02e',1.1,.8,.6,4);tak('#a970ff',-1.1,.6,.7,4);s(g,'#8a7a9a',.3,.1,-.6,.9,.45,.7)}];""")
E("{x:ISL[3].x+2,z:ISL[3].z+15,r:4.6});","{x:ISL[3].x+2,z:ISL[3].z+15,r:4.6},{x:ISL[4].x-KX*24,z:ISL[4].z-KZ*24,r:5.6},{x:ISL[5].x-3,z:ISL[5].z-19,r:6.4},{x:ISL[5].x+14,z:ISL[5].z-6,r:1.5});")
E("if(land(x,z)<.5||!clear(x,z,3.4)","if(land(x,z)<.5||land(x,z)>2.4||(i==5&&hyp(x-o.x,z-o.z-10)<7)||!clear(x,z,3.4)")
E(" if(i==3){sprinkle("," if(i==4){sprinkle(tuft,['#4fc39a','#7fe0b0','#2fa88a'],3200,0,1.05,()=>1,{side:TH.DoubleSide});bake(fl,0);sprinkle(fl.children[0].geometry,['#ffffff','#7fd8ff','#ff9ad5','#c9a0ff'],300,0,1.35,()=>1,{vertexColors:true})}\n if(i==5){const F=(x,z)=>land(x,z)<9;sprinkle(tuft,['#1fa57a','#37c98f','#13806b'],900,0,3.6,F,{side:TH.DoubleSide});sprinkle(new TH.SphereGeometry(.16,9,6,0,6.3,0,1.6),['#ffb3c7','#fff2df','#ffa27a','#c9a0ff'],240,0,1.2,F);bake(fl,0);sprinkle(fl.children[0].geometry,['#ff8fb5','#ffcf5a','#b98cff','#6fe0ff'],260,0,2.1,F,{vertexColors:true})}\n if(i==3){sprinkle(")
E("/* bruggen met een slagboom */","""/* Watereiland: berg met waterval, regenboog, lelies en de draaikolk */
const KOLK=V3(ISL[4].x,0,ISL[4].z),LIFT=V3(ISL[5].x,0,ISL[5].z+10);
{const x=ISL[4].x-KX*24,z=ISL[4].z-KZ*24,g=new TH.Group(),e=new TH.LatheGeometry([[5.6,0],[5,1.6],[4.3,4],[3.6,6.4],[2.9,8.4],[1.6,9.2],[0,9.3]].map(a=>new TH.Vector2(...a)),40),p=e.attributes.position;for(let i=0;i<p.count;i++){const a=Math.atan2(p.getZ(i),p.getX(i)),k=1+.08*Math.sin(a*6+p.getY(i)*.7)+.05*Math.sin(a*13);p.setX(i,p.getX(i)*k);p.setZ(i,p.getZ(i)*k)}e.computeVertexNormals();mk(g,e,'#7f9aa3');s(g,'#5cc795',0,9.1,0,3,.55,3);for(let i=0;i<9;i++){const a=i*.7;s(g,i%2?'#4fb98a':'#6bd6a0',Math.cos(a)*(3+i%3*.7),7.5-i%3*2.4,Math.sin(a)*(3+i%3*.7),.9,.4,.9)}
 for(let i=-2;i<3;i++)tu(g,i%2?'#d9f7ff':'#7fdcff',[[i*.42,9.45,1.4],[i*.45,9.3,3.1],[i*.5,8.2,3.9],[i*.55,5,4.9],[i*.62,1.6,6],[i*.7,.35,7.2],[i*.7,-.2,9.5]],.33,'g',30);bake(g,0);place(g,x,z,1,Math.atan2(KX,KZ));g.position.y=.2;G[4].add(g);const FO=[];for(let i=0;i<16;i++){const q=new TH.Mesh(SG,new TH.MeshStandardMaterial({color:'#ffffff',transparent:true,opacity:.8}));g.add(q);FO.push(q)}anim.push(t=>FO.forEach((q,i)=>{const k=(t*.55+i/16)%1;if(i<8){q.position.set((i%4-1.5)*.55,9-k*8.5,3.6+k*3);q.scale.setScalar(.16)}else{const a=i*1.9;q.position.set(Math.cos(a)*1.4*(.5+k),.6+k*.9,7+Math.sin(a)*.8*(.5+k));q.scale.setScalar(.55*(1-k)+.05)}}));
 const rg=new TH.Group();['#ff5a6e','#ff9a3c','#ffe04a','#5fd35a','#3fa9f5','#9b6bff'].forEach((c,i)=>{const m=new TH.Mesh(new TH.TorusGeometry(27-i*.95,.5,8,60,PI),new TH.MeshBasicMaterial({color:c,transparent:true,opacity:.62,depthWrite:false}));rg.add(m)});rg.position.set(ISL[4].x-KX*8,-2,ISL[4].z-KZ*8);rg.rotation.y=Math.atan2(KX,KZ);G[4].add(rg);
 for(let i=0;i<14;i++){const a=i*2.4,d=8.5+i%4*1.6,X=ISL[4].x+Math.cos(a)*d,Z=ISL[4].z+Math.sin(a)*d;if(land(X,Z)>-.5||Math.abs((X-ISL[4].x)*KZ-(Z-ISL[4].z)*KX)<3.5)continue;const l=new TH.Group();mk(l,new TH.CylinderGeometry(.95,.9,.07,26,1,false,.3,5.7),'#3fae6a',[0,.05,0]);if(i%2)for(let k=0;k<2;k++)for(let j=0;j<8;j++){const b=j*PI/4+k*.4;s(l,k?'#ffd6ec':'#ff8fc4',Math.cos(b)*(.3-k*.12),.22+k*.1,Math.sin(b)*(.3-k*.12),.1,.17,.2,[-.6,-b+PI/2,0,'YXZ'])}bake(l,0);l.position.set(X,0,Z);G[4].add(l);anim.push(t=>l.position.y=Math.sin(t*1.4+i)*.04)}
 const kg=new TH.Group();for(let j=0;j<4;j++){const P=[];for(let i=0;i<=24;i++){const k=i/24,a=j*PI/2+k*4.4;P.push([Math.cos(a)*(.25+k*2.9),.05-(1-k)*.02,Math.sin(a)*(.25+k*2.9)])}tu(kg,j%2?'#ffffff':'#a8ecff',P,.13,'e',50)}mk(kg,new TH.CylinderGeometry(3.1,3.1,.03,40),'#1478b8',[0,.02,0],0,0,'e');cy(kg,'#073f78',0,.05,0,.6,.6,.04,0,'e');bake(kg,0);kg.traverse(m=>m.castShadow=false);kg.position.copy(KOLK);G[4].add(kg);anim.push(t=>kg.rotation.y=-t*1.9)}
/* pijlen: bij de draaikolk omlaag, bij de bellenlift omhoog, bij de steiger naar Bootamon */
const pijl=(p,y,op,g0)=>{const g=new TH.Group();mk(g,new TH.ConeGeometry(.62,.8,24),'#ffcf33',[0,op?.55:-.55,0],0,[op?0:PI,0,0],'e');cy(g,'#ffcf33',0,op?-.1:.1,0,.24,.24,.7,0,'e');bake(g,0);g0.add(g);anim.push(t=>{g.position.set(p.x,y+Math.sin(t*4)*.3,p.z);g.rotation.y=t*2});return g};
pijl(KOLK,3.6,0,G[4]);pijl(LIFT,5.2,1,G[5]);const bpijl=pijl(V3(10.3,0,34),3.9,0,G[0]);
/* de steiger */
{const g=new TH.Group();for(let k=0;k<20;k++)rb(g,k%2?'#a9764a':'#b98455',7,.92,25.3+k*.6,3,.14,.54,.04);for(let k=0;k<5;k++)flip2(q=>{const z=25.6+k*2.75;cy(g,'#7a5233',7+q*1.45,.2,z,.13,.15,3);s(g,'#ffcf33',7+q*1.45,1.75,z,.15)});cy(g,'#7a5233',5.4,2.4,25.2,.09,.1,3.2);rb(g,'#ffffff',5.4,3.5,25.2,2.1,1.1,.12,.05);rb(g,'#5fc3f5',5.4,3.5,25.14,1.9,.9,.12,.04);mk(g,new TH.SphereGeometry(.42,20,10,0,PI*2,PI/2,PI/2),'#ff5a4d',[5.4,3.5,25.05],[1,.7,.3]);const zl=new TH.Shape([[0,0],[.42,0],[0,.45]].map(a=>new TH.Vector2(...a)));plak(zl,.03,'#ffffff',g,[5.42,3.53,25.02]);plak(zl,.03,'#ffffff',g,[5.38,3.53,25.0],[0,PI,0]);bake(g,0);G[0].add(g)}
/* Onderwatereiland: schelpenkasteel, schatkist, bellenlift, lichtstralen en het wateroppervlak boven je */
const kist={g:new TH.Group(),x:ISL[5].x+14,z:ISL[5].z-6,open:0};
{const g=new TH.Group(),T1=(x,z,h,r,c,d)=>{cy(g,c,x,h/2,z,r*.86,r,h,0,'m',26);tor(g,'#ffffff',x,h,z,r*.86,.13,PI*2,[PI/2,0,0]);const P=[];for(let i=0;i<=40;i++){const k=i/40,a=k*PI*8;P.push([x+Math.cos(a)*r*(1.02*(1-k)),h+.1+k*r*2.1,z+Math.sin(a)*r*(1.02*(1-k))])}mk(g,new TH.ConeGeometry(r*1.02,r*2.3,26),d,[x,h+r*1.12,z]);tu(g,'#fff0d8',P,.1,'g',90);s(g,'#ffe27a',x,h+r*2.4,z,.22,.22,.22,0,'e');for(let i=0;i<3;i++){const a=i*.9-.9;s(g,'#fff3a8',x+Math.sin(a)*r*.93,h*.68,z+Math.cos(a)*r*.93,.26,.36,.14,[0,a,0],'e')}};T1(0,0,7,2,'#ffb3cf','#ff6f9f');T1(-3.6,1,4.6,1.35,'#c9b3ff','#8f6bff');T1(3.6,1,5.2,1.35,'#a8ecf0','#2fb7c0');T1(-1.9,-2.6,5.6,1.1,'#ffd9a0','#ff9a3c');T1(2.1,-2.6,4.8,1.1,'#ffc0e0','#e85a9e');rb(g,'#ffe3ef',0,1.4,1.6,6.4,2.8,1.4,.2);cy(g,'#7a4a8a',0,1.1,2.34,.8,.8,.12,[PI/2,0,0]);rb(g,'#7a4a8a',0,.5,2.34,1.6,1.1,.12,.03);for(let i=0;i<7;i++){const a=(i-3)*.42;s(g,i%2?'#ffffff':'#ff9fc4',Math.sin(a)*1.25,1.3+Math.cos(a)*1.2,2.36,.2,.42,.14,[0,0,-a])}for(let i=0;i<6;i++)s(g,'#ffe3ef',-2.8+i*1.12,2.95,1.7,.36,.36,.5);bake(g,0);g.position.set(ISL[5].x-3,.7,ISL[5].z-19);G[5].add(g);
 const c=kist.g;rb(c,'#a8683a',0,.45,0,1.7,.85,1.05,.08);for(const x of[-.6,0,.6])rb(c,'#ffcf33',x,.45,.02,.14,.9,1.1,.03,0,'g');rb(c,'#6b4a22',0,.86,0,1.5,.06,.85,.02);for(let i=0;i<14;i++)s(c,i%4?'#ffd84a':['#ff5a7a','#5fd0ff','#7dea6a'][i%3],Math.sin(i*2.4)*.6,.9+i%3*.09,Math.cos(i*1.7)*.32,.14,.1,.14,0,'g');const D=sub(c,0,.86,-.52);mk(D,new TH.CylinderGeometry(.53,.53,1.7,22,1,false,0,PI),'#a8683a',[0,0,.52],0,[0,0,PI/2]);for(const x of[-.6,0,.6])mk(D,new TH.CylinderGeometry(.56,.56,.15,22,1,false,0,PI),'#ffcf33',[x,0,.52],0,[0,0,PI/2],'g');s(D,'#ffcf33',0,.06,1.08,.13,.16,.06,0,'g');bake(c);kist.d=D;c.position.set(kist.x,land(kist.x,kist.z)-.05,kist.z);c.rotation.y=-.5;G[5].add(c);
 const top=new TH.Mesh(new TH.PlaneGeometry(180,180).rotateX(PI/2),new TH.MeshStandardMaterial({color:'#7fe3ff',emissive:'#2f9fd0',emissiveIntensity:.55,roughness:.2,normalMap:nT,side:TH.DoubleSide,transparent:true,opacity:.8}));top.position.set(ISL[5].x,17,ISL[5].z);G[5].add(top);
 for(let i=0;i<8;i++){const m=new TH.Mesh(new TH.CylinderGeometry(.7,2.6,19,18,1,true),new TH.MeshBasicMaterial({color:'#e8fbff',transparent:true,opacity:.1,depthWrite:false,side:TH.DoubleSide,fog:false}));const a=i*2.4;m.position.set(ISL[5].x+Math.cos(a)*(6+i*3),9,ISL[5].z+Math.sin(a)*(6+i*3));m.rotation.z=.16;G[5].add(m);anim.push(t=>{m.material.opacity=.07+Math.sin(t*.8+i*1.7)*.045;m.rotation.x=Math.sin(t*.3+i)*.06})}
 const BL=[],bm=new TH.MeshStandardMaterial({color:'#e8fbff',transparent:true,opacity:.55,roughness:.05});for(let i=0;i<26;i++){const q=new TH.Mesh(SG,bm);G[5].add(q);BL.push(q)}anim.push(t=>BL.forEach((q,i)=>{const k=(t*.22+i/26)%1,a=i*2.4+t*1.4;q.position.set(LIFT.x+Math.cos(a)*(.4+i%4*.33),1+k*15,LIFT.z+Math.sin(a)*(.4+i%4*.33));q.scale.setScalar(.13+i%3*.1)}));const ri=new TH.Mesh(new TH.TorusGeometry(1.9,.16,10,40).rotateX(PI/2),new TH.MeshBasicMaterial({color:'#8ff0ff'}));ri.position.set(LIFT.x,land(LIFT.x,LIFT.z)+.12,LIFT.z);G[5].add(ri)}
/* bruggen met een slagboom */""")
E("if(k%5==0)flip2(q=>{const x=b.x+b.ux*t*b.L-b.uz*q*1.85,z=b.z+b.uz*t*b.L+b.ux*q*1.85;cy(g,'#7a5233',x,deck(t)-.6,z,.1,.12,3);","if(k%5==0)flip2(q=>{const x=b.x+b.ux*t*b.L-b.uz*q*1.85,z=b.z+b.uz*t*b.L+b.ux*q*1.85,o=t>.35&&t<.65,l=o?1.3:deck(t)+2.4;cy(g,'#7a5233',x,deck(t)+.9-l/2,z,.1,.12,l);")
E("SC.add(g);anim.push((t,d)=>{g.position.x+=d*.7;","SC.add(g);anim.push((t,d)=>{g.visible=!onder();g.position.x+=d*.7;")
E("const air=new TH.Points(","const onder=()=>H.position.z>300;\nconst air=new TH.Points(")
# ---- speler
E("let H,bud,mobs=[]","""/* duikhelm, lelieblad om op te staan bij stoeien op zee, en schuim achter de boot */
const helm=new TH.Mesh(new TH.SphereGeometry(.56,28,20),new TH.MeshStandardMaterial({color:'#d9f8ff',transparent:true,opacity:.3,roughness:.02,metalness:.2,depthWrite:false}));helm.position.set(0,1.72,0);{const k=new TH.Mesh(new TH.TorusGeometry(.4,.07,10,30).rotateX(PI/2),MAT.g.clone());k.material.vertexColors=false;k.material.color.set('#ffcf33');k.position.y=-.4;helm.add(k)}
const pads=[0,1].map(()=>{const l=new TH.Group();mk(l,new TH.CylinderGeometry(1.25,1.15,.12,32,1,false,.3,5.7),'#3fae6a',[0,0,0]);tor(l,'#7fe08f',0,.05,0,1.12,.05,PI*2,[PI/2,0,0]);bake(l,0);l.visible=false;SC.add(l);return l});
const spat=Array.from({length:22},()=>{const m=new TH.Mesh(SG,new TH.MeshBasicMaterial({color:'#ffffff',transparent:true}));m.visible=false;m.userData.l=0;SC.add(m);return m});let spT=0;
const spetter=(x,z,n=1,q=1)=>{for(const m of spat){if(n<=0)break;if(m.userData.l>0)continue;m.userData.l=1;m.userData.q=q;m.position.set(x+rnd(.8)-.4,.03,z+rnd(.8)-.4);n--}};
let H,bud,mobs=[]""")
E("return bud&&(c.auto?c:","return bud&&c&&(c.auto?c:")
E("const x=o.x+Math.cos(a)*q,z=o.z+Math.sin(a)*q;if(land(x,z)>.6&&","const x=o.x+Math.cos(a)*q,z=o.z+Math.sin(a)*q;if(land(x,z)>.6&&land(x,z)<2.2&&(i<5||hyp(x-LIFT.x,z-LIFT.z)>5)&&") if "const x=o.x+Math.cos(a)*q,z=o.z+Math.sin(a)*q;if(land(x,z)>.6&&" in h else E("z=o.z+Math.sin(a)*q;if(land(x,z)>.6&&","z=o.z+Math.sin(a)*q;if(land(x,z)>.6&&land(x,z)<2.2&&(i<5||hyp(x-LIFT.x,z-LIFT.z)>5)&&")
E("function mob(i,w,x,z,o={})","""/* plekjes in zee: groep 0-4 rond een eiland, groep 5 in de lagune */
const diepG=(x,z)=>land(x,z)<-1&&!bridge(x,z)&&!onSt(x,z)&&hyp(x-KOLK.x,z-KOLK.z)>4.4;
const spotZee=k=>{const o=ISL[k<5?k:4];for(let t=0;t<200;t++){const a=rnd(6.28),q=k<5?o.r*1.02+rnd(13):5+rnd(8),x=o.x+Math.cos(a)*q,z=o.z+Math.sin(a)*q;if(diepG(x,z)&&mobs.every(m=>hyp(m.x-x,m.z-z)>5)&&hyp(H.position.x-x,H.position.z-z)>11)return[x,z]}return null};
function wildZee(k){const q=C.map((_,i)=>i).filter(i=>C[i].zee&&(!C[i].kade||has(i))),nw=q.filter(i=>!has(i)&&C[i].zee==2&&!mobs.some(m=>m.i==i&&m.zk==k)),n=(nw.length&&rnd(1)<.6?nw:q).flatMap(i=>Array(mobs.some(m=>m.i==i&&m.zk==k)?1:has(i)?2:5).fill(i)),p=spotZee(k);if(p)mob(pick(n),9,...p,{zee:1,zk:k});return p}
const mY=m=>m.zee?-(C[m.i].diep??.3):gy(m.x,m.z)+(m.zw?.8+Math.sin(T*1.3+m.ph)*.35:0);
function mob(i,w,x,z,o={})""")
E("const m={i,w,x,z,hx:x,hz:z,tx:x,tz:z,wait:rnd(3),g,ph:rnd(6),k:g.scale.x,...o};g.position.set(x,gy(x,z),z);","const m={i,w,x,z,hx:x,hz:z,tx:x,tz:z,wait:rnd(3),g,ph:rnd(6),k:g.scale.x,zw:w==5&&!o.boss,...o};g.position.set(x,mY(m),z);")
E("m.g.rotation.y=.75}})}","m.g.rotation.y=.75}});if(!has(BI)&&!mobs.some(m=>m.i==BI))mob(BI,0,10.3,34,{pal:2,zee:1}).g.rotation.y=-1.2;bpijl.visible=!has(BI)}")
E("const bossAt=w=>{","const bossAt=w=>{if(w==4)return[ISL[4].x+KZ*22,ISL[4].z-KX*22];if(w==5)return[ISL[5].x+4,ISL[5].z-9];")
E("function fill(){friends();","function fill(){friends();for(let k=0;k<6;k++)while(mobs.filter(m=>m.zk==k).length<(k==5?4:k==4?3:2)&&wildZee(k));")
# ---- lus
E("m=d>.25;if(m){","m=d>.25;if(m){") 
E("else if(bud)pose(bud,T,false);\n","else if(bud)pose(bud,T,false);\n water(dt,mv);\n")
E("const nx=m.x+dx/d*dt*1.7,nz=m.z+dz/d*dt*1.7;if(land(nx,nz)>.5&&obs.every(","const nx=m.x+dx/d*dt*1.7,nz=m.z+dz/d*dt*1.7;if((m.zee?diepG(nx,nz):land(nx,nz)>.5&&land(nx,nz)<2.4)&&obs.every(")
E("m.g.position.set(m.x,gy(m.x,m.z),m.z)}pose(","m.g.position.set(m.x,mY(m),m.z)}pose(")
E("['#fff7c2','#ffffff','#ff9a3e','#ffffff'][cw]","['#fff7c2','#ffffff','#ff9a3e','#ffffff','#d9fbff','#e8fdff'][cw]")
E("[.06,.05,.12,.16][cw]","[.06,.05,.12,.16,.07,.13][cw]")
E("[-.15,-.1,1.3,-2][cw]","[-.15,-.1,1.3,-2,-.12,1.5][cw]")
E("function step(nx,nz){","""/* alles wat met water te maken heeft, elke tel */
const zonK=new TH.Color(),hemK=new TH.Color();
function water(dt,mv){const o=onder(),q=H.position,k=Math.min(1,dt*3);sea.visible=!o;if(helm.parent!=H.body)H.body.add(helm);helm.visible=o;
 SC.fog.near+=((o?9:45)-SC.fog.near)*k;SC.fog.far+=((o?60:150)-SC.fog.far)*k;sun.intensity+=((o?.6:.95)-sun.intensity)*k;hem.intensity+=((o?.8:.62)-hem.intensity)*k;sun.color.lerp(zonK.set(o?'#bfeaff':'#fff0d2'),k);hem.color.lerp(hemK.set(o?'#a8e4ff':'#dff1ff'),k);
 if(zee&&mv&&scr=='world'&&(spT-=dt)<0){spT=.05;const a=H.rotation.y;for(const e of[-1,1])spetter(q.x-Math.sin(a)*1.3+Math.cos(a)*e*.8,q.z-Math.cos(a)*1.3-Math.sin(a)*e*.8,1)}
 for(const m of spat){const u=m.userData;if(u.l>0){u.l-=dt*1.1;m.visible=u.l>0;const w=(1.25-u.l)*.75*u.q;m.scale.set(w,.05,w);m.material.opacity=Math.max(0,u.l)*.7}}
 const e=scr=='enc'&&E.H;[e&&nat(E.H.x,E.H.z)&&E.H,e&&nat(E.B.x,E.B.z)&&!C[S.bud].drijf&&E.B].forEach((p,i)=>{pads[i].visible=!!p&&!o;if(p)pads[i].position.set(p.x,-.02,p.z)});
 if(kist.d)kist.d.rotation.x+=((kist.open?-1.7:0)-kist.d.rotation.x)*Math.min(1,dt*4);
 if(scr!='world'||dk)return;
 if(o){if(!kist.open&&hyp(q.x-kist.x,q.z-kist.z)<3){kist.open=1;S.ap+=5;save();FX.win();rumble(300);burst(...proj(kist.g),['star','gem','heart'],22);say('Een schat! Vijf appels voor jou!',1)}if(T>dkT&&hyp(q.x-LIFT.x,q.z-LIFT.z)<1.7)duik(0)}
 else if(zee){const d=hyp(q.x-KOLK.x,q.z-KOLK.z);if(T>dkT&&d<2.4)duik(1);else if(d<11&&T>hintT+15){hintT=T;say('Vaar in de draaikolk om te duiken!',1)}}
 if(vorig>=0&&!zee&&!o&&land(q.x,q.z)>.6&&T-inT>1.5){S.bud=vorig;vorig=-1;save();setBud();burst(...proj(bud),'puff',8);say(nm(S.bud)+' loopt weer mee!',1)}}
/* in de boot stappen, ook als er een ander vriendje mee is */
function instap(x,z){vorig=S.bud;S.bud=BI;save();setBud();H.position.x=x;H.position.z=z;zee=1;inT=T;trail=[];spetter(x,z,12,1.5);FX.jump();[392,392].forEach((f,i)=>tone(f/2,.15+i*.28,.22,.16,'square'));rumble(200,.5);say('Toet toet! Stap maar in, '+nm(BI)+' vaart!',1)}
async function duik(neer){if(dk)return;dk=1;aim=null;$('duik').classList.add('on');say(neer?'Daar gaan we! Diep onder water!':'Omhoog! Naar boven!',1);rumble(700,.6);for(let i=0;i<9;i++)tone(neer?700-i*55:260+i*70,i*.09,.16,.12,'sine',neer?300:900);
 await wait(800);if(scr=='world'){if(neer){if(vorig>=0){S.bud=vorig;vorig=-1}zee=0;kist.open=0;H.position.set(LIFT.x,0,LIFT.z-3.5);H.position.y=gy(H.position.x,H.position.z)+3;yaw=PI}else{if(S.bud!=BI){vorig=S.bud;S.bud=BI}zee=1;inT=T;H.position.set(KOLK.x+KX*6,-.3,KOLK.z+KZ*6);yaw=Math.atan2(KX,KZ)}H.rotation.y=yaw;save();setBud();trail=[];cp.set(0,0,0);jv=jy=0;calm=2;dkT=T+2.5;hintT=T;await wait(350)}
 $('duik').classList.remove('on');dk=0}
function step(nx,nz){""")
E("if(free(nx,nz)){q.x=nx;q.z=nz;return true}if(free(nx,q.z)){q.x=nx;return true}if(free(q.x,nz)){q.z=nz;return true}return false}","if(mag(nx,nz)){q.x=nx;q.z=nz;return true}if(mag(nx,q.z)){q.x=nx;return true}if(mag(q.x,nz)){q.z=nz;return true}return false}")
E("function walk(p,dt){const q=H.position;","function walk(p,dt){if(dk)return false;const q=H.position;")
E("step(q.x+wx*vl*dt,q.z+wz*vl*dt);","""step(q.x+wx*vl*dt,q.z+wz*vl*dt);
  if(boot()){const w=nat(q.x,q.z)||(zee&&land(q.x,q.z)<.16);if(w&&!zee){spetter(q.x,q.z,10,1.4);tone(300,0,.3,.1,'sine',120);inT=T}zee=w?1:0}
  else{const tx=q.x+wx*1.5,tz=q.z+wz*1.5;if(!onder()&&nat(tx,tz)&&!bridge(q.x,q.z)){ins+=dt;if(ins>.45){ins=0;if(has(BI))instap(q.x+wx*1.7,q.z+wz*1.7);else if(T>hintT+9){hintT=T;say('Je hebt een bootje nodig! Bootamon wacht bij de steiger.',1)}}}else ins=0}
  """)
E("if(jv||jy){jv-=22*dt;","if(jv||jy){jv-=(onder()?7:22)*dt;")
E("q.y+=(gy(q.x,q.z)+jy-q.y)","q.y+=(hg(q.x,q.z)+jy-q.y)")
E("const jump=()=>{if(!jy){jv=8.4;","const jump=()=>{if(!jy){jv=onder()?6.2:8.4;if(zee)spetter(H.position.x,H.position.z,8,1.3);")
E("ty=Math.max(ty,gy(tx,tz)+.8);","ty=Math.max(ty,(zee?Math.max(0,land(tx,tz)):gy(tx,tz))+.8);if(onder())ty=Math.min(ty,15);")
E("cam.position.copy(cp);cam.lookAt(cl);","cam.position.copy(cp);if(schok>0){schok=Math.max(0,schok-dt*1.6);cam.position.x+=(rnd(1)-.5)*schok;cam.position.y+=(rnd(1)-.5)*schok}cam.lookAt(cl);")
E("H.rotation.y=PI;yaw=PI;pit=.34;trail=[];setBud();","H.rotation.y=PI;yaw=PI;pit=.34;trail=[];zee=0;dk=0;if(vorig>=0){S.bud=vorig;vorig=-1}setBud();")
E("say('Zoek de beestjes!',1)}};","say(has(BI)?'Zoek de beestjes! Of ga varen!':'Kijk, bij de steiger wacht Bootamon!',1)}};")
E("'Banana','Wolkamon','Beramon'].map(ix)","'Banana','Wolkamon','Bootamon'].map(ix)")
E("mobs.filter(m=>m.i==i&&m.pal).forEach(drop);play();","mobs.filter(m=>m.i==i&&m.pal).forEach(drop);play();")
# ---- stoeien
E("let v=0;if(![3.6,6.4].every(d=>land(m.x-x*d*z,m.z-y*d*z)>.2))v=-40;","let v=0;if(m.zee?[3.6,6.4].some(d=>bridge(m.x-x*d*z,m.z-y*d*z)||land(m.x-x*d*z,m.z-y*d*z)>1.9):![3.6,6.4].every(d=>land(m.x-x*d*z,m.z-y*d*z)>.2))v=-40;else if(land(cx,cz)>2.6)v=-20;")
E("en:m.boss?8:4,mx:m.boss?8:4,hp:5,sp:0,","en:m.boss?10:5,mx:m.boss?10:5,hp:5,sp:0,tr:0,sl:zetten(S.bud),h0:q.clone(),")
E("W:V3(m.x,gy(m.x,m.z),m.z)","W:V3(m.x,m.zee?mY(m):gy(m.x,m.z)+(m.zw?.45:0),m.z)")
E("me.B=at(3.6);","me.B=at(3.6);if(C[S.bud].drijf&&nat(me.B.x,me.B.z))me.B.y=-(C[S.bud].diep||.3);")
E("m.pal&&mobs.some(o=>o!=m&&o.pal)?","m.pal==1&&mobs.some(o=>o!=m&&o.pal==1)?")
E("huis.visible=stralen.visible=raam.visible=bubble.visible=ball.visible=false;\n","huis.visible=stralen.visible=raam.visible=bubble.visible=ball.visible=schildB.visible=false;\n")
i0=h.index("/* beestje met twee speciale aanvallen: beurt b kiest welke */");i1=h.index("const lunge=")
h=h[:i0]+"""/* speciale aanval: om en om de eigen aanval en een tweede. Banana heeft er zelf twee, de rest krijgt er een bij na het evolueren */
const T2={plant:[['Bloemenregen','petal'],['Blaadjesstorm','leaf']],vuur:[['Vuurwerkshow','vuurwerk'],['Vuurregen','flame']],water:[['Megagolf','drop'],['Visjesregen','vis']],lekkers:[['Koekjesregen','bakker'],['Toetjesregen','toetje']],muziek:[['Liedjesregen','note'],['Fluitconcert','fluit']],springen:[['Stuiterbalregen','stuiter'],['Sterrenregen','star']],dieren:[['Bladerstorm','vos'],['Sterrenregen','star']],hout:[['Blaadjesstorm','leaf']],boom:[['Blaadjesstorm','leaf']],tekenen:[['Stiftenregen','stift'],['Potloodregen','potlood']],kerst:[['Cadeautjesregen','cadeau'],['Sneeuwstorm','flake']],bloemen:[['Blaadjesstorm','leaf']],sneeuw:[['Cadeautjesregen','cadeau']],lucht:[['Regenbui','drop']],gereedschap:[['Schroevenregen','schroef'],['Hamerregen','tool']],stroom:[['Vuurwerkshow','vuurwerk']],race:[['Vuurwerkshow','vuurwerk']]};
const tweede=c=>{const[m,p]=(T2[c.s]||[['Sterrenregen','star']]).find(a=>a[1]!=c.p)||['Sterrenregen','star'];return{...c,m,p,mix:0,na:0,spring:0,h:c.h??1.2}};
const beurt=(c,b,st)=>!b?c:c.twee?{...c,...c.twee}:st?tweede(c):c;
/* gewone aanvallen: plaatje, naam, wanneer hij raak is */
const AV=[['push','Duw',390],['bump','Koprol',500],['tol','Tolaanval',480],['stamp','Superstamp',640],['zig','Zigzag',600],['kop','Kopstoot',560],['buik','Buikschuiver',480]];
/* slimme trucjes */
const TR=[['kietel','Kietelen'],['schild','Schild'],['dans','Dansje'],['heart','Knuffel'],['boe','Boe!']];
let lt=-1;
/* elk beestje heeft een vaste eigen aanval; de tweede en het trucje wisselen per keer */
const zetten=i=>{const a=i%AV.length;let b,t;do b=Math.floor(rnd(AV.length));while(b==a);do t=Math.floor(rnd(TR.length));while(t==lt);lt=t;return[a,b,t]};
function acts(){const c=beurt(C[S.bud],E.tw,stg(S.bud)),[a,b,t]=E.sl,q=[AV[a],AV[b],TR[t],[c.p,c.m]];$('acts').innerHTML=q.map(([p,n],j)=>`<button class="btn ${['','','slim','kracht'][j]}" id="act${j}" ${j==2&&E.tr||j==3&&E.sp?'disabled':''}>${sh(p)}<span${n.length>10?` style="font-size:${n.length>15?.68:.82}em"`:''}>${n}</span></button>`).join('');[0,1,2,3].forEach(j=>$('act'+j).onclick=()=>attack(j));const l=$('act'+(E.last||0));(l.disabled?$('act0'):l).focus()}
"""+h[i1:]
E("const sprong=(g,a,b)=>","""const ring=new TH.Mesh(new TH.RingGeometry(.82,1,48).rotateX(-PI/2),new TH.MeshBasicMaterial({color:'#ffffff',transparent:true,side:TH.DoubleSide,depthWrite:false}));ring.visible=false;SC.add(ring);
const golf=(p,q=1)=>tw(.55,k=>{ring.visible=k<1;ring.position.set(p.x,p.y+.12,p.z);ring.scale.setScalar(.4+k*4.6*q);ring.material.opacity=.85*(1-k)});
const schildB=bubble.clone();schildB.material=bubble.material.clone();schildB.material.color.set('#8fd8ff');schildB.material.opacity=.4;SC.add(schildB);
/* een gewone aanval uitvoeren: beestje g gaat van a naar b */
const doe=(n,g,a,b)=>{const B=g.body,klaar=()=>{B.rotation.set(0,0,0);g.position.copy(a)},px=-(b.z-a.z),pz=b.x-a.x,L=hyp(px,pz)||1;
 if(n<2)return lunge(g,a,b,n,n?.95:.75);
 if(n==2)return tw(1,k=>{const q=k<.5?smooth(0,.48,k):1-smooth(.6,1,k);g.position.lerpVectors(a,b,q*.74);B.rotation.y=k*PI*10;B.rotation.z=Math.sin(k*PI)*.3;if(k==1)klaar()});
 if(n==3){let r=0;return tw(1.25,k=>{const v=k<.48?k/.48:k<.56?1:1-(k-.56)/.44,y=k<.4?Math.sin(k/.4*PI/2)*4:k<.48?4*(1-((k-.4)/.08)**2):k<.62?0:Math.sin((k-.62)/.38*PI)*1.3;g.position.lerpVectors(a,b,Math.max(0,Math.min(1,v))*.7);g.position.y+=y;if(k>.48&&!r){r=1;schok=.7;golf(g.position);rumble(200,1);tone(90,0,.35,.35,'sine',40)}if(k==1)klaar()})}
 if(n==4)return tw(1.15,k=>{const q=k<.55?k/.55:1-(k-.55)/.45,w=Math.sin(Math.min(1,k/.55)*PI*3)*(k<.55?1.5:0);g.position.lerpVectors(a,b,q*.74);g.position.x+=px/L*w;g.position.z+=pz/L*w;B.rotation.z=-w*.25;B.rotation.x=.25*q;if(k==1)klaar()});
 if(n==5)return tw(1,k=>{const q=k<.35?-.22*Math.sin(k/.35*PI/2):k<.52?-.22+.98*((k-.35)/.17):.76*(1-(k-.52)/.48);g.position.lerpVectors(a,b,Math.max(0,q));if(q<0){g.position.x+=(a.x-b.x)*-q;g.position.z+=(a.z-b.z)*-q}B.rotation.x=q<0?q*1.2:q*.75;if(k==1)klaar()});
 return tw(1,k=>{const q=k<.5?smooth(0,.5,k):1-smooth(.62,1,k);g.position.lerpVectors(a,b,q*.76);B.rotation.x=Math.min(1,q*2)*1.35;g.position.y+=Math.min(1,q*2)*.35;if(k==1)klaar()})};
const sprong=(g,a,b)=>""")
i0=h.index("async function attack(j){");i1=h.index("async function counter(me){")
h=h[:i0]+"""async function attack(j){if(!live(E,'fight')||E.busy)return;const me=E,c=beurt(C[S.bud],E.tw,stg(S.bud));if(j==3)E.tw=!E.tw;E.busy=1;E.last=j;E.sp=j==3?2:Math.max(0,E.sp-1);E.tr=j==2?2:Math.max(0,E.tr-1);[...$('acts').children].forEach(b=>b.disabled=true);FX.jump();
 if(j==2)return truc(me,me.sl[2]);const v=AV[me.sl[j]]||[];
 if(j==3)bud.userData.wissel=performance.now()+1400;if(j<2)doe(me.sl[j],bud,me.B,me.W);else{say((c.roep||(c.lach?'Hihihi! ':''))+nm(S.bud)+' doet '+c.m+'!',1);if(!c.spring)tw(.7,k=>bud.body.position.y+=Math.sin(k*PI)*.5);if(c.spring)sprong(bud,me.B,me.W);else if(bud.o)straal(bud,c,me.W.clone().add(V3(0,1,0)),1+stg(S.bud)*.25);else burst(...proj(bud),c.p,[20,30,40][stg(S.bud)],...proj(me.W))}
 await wait(j==3?950:v[2]);if(!live(me))return;const raak=j<2&&!me.x2&&Math.random()<.22,n=((j==3?c.sterk?3:2:1)+(raak?1:0)+(sup(S.bud)?1:0))*(me.x2?2:1);
 if(me.x2||raak){say(me.x2?'Dubbel zo sterk! Boem!':'Superraak!',1);schok=.5;burst(...proj(me.W),'star',14)}me.x2=0;
 me.en=Math.max(0,me.en-n);bar('wen',me.en,me.mx);tone(150,0,.2,.3,'square',60);rumble(220,.8);if(j<2||bud.o)burst(...proj(me.W),j>2?c.mix||c.p:v[0],9);shake(me.m.g,me.W);if(j==3&&c.na)say(C[me.i].n+' '+c.na,1);
 await wait(850);if(!live(me))return;me.en?counter(me):me.m.boss?victory(me):tired(me)}
/* trucjes: 0 kietelen, 1 schild, 2 dansje, 3 knuffel, 4 boe */
async function truc(me,t){const a=nm(S.bud),b=C[me.i].n,g=me.m.g;
 if(t==0){say(a+' kietelt '+b+'! Hihihi!',1);lunge(bud,me.B,me.W,0,1.7);await wait(600);if(!live(me))return;for(let i=0;i<3;i++)setTimeout(()=>live(me)&&FX.ha(),i*330);burst(...proj(me.W),['kietel','lol'],14);tw(1.1,k=>{g.body.rotation.z=Math.sin(k*42)*.3*(1-k);g.body.rotation.y=k==1?0:Math.sin(k*20)*.4})}
 if(t==1){say(a+' maakt een schild!',1);me.sch=1;const r=C[S.bud].t[1]*.62*bud.k*.8+.55;schildB.visible=true;tw(.5,k=>{schildB.position.set(me.B.x,me.B.y+r*.72,me.B.z);schildB.scale.setScalar(r*Math.min(1,k*1.15+.01))});[523,659,880].forEach((f,i)=>tone(f,i*.09,.3,.12,'sine'));await wait(500)}
 if(t==2){say(a+' doet een dansje! De volgende aanval is dubbel zo sterk!',1);me.x2=1;[523,659,784,659,880,784].forEach((f,i)=>tone(f,i*.14,.13,.13));burst(...proj(bud),['note','star'],14);tw(1.3,k=>{bud.position.y=me.B.y+Math.abs(Math.sin(k*PI*4))*.6;bud.body.rotation.y=k==1?0:Math.sin(k*PI*4)*.9;bud.body.rotation.z=k==1?0:Math.sin(k*PI*8)*.25});await wait(500)}
 if(t==3){say('Dikke knuffel! '+a+' krijgt nieuwe kracht!',1);lunge(bud,me.B,me.W,0,1.5);await wait(560);if(!live(me))return;me.hp=Math.min(5,me.hp+2);bar('ben',me.hp,5);FX.apple();burst(...proj(me.W),'heart',18)}
 if(t==4){say('BOE! '+b+' schrikt!',1);tw(1.1,k=>{const q=Math.sin(Math.min(1,k*2.2)*PI*.5)*(k<.75?1:(1-k)*4);bud.body.scale.multiplyScalar(1+q*.55);bud.body.position.y+=q*.2});await wait(260);if(!live(me))return;tone(110,0,.5,.3,'sawtooth',60);schok=.6;rumble(260,1);burst(...proj(me.W),['boe','bump'],8);const d=me.W.clone().sub(me.B).setY(0).normalize();tw(1.1,k=>{const q=Math.sin(k*PI);g.position.set(me.W.x+d.x*q*1.6,me.W.y+Math.abs(Math.sin(k*PI*2))*1.1,me.W.z+d.z*q*1.6)})}
 const af=t==0||t==4;if(af){me.en=Math.max(0,me.en-1);bar('wen',me.en,me.mx)}await wait(1350);if(!live(me))return;if(!me.en)return me.m.boss?victory(me):tired(me);
 if(af||t==3){say(t==0?b+' moet zo lachen, die slaat een beurt over!':t==4?b+' durft even niets te doen!':b+' vindt het zo lief, die doet even niets!',1);await wait(1300);if(!live(me))return;me.busy=0;return acts()}counter(me)}
"""+h[i1:]
E("async function counter(me){const c=beurt(C[me.i],Math.random()<.5),g=me.m.g;let safe=0;","async function counter(me){const c=beurt(C[me.i],Math.random()<.5),g=me.m.g,sch=me.sch,los=!c.f&&Math.random()<.5,vz=Math.floor(rnd(AV.length));let safe=0;me.sch=0;")
E(" if(c.f){me.ph='win';"," if(c.f&&!sch){me.ph='win';")
E(" g.userData.wissel=performance.now()+1400;if(g.o)straal("," if(los){say(c.n+' doet '+AV[vz][1]+'!',1);doe(vz,g,me.W,me.B).then(()=>g.scale.setScalar(me.m.k));tone(400,.1,.35,.12,'sawtooth',120);await wait(AV[vz][2]+40);if(!live(me))return}else{\n g.userData.wissel=performance.now()+1400;if(g.o)straal(")
E("tone(400,.1,.35,.12,'sawtooth',120);await wait(850);if(!live(me))return;\n if(safe){","tone(400,.1,.35,.12,'sawtooth',120);await wait(850);if(!live(me))return}\n if(sch){say('Boing! Het schild houdt alles tegen!',1);FX.pop();rumble(150,.4);burst(...proj(me.B),['schild','star'],9);const r=schildB.scale.x;tw(.45,k=>{schildB.scale.setScalar(r*(1+Math.sin(k*PI*3)*.14*(1-k)+(k>.8?(k-.8)*2:0)));schildB.visible=k<1});await wait(1200);if(!live(me))return}\n else if(safe){")
E("function leave(){const m=E.m;huis.visible=","function leave(){const m=E.m,h0=E.h0;schildB.visible=ring.visible=false;schok=0;huis.visible=")
E("gates.forEach((g,i)=>g.visible=!S.boss[i]);E={};","gates.forEach((g,i)=>g.visible=!S.boss[i]);{const q=H.position,n=nat(q.x,q.z);if(!boot()&&n)q.copy(h0);else if(!onder()&&boot())zee=n?1:0;if(!zee&&!free(q.x,q.z)&&h0)q.copy(h0)}if(m.i==BI&&E.won&&m.pal){bpijl.visible=false;setTimeout(()=>scr=='world'&&say('Loop het water in, dan vaart Bootamon je overal heen!',1),900)}E={};")
E("evolutie(i,was);if(E!=me)return;show('enc')}","evolutie(i,was);if(E!=me)return;show('enc')}")
E("say('Die woont op '+W[C[i].w].n+'.',1)","say('Die woont '+woont(i)+'.',1)")
E("Zoek op: ${W[C[i].w].n}","Zoek ${woont(i)}")
E("$('tk').onclick=()=>{S.bud=i;save();","$('tk').onclick=()=>{if(zee&&!C[i].boot){vorig=i;FX.ok();return say(nm(i)+' wacht op je aan land!',1)}vorig=-1;S.bud=i;save();")
# ---- projectielen
E("MINI={banaan:[","MINI={shell:['#ff9fc4','#ffe3b0','#c9a0ff','#8fe8e0'].map(c=>mini(g=>{for(let i=0;i<7;i++){const a=(i-3)*.36;s(g,i%2?'#ffffff':c,Math.sin(a)*.13,Math.cos(a)*.13,0,.05,.15,.06,[0,0,-a])}s(g,c,0,-.05,0,.09,.06,.06)})),boot:[...['#ff5a4d','#3f8fe0','#ffcf33'].map(c=>mini(g=>{mk(g,new TH.SphereGeometry(1,20,8,0,PI*2,PI/2,PI/2),c,[0,0,0],[.16,.15,.28]);cy(g,'#fff6ea',0,.02,0,.15,.15,.03);cy(g,'#8a5128',0,.2,0,.015,.015,.4);const e=new TH.ConeGeometry(.17,.3,4);mk(g,e,'#ffffff',[0,.24,.02],[.2,1,1])},1)),mini(g=>{tor(g,'#ffffff',0,0,0,.17,.07);for(let k=0;k<4;k++)tor(g,'#ff5a4d',0,0,0,.17,.075,.5,[0,0,k*PI/2])})],banaan:[")
E("wol:['#ff6fae'","schuim:['#ffffff','#e3f7ff','#ffe3f2'],inkt:['#3b2a7a','#5b45b8','#2a1f5c'],wol:['#ff6fae'")
E("if(c.p=='schil')[0,1,2]","if(c.p=='boot')[0,.3].forEach(q=>tone(196,q,.24,.16,'square'));if(c.p=='schuim'||c.p=='inkt')for(let i=0;i<8;i++)tone(c.p=='inkt'?200+rnd(120):500+rnd(700),i*.1,.12,.09,'sine',c.p=='inkt'?90:1500);if(c.p=='schil')[0,1,2]")
E("c.p=='schroef'||c.p=='vis')m.lookAt(to)","c.p=='schroef'||c.p=='vis'||c.p=='boot')m.lookAt(to)")
open(O+'index.html','w').write(h)
