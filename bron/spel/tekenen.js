/* Tekenmachine: maakt van elk 3D-beestje een kleurplaat (lijntekening) en pakt die in als A4-pdf.
   Er is geen lijst met tekeningen: alles komt uit C in beestjes.js, dus een nieuw beestje heeft vanzelf een kleurplaat. */
const Tekenmachine=({R,icoon,naam})=>{
/* een nummer is het beestje + 1000 keer de vorm: 0 gewoon, 1 geëvolueerd, 2 met kroon, 3 hoogste vorm */
const kap=(v,a,b)=>Math.max(a,Math.min(b,v)),tik=()=>new Promise(r=>setTimeout(r));
/* ---- 1. beestje van voren in drie lagen: kleur, richting van het vlak, diepte ---- */
let lagen=null;
function kiek(i,N){
 const T=THREE;lagen??={c:new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide,toneMapped:false}),n:new T.MeshNormalMaterial({side:T.DoubleSide}),d:new T.ShaderMaterial({side:T.DoubleSide,uniforms:{a:{value:0},b:{value:1}},vertexShader:'varying float z;void main(){vec4 p=modelViewMatrix*vec4(position,1.);z=-p.z;gl_Position=projectionMatrix*p;}',fragmentShader:'varying float z;uniform float a,b;void main(){float v=clamp((z-a)/(b-a),0.,1.)*255.;gl_FragColor=vec4(floor(v)/255.,fract(v),0.,1.);}'})};
 const sc=new T.Scene(),cam=new T.PerspectiveCamera(20,1,.5,60),o=beast(i%1000,i/1000|0),an=o.userData.an;o.userData.enc=1;
 const rust=()=>{for(let k=0;k<20;k++)an?.(.4+k*.002)};rust();
 /* losse dingen die om het beestje heen draaien, laten we weg */
 {const L=o.children[0]?.children||[],P=L.map(c=>c.position.clone());an?.(1.3);const Q=L.map(c=>c.position.clone());rust();L.forEach((c,k)=>{if(c.isGroup&&(Math.hypot(P[k].x-Q[k].x,P[k].z-Q[k].z)>.45||Math.hypot(c.position.x,c.position.z)>1.3))c.visible=false})}
 sc.add(o);o.updateMatrixWorld(true);const bx=new T.Box3();(function f(x){if(!x.visible)return;if(x.isMesh)bx.union(new T.Box3().setFromBufferAttribute(x.geometry.attributes.position).applyMatrix4(x.matrixWorld));x.children.forEach(f)})(o);
 const m=bx.getCenter(new T.Vector3()),q=bx.getSize(new T.Vector3()),d=Math.max(q.x,q.y,q.z*.8)*3.6;cam.position.set(m.x+d*.2,m.y+d*.13,m.z+d*.96);cam.lookAt(m);lagen.d.uniforms.a.value=d-3.5;lagen.d.uniforms.b.value=d+3.5;
 const rt=new T.WebGLRenderTarget(N,N),uit={},oud=R.getRenderTarget(),al=R.getClearAlpha();R.setClearAlpha(0);R.setRenderTarget(rt);
 for(const k in lagen){sc.overrideMaterial=lagen[k];R.clear();R.render(sc,cam);const b=uit[k]=new Uint8Array(N*N*4);R.readRenderTargetPixels(rt,0,0,N,N,b)}
 R.setRenderTarget(oud);R.setClearAlpha(al);rt.dispose();o.traverse(x=>{if(x.geometry&&x.geometry!=SG&&x.geometry!=SM&&x.geometry!=SL)x.geometry.dispose()});return uit}
/* ---- 2. gereedschap voor zwart-witplaatjes ---- */
function eilandjes(m,W,H){/* aaneengesloten vlekken: nummer per punt en gegevens per vlek */
 const l=new Int32Array(W*H),st=new Int32Array(W*H),V=[null];for(let s=0;s<m.length;s++){if(!m[s]||l[s])continue;const n=V.length;let t=0,a=0,x0=W,x1=0,y0=H,y1=0;st[t++]=s;l[s]=n;while(t){const p=st[--t],x=p%W,y=(p-x)/W;a++;if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;for(let v=-1;v<2;v++)for(let u=-1;u<2;u++){const X=x+u,Y=y+v;if(X<0||Y<0||X>=W||Y>=H)continue;const k=Y*W+X;if(m[k]&&!l[k]){l[k]=n;st[t++]=k}}}V.push({a,x0,x1,y0,y1})}return{l,V}}
