# Hekkenmon en het grote huis met het hek; Krokodillenmon woont daar ook
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p60.py').read())
def B(a,c,n=1):
    global b
    assert b.count(a)==n,(b.count(a),a);b=b.replace(a,c)
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a);h=h.replace(a,c)
B("{n:'Krokodillenmon',jona:1,w:0,w2:4,","{n:'Krokodillenmon',jona:1,hek:[-2.3,3.3],w:0,")
i=b.index("\n];",b.index("{n:'Krokodillenmon'"))
b=b[:i]+(""if b[:i].rstrip().endswith(",") else ",")+"""
/* een levend tuinhek met klimbloemen en een vogelhuisje */
{n:'Hekkenmon',jona:1,hek:[2.5,4.5],w:0,roep:'Klepperdeklep! ',m:'Hekkenaanval',p:'hek',na:'zit achter het hek!',o:[[0,1.5,.5],[-.9,1.2,.5],[.9,1.2,.5]],h:1.1,t:[0,2.32,0],b(g){const W='#fffaf0',S='#e6d3b0',K=['#ff8fb5','#ffd34d','#8fdcff'],u=g.userData;u.wissel=0;const J=sub(g),L=[];
 const lat=(o,w,h,c)=>{const V=new TH.Shape();V.moveTo(-w,0);V.lineTo(w,0);V.lineTo(w,h);V.quadraticCurveTo(w*.9,h+.12,0,h+.3);V.quadraticCurveTo(-w*.9,h+.12,-w,h);V.lineTo(-w,0);plak(V,.13,c,o,[0,0,-.065],0,'m',.035)};
 for(let i=-2;i<3;i++){const o=sub(J,i*.4,.34,i?0:.05);lat(o,i?.155:.17,1.2-Math.abs(i)*.1,i%2?'#9fdcff':W);if(Math.abs(i)==2)s(o,'#b98a55',0,.95,.1,.035,.035,.03);L.push([o,i])}
 rb(J,S,0,.62,-.02,2.05,.17,.12,.04);rb(J,S,0,1.34,-.05,2.05,.17,.12,.04);
 /* gezicht op een houten bordje */
 rb(J,'#ffd9a0',0,1.02,.14,1.12,.82,.14,.12);ey(J,1.12,.24,.26,.155);mouth(J,0,.84,.31,.13);blush(J,.88,.43,.22);
 flip2(q=>{tu(J,'#4fae3f',[[q*.98,.3,.1],[q*.82,.7,.16],[q*1.0,1.05,.12],[q*.8,1.45,.14]],.035);for(const[x,y,c]of[[.86,.62,0],[1.0,1.02,1],[.8,1.44,2]]){for(let i=0;i<5;i++)s(J,K[(c+(q>0))%3],q*x+Math.cos(i*1.257)*.09,y+Math.sin(i*1.257)*.09,.2,.065,.065,.04);s(J,'#fff6c9',q*x,y,.23,.05)}for(const[x,y]of[[1.02,.5],[.74,.9],[.98,1.28]])s(J,'#6cc048',q*x,y,.17,.1,.05,.03,[0,0,q*.7])});
 /* vogelhuisje met een vogeltje */
 const H=sub(J,0,1.78,.02);rb(H,'#4fb0e8',0,.17,0,.42,.36,.34,.04);flip2(q=>rb(H,'#ff6f61',q*.15,.42,0,.42,.07,.46,.03,[0,0,-q*.72]));cy(H,INK,0,.18,.17,.1,.1,.02,[PI/2,0,0]);const v0=sub(H,0,.18,.16);s(v0,'#ffd34d',0,0,0,.085);stek(v0,'#ff8a2e',0,-.01,.09,.03,.09,[PI/2,0,0]);flip2(q=>s(v0,INK,q*.035,.03,.07,.016));
 flip2(q=>{cy(g,'#b98a55',q*.42,.2,0,.09,.09,.36);s(g,'#8a5a30',q*.44,.09,.1,.19,.11,.26)});const A=[];flip2(q=>A.push([arm(J,q,1.0,.98,.06,S,W),q]));
 let v=0;u.an=t=>{const f=performance.now()<u.wissel;v+=((f?1:0)-v)*.15;L.forEach(([o,i])=>{o.rotation.z=Math.sin(t*2.6+i)*.03+v*Math.sin(t*20+i*1.6)*.11;o.position.y=.34+v*Math.abs(Math.sin(t*14+i))*.13});J.rotation.z=Math.sin(t*2.2)*.045;v0.position.z=.16+Math.max(0,Math.sin(t*1.7))*.09;A.forEach(([a,q])=>a.rotation.z=q*(Math.sin(t*2.9+q)*.15+v*Math.abs(Math.sin(t*11))*.8))}}},"""+b[i:]
