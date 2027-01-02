# Schoenamon
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p63.py').read())
def B(a,c,n=1):
    global b
    assert b.count(a)==n,(b.count(a),a);b=b.replace(a,c)
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a);h=h.replace(a,c)
i=b.index("\n];",b.index("{n:'Hekkenmon'"))
b=b[:i]+(""if b[:i].rstrip().endswith(",") else ",")+"""
/* een gymschoen met wapperende veters; de neus is zijn gezicht */
{n:'Schoenamon',jona:1,w:0,roep:'Stap, stap, stap! ',m:'Schoenenaanval',p:'schoen',na:'krijgt een schop!',o:[[0,1.2,1.1],[-.8,1.2,.4],[.8,1.2,.4]],h:1.2,t:[0,2.42,-.42],b(g){const R='#f2453d',W='#fffdf5',B='#3f7fe0',Y='#ffcf33',u=g.userData;u.wissel=0;const J=sub(g);
 /* zool met ribbels */
 rb(J,W,0,.2,-.02,1.16,.3,2.1,.14);s(J,W,0,.2,.86,.62,.16,.5);rb(J,B,0,.24,-.02,1.2,.08,2.05,.03);s(J,B,0,.24,.86,.635,.05,.51);for(let i=0;i<7;i++)rb(J,'#5a4a78',0,.05,-.85+i*.29,1.0,.09,.15,.03);
 /* neus, wreef en hoge schacht */
 s(J,R,0,.62,.5,.6,.5,.76);s(J,R,0,.92,.0,.56,.62,.7);cy(J,R,0,1.28,-.44,.5,.56,1.25,0,'m',30);s(J,R,0,.62,-.5,.57,.55,.52);tor(J,W,0,1.9,-.44,.45,.1,PI*2,[PI/2,0,0]);cy(J,'#7c2a4a',0,1.88,-.44,.42,.42,.06,0,'m',28);
 rb(J,W,0,1.3,-.97,.24,.95,.1,.04);tor(J,Y,0,1.98,-1.0,.12,.04,PI*2,[0,0,0]);
 flip2(q=>{const o=sub(J,q*.545,1.2,-.42,[0,q*PI/2,0]);cy(o,W,0,0,0,.27,.27,.06,[PI/2,0,0]);mk(o,star3(.2),B,[0,0,.035]);for(let i=0;i<3;i++)rb(J,Y,q*.555,.62+i*.02,.02-i*.17,.05,.42,.08,.02,[.35,0,0])});
 /* gezicht op de neus */
 ey(J,.92,1.08,.27,.17);s(J,W,0,.5,1.0,.4,.27,.32);mouth(J,0,.56,1.3,.12);blush(J,.68,.95,.42);
 /* tong, gaatjes en veters */
 const T=sub(J,0,1.6,.02,[-.32,0,0]);rb(T,'#ff7a5f',0,.2,0,.52,.85,.13,.06);rb(T,W,0,.42,.07,.32,.2,.04,.02);for(let i=0;i<3;i++){const y=1.3+i*.21,z=.36-i*.12;tu(J,W,[[-.34,y,z-.12],[0,y+.05,z+.07],[.34,y+.1,z-.12]],.045);tu(J,W,[[.34,y,z-.12],[0,y+.05,z+.09],[-.34,y+.1,z-.12]],.045)}
 const V=[];flip2(q=>{const o=sub(J,0,1.96,.2);tu(o,W,[[0,0,0],[q*.2,.2,.05],[q*.46,.2,.06],[q*.42,-.02,.08],[q*.12,-.02,.05],[0,0,0]],.05);const e=sub(o,0,0,.04);tu(e,W,[[0,0,0],[q*.2,-.12,.12],[q*.42,-.36,.14],[q*.56,-.5,.1]],.045);cy(e,B,q*.58,-.53,.1,.05,.05,.14,[0,0,q*.8]);V.push([o,e,q])});
 const A=[];flip2(q=>A.push([arm(J,q,.52,1.0,.2,R,W),q]));
 let v=0;u.an=t=>{const f=performance.now()<u.wissel;v+=((f?1:0)-v)*.15;/* stapt: hiel op, teen op */const k=Math.sin(t*3.2);J.rotation.x=k*.07-v*Math.max(0,Math.sin(t*13))*.45;J.position.y=Math.max(0,Math.abs(k)-.3)*.09+v*Math.abs(Math.sin(t*13))*.18;V.forEach(([o,e,q])=>{o.rotation.z=q*Math.sin(t*3.4)*.12;e.rotation.z=q*(Math.sin(t*4+1)*.22+v*Math.sin(t*20)*.5)});T.rotation.x=-.32+Math.sin(t*2.6)*.05;A.forEach(([a,q])=>a.rotation.z=q*(Math.sin(t*3.2+q)*.16+v*Math.abs(Math.sin(t*11))*.7))}}},"""+b[i:]
