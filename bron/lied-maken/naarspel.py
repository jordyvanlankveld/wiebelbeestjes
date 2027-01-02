# teksten met tijden -> liedjes.js, muziek -> mp3 naast het spel
import json,shutil
D='/tmp/claude-0/s/853247216744/scratchpad/lied/';O='/home/user/wiebelbeestjes/'
t,r=(json.load(open(D+k+'.json')) for k in('thema','rap'))
F=lambda L:',\n'.join('  '+json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in L)
nm={n for _,n in r['namen']}
R=[[[a,w+(',' if w in nm and i<len(x)-1 and not x[i+1][1].startswith(('en','die')) else '')] for i,(a,w) in enumerate(x)] for x in r['regels']]
open(O+'liedjes.js','w').write('/* De liedjes: per regel de woorden met hun tijd in seconden. In de rap staat bij namen wanneer elk beestje genoemd wordt. */\nconst LIED={\nthema:{f:"themalied.mp3",n:"Themalied",bpm:%s,duur:%s,regels:[\n%s]},\nrap:{f:"beestjesrap.mp3",n:"Beestjesrap",bpm:%s,duur:%s,regels:[\n%s],\n namen:%s}};\n'%(t['bpm'],t['duur'],F(sorted(t['regels'],key=lambda x:x[0][0])),r['bpm'],r['duur'],F(R),json.dumps(r['namen'],ensure_ascii=False,separators=(',',':'))))
for f in('themalied.mp3','beestjesrap.mp3'):shutil.copy(D+f,O+f)