B("Krokodillenmon:{n:'Krokodrakamon'","""Hekkenmon:{n:'Poortamon',c:{'#fffaf0':'#ffd23f','#9fdcff':'#ffe89a','#ffd9a0':'#fff3dc','#e6d3b0':'#8b5cf6','#4fb0e8':'#ff7fb5','#ff6f61':'#7a4fd0'},t:[0,3.12,-.2],b(g){const P='#a58bff',D='#7a4fd0';
 /* twee kasteeltorens naast het hek, met een regenboogpoort en vlaggetjes */
 const F=[];flip2(q=>{const o=sub(g,q*1.34,0,-.12);cy(o,P,0,.95,0,.27,.31,1.9);for(let i=0;i<7;i++){const a=i*PI*2/7;rb(o,P,Math.cos(a)*.27,2.0,Math.sin(a)*.27,.15,.2,.15,.03)}cy(o,'#c9b8ff',0,1.88,0,.34,.34,.1);mk(o,new TH.ConeGeometry(.3,.62,20),D,[0,2.38,0],0,0,'g');s(o,'#fff3a8',0,1.3,.27,.09,.15,.05,0,'e');cy(o,'#ffcf33',0,2.8,0,.018,.018,.34);const f=sub(o,0,2.88,0),S=new TH.Shape();S.moveTo(0,.1);S.lineTo(.32,0);S.lineTo(0,-.1);plak(S,.02,'#ff5a7a',f,[0,0,0],0,'m',.01);F.push(f)});['#ff4d5e','#ffb02e','#4fd06a','#3fa9f5'].forEach((c,i)=>tor(g,c,0,1.72,-.2,1.3-i*.09,.05,PI,0,'g'));cy(g,'#ffcf33',0,.45,.2,.12,.12,.06,[PI/2,0,0],'g');s(g,INK,0,.45,.235,.035,.05,.02);meer(g,t=>F.forEach((f,i)=>f.rotation.y=Math.sin(t*3+i)*.4))}},
Krokodillenmon:{n:'Krokodrakamon'""")
B("SOORT.water[1]+=' Krokodillenmon';","SOORT.water[1]+=' Krokodillenmon';SOORT.hek=['hek','Hekkenmon'];")
E("const SH={","const SH={hek:P('M30 70l14-20 14 20v112h-28zM86 58l14-20 14 20v124h-28zM142 70l14-20 14 20v112h-28z','#fffaf0',9)+P('M18 90h164v18h-164zM18 144h164v18h-164z','#e0b878',8),")
E("krok:[mini(g=>{","hek:[mini(g=>{s(g,'#fffaf0',0,0,0,.075,.3,.04);mk(g,new TH.ConeGeometry(.09,.16,4),'#fffaf0',[0,.33,0],[1,1,.5]);rb(g,'#ff8fb5',0,-.05,.03,.17,.07,.03,.01)}),mini(g=>{for(let i=-1;i<2;i++){rb(g,i?'#fff0c9':'#fffaf0',i*.17,0,0,.12,.46,.05,.02);mk(g,new TH.ConeGeometry(.08,.12,4),i?'#fff0c9':'#fffaf0',[i*.17,.28,0],[1,1,.5])}rb(g,'#e0b878',0,-.1,.03,.54,.07,.04,.015);rb(g,'#e0b878',0,.12,.03,.54,.07,.04,.015)})],krok:[mini(g=>{")
# niet in het wild, altijd thuis bij het hek
E("ids(w).filter(i=>!C[i].maat||has(i))","ids(w).filter(i=>(!C[i].maat||has(i))&&!C[i].hek)")
E("function friends(){","""/* wie bij het hek woont is altijd thuis; hij komt pas weer buiten als je even weg bent geweest */
function thuis(){C.forEach((c,i)=>{if(!c.hek||mobs.some(m=>m.i==i&&m.hek))return;const p=HP(...c.hek);if(H&&scr!='title'&&hyp(H.position.x-p[0],H.position.z-p[1])<17)return;mob(i,0,...p,{pal:3,hek:1}).g.rotation.y=HUIS.a})}
{let tt=0,gezegd=0;anim.push((t,dt)=>{if((tt+=dt)<1||!H||scr!='world')return;tt=0;thuis();if(!gezegd&&!lucht&&!dk&&!zee&&!onder()&&hyp(H.position.x-HUIS.x,H.position.z-HUIS.z)<13){gezegd=1;say('Kijk, een groot huis met een hek! Wie woont daar?',1)}})}
function friends(){thuis();""")
E("/* vuurtoren, vulkaan, ijspaleis */","""/* het grote huis met het hek: hier wonen Hekkenmon en Krokodillenmon */
{const X=HUIS.x,Z=HUIS.z,G0=G[0],yh=land(...HP(0,-2.4)),g=new TH.Group(),M='#ffd766',R0='#e8574a',L='#fffdf5';
 /* geen boom in de tuin */
 for(let i=obs.length;i--;)if(obs[i].g&&obs[i].r<1&&hyp(obs[i].x-X,obs[i].z-Z)<9){G0.remove(obs[i].g);obs.splice(i,1)}
 rb(g,'#b9a99a',0,-.2,0,5.1,1.3,3.9,.1);rb(g,M,0,2.5,0,4.7,4.4,3.5,.12);const V=new TH.Shape();V.moveTo(-2.35,0);V.lineTo(2.35,0);V.lineTo(0,2.3);V.lineTo(-2.35,0);plak(V,3.3,M,g,[0,4.6,-1.65],0,'m',.02);
 flip2(q=>{rb(g,R0,q*1.42,5.72,0,3.95,.24,4.5,.08,[0,0,-q*.775]);for(let i=0;i<4;i++)rb(g,'#cf4338',q*(.55+i*.62),6.71-i*.61,0,.1,.12,4.54,.04,[0,0,-q*.775]);cy(g,L,q*2.32,2.5,1.72,.1,.1,4.4)});tu(g,'#cf4338',[[0,7.12,-2.25],[0,7.12,2.25]],.17);
 rb(g,L,0,2.55,1.78,4.7,.14,.1,.03);
 /* deur met luifel */
 rb(g,L,0,1.35,1.77,1.5,2.2,.12,.05);rb(g,'#3f8fd8',0,1.3,1.83,1.2,2.0,.12,.05);mk(g,star3(.2),'#ffe45c',[0,1.85,1.92],0,0,'g');s(g,'#ffcf33',.42,1.2,1.93,.08,.08,.08,0,'g');rb(g,R0,0,2.62,2.15,1.9,.14,.95,.05,[.28,0,0]);
 /* ramen met licht en bloembakken */
 const raam=(x,y,w,q)=>{rb(g,L,x,y,1.77,w+.22,q+.22,.1,.05);rb(g,'#ffe9a0',x,y,1.82,w,q,.07,.03,0,'e');rb(g,L,x,y,1.86,.07,q,.05,.02);rb(g,L,x,y,1.86,w,.07,.05,.02);rb(g,'#a9713f',x,y-q/2-.2,1.98,w+.24,.22,.32,.05);for(let i=0;i<5;i++)s(g,['#ff6fae','#ffd34d','#ff7a5a','#c9a0ff','#ffffff'][i],x+(i-2)*w*.24,y-q/2-.03,2.02,.13,.12,.12)};
 raam(-1.55,1.65,.8,.95);raam(1.55,1.65,.8,.95);raam(-1.35,3.65,.95,1.05);raam(1.35,3.65,.95,1.05);tor(g,L,0,5.5,1.72,.42,.09);cy(g,'#ffe9a0',0,5.5,1.7,.4,.4,.08,[PI/2,0,0],'e');
 rb(g,'#b5654a',1.35,6.75,-.9,.62,1.9,.62,.05);rb(g,'#8f4a36',1.35,7.72,-.9,.78,.18,.78,.04);bake(g,0);const w0=HP(0,-2.4);g.position.set(w0[0],yh,w0[1]);g.rotation.y=HUIS.a;g.scale.set(1.1,1.22,1.1);G0.add(g);
 /* rook uit de schoorsteen */
 const RK=[];for(let i=0;i<5;i++){const m=new TH.Mesh(SG,new TH.MeshStandardMaterial({color:'#ffffff',transparent:true,roughness:1}));g.add(m);RK.push(m)}anim.push(t=>RK.forEach((m,i)=>{const k=(t*.16+i/5)%1;m.position.set(1.35+Math.sin(i*2+t*.5)*.15+k*.7,7.9+k*2.6,-.9);m.scale.setScalar(.16+k*.42);m.material.opacity=.7*(1-k)}));
 /* het hek: latjes die met de grond meelopen, en van voren wijd open */
 const f=new TH.Group(),N=58,A0=.52,A=i=>A0+(PI*2-2*A0)*i/N,P=(i,dy)=>{const p=HP(Math.sin(A(i))*HUIS.r,Math.cos(A(i))*HUIS.r);return[p[0]-X,land(...p)+dy,p[1]-Z]};
 for(let i=0;i<=N;i++){const p=P(i,0),r=[0,HUIS.a+A(i),0],k=i==0||i==N;if(k){cy(f,L,p[0],p[1]+.75,p[2],.16,.18,1.8);s(f,'#ff6f61',p[0],p[1]+1.78,p[2],.25,.25,.25,0,'g')}else{rb(f,L,p[0],p[1]+.5,p[2],.3,1.2,.09,.03,r);mk(f,new TH.ConeGeometry(.2,.26,4),L,[p[0],p[1]+1.2,p[2]],[1,1,.45],r)}}
 for(const y of[.42,.88])tu(f,'#e6d3b0',Array.from({length:N/2+1},(_,i)=>P(i*2,y)),.06,'m',90);
 for(let i=2;i<N;i+=5){const p=P(i,0),q=1.02;for(let k=0;k<3;k++)s(f,['#6cc048','#57ab3c','#8fd65f'][k],X-X+p[0]*q+Math.sin(k*2)*.25,p[1]+.18,p[2]*q+Math.cos(k*2)*.25,.3,.26,.3);for(let k=0;k<3;k++)s(f,['#ff6fae','#ffd34d','#ffffff','#b98cff'][(i+k)%4],p[0]*q+Math.sin(k*2.1)*.3,p[1]+.4,p[2]*q+Math.cos(k*2.1)*.3,.1)}
 /* stapstenen naar de deur, brievenbus en vijver */
 for(let i=0;i<6;i++){const p=HP(i%2?.22:-.22,.7+i*1.15);cy(f,i%2?'#d9cdbb':'#c9bba6',p[0]-X,land(...p)+.02,p[1]-Z,.52,.56,.16,0,'m',22)}
 {const p=HP(4.0,5.9),y=land(...p);cy(f,'#a9713f',p[0]-X,y+.5,p[1]-Z,.07,.07,1.1);rb(f,'#ff5a4d',p[0]-X,y+1.15,p[1]-Z,.5,.42,.7,.14,[0,HUIS.a,0])}
 {const p=HP(...HUIS.v),y=land(...p);cy(f,'#d8c39a',p[0]-X,y-.06,p[1]-Z,1.75,1.95,.36,0,'m',36);cy(f,'#4fc3f0',p[0]-X,y+.13,p[1]-Z,1.45,1.45,.06,0,'g',36);for(let i=0;i<9;i++){const a=i*.7;s(f,i%2?'#b7b0a4':'#cfc8bb',p[0]-X+Math.cos(a)*1.62,y+.1,p[1]-Z+Math.sin(a)*1.62,.26,.18,.24)}mk(f,new TH.CylinderGeometry(.36,.36,.05,20,1,false,.3,5.6),'#4fae5a',[p[0]-X+.5,y+.18,p[1]-Z-.4]);s(f,'#ffd34d',p[0]-X-.4,y+.28,p[1]-Z+.3,.2,.15,.24);s(f,'#ffd34d',p[0]-X-.4,y+.46,p[1]-Z+.42,.12);s(f,'#ff8a2e',p[0]-X-.4,y+.45,p[1]-Z+.55,.05,.025,.06)}
 bake(f,0);f.position.set(X,0,Z);G0.add(f);
 obs.push({x:w0[0],z:w0[1],r:3},{x:HP(...HUIS.v)[0],z:HP(...HUIS.v)[1],r:1.7});for(let i=0;i<=N;i+=2){const p=P(i,0);obs.push({x:p[0]+X,z:p[2]+Z,r:.4})}}
/* vuurtoren, vulkaan, ijspaleis */""")
E("const START=[0,27],RAD=[-9,7];","const START=[0,27],RAD=[-9,7],HUIS={x:18,z:14,r:6.4,a:Math.atan2(-18,13),v:[-3.6,.7]},HP=(x,z)=>[HUIS.x+Math.sin(HUIS.a)*z+Math.cos(HUIS.a)*x,HUIS.z+Math.cos(HUIS.a)*z-Math.sin(HUIS.a)*x];")
open(O+'beestjes.js','w').write(b);open(O+'index.html','w').write(h)
