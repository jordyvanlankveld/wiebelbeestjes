# vliegen makkelijker voor een kind van vijf
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p51.py').read())
E("let vlTip=0,lucht=0,","/* auto: de stuurautomaat brengt je naar een plek om te landen; vstil: hoe lang je niets doet in de lucht; bank: scheef hangen in de bocht */\nlet auto=null,autoT=0,vstil=0,vdr=0,bank=0,vlTip=0,lucht=0,")
i=h.index("function opstijgen(){");j=h.index("const mag=(x,z)=>");h=h[:i]+"""function opstijgen(){if(lucht)return;lucht=1;dal=0;auto=null;vstil=-5;vdr=0;dicht=raak=null;aim=null;jv=jy=0;FX.jump();[330,440,554,660].forEach((f,i)=>tone(f,i*.11,.3,.12,'sine'));rumble(350,.6);burst(...proj(H,.2),'puff',10);say('We vliegen! Volg de pijl naar de ringen!',1)}
/* landen kan altijd: is hier geen plek, dan vliegt hij zelf naar de dichtstbijzijnde plek op een eiland */
const landplek=()=>{const q=H.position,ok=(x,z)=>kanLanden(x,z)&&!bridge(x,z)&&!onSt(x,z)&&lok(x,z)>.55&&mag(x,z);if(ok(q.x,q.z))return[q.x,q.z];for(let r=2;r<230;r+=r<30?2:4)for(let i=0;i<28;i++){const a=H.rotation.y+(i%2?1:-1)*Math.ceil(i/2)*PI/14,x=q.x+Math.sin(a)*r,z=q.z+Math.cos(a)*r;if(ok(x,z))return[x,z]}return[...START]};
function landen(){const q=H.position,p=landplek();vstil=0;aim=null;if(hyp(p[0]-q.x,p[1]-q.z)>1){if(auto)return;auto=p;autoT=T;FX.ok();return say('Ik breng je naar het eiland!',1)}auto=null;lucht=0;dal=1;calm=.8;[660,554,440,330].forEach((f,i)=>tone(f,i*.11,.26,.1,'sine'))}
"""+h[j:]
# sturen als een vliegtuigje
E(" if(m>.05){aim=null;const c=Math.cos(yaw),n=Math.sin(yaw);",""" if(auto&&m>.3&&T>autoT+.7)auto=null;if(!lucht)auto=null;
 {const X=lucht&&!auto?Math.max(-1,Math.min(1,x)):0;vdr+=(X-vdr)*Math.min(1,dt*7);bank+=((lucht?vdr*.42:0)-bank)*Math.min(1,dt*6)}
 if(auto){wx=auto[0]-q.x;wz=auto[1]-q.z;m=hyp(wx,wz);if(m<.9){m=0;landen()}else{const k=Math.min(1,.35+m/14);wx*=k/m;wz*=k/m;m=1;yaw=turn(yaw,Math.atan2(wx,wz),dt*2.4)}}
 else if(lucht&&m>.05){/* links en rechts draaien, vooruit gaat vanzelf; omlaag is omkeren; duw je alleen vooruit, dan stuurt het spel zelf naar de volgende ring */
  aim=null;yaw-=vdr*dt*1.7;if(y>.5)yaw+=(x>.2?-1:1)*dt*1.9;const r=ringdoel;let tr=1;if(r&&Math.abs(x)<.3&&y<.3){const a=Math.atan2(r.x-q.x,r.z-q.z)-yaw,v=Math.atan2(Math.sin(a),Math.cos(a)),d=hyp(r.x-q.x,r.z-q.z);if(d>1.5){yaw+=Math.max(-1.5,Math.min(1.5,v*2.2))*dt;tr=Math.abs(v)>.9?.5:1}}
  const k=(y<-.25?1:.66)*tr;wx=Math.sin(yaw)*k;wz=Math.cos(yaw)*k;m=1}
 else if(m>.05){aim=null;const c=Math.cos(yaw),n=Math.sin(yaw);""")
