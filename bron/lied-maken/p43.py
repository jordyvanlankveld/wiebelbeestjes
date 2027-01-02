D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p42.py').read())
h=open(O+'index.html').read()
E("#duik{position:fixed;","#stoei{position:fixed;left:0;top:0;z-index:5;display:none;white-space:nowrap;font-size:clamp(18px,3.3vh,26px);min-height:52px;padding:6px 18px}#stoei svg{width:30px;height:30px}\n#duik{position:fixed;")
E('<div id="duik"></div>','<div id="duik"></div><button class="btn" id="stoei" tabindex="-1"></button>')
i0=h.index(" calm-=dt;if(calm<0)for(const o of mobs){");i1=h.index(" return m>.05}",i0)
h=h[:i0]+""" calm-=dt;let bij=null,bd=1e9;if(calm<0)for(const o of mobs){const d=hyp(o.x-q.x,o.z-q.z),r=o.boss?5.4:o.zee?4.2:3.2;if(d<r&&d<bd){bd=d;bij=o}}if(bij!=dicht){dicht=bij;if(bij){FX.tik();$('stoei').innerHTML='<span class="key">✕</span>'+sh('bump')+'<span>'+(bij.boss?'Reus uitdagen!':'Stoeien!')+'</span>'}}
"""+h[i1:]
E("const jump=()=>{if(!jy){","/* een gevecht begint alleen als je er zelf voor kiest: met ✕, spatie of een tik op de knop */\nlet dicht=null;const daag=()=>{const m=dicht;if(!m||scr!='world'||dk)return false;dicht=null;$('stoei').style.display='none';meet(m);return true};\n$('stoei').onclick=daag;\nconst jump=()=>{if(daag())return;if(!jy){")
E(" water(dt,mv);\n"," water(dt,mv);{const e=$('stoei'),a=scr=='world'&&!dk&&dicht&&mobs.includes(dicht);e.style.display=a?'inline-flex':'none';if(a){const[x,y]=proj(dicht.g,(C[dicht.i].t[1]+.9)*dicht.k);e.style.transform=`translate(${Math.max(120,Math.min(innerWidth-120,x))}px,${Math.max(130,Math.min(innerHeight-60,y))}px) translate(-50%,-50%) scale(${1+Math.sin(T*6)*.04})`}}\n")
E("if(!m.pal&&!m.boss){if((m.wait-=dt)<0)","if(!m.pal&&!m.boss&&m!=dicht){if((m.wait-=dt)<0)")
E("function toTitle(){","function toTitle(){dicht=null;")
open(O+'index.html','w').write(h)
