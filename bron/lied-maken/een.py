# maakt een enkel html-bestand waar alles in zit
import re,base64,json,subprocess
AANTAL=subprocess.run(['node','-e',"const vm=require('vm'),fs=require('fs');const pr=new Proxy(function(){},{get:(t,k)=>k==Symbol.toPrimitive?()=>1:pr,apply:()=>pr,construct:()=>pr,set:()=>true});const c={THREE:pr,Math};vm.runInNewContext(fs.readFileSync('/home/user/wiebelbeestjes/beestjes.js','utf8')+';this.n=C.length',c);console.log(c.n)"],capture_output=True,text=True,check=True).stdout.strip()
D='/tmp/claude-0/s/853247216744/scratchpad/';O='/home/user/wiebelbeestjes/';h=open(O+'index.html').read();b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
def E(a,c):
    global h
    assert h.count(a)==1,a[:80];h=h.replace(a,c)
F=D+'kleur/fnt/package/files/grandstander-latin-%d-normal.woff2'
E('<link href="https://fonts.googleapis.com/css2?family=Grandstander:wght@800;900&display=swap" rel="stylesheet">','<style>'+''.join("@font-face{font-family:Grandstander;font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"%(w,b(F%w)) for w in(800,900))+'</style>')
h=re.sub(r'<meta name="claude:search"[^>]*>\n?','',h)
import sys
U=(sys.argv[1] if len(sys.argv)>1 else 'https://JOUW-ADRES.nl').rstrip('/')+'/'
B='Loop over negen eilanden, vaar, vlieg, duik, puzzel en vang '+AANTAL+' zelfbedachte beestjes. Een vrolijk 3D-spel met een eigen themalied en een rap, voor controller, toetsenbord en muis.'
E('<title>Wiebelbeestjes</title>',f'''<title>Wiebelbeestjes</title>
<meta name="description" content="{B}">
<meta name="robots" content="noindex, nofollow, noarchive, noimageindex">
<!-- voor het plaatje bij delen (WhatsApp enzo): zet hier het echte webadres neer -->
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}wiebelbeestjes-delen.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Een jongen in een gele jas met een roze draakje, een kiwi, een banaan en andere beestjes bij een reuzenrad">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="Wiebelbeestjes">
<meta property="og:title" content="Wiebelbeestjes">
<meta property="og:description" content="{B}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#6fc4f0">
<link rel="icon" type="image/png" href="data:image/png;base64,{b(D+'fav.png')}">
<link rel="apple-touch-icon" href="data:image/png;base64,{b(D+'fav.png')}">''')
for f in('three.min.js','beestjes.js','tekenen.js','liedjes.js','stem.js'):
    s=open(O+f).read();assert '</script' not in s.lower(),f;E(f'<script src="{f}"></script>','<script>\n'+s+'\n</script>')
# online: de geluiden staan ernaast, met de versie in de naam; dan start het spel snel, ook op traag internet
import os,shutil,hashlib,glob
os.makedirs(O+'online',exist_ok=True)
for f in glob.glob(O+'online/*.mp3'):os.remove(f)
NA={}
for f in('stem.mp3','themalied.mp3','beestjesrap.mp3'):
    d=open(O+f,'rb').read();NA[f]=f[:-4]+'-'+hashlib.sha256(d).hexdigest()[:8]+'.mp3';open(O+'online/'+NA[f],'wb').write(d)
i=h.rindex('<script>\n',0,h.index("/* in de versie van een bestand"));w=h[:i]+'<script id="naast">window.NAAST='+json.dumps(NA)+'</script>\n'+h[i:];h=h[:i]+'<script>const BIJ_={'+','.join(f'"{f}":"{b(O+f)}"' for f in('themalied.mp3','beestjesrap.mp3','stem.mp3'))+'};window.BIJ=BIJ_</script>\n'+h[i:]
assert not re.search(r'(src|href)="(?!data:|#)[^"]+\.(js|mp3|css)',h)
import os,shutil
os.makedirs(O+'online',exist_ok=True);open(O+'Wiebelbeestjes.html','w').write(h);open(O+'online/index.html','w').write(re.sub(r'<meta name="robots"[^>]*>\n','',w));shutil.copy(O+'wiebelbeestjes-delen.jpg',O+'online/');print(round(len(h)/1e6,1),'MB')