B("Hekkenmon:{n:'Poortamon'","""Schoenamon:{n:'Rolschaatsamon',c:{'#f2453d':'#7a4fe0','#3f7fe0':'#ff4fa0','#ff7a5f':'#4fd8f0','#5a4a78':'#ffcf33'},o:[[0,1.5,1.1],[-.9,1.4,.4],[.9,1.4,.4]],t:[0,2.66,-.42],b(g){const w=[],vl=[],vm=[];
 /* de schoen staat op wielen die echt draaien, met vleugels en een raketje */
 const K=[...g.children];K.forEach(c=>c.position.y+=0);flip2(q=>{for(const z of[.62,-.62]){const o=sub(g,q*.62,.2,z);cy(o,'#ffcf33',0,0,0,.27,.27,.2,[0,0,PI/2],'g',26);cy(o,'#ffffff',q*.09,0,0,.14,.14,.08,[0,0,PI/2],'g');for(let i=0;i<4;i++){const a=i*PI/2;s(o,'#ff4fa0',q*.14,Math.cos(a)*.18,Math.sin(a)*.18,.035)}w.push(o)}const v=sub(g,q*.5,1.45,-.62);for(let i=0;i<4;i++)mk(v,blad(.17,.95-i*.14,-.1),i%2?'#ffffff':'#bdf3ff',[0,-i*.12,-i*.05],0,[-.3,0,-q*(.7+i*.3)]);vl.push([v,q]);
  const r=sub(g,q*.3,.62,-1.06,[PI/2,0,0]);cy(r,'#dfe6f2',0,0,0,.13,.15,.42,0,'g');cy(r,'#ffcf33',0,-.24,0,.17,.13,.1,0,'g');const f=sub(r,0,-.3,0);s(f,'#ff8a1f',0,-.14,0,.1,.24,.1,0,'e');s(f,'#ffe45c',0,-.08,0,.06,.15,.06,0,'e');vm.push(f)});
 meer(g,t=>{w.forEach(o=>o.rotation.x=t*7);vl.forEach(([v,q])=>v.rotation.y=q*(.45+Math.sin(t*6)*.35));vm.forEach((f,i)=>f.scale.set(1,.8+Math.sin(t*23+i*2)*.3,1))})}},
Hekkenmon:{n:'Poortamon'""")
B("SOORT.hek=['hek','Hekkenmon'];","SOORT.hek=['hek','Hekkenmon'];SOORT.schoenen=['schoen','Schoenamon'];")
E("const SH={","const SH={schoen:P('M22 62q24 8 52-10q8-8 16 2l28 34q14 14 42 18q22 4 22 26v20h-162q-8-46 2-90z','#f2453d',9)+P('M18 142h166q4 0 4 10t-10 12h-154q-10-2-10-12t4-10z','#fffdf5',8)+'<path d=\"M84 76l20-12M98 92l20-12M112 108l18-12\" fill=\"none\" stroke=\"#fffdf5\" stroke-width=\"9\" stroke-linecap=\"round\"/>',")
E("hek:[mini(g=>{","schoen:[mini(g=>{rb(g,'#fffdf5',0,-.16,0,.24,.08,.56,.035);s(g,'#f2453d',0,-.05,.13,.12,.11,.17);rb(g,'#f2453d',0,.05,-.13,.22,.34,.26,.06);tor(g,'#fffdf5',0,.22,-.13,.09,.025,PI*2,[PI/2,0,0]);for(let i=0;i<2;i++)rb(g,'#fffdf5',0,.06+i*.07,.05-i*.04,.2,.025,.04,.01)}),mini(g=>{rb(g,'#fffdf5',0,-.14,0,.22,.07,.52,.03);s(g,'#3f7fe0',0,-.05,.1,.115,.1,.18);rb(g,'#3f7fe0',0,.02,-.13,.21,.26,.24,.05);mk(g,star3(.08),'#ffcf33',[.112,.03,-.12],0,[0,PI/2,0])}),mini(g=>{tu(g,'#fffdf5',[[-.26,-.1,0],[-.1,.12,.03],[.08,-.1,0],[.26,.1,0]],.032);for(const q of[-1,1])cy(g,'#f2453d',q*.27,q*.11,0,.04,.04,.1,[0,0,-.9])})],hek:[mini(g=>{")
open(O+'beestjes.js','w').write(b);open(O+'index.html','w').write(h)
