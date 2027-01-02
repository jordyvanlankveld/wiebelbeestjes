bash /tmp/claude-0/s/853247216744/scratchpad/tb.sh && python3 - <<'PY'
p='/tmp/claude-0/s/853247216744/scratchpad/tst/index.html';h=open(p).read()
h=h.replace("window.GAME={","window.GAME={get zee(){return zee},get dicht(){return dicht},get vorig(){return vorig},get cam(){return cam},AV,TR,T2,doe,KOLK,LIFT,kist,duik,instap,mag,onder,nat,truc,SHk:k=>!!SH[k],PRk:k=>!!(SM2[k]||MINI[k]),key,setBud,tweede,mob,wildZee,get bud(){return bud},camtest(){const c=cam.position,o=obs.filter(o=>!o.g||o.g.visible),d=Math.min(...o.map(o=>hyp(o.x-c.x,o.z-c.z)-o.r));return{d:+d.toFixed(2),zicht:+Math.min(...o.filter(o=>!o.g).map(o=>seg(o.x,o.z,c.x,c.z,E.W.x,E.W.z)-o.r+1)).toFixed(2)}},",1)
open(p,'w').write(h)
PY