E("m=1;yaw=turn(yaw,Math.atan2(wx,wz),dt*.7)}}else m=0;","m=1;yaw=turn(yaw,Math.atan2(wx,wz),dt*(lucht?1.7:.7))}}else m=0;")
E("const vl=lucht?17:rijdt()?13:8.2;step(q.x+wx*vl*dt,q.z+wz*vl*dt);","const vl=lucht?15:rijdt()?13:8.2;if(!step(q.x+wx*vl*dt,q.z+wz*vl*dt)&&lucht)yaw=turn(yaw,Math.atan2(45-q.x,30-q.z),dt*3);")
E(" if(vliegt()&&!vlTip&&",""" if(lucht&&!auto){if(m>.05)vstil=0;else vstil+=dt;const k=kanLanden(q.x,q.z)&&!bridge(q.x,q.z);if(vstil>(k?LSTIL:4.5))landen()}
 if(vliegt()&&!vlTip&&""")
E("hyp(r.x-q.x,r.z-q.z)<2.7&&Math.abs(r.g.position.y-q.y-1)<4","hyp(r.x-q.x,r.z-q.z)<3.6&&Math.abs(r.g.position.y-q.y-1)<6")
E("const omhoog=()=>","const LSTIL=2.4;const omhoog=()=>")
# meer ringen: een spoor over het water tussen de eilanden
E("m(ISL[0],ISL[1],.5),m(ISL[0],ISL[4],.5),m(ISL[1],ISL[2],.5),m(ISL[2],ISL[3],.5),m(ISL[0],ISL[3],.5),m(ISL[0],HEM,.42),m(ISL[0],HEM,.6),","...[[0,1],[1,2],[2,3],[3,4],[0,4],[0,3],[0,6],[1,6]].flatMap(([a,b])=>[.38,.52,.66].map(k=>m(ISL[a],ISL[b],k))),")
E("r.z-H.position.z)<120;","r.z-H.position.z)<78;")
E("function friends(){","""/* gouden pijl naar de volgende ring, en een groene cirkel op de grond waar je kunt landen */
let ringdoel=null;const wijs=new TH.Group(),cirk=new TH.Mesh(new TH.TorusGeometry(1.5,.14,8,40).rotateX(PI/2),new TH.MeshBasicMaterial({color:'#5dff8a',transparent:true,opacity:.9}));{const g=sub(wijs),e=new TH.Shape([[0,1.15],[.72,.2],[.3,.2],[.3,-.75],[-.3,-.75],[-.3,.2],[-.72,.2]].map(a=>new TH.Vector2(...a)));for(const[k,c,y]of[[1.16,'#2a1f3d',-.05],[1,'#ffcf33',0]])mk(g,new TH.ExtrudeGeometry(e,{depth:.2,bevelEnabled:false}).rotateX(PI/2),c,[0,y,0],[k,k,k],0,'e');bake(g,0);wijs.rotation.order='YXZ';wijs.userData.p=g;wijs.visible=cirk.visible=false;SC.add(wijs,cirk)}
anim.push(t=>{const q=H?.position,aan=scr=='world'&&lucht&&!onder();ringdoel=null;if(aan){let b=1e9;for(const r of ringen){if(r.weg)continue;const d=hyp(r.x-q.x,r.z-q.z),a=Math.atan2(r.x-q.x,r.z-q.z)-yaw,w=d*(1.6-Math.cos(a));if(w<b){b=w;ringdoel=r}}}
 const r=ringdoel;wijs.visible=!!r&&!auto;if(wijs.visible){const a=Math.atan2(r.x-q.x,r.z-q.z);wijs.position.set(q.x+Math.sin(yaw)*1.2,q.y+3.9+Math.sin(t*5)*.12,q.z+Math.cos(yaw)*1.2);wijs.rotation.set(-.95,yaw,0);{const o=wijs.userData.p.rotation;o.y=turn(o.y,a-yaw,.2)}wijs.scale.setScalar(1+Math.sin(t*5)*.06)}
 const k=aan&&kanLanden(q.x,q.z)&&!bridge(q.x,q.z);cirk.visible=!!k;if(k){cirk.position.set(q.x,gy(q.x,q.z)+.18,q.z);cirk.scale.setScalar(1+Math.sin(t*6)*.08)}
 const e=$('vland');e.style.display=aan&&!auto?'inline-flex':'none';if(aan){const s=k?'Landen!':'Naar het eiland!';if(e.dataset.s!=s){e.dataset.s=s;e.innerHTML='<span class="key">✕</span>'+sh('pijl')+'<span>'+s+'</span>'}e.style.setProperty('--v',Math.max(0,Math.min(100,vstil/(k?LSTIL:4.5)*100))+'%')}document.body.classList.toggle('vliegt',!!aan)});
function friends(){""")
E("$('stoei').onclick=daag;","$('stoei').onclick=daag;$('vland').onclick=()=>{if(scr=='world'&&lucht)landen()};")
E("bud.position.copy(P0);bud.rotation.y=H.rotation.y;pose(bud,T,mv)}","bud.position.copy(P0);bud.rotation.y=H.rotation.y;pose(bud,T,mv)}H.rotation.z=rij?bank:0;if(bud)bud.rotation.z=rij?bank:0;if(rij){}")
i=h.index('<button',h.index('id="stoei"')-40);j=h.index("</button>",i)+9;print(h[i:j]);h=h[:j]+'<button class="btn" id="vland" style="display:none"></button>'+h[j:]
E("#lkies{position:absolute;inset:0;","#vland{position:fixed;left:50%;bottom:max(4vh,18px);transform:translateX(-50%);z-index:5;white-space:nowrap;font-size:clamp(20px,3.8vh,32px);min-height:64px;padding:8px 26px;background:linear-gradient(90deg,#7fe39a var(--v,0%),var(--y) 0)}#vland svg{width:38px;height:38px}body.vliegt #spring{display:none!important}\n#lkies{position:absolute;inset:0;")
E("function unstage(){lucht=dal=0;rit=null;","function unstage(){lucht=dal=0;rit=auto=null;bank=vdr=0;")
open(O+'index.html','w').write(h)
# --- beestjesboek: grote plaatjes met schuiven, gevangen beestjes vooraan ---
E("#grid{display:grid;grid-template-columns:repeat(13,minmax(0,1fr));gap:1.6vh;align-content:center;justify-items:center}","#grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;align-content:start;justify-items:center;min-height:0;overflow-y:auto;overscroll-behavior:contain;padding:10px 12px 24px}#grid button:not(.no){order:-1}")
E("#grid button{width:min(100%,14.4vh);","#grid button{width:100%;")
E("#grid{grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;","#grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;")
E("#grid{grid-template-columns:repeat(8,minmax(0,1fr));gap:8px;","#grid{grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;")
E("#grid button{width:min(100%,7.4vh)}","")
open(O+'index.html','w').write(h)
E("if(m<.9){m=0;landen()}","if(m<.9){m=0;q.x=auto[0];q.z=auto[1];landen()}")
E("min-height:0;overflow-y:auto;overscroll-behavior:contain;padding:10px 12px 24px}","min-height:0;overflow-y:auto;overscroll-behavior:contain;padding:16px 16px 24px}")
E(":is(#plist,#tlist){position:absolute;inset:0;padding:13vh max(3vw,calc(50vw - 98vh)) 3vh;display:flex;flex-wrap:wrap;gap:2.4vh;align-content:center;justify-content:center}",":is(#plist,#tlist){position:absolute;inset:13vh 0 0;padding:20px max(90px,calc(50vw - 80vh)) 30px;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:18px;align-content:start;overflow-y:auto;overscroll-behavior:contain;-webkit-mask:linear-gradient(#0000,#000 14px);mask:linear-gradient(#0000,#000 14px)}")
E(":is(#plist,#tlist) button{width:min(5.4vw,12.6vh);",":is(#plist,#tlist) button{width:100%;")
E(":is(#plist,#tlist) button{width:14.5vw}","")
E("inset:58px 84px 0;padding:14px 12px 20px;display:grid;grid-template-columns:repeat(10,","inset:58px 84px 0;padding:14px 12px 20px;display:grid;grid-template-columns:repeat(7,")
E("top:auto;bottom:196px;","top:auto;bottom:224px;")
i=h.index("#lzet{position");j=h.index("}",i);print(h[i:j]);h=h[:i]+h[i:j].replace("top:50%","top:42%")+h[j:]
open(O+'index.html','w').write(h)
