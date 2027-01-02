// haalt alle namen, aanvallen en uitroepen uit het spel
const fs=require('fs'),vm=require('vm');const O='/home/user/wiebelbeestjes/';const h=fs.readFileSync(O+'index.html','utf8');
const pr=new Proxy(function(){},{get:(t,k)=>k==Symbol.toPrimitive?()=>1:pr,apply:()=>pr,construct:()=>pr,set:()=>true});
const c={THREE:pr,document:pr,window:{},Math,console,performance};c.window=c;vm.createContext(c);vm.runInContext(fs.readFileSync(O+'three.min.js','utf8').slice(0,0)+fs.readFileSync(O+'beestjes.js','utf8')+';this.C_=C;this.SO=SOORT',c);
const g=(a,b)=>{const i=h.indexOf(a);return h.slice(i+a.length,h.indexOf(b,i))};
const AV=vm.runInNewContext(g('const AV=',';\n')),T2=vm.runInNewContext('('+g('const T2=',';\n')+')');
const W=[...g('const W=[','];').matchAll(/n:'([^']+)'/g)].map(m=>m[1]);
console.log(JSON.stringify({C:c.C_.map(x=>({n:x.n,e:x.e.n,top:x.top,m:x.m,s:x.s,p:x.p,roep:x.roep,na:x.na,lach:x.lach,maat:x.maat,twee:x.twee&&{m:x.twee.m,na:x.twee.na},pal:x.pal,kade:x.kade,zee:x.zee,w:x.w,huis:x.huis,f:x.f})),AV,T2,W}))