function vol(l,n,v,W){/* oppervlak zonder gaatjes */
 const w=v.x1-v.x0+3,h=v.y1-v.y0+3,b=new Uint8Array(w*h),st=[0];b[0]=1;let buiten=0;while(st.length){const p=st.pop(),x=p%w,y=(p-x)/w;buiten++;for(const[u,q]of[[1,0],[-1,0],[0,1],[0,-1]]){const X=x+u,Y=y+q;if(X<0||Y<0||X>=w||Y>=h)continue;const k=Y*w+X;if(b[k])continue;const gx=X+v.x0-1,gy=Y+v.y0-1;if(gx>=0&&gy>=0&&gx<W&&gy*W+gx<l.length&&l[gy*W+gx]==n)continue;b[k]=1;st.push(k)}}return w*h-buiten}
function dikker(m,r,W,H){/* vierkant uitsmeren, zo snel als het kan */
 if(r<1)return m;let a=m;for(const[s,n,q,k]of[[1,W,W,H],[W,H,1,W]]){const o=new Uint8Array(m.length);for(let j=0;j<k;j++){let last=-1e9;const b=j*q;for(let x=0;x<n;x++){if(a[b+x*s])last=x;if(x-last<=r)o[b+x*s]=1}last=1e9;for(let x=n-1;x>=0;x--){if(a[b+x*s])last=x;if(last-x<=r)o[b+x*s]=1}}a=o}return a}
function zachter(m,r,W,H){let a=Float32Array.from(m);for(let ronde=0;ronde<2;ronde++)for(const[s,n,q,k]of[[1,W,W,H],[W,H,1,W]]){const o=new Float32Array(m.length);for(let j=0;j<k;j++){const b=j*q;let t=0;for(let x=-r;x<n;x++){if(x+r<n)t+=a[b+(x+r)*s];if(x-r-1>=0)t-=a[b+(x-r-1)*s];if(x>=0)o[b+x*s]=t/(2*r+1)}}a=o}return a}
/* ---- 3. lijntekening ---- */
function lijn(i,N,dik){
 const{c,n,d}=kiek(i,N),NN=N*N,a=new Uint8Array(NN);for(let p=0;p<NN;p++)a[p]=c[p*4+3]>127?1:0;
 {const{l,V}=eilandjes(a,N,N);let t=0;for(const v of V)if(v)t+=v.a;for(let p=0;p<NN;p++)if(a[p]&&V[l[p]].a<t*.003)a[p]=0}
 let vlak=0;for(let p=0;p<NN;p++)vlak+=a[p];
 const w=new Float32Array(256);for(let k=0;k<256;k++)w[k]=Math.sqrt(k);const Z=p=>(d[p*4]+d[p*4+1]/255)/255*7;
 const randen=(nm,zm)=>{const e=new Uint8Array(NN);let t=0;for(let y=0;y<N-1;y++)for(let x=0;x<N-1;x++){const p=y*N+x,P=p*4;for(const q of[p+1,p+N]){const Q=q*4;if(a[p]!=a[q]){e[p]=1;continue}if(!a[p])continue;
   if(Math.abs(w[c[P]]-w[c[Q]])>1.1||Math.abs(w[c[P+1]]-w[c[Q+1]])>1.1||Math.abs(w[c[P+2]]-w[c[Q+2]])>1.1||Math.abs(Z(p)-Z(q))>zm||(n[P]/127.5-1)*(n[Q]/127.5-1)+(n[P+1]/127.5-1)*(n[Q+1]/127.5-1)+(n[P+2]/127.5-1)*(n[Q+2]/127.5-1)<nm)e[p]=1}t+=e[p]}return[e,t/Math.sqrt(vlak)]};
 /* bij een heel druk beestje (veel stekels, blaadjes of stukjes) tellen kleine knikjes niet mee */
 let[e,druk]=randen(.86,.09);const eerst=druk;if(druk>TEK.druk)[e,druk]=randen(.35,.2);if(druk>TEK.heel)[e,druk]=randen(-2,9);TEK.log?.push([i,+eerst.toFixed(1),+druk.toFixed(1)]);
 {const{l,V}=eilandjes(e,N,N),min=45*N/1800;for(let p=0;p<NN;p++)if(e[p]&&V[l[p]].a<min)e[p]=0}
 /* zwart blijft zwart als het klein is (mond, streepjes) of als het een oog is; grote zwarte vlakken mag je zelf kleuren */
 const ink=new Uint8Array(NN);for(let p=0;p<NN;p++){const P=p*4,r=c[P],g=c[P+1],b=c[P+2];ink[p]=a[p]&&Math.max(r,g,b)<46&&b>r+2&&r>=g?1:0}
 {const{l,V}=eilandjes(ink,N,N),ok=V.map((v,k)=>{if(!v)return 0;const f=v.a/vlak;if(f<.012)return 1;if(f>.13)return 0;const W=v.x1-v.x0+1,H=v.y1-v.y0+1,s=vol(l,k,v,N);return v.a/s<.975&&v.a/s>.7&&s/W/H>.6&&W/H>.5&&W/H<2.4?1:0});for(let p=0;p<NN;p++)if(ink[p]&&!ok[l[p]])ink[p]=0}
 const r=Math.max(1,Math.round(dik/2)),rand=new Uint8Array(NN);for(let p=N;p<NN-N;p++)if(a[p]&&(!a[p-1]||!a[p+1]||!a[p-N]||!a[p+N]))rand[p]=1;
 const v1=dikker(e,r,N,N),v2=dikker(rand,Math.round(r*1.5),N,N),som=new Uint8Array(NN);for(let p=0;p<NN;p++)som[p]=v1[p]|v2[p]|ink[p];
 const z=zachter(som,Math.max(1,Math.round(r*.7)),N,N),bin=dikker(a,Math.round(r*1.5),N,N);
 let x0=N,x1=0,y0=N,y1=0;for(let p=0;p<NN;p++)if(bin[p]){const x=p%N,y=N-1-(p-x)/N;if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}
 x0=Math.max(0,x0-3);y0=Math.max(0,y0-3);x1=Math.min(N-1,x1+3);y1=Math.min(N-1,y1+3);const W=x1-x0+1,H=y1-y0+1,k=document.createElement('canvas');k.width=W;k.height=H;const x=k.getContext('2d'),I=x.createImageData(W,H);
 for(let y=0;y<H;y++)for(let u=0;u<W;u++){const p=(N-1-y-y0)*N+u+x0,q=(y*W+u)*4,t=kap((z[p]-.32)/.36,0,1),g=Math.round(255*(1-t));I.data[q]=I.data[q+1]=I.data[q+2]=g;I.data[q+3]=bin[p]?255:Math.round(255*t)}
 x.putImageData(I,0,0);return k}
