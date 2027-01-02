# Krokodillenmon
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p59.py').read())
def B(a,c,n=1):
    global b
    assert b.count(a)==n,(b.count(a),a);b=b.replace(a,c)
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a);h=h.replace(a,c)
i=b.index("\n];",b.index("{n:'Broodtamon'"))
b=b[:i]+(""if b[:i].rstrip().endswith(",") else ",")+"""
/* een vrolijke krokodil met een happende bek en een tandenborstel */
{n:'Krokodillenmon',jona:1,w:0,w2:4,roep:'Hap hap hap! ',m:'Krokodillenaanval',p:'krok',na:'is gehapt!',o:[[0,1.7,1.3],[-.7,1.3,.8],[.7,1.3,.8]],h:1.1,t:[0,2.42,.1],b(g){const K='#4fae5a',L='#f7e39a',D='#2f8246',W='#fffdf5',R='#ff6f7f',u=g.userData;u.wissel=0;
 s(g,K,0,.86,-.04,.62,.68,.56);s(g,L,0,.82,.2,.44,.54,.4);for(let i=0;i<4;i++)tor(g,'#e3c56a',0,.5+i*.2,.17-Math.abs(i-1.5)*.03,.42-Math.abs(i-1.4)*.05,.018,PI,[PI/2,0,0]);
 flip2(q=>{s(g,K,q*.38,.24,.14,.27,.25,.34);for(let i=-1;i<2;i++)s(g,L,q*.38+i*.12,.1,.44,.055,.05,.07)});
 const N=sub(g,0,1.36,.02);s(N,K,0,.18,0,.5,.42,.46);const bek=(o,y,c)=>{s(o,c,0,y,.62,.35,.17,.56);s(o,c,0,y,1.02,.27,.15,.2)};
 /* onderkaak met tong en tandjes, bovenkaak kan open en dicht */
 bek(N,-.06,K);s(N,R,0,.03,.66,.25,.07,.44,0,'g');flip2(q=>{for(let i=0;i<4;i++)mk(N,new TH.ConeGeometry(.045,.13,8),W,[q*(.29-i*.02),.1,.42+i*.19],0,0,'g')});
 const J=sub(N,0,.16,.12);bek(J,.13,K);s(J,D,0,.2,.6,.2,.12,.36);flip2(q=>{for(let i=0;i<4;i++)mk(J,new TH.ConeGeometry(.045,.13,8),W,[q*(.3-i*.02),.0,.4+i*.19],0,[PI,0,0],'g');s(J,K,q*.13,.27,1.02,.09,.07,.09);s(J,INK,q*.13,.31,1.07,.035,.03,.035)});
 flip2(q=>{s(J,K,q*.23,.42,.02,.21,.22,.2);eye1(J,q*.23,.46,.16,.145);s(J,'#ff9db0',q*.37,.16,.36,.08,.05,.06)});
 for(let i=0;i<6;i++)mk(g,new TH.ConeGeometry(.12-Math.abs(i-2)*.012,.26,8),D,[0,1.5-i*.21,-.44-Math.sin(i*.6)*.16],0,[-1.15,0,0]);
 const S=sub(g,0,.5,-.45);tu(S,K,[[0,0,0],[.08,-.1,-.45],[.0,-.22,-.85],[-.25,-.24,-1.2]],.2);s(S,K,0,0,0,.3,.28,.3);tu(S,K,[[-.2,-.24,-1.1],[-.42,-.2,-1.35],[-.68,-.12,-1.42]],.12);for(let i=0;i<4;i++)mk(S,new TH.ConeGeometry(.08,.2,8),D,[[.06,.06,0,-.2][i],[.2,.08,.0,-.02][i],[-.3,-.6,-.88,-1.16][i]],0,[-.5,0,0]);
 const A=[];flip2(q=>A.push([arm(g,q,.5,1.08,.06,K,K),q]));const Z=sub(A[1][0],.3,.3,.52,[0,0,-.2]);rb(Z,'#4f9df0',0,.18,0,.1,.85,.08,.03);rb(Z,'#4f9df0',0,.68,0,.12,.26,.1,.03);for(let i=0;i<3;i++)rb(Z,i==1?'#7fe3ff':W,-.11,.6+i*.08,0,.14,.07,.1,.02);
 let v=0;u.an=t=>{const f=performance.now()<u.wissel;v+=((f?1:0)-v)*.18;J.rotation.x=-.16-Math.max(0,Math.sin(t*2.2))*.16-v*(.35+Math.sin(t*22)*.4);N.rotation.y=Math.sin(t*1.3)*.1;S.rotation.y=Math.sin(t*2.4)*(.3+v*.5);A.forEach(([a,q])=>a.rotation.z=q*(Math.sin(t*2.8+q)*.13+v*Math.abs(Math.sin(t*11))*.6))}}},"""+b[i:]
