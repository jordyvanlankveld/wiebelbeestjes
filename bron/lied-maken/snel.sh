# snel: laatste patch draaien, tst bouwen met extra namen. gebruik: bash snel.sh p56.py
cd /tmp/claude-0/s/853247216744/scratchpad; python3 $1 >/dev/null && node --check /home/user/wiebelbeestjes/beestjes.js && bash tb2.sh && bash tb3.sh && cp /home/user/wiebelbeestjes/{beestjes,tekenen}.js tst/
[ -f /home/user/wiebelbeestjes/puzzels.js ] && cp /home/user/wiebelbeestjes/puzzels.js tst/
sed -i 's/window.GAME={/window.GAME={icon,foto,pzWie,FOTO,toPuz,toStuk,get pz(){return pz},pzDoel,get roei(){return roei},boten,STG,bootIn,land,free,get lola(){return lola},GI,LO,LIN,hg,gy,tired,evolutie,G,obs,/' tst/index.html