/* ---- 4. bladzijde ---- */
const DPI=mm=>Math.round(mm*TEK.dpm);
function blad(W,H){const k=document.createElement('canvas');k.width=DPI(W);k.height=DPI(H);const x=k.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,k.width,k.height);x.scale(k.width/W,k.height/H);x.lineWidth=.9;x.lineJoin=x.lineCap='round';x.strokeStyle='#000';x.imageSmoothingQuality='high';return[k,x]}
const vorm=(x,p,f='#fff')=>{const q=typeof p=='string'?new Path2D(p):p;if(f){x.fillStyle=f;x.fill(q)}x.stroke(q)},rond=(X,Y,a,b=a,h=0)=>{const p=new Path2D();p.ellipse(X,Y,a,b,h,0,7);return p};
const op=(x,X,Y,s,f)=>{x.save();x.translate(X,Y);x.scale(s,s);f();x.restore()};
const D={
 zon:(x,X,Y)=>op(x,X,Y,1,()=>{for(let i=0;i<10;i++){x.save();x.rotate(i*PI/5);vorm(x,'M-2.6-11.5L0-17.5 2.6-11.5z');x.restore()}vorm(x,rond(0,0,9.6));vorm(x,'M-3.6 2.6q3.6 4 7.2 0',0);for(const q of[-3.2,3.2])vorm(x,rond(q,-1.6,.8),'#000')}),
 wolk:(x,X,Y,s=1.1)=>op(x,X,Y,s,()=>vorm(x,'M8 20a7 7 0 0 1 1-14 10 10 0 0 1 18-3 8 8 0 0 1 12 5 6 6 0 0 1-1 12z')),
 bloem:(x,X,Y)=>op(x,X,Y,1.5,()=>{x.lineWidth=.6;vorm(x,'M0 0V16',0);for(let i=0;i<5;i++){const h=i*PI*.4;vorm(x,rond(Math.sin(h)*3.3,-Math.cos(h)*3.3,2.1,2.7,h))}vorm(x,rond(0,0,2))}),
 gras:(x,W,H)=>{let d=`M-2 ${H+3}V${H-17}`;for(let q=-2;q<W+4;q+=8)d+=`Q${q+1} ${H-23} ${q+3} ${H-27}Q${q+5} ${H-22} ${q+8} ${H-17}`;vorm(x,d+`V${H+3}z`)},
 bodem:(x,W,H)=>vorm(x,`M-3 ${H+3}V${H-20}q${W*.12} -12 ${W*.25} -3t${W*.27} -1t${W*.27} 0t${W*.27} 0V${H+3}z`),
 bel:(x,X,Y,r)=>{vorm(x,rond(X,Y,r));vorm(x,`M${X-r*.5} ${Y-r*.1}a${r*.6} ${r*.6} 0 0 1 ${r*.5} ${-r*.45}`,0)},
 vlok:(x,X,Y,r)=>{for(let i=0;i<6;i++){x.save();x.translate(X,Y);x.rotate(i*PI/3);vorm(x,`M0 0V${-r}M0 ${-r*.62}l${r*.26} ${-r*.24}M0 ${-r*.62}l${-r*.26} ${-r*.24}`,0);x.restore()}}};
