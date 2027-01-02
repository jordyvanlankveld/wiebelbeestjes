# laadscherm met wiebelende beestjes en een balk die echt meeloopt
import base64
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/'
exec(open(D+'p62.py').read())
def E(a,c,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a);h=h.replace(a,c)
E("</style></head><body>","""/* laadscherm: staat er meteen en verbergt alles tot het spel klaar is */
#laad{position:fixed;inset:0;z-index:9500;overflow:hidden;background:linear-gradient(#3d9fe8,#9ad8fb 62%,#d9f3ff);display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:max(5vh,20px) 14px max(4.5vh,20px);transition:opacity .4s}#laad.weg{opacity:0;pointer-events:none}
#laad::before{content:"";position:absolute;left:-20vw;right:-20vw;bottom:-32vh;height:72vh;border-radius:50%;background:linear-gradient(#83d15a,#4c9a34 60%)}#laad>*{position:relative}
#laad .wolk{position:absolute;width:26vw;max-width:260px;aspect-ratio:3;border-radius:99px;background:#fff;opacity:.75;animation:drijf 16s ease-in-out infinite alternate}#laad .wolk::before{content:"";position:absolute;left:24%;bottom:30%;width:44%;aspect-ratio:1;border-radius:50%;background:#fff}
#laadrij{display:flex;align-items:flex-end;justify-content:center;gap:1.6vw;margin-top:auto;margin-bottom:3.5vh}#laadrij span{display:block;transform-origin:50% 100%;animation:hup 1.15s ease-in-out infinite}#laadrij img{display:block;height:min(34vh,20vw,250px);width:auto}
#laadrij span:nth-child(2){animation-delay:-.23s}#laadrij span:nth-child(3){animation-delay:-.46s}#laadrij span:nth-child(4){animation-delay:-.69s}#laadrij span:nth-child(5){animation-delay:-.92s}
#laadbalk{width:min(82vw,620px);height:clamp(30px,6vh,46px);border:5px solid var(--k);border-radius:99px;background:var(--w);overflow:hidden;box-shadow:0 6px 0 #2a1f3d55;flex:none}#laadbalk i{display:block;width:100%;height:100%;border-radius:99px;background:repeating-linear-gradient(115deg,#ffcf33 0 22px,#ffb62e 22px 44px);transform:translateX(-100%);animation:vul 9s cubic-bezier(.12,.7,.3,1) forwards}
#laad #load{margin-top:14px;background:var(--w);border:4px solid var(--k);border-radius:24px;padding:6px 22px;font-size:clamp(19px,3.4vh,28px);font-weight:900;text-align:center}
@keyframes hup{0%,100%{transform:scale(1.07,.92) rotate(0)}28%{transform:translateY(-13%) scale(.96,1.06) rotate(-5deg)}55%{transform:scale(1.07,.92) rotate(0)}78%{transform:translateY(-6%) scale(.98,1.03) rotate(5deg)}}@keyframes vul{to{transform:translateX(-50%)}}@keyframes drijf{to{transform:translateX(9vw)}}
@media(max-aspect-ratio:1/1){#laadrij img{height:min(26vh,33vw)}#laadrij span:nth-child(n+4){display:none}}@media(prefers-reduced-motion:reduce){#laadrij span,#laad .wolk{animation:none}}
</style></head><body><div id="laad" role="status"><b class="wolk" style="left:5vw;top:34vh"></b><b class="wolk" style="right:9vw;top:27vh;animation-delay:-9s"></b><h1>Wiebelbeestjes</h1><div id="laadrij">"""+''.join('<span><img alt="" draggable="false" src="data:image/webp;base64,%s"></span>'%base64.b64encode(open(D+'ld_%d.webp'%i,'rb').read()).decode() for i in(3,1,0,2,4))+"""</div><div id="laadbalk"><i></i></div><p id="load">De eilanden worden gebouwd…</p></div>
<script>addEventListener('error',e=>{const l=document.getElementById('load');if(l&&e.error&&!l.dataset.v)l.textContent='Oeps, dat ging niet goed. Sluit het spel en open het opnieuw.'})</script>
""")
E('<p id="load">Even laden…</p>','')
E("$('load').textContent='Deze browser kan geen 3D","$('load').dataset.v=1;$('load').textContent='Deze browser kan geen 3D")
# plaatjes achter elkaar maken zonder steeds het scherm van maat te laten wisselen
E("return o=>{R.setPixelRatio(1);R.setSize(384,384,false);","return o=>{if(cv.width!=384||cv.height!=384){R.setPixelRatio(1);R.setSize(384,384,false)}")
E("sc.remove(o);vrij(o);size();","sc.remove(o);vrij(o);if(!reeks)size();")
E("const icons={},shot=","let reeks=0;const icons={},shot=")
i=h.index("ui();setKid();fill();who();stage();size();C.forEach((_,i)=>icon(i));$('load').remove();");j=h.index("requestAnimationFrame(loop);",i)+len("requestAnimationFrame(loop);")
rest=h[i:j].split("$('load').remove();")[1]
h=h[:i]+"""/* het laatste stuk van het laden: van elk beestje een plaatje, en de balk loopt mee */
const laden=(async()=>{const L=$('laad'),f=L.querySelector('i'),adem=()=>new Promise(r=>setTimeout(r,0));ui();setKid();fill();who();stage();
 f.style.transform=getComputedStyle(f).transform;f.style.animation='none';const m0=Math.max(.3,1+new DOMMatrix(f.style.transform).m41/(f.offsetWidth||1));f.style.transition='transform .2s linear';$('load').textContent='De beestjes worden wakker…';await adem();
 reeks=1;let t=performance.now();for(let i=0;i<C.length;i++){icon(i);if(performance.now()-t>45){f.style.transform='translateX('+(-100*(1-m0)*(1-(i+1)/C.length))+'%)';await adem();t=performance.now()}}reeks=0;size();
 f.style.transform='none';"""+rest+"""
 await even(260);L.classList.add('weg');await even(420);L.remove()})();"""+h[j:]
open(O+'index.html','w').write(h)
