// staat elk beestje overal in? zo niet, dan stopt het bouwen
const fs=require('fs'),vm=require('vm'),O='/home/user/wiebelbeestjes/';const d=JSON.parse(fs.readFileSync(__dirname+'/lied/namen.json')),c={};vm.runInNewContext(fs.readFileSync(O+'liedjes.js','utf8')+fs.readFileSync(O+'stem.js','utf8')+';this.L=LIED;this.S=STEM',c);
const mis=[];const t={};c.L.rap.namen.forEach(n=>t[n[1]]=(t[n[1]]||0)+1);for(const b of d.C){if(t[b.n]!=1)mis.push('rap: '+b.n);if(!c.S[b.n]||!c.S[b.e]||!c.S['doet '+b.m+'!'])mis.push('stem: '+b.n);if(!b.s||!b.e)mis.push('soort/evolutie: '+b.n)}
console.log(d.C.length,'beestjes, ontbreekt:',mis.length?mis:'niets');if(mis.length)process.exit(1)