function titel(x,t,X,Y,mm,k='#fff',br=130){x.save();let s=mm;x.textAlign='center';x.textBaseline='middle';x.font=`900 ${s}px Grandstander,"Comic Sans MS",sans-serif`;const w=x.measureText(t).width;if(w>br)x.font=`900 ${s*=br/w}px Grandstander,"Comic Sans MS",sans-serif`;x.lineWidth=s*.15;x.strokeText(t,X,Y);x.fillStyle=k;x.fillText(t,X,Y);x.restore()}
const past=(x,k,X,Y,W,H,mid)=>{const s=Math.min(W/k.width,H/k.height),w=k.width*s,h=k.height*s;x.drawImage(k,X+(W-w)/2,Y+(H-h)/(mid?2:1),w,h)};
async function klein(i){const m=new Image();m.src=icoon(i);await m.decode();if(m.knip)return m.knip;const k=document.createElement('canvas'),x=k.getContext('2d',{willReadFrequently:true});k.width=m.width;k.height=m.height;x.drawImage(m,0,0);const d=x.getImageData(0,0,k.width,k.height).data;let a=k.width,b=0,c=k.height,e=0;for(let p=3;p<d.length;p+=4)if(d[p]>20){const q=(p>>2)%k.width,r=(p>>2)/k.width|0;a=Math.min(a,q);b=Math.max(b,q);c=Math.min(c,r);e=Math.max(e,r)}const o=document.createElement('canvas');o.width=b-a+1;o.height=e-c+1;o.getContext('2d').drawImage(k,-a,-c);return o}
/* hoeveel vakjes naast elkaar geven de grootste beestjes */
const rooster=(n,W,H)=>{let b=null;for(let k=1;k<=n;k++){const r=Math.ceil(n/k),m=Math.min(W/k,H/r);if(!b||m>b.m)b={k,r,m}}return b};
async function een(i){/* een beestje groot, met een klein voorbeeld in kleur */
 const W=210,H=297,[k,x]=blad(W,H);const l=lijn(i,TEK.groot,7*TEK.groot/1800);await tik();
 const c=C[i%1000],nat=c.s=='water',kou=c.s=='kerst'||c.s=='sneeuw';
 if(nat){D.bodem(x,W,H);[[20,34,8],[34,60,4],[16,92,5],[188,150,5],[178,30,7],[192,48,4],[14,170,4],[196,200,6]].forEach(b=>D.bel(x,...b))}else if(kou){D.bodem(x,W,H);[[24,26,9],[186,26,9],[52,14,5],[158,14,5],[14,84,6],[16,150,5],[196,150,6]].forEach(b=>D.vlok(x,...b))}else{D.zon(x,24,24);D.wolk(x,150,12)}
 if(!nat&&!kou){[14,48,166,196].forEach((b,j)=>D.bloem(x,b,262+j%2*7));D.gras(x,W,H)}
 titel(x,naam(i%1000,i/1000|0),W/2,nat||kou?28:50,18,'#fff',nat||kou?140:180);past(x,l,17,64,176,l.width>l.height*1.25?190:205);
 const V=[162,62,40,42];x.beginPath();x.fillStyle='#fff';const q=new Path2D();q.moveTo(V[0]+4,V[1]);q.arcTo(V[0]+V[2],V[1],V[0]+V[2],V[1]+V[3],4);q.arcTo(V[0]+V[2],V[1]+V[3],V[0],V[1]+V[3],4);q.arcTo(V[0],V[1]+V[3],V[0],V[1],4);q.arcTo(V[0],V[1],V[0]+V[2],V[1],4);q.closePath();x.lineWidth=.7;vorm(x,q);past(x,await klein(i),V[0]+3,V[1]+3,V[2]-6,V[3]-6,1);
 return[{k,W,H}]}
