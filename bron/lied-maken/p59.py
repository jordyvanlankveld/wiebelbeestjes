# Broodtamon
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p58.py').read())
def B(a,c,n=1):
    global b
    assert b.count(a)==n,(b.count(a),a);b=b.replace(a,c)
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a);h=h.replace(a,c)
i=b.index("\n];",b.index("{n:'Viezeluier'"))
b=b[:i]+(""if b[:i].rstrip().endswith(",") else ",")+"""
/* een knapperig broodje met een bakkersmuts */
{n:'Broodtamon',jona:1,w:0,roep:'Knapperdeknap! ',m:'Broodaanval',p:'brood',na:'zit onder de kruimels!',o:[[0,1.6,.6],[-.8,1.2,.7],[.8,1.2,.7]],h:1.1,t:[0,2.75,0],b(g){const K='#c9813a',L='#f6dba6',D='#9a5a26',M='#fffdf5',u=g.userData;u.wissel=0;const J=sub(g);
 /* boterhamvorm: recht van onderen, twee bolle schouders */
 const V=(q,r)=>{const S=new TH.Shape();S.moveTo(-.56*q,-.62*q);S.lineTo(.56*q,-.62*q);S.quadraticCurveTo(.66*q,-.62*q,.65*q,-.5*q);S.lineTo(.62*q,.16*q);S.bezierCurveTo(1.0*q,.3*q,.88*q,.8*q,.42*q,.78*q);S.quadraticCurveTo(0,.92*q,-.42*q,.78*q);S.bezierCurveTo(-.88*q,.8*q,-1.0*q,.3*q,-.62*q,.16*q);S.lineTo(-.65*q,-.5*q);S.quadraticCurveTo(-.66*q,-.62*q,-.56*q,-.62*q);return S};
 plak(V(1),.95,K,J,[0,1.12,-.56],0,'m',.06);plak(V(.86),.03,L,J,[0,1.12,.45],0,'m',.02);
 for(const[x,y,r]of[[-.42,1.55,.035],[.45,1.5,.04],[.3,.66,.035],[-.36,.7,.045],[.1,1.62,.03],[.5,.95,.03]])s(J,'#e3bb78',x,y,.5,r,r*.8,.012);
 for(let i=0;i<3;i++)tu(J,D,[[-.3,1.93,-.36+i*.28],[0,2.02,-.3+i*.28],[.3,1.93,-.22+i*.28]],.04);
 ey(J,1.3,.5,.27,.17);mouth(J,0,1.0,.52,.15);blush(J,1.05,.52,.45);
 const T=sub(J,.12,1.96,.02,[.08,0,-.16]);cy(T,M,0,.1,0,.36,.33,.24);cy(T,'#ff6f61',0,.03,0,.345,.345,.08);for(let i=0;i<6;i++){const a=i*PI/3;s(T,M,Math.cos(a)*.26,.34,Math.sin(a)*.26,.23,.2,.23)}s(T,M,0,.44,0,.28,.22,.28);
 flip2(q=>{tu(g,K,[[q*.3,.55,.05],[q*.32,.24,.08]],.11);s(g,D,q*.33,.13,.18,.22,.13,.3)});
 const A=[];flip2(q=>A.push([arm(J,q,.66,1.12,.1,K,L),q]));
 /* een stokbrood in zijn hand */
 const Z=sub(A[1][0],.3,.34,.56,[-.5,0,-.3]);cy(Z,'#d98f3f',0,.32,0,.1,.1,.9);s(Z,'#d98f3f',0,.77,0,.1,.13,.1);s(Z,'#d98f3f',0,-.13,0,.1,.13,.1);for(let i=0;i<4;i++)s(Z,L,0,.05+i*.2,.085,.075,.03,.03,[0,0,.5]);
 let v=0;u.an=t=>{const f=performance.now()<u.wissel;v+=((f?1:0)-v)*.15;J.position.y=Math.abs(Math.sin(t*2.5))*.05+v*Math.abs(Math.sin(t*13))*.12;J.rotation.z=Math.sin(t*2.5)*.04;T.rotation.x=.08+Math.sin(t*2.5+1)*.05;A.forEach(([a,q])=>a.rotation.z=q*(Math.sin(t*2.9+q)*.14+v*Math.abs(Math.sin(t*11))*.8))}}},"""+b[i:]
