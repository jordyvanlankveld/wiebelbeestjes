# Vliegmon: een beestje waarop je vliegt
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p49.py').read())
b=open(D+'v49b.js').read()
def B(a,c):
    global b
    assert b.count(a)==1,(b.count(a),a[:90]);b=b.replace(a,c)
B("\n];",""",
/* op Vliegmon kun je vliegen (vlieg:1) */
{n:'Vliegmon',jona:1,w:0,auto:1,vlieg:1,zit:[1.2,-.36],roep:'Zoef! ',m:'Vliegtuigaanval',p:'papier',o:[[0,1.2,1.3],[-1.1,1.15,.8],[1.1,1.15,.8]],h:1,t:[0,2,.3],b(g){const K='#3fa9f5',W='#ffffff',R='#ff5a4d',Y='#ffcf33',u=g.userData;u.auto=1;u.wissel=0;s(g,K,0,1.05,0,.74,.68,1.16,0,'g');s(g,W,0,.88,.1,.66,.54,1.08);
 ey(g,1.3,.96,.25,.165);mouth(g,0,1.03,1.18,.14);blush(g,1.08,1.03,.43);
 tor(g,'#8a5a34',0,1.46,.62,.42,.05,PI,[-.75,0,0]);flip2(q=>{tor(g,Y,q*.2,1.68,.6,.15,.045,PI*2,[-.55,q*.2,0],'g');s(g,'#bfefff',q*.2,1.68,.6,.13,.13,.05,[-.55,q*.2,0],'g')});
 rb(g,'#8a5a34',0,1.74,-.32,.5,.12,.62,.05);rb(g,'#a9714a',0,1.86,-.62,.5,.26,.12,.05);
 tor(g,R,0,.92,.52,.66,.1,PI*2,[.12,0,0]);const J=sub(g,.5,1.15,.3);rb(J,R,.05,.05,-.3,.2,.06,.62,.03,[.15,0,0]);
 const V=[],P=[];flip2(q=>{const o=sub(g,q*.55,1.08,.05);rb(o,K,q*.72,0,0,1.5,.13,.74,.06,0,'g');rb(o,R,q*1.36,.01,0,.26,.15,.76,.06,0,'g');mk(o,star3(.17),Y,[q*.98,.09,.05],0,[-PI/2,0,0],'g');cy(o,W,q*.55,-.02,.34,.17,.13,.5,[PI/2,0,0],'g');s(o,Y,q*.55,-.02,.62,.09,.09,.09,0,'g');const p=sub(o,q*.55,-.02,.66);for(let i=0;i<3;i++){const a=i*PI*2/3;rb(p,'#5a4a6a',Math.cos(a)*.17,Math.sin(a)*.17,0,.32,.09,.03,.02,[0,0,a])}P.push(p);V.push([o,q]);
  const w=sub(g,q*.36,.32,.3);cy(w,'#d9dce6',0,.14,0,.04,.04,.3);cy(w,INK,0,0,0,.17,.17,.13,[0,0,PI/2]);cy(w,W,q*.05,0,0,.08,.08,.06,[0,0,PI/2]);rb(g,K,q*.42,1.22,-1.2,.72,.09,.36,.04,0,'g');rb(g,R,q*.72,1.23,-1.2,.16,.11,.37,.04,0,'g')});
 rb(g,K,0,1.58,-1.18,.1,.72,.46,.04,[-.25,0,0],'g');rb(g,R,0,1.88,-1.28,.12,.18,.42,.04,[-.25,0,0],'g');s(g,K,0,1.12,-1.02,.34,.32,.42,0,'g');
 let r=0;u.an=t=>{const l=u.lucht;r+=l?.75:u.mv?.4:.07;P.forEach((p,i)=>p.rotation.z=(i?1:-1)*r);V.forEach(([o,q])=>o.rotation.z=q*(l?Math.sin(t*3)*.07+.06:Math.sin(t*2)*.03));J.rotation.x=Math.sin(t*(l?11:3))*.16;J.rotation.y=Math.sin(t*(l?8:2))*.2}}}
];""")
B("Badeendamon:{n:'Zwaanamon'","""Vliegmon:{n:'Regenboogvliegmon',c:{'#3fa9f5':'#8b5cf6','#ff5a4d':'#ff5fae'},t:[0,1.98,.28],o:[[0,1.2,1.3],[-1.3,1.15,.8],[1.3,1.15,.8]],b(g){const V=[],L=[],K=['#ff4d5e','#ff9a2e','#ffd93b','#4fd06a','#3fa9f5','#8b5cf6'];flip2(q=>{const o=sub(g,q*1.0,1.16,-.25);K.forEach((c,i)=>mk(o,blad(.2,1.5-i*.12,-.2),c,[q*i*.03,-i*.035,-i*.1],0,[-.5-i*.17,0,-q*(1.12+i*.05)],'g'));V.push([o,q]);s(g,'#ffcf33',q*.42,1.3,-1.52,.09,.09,.09,0,'g')});K.forEach((c,i)=>{const o=sub(g,(i-2.5)*.13,1.12,-1.3);for(let j=0;j<6;j++)s(o,c,0,Math.sin(j*.9)*.06,-j*.2,.075,.075,.14,0,'g');L.push(o)});mk(g,star3(.2),'#ffcf33',[0,.72,1.12],0,[.2,0,0],'g');meer(g,t=>{const l=g.userData.lucht;V.forEach(([o,q])=>o.rotation.z=q*Math.sin(t*(l?7:2.4))*(l?.24:.1));L.forEach((o,i)=>{o.rotation.x=Math.sin(t*(l?7:2.5)+i*.5)*.16;o.rotation.y=Math.sin(t*2+i*.4)*.1})})}},
Badeendamon:{n:'Zwaanamon'""")
B("SOORT.puzzel=[","SOORT.lucht[1]+=' Vliegmon';SOORT.puzzel=[")
open(O+'beestjes.js','w').write(b)
# ---- in het spel
E("'Vossie','Stuiterballamon','Paardamon'","'Vossie','Stuiterballamon','Paardamon'") if 0 else None
i=h.index("JONA=[");j=h.index(".map(ix)",i);h=h[:j]+h[j:].replace(".map(ix)",".map(ix)",1)
E("const BI=ix('Bootamon')","/* nieuwe beestjes met jona:1 staan vanzelf vooraan bij het kiezen */\nC.forEach((c,i)=>{if(c.jona&&!JONA.includes(i))JONA.unshift(i)});\nconst BI=ix('Bootamon')")
E("const SH={bolt:","const SH={papier:P('M18 100L182 26 130 174 94 124z','#fff',9)+P('M182 26L94 124l4 44 26-30','#9fdcff',7),bolt:")
E("kiwi:[mini(g=>kiwi(g,1))","papier:['#ffffff','#ffe27a','#ffb3d4','#a9e2ff'].map(c=>mini(g=>{for(const q of[-1,1]){const e=new TH.Shape([[0,.42],[.3,-.3],[0,-.2]].map(([x,y])=>new TH.Vector2(q*x,y)));mk(g,new TH.ExtrudeGeometry(e,{depth:.02,bevelEnabled:false}).rotateX(PI/2),c,[0,.05,0],0,[0,0,q*.35])}rb(g,'#c9d2e0',0,-.03,.02,.02,.16,.5,.005)})),kiwi:[mini(g=>kiwi(g,1))")
# vliegen
E("const boot=()=>rijdt()?.boot;","""const boot=()=>rijdt()?.boot;
/* ---------- vliegen: lucht = we zijn in de lucht, dal = we zakken naar de grond ---------- */
let lucht=0,dal=0,veilig=null,ringT=0;const vliegt=()=>rijdt()?.vlieg,HOOG=7;
const kanLanden=(x,z)=>free(x,z)&&!nat(x,z)&&obs.every(o=>hyp(o.x-x,o.z-z)>o.r+.6);
/* zo hoog vliegen we hier: boven het land en over hoge dingen heen */
const vh=(x,z)=>{let y=Math.max(0,land(x,z),gy(x,z))+HOOG;for(const o of obs)if(o.r>2.2){const d=hyp(o.x-x,o.z-z)-o.r;if(d<7)y=Math.max(y,HOOG+smooth(7,1,d)*9)}return y+Math.sin(T*1.6)*.25};
function opstijgen(){if(lucht)return;lucht=1;dal=0;dicht=raak=null;aim=null;jv=jy=0;FX.jump();[330,440,554,660].forEach((f,i)=>tone(f,i*.11,.3,.12,'sine'));rumble(350,.6);burst(...proj(H,.2),'puff',10);say('We vliegen!',1)}
function landen(){const q=H.position;if(!kanLanden(q.x,q.z)){FX.no();return say('Vlieg eerst naar het gras!',1)}lucht=0;dal=1;aim=null;calm=.8;[660,554,440,330].forEach((f,i)=>tone(f,i*.11,.26,.1,'sine'))}""")
E("const mag=(x,z)=>{if(!boot())","const mag=(x,z)=>{if(lucht)return z<262&&hyp(x-60,z-50)<175;if(!boot())")
E("function step(nx,nz){const q=H.position;for(const o of obs){","function step(nx,nz){const q=H.position;if(!lucht)for(const o of obs){")
E("const vl=rijdt()?13:8.2;","const vl=lucht?17:rijdt()?13:8.2;")
E("if(!onder()&&nat(tx,tz)&&!bridge(q.x,q.z)){ins+=dt;if(ins>.45){ins=0;if(has(BI))","if(!lucht&&!dal&&!onder()&&nat(tx,tz)&&!bridge(q.x,q.z)){ins+=dt;if(ins>(vliegt()?.12:.45)){ins=0;if(vliegt())opstijgen();else if(has(BI))")
E("q.y+=(hg(q.x,q.z)+jy-q.y)*Math.min(1,dt*(jy?40:16));","""if(!lucht&&!dal&&!zee&&!onder()&&kanLanden(q.x,q.z))veilig=[q.x,q.z];
 if((lucht||dal)&&!vliegt()){lucht=dal=0;if(!kanLanden(q.x,q.z)&&veilig){q.x=veilig[0];q.z=veilig[1];trail=[];cp.set(0,0,0)}}
 if(dal){q.y+=(hg(q.x,q.z)-q.y)*Math.min(1,dt*3.4);if(q.y-hg(q.x,q.z)<.12){dal=0;FX.tik();burst(...proj(H,.1),'puff',6)}}else q.y+=((lucht?vh(q.x,q.z):hg(q.x,q.z)+jy)-q.y)*Math.min(1,dt*(lucht?2.2:jy?40:16));
 if(vliegt()){bud.userData.lucht=lucht||dal;for(const r of ringen)if(lucht&&!r.weg&&hyp(r.x-q.x,r.z-q.z)<2.7&&Math.abs(r.g.position.y-q.y-1)<4){r.weg=T+25;S.ap++;save();ui();[523,659,784,1047].forEach((f,i)=>tone(f,i*.07,.22,.14));rumble(160,.5);burst(...proj(r.g,0),['star','heart','gem'],16);if(T>ringT+6){ringT=T;say('Door de ring!',1)}}}""")