async function veel(t,I,stap){/* een groep: bladzijde om te kleuren en dezelfde bladzijde in kleur; bij heel veel beestjes meer bladzijden */
 const W=297,H=210,uit=[],mx=100,n=Math.ceil(I.length/mx);let af=0;for(let b=0;b<n;b++){const J=I.slice(Math.round(b*I.length/n),Math.round((b+1)*I.length/n)),G=rooster(J.length,W-16,H-32),A=blad(W,H),K=blad(W,H);const cw=(W-16)/G.k,ch=(H-32)/G.r,N=kap(Math.round(G.m*TEK.dpm*1.7),360,1100);
  titel(A[1],t,W/2,14,13);titel(K[1],'Zo zien ze eruit!',W/2,14,12,'#ffcf33');
  for(let j=0;j<J.length;j++){const r=j/G.k|0,inr=Math.min(G.k,J.length-r*G.k),X=8+(j%G.k)*cw+(G.k-inr)*cw/2,Y=25+r*ch,m=Math.min(1.6,G.m*.04);past(A[1],lijn(J[j],N,kap(N/G.m*G.m*.0085,2,8)),X+m,Y+m,cw-2*m,ch-2*m);past(K[1],await klein(J[j]),X+m,Y+m,cw-2*m,ch-2*m);stap?.(++af/I.length);await tik()}
  uit.push({k:A[0],W,H},{k:K[0],W,H})}return uit}
/* ---- 5. pdf: elke bladzijde is een foto van het blad ---- */
async function pdf(B,t){const E=new TextEncoder(),st=[],pl=[];let len=0;const zet=x=>{const u=typeof x=='string'?E.encode(x):x;st.push(u);len+=u.length},ob=(n,x)=>{pl[n]=len;zet(n+' 0 obj\n');[].concat(x).forEach(zet);zet('\nendobj\n')};
 zet('%PDF-1.4\n');ob(1,'<</Type/Catalog/Pages 2 0 R>>');ob(2,`<</Type/Pages/Count ${B.length}/Kids[${B.map((_,i)=>4+i*3+' 0 R').join(' ')}]>>`);ob(3,`<</Title(${t.replace(/[^ -'*-\[\]-~]/g,'')})/Creator(Wiebelbeestjes)>>`);
 for(let i=0;i<B.length;i++){const{k,W,H}=B[i],w=(W*72/25.4).toFixed(2),h=(H*72/25.4).toFixed(2),f=new Uint8Array(await(await new Promise(r=>k.toBlob(r,'image/jpeg',.86))).arrayBuffer()),n=4+i*3,s=`q ${w} 0 0 ${h} 0 0 cm /I Do Q`;
  ob(n,`<</Type/Page/Parent 2 0 R/MediaBox[0 0 ${w} ${h}]/Resources<</XObject<</I ${n+1} 0 R>>>>/Contents ${n+2} 0 R>>`);ob(n+1,[`<</Type/XObject/Subtype/Image/Width ${k.width}/Height ${k.height}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${f.length}>>stream\n`,f,'\nendstream']);ob(n+2,`<</Length ${s.length}>>stream\n${s}\nendstream`)}
 const x=len;zet(`xref\n0 ${pl.length}\n0000000000 65535 f \n`+pl.slice(1).map(p=>String(p).padStart(10,'0')+' 00000 n \n').join('')+`trailer<</Size ${pl.length}/Root 1 0 R/Info 3 0 R>>\nstartxref\n${x}\n%%EOF`);return new Blob(st,{type:'application/pdf'})}
return{een,veel,pdf,lijn}};
/* dpm: punten per millimeter (10 = 254 dpi) */
const TEK={dpm:10,groot:1500,druk:34,heel:36,log:null};