B("Broodtamon:{n:'Sandwichamon'","""Krokodillenmon:{n:'Krokodrakamon',c:{'#4fae5a':'#7a4fd0','#2f8246':'#ffb52e','#f7e39a':'#ffe9c4','#e3c56a':'#ffb52e','#4f9df0':'#ff5a7a'},t:[0,2.36,.1],b(g){const w=[];flip2(q=>{const o=sub(g,q*.3,1.3,-.42);for(let i=0;i<4;i++)mk(o,blad(.24-i*.02,1.35-i*.2,-.15),i%2?'#ffd86a':'#ff9a2e',[0,-i*.05,-i*.03],0,[0,0,-q*(.75+i*.38)]);tu(o,'#7a4fd0',[[0,0,0],[q*.4,.32,0],[q*.75,.5,-.05]],.06);w.push([o,q]);stek(g,'#fff3d0',q*.3,2.2,-.12,.09,.5,[-.5,0,-q*.35],'g');tor(g,'#ffcf33',q*.38,.42,.12,.24,.045,PI*2,[PI/2,0,0],'g');s(g,'#ffcf33',q*.5,1.2,0,.21,.15,.23,0,'g')});cy(g,'#ffcf33',0,1.06,.5,.15,.15,.05,[PI/2,0,0],'g');mk(g,star3(.1),'#ff5a7a',[0,1.06,.54],0,0,'g');for(let i=0;i<4;i++)stek(g,'#ffb52e',0,1.2-i*.24,-.66-i*.06,.1,.42,[-1.1,0,0],'g');meer(g,t=>w.forEach(([o,q])=>o.rotation.y=q*(.35+Math.sin(t*4)*.32)))}},
Broodtamon:{n:'Sandwichamon'""")
B("SOORT.lekkers[1]+=' Broodtamon';","SOORT.lekkers[1]+=' Broodtamon';SOORT.water[1]+=' Krokodillenmon';")
B("Paardamon Wolkamon',2:","Paardamon Wolkamon Krokodillenmon',2:")
E("const SH={","const SH={krok:P('M14 92q8-44 52-40q6-22 26-18q18 4 18 22l70 14q14 6 12 24l-10 10-14-12-14 12-14-12-14 12-14-12-14 12-14-12-10 12-12-12z','#4fae5a',8)+P('M16 118l170 6q6 34-28 38l-94 2q-44-4-48-46z','#4fae5a',8)+F('M40 122l130 5q-4 16-22 18l-74 2q-28-4-34-25z','#ff6f7f')+F('M62 122l9 18 9-18zM92 123l9 18 9-18zM122 124l9 18 9-18z','#fffdf5')+eye(86,56,11),")
E("brood:[mini(g=>{for(const[x,z]","""krok:[mini(g=>{const K='#4fae5a';s(g,K,0,-.09,.05,.17,.07,.3);s(g,'#ff6f7f',0,-.03,.08,.12,.03,.22);const r=[-.5,0,0],q3=(x,y,z)=>[x,.03+y*.878+z*.479,-.12-y*.479+z*.878];s(g,K,...q3(0,.04,.17),.17,.08,.3,r);flip2(q=>{s(g,K,...q3(q*.09,.13,.02),.075,.08,.07);s(g,'#ffffff',...q3(q*.09,.16,.06),.05,.055,.04);s(g,INK,...q3(q*.09,.16,.095),.025,.03,.02);for(let i=0;i<3;i++){mk(g,new TH.ConeGeometry(.025,.08,6),'#fffdf5',q3(q*.13,-.03,.12+i*.13),0,[PI-.5,0,0]);mk(g,new TH.ConeGeometry(.025,.08,6),'#fffdf5',[q*.13,-.01,.05+i*.12],0,0)}})}),mini(g=>{mk(g,new TH.ConeGeometry(.13,.4,10),'#fffdf5',[0,0,0]);s(g,'#fffdf5',0,-.2,0,.13,.06,.13)})],brood:[mini(g=>{for(const[x,z]""")
open(O+'beestjes.js','w').write(b);open(O+'index.html','w').write(h)