E("for(const a of[...apples])if(hyp","if(!lucht&&!dal)for(const a of[...apples])if(hyp")
E("let bij=null,bd=1e9;if(calm<0)","let bij=null,bd=1e9;if(calm<0&&!lucht&&!dal)")
E("const jump=()=>{if(daag())return;","const omhoog=()=>{if(!vliegt()||onder())return false;if(lucht)landen();else if(!dal)opstijgen();return true};\nconst jump=()=>{if(daag()||omhoog())return;")
E("$('spring').onpointerdown=e=>{e.preventDefault();if(scr=='world'&&!dk&&!jy)","$('spring').onpointerdown=e=>{e.preventDefault();if(scr=='world'&&!dk&&omhoog())return;if(scr=='world'&&!dk&&!jy)")
E("function unstage(){","function unstage(){lucht=dal=0;")
E("let D=8.6;while(D>3.4&&obs","let D=lucht?11:8.6;while(!lucht&&D>3.4&&obs")
E("pl.constant=-H.position.y;","pl.constant=lucht?-Math.max(0,gy(H.position.x,H.position.z)):-H.position.y;")
# ringen in de lucht
E("function friends(){","""/* regenboogringen in de lucht: je ziet ze als je op een vliegend beestje zit */
const ringen=[];{const K=['#ff4d5e','#ff9a2e','#ffd93b','#4fd06a','#3fa9f5','#8b5cf6'],m=(a,b,k)=>[a.x+(b.x-a.x)*k,a.z+(b.z-a.z)*k],P=[[START[0]+3,START[1]-16],[14,14],[-16,-8],m(ISL[0],ISL[1],.5),m(ISL[0],ISL[4],.5),m(ISL[1],ISL[2],.5),m(ISL[2],ISL[3],.5),m(ISL[0],ISL[3],.5),...[1,2,3,4].map(i=>[ISL[i].x+5,ISL[i].z+6])];
P.forEach(([x,z],j)=>{const g=new TH.Group();K.forEach((c,i)=>mk(g,new TH.TorusGeometry(2.9-i*.13,.075,8,44),c,[0,0,0],0,0,'g'));for(let i=0;i<6;i++)mk(g,star3(.26),'#ffe45c',[Math.cos(i*PI/3)*3.25,Math.sin(i*PI/3)*3.25,-.03],0,0,'e');bake(g,0);g.position.set(x,Math.max(0,land(x,z))+HOOG+1.1,z);g.visible=false;SC.add(g);ringen.push({x,z,g,j,weg:0})});
anim.push(t=>{const aan=scr=='world'&&!!vliegt()&&!onder();for(const r of ringen){if(r.weg&&t>r.weg)r.weg=0;r.g.visible=aan&&!r.weg&&hyp(r.x-H.position.x,r.z-H.position.z)<120;if(r.g.visible){r.g.rotation.y=turn(r.g.rotation.y,Math.atan2(H.position.x-r.x,H.position.z-r.z),.03);r.g.rotation.z=t*.4+r.j;r.g.position.y=vh(r.x,r.z)+1.1}}})}
function friends(){""")
E("' is jouw eerste vriend! Loop maar naar het grote rad!'","(C[i].vlieg?' is jouw eerste vriend! Spring en je vliegt!':' is jouw eerste vriend! Loop maar naar het grote rad!')")
open(O+'index.html','w').write(h)
E(" if(vliegt()){bud.userData.lucht=lucht||dal;"," if(vliegt()&&!vlTip&&!lucht&&calm<0){vlTip=1;say('Spring en je vliegt!',1)}\n if(vliegt()){bud.userData.lucht=lucht||dal;")
E("let lucht=0,dal=0,","let vlTip=0,lucht=0,dal=0,")
open(O+'index.html','w').write(h)
E("function loop(ms){requestAnimationFrame(loop);","function loop(ms){requestAnimationFrame(loop);if(scr=='tek'&&$('tek').classList.contains('bezig')){last=ms;pad();return}/* tekent een kleurplaat: de wereld staat even stil */")
open(O+'index.html','w').write(h)
