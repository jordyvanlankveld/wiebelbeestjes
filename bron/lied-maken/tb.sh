cd /tmp/claude-0/s/853247216744/scratchpad && mkdir -p tst && cp /home/user/wiebelbeestjes/*.js /home/user/wiebelbeestjes/*.mp3 tst/ && python3 - <<'PY'
h=open('/home/user/wiebelbeestjes/index.html').read()
open('chk.js','w').write(h[h.rindex('<script>')+8:h.rindex('</script>')])
h=h.replace('R.render(SC,cam)','window.NR||R.render(SC,cam)')
k=h.rindex('\n}\n</script>');h=h[:k]+"\nladen.then(()=>{window.GAME={get H(){return H},get mobs(){return mobs},get S(){return S},get E(){return E},get scr(){return scr},get yaw(){return yaw},meet,free,land,BR,ISL,gy,drop,fill,setYaw:v=>yaw=v,R,C,shot,beast,icon,ix}});"+h[k:]
open('tst/index.html','w').write(h)
PY
node --check chk.js 2>&1 | cut -c1-300 | head -5