B("Dozamon:{n:'Raketdozamon'","""Broodtamon:{n:'Sandwichamon',c:{'#ff6f61':'#4fae3f'},t:[0,3.35,0],b(g){const G='#6cc048',K='#ffcf33',R='#ff5a4d',C0='#d98f3f';
 /* een reuzensandwich eromheen: sla, kaas, tomaat en ei op zijn hoofd, met een prikker en een vlaggetje */
 const o=sub(g,0,2.02,-.08);for(let i=0;i<12;i++){const a=i*PI/6;s(o,i%2?G:'#8fd65f',Math.sin(a)*.62,.02+i%2*.05,Math.cos(a)*.5,.26,.07,.22,[0,a,.2])}rb(o,K,0,.13,0,1.2,.07,1.0,.03,[0,.5,0],'g');for(const[x,z]of[[-.34,.24],[.32,.26],[0,-.26]]){cy(o,R,x,.21,z,.27,.27,.07,0,'g');cy(o,'#ff9a7a',x,.25,z,.2,.2,.02,0,'g')}s(o,'#ffffff',.05,.29,.1,.46,.05,.38);s(o,'#ffb81f',.08,.34,.14,.18,.1,.17,0,'g');
 s(o,C0,0,.42,-.06,.72,.34,.62);for(let i=0;i<14;i++){const a=i*2.4,r=.12+i%5*.11;s(o,'#fff3d0',Math.cos(a)*r,.42+.34*Math.sqrt(Math.max(0,1-(r/.72)**2))+.0,-.06+Math.sin(a)*r*.86,.04,.02,.026,[0,a,0])}cy(o,'#a9713f',0,.95,-.06,.022,.022,.7);s(o,'#6cae3a',0,.82,-.06,.11,.09,.11,0,'g');const F=sub(o,0,1.18,-.06);const S=new TH.Shape();S.moveTo(0,.13);S.lineTo(.42,0);S.lineTo(0,-.13);plak(S,.02,R,F,[0,0,0],0,'m',.01);
 flip2(q=>{const p=sub(g,q*.86,1.62,-.42,[0,0,-q*.75]);cy(p,C0,0,.28,0,.13,.13,.8);s(p,C0,0,.68,0,.13,.17,.13);for(let i=0;i<3;i++)s(p,'#f6dba6',0,.12+i*.2,.11,.09,.035,.03,[0,0,.5])});meer(g,t=>{F.rotation.y=Math.sin(t*3)*.35})}},
Dozamon:{n:'Raketdozamon'""")
B("SOORT.dozen=['doos','Dozamon'];","SOORT.dozen=['doos','Dozamon'];SOORT.lekkers[1]+=' Broodtamon';")
E("const SH={","const SH={brood:P('M44 176q-10 0-10-12l4-56q-32-14-26-46q8-34 48-36q20-10 40-8q20-2 40 8q40 2 48 36q6 32-26 46l4 56q0 12-10 12z','#c9813a',9)+P('M58 160l4-60q-30-10-26-34q6-22 34-22q30-10 60 0q28 0 34 22q4 24-26 34l4 60z','#f6dba6',5)+F(el(80,84,6,5),'#e3bb78')+F(el(122,96,7,5),'#e3bb78')+F(el(96,132,6,5),'#e3bb78'),")
E("doos:[['#c98f55'","""brood:[mini(g=>{for(const[x,z]of[[-.15,0],[.15,0]])s(g,'#c9813a',x,.12,z,.2,.16,.09);rb(g,'#c9813a',0,-.08,0,.52,.42,.16,.05);rb(g,'#f6dba6',0,-.07,.05,.4,.34,.09,.03);flip2(q=>s(g,'#f6dba6',q*.13,.12,.04,.14,.11,.07))}),mini(g=>{s(g,'#d98f3f',0,0,0,.44,.13,.13);for(let i=-1;i<2;i++)s(g,'#f6dba6',i*.17,.06,.08,.035,.08,.05,[0,0,.5])}),mini(g=>{for(let i=-3;i<4;i++){const a=i*.42;s(g,i%2?'#e0973f':'#c9742a',Math.sin(a)*.3,Math.cos(a)*.3-.2,0,.12-Math.abs(i)*.018,.15-Math.abs(i)*.025,.14-Math.abs(i)*.022,[0,0,-a])}}),mini(g=>{s(g,'#d98f3f',0,0,0,.27,.18,.27);for(let i=0;i<8;i++)s(g,'#fff3d0',Math.cos(i*2.4)*(.05+i*.018),.165-i*.008,Math.sin(i*2.4)*(.05+i*.018),.028,.015,.02)})],doos:[['#c98f55'""")
open(O+'beestjes.js','w').write(b);open(O+'index.html','w').write(h)
