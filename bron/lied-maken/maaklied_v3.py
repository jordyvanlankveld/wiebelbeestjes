import sys,json,subprocess
from concurrent.futures import ProcessPoolExecutor
from klank import *;from zang2 import maak,praat,kernen
from tekst import *
import soundfile as sf
PIM='nl_NL-pim-medium';NAT='nl_BE-nathalie-medium';RON='nl_NL-ronnie-medium';RDH='nl_BE-rdh-medium'
def job(a):
    f,ar,kw=a;return maak(*ar,**kw) if f=='m' else (praat(*ar,**kw),0)
def rend(J):
    with ProcessPoolExecutor(4) as p:return list(p.map(job,J,chunksize=2))
def klaar(B,mix,naam,sec,doel=3.5):
    VK=[k for k in('stem','koor','praat') if k in B.b];v=B.b['stem']*mix['stem'];m=sum(B.b[k]*mix[k] for k in B.b if k not in VK+['galm'] and k in mix);ac=np.abs(v).max(1)>.02;q=10**((doel-20*np.log10(np.sqrt((v[ac]**2).mean()/(m[ac]**2).mean())))/20)
    for k in VK:B.b[k]=B.b[k]*q
    B.b['galm']=B.b['galm']*q**.7
    o=sum(B.b[k]*g for k,g in mix.items() if k in B.b);o=piek(o,9000,4,.5);o=o/np.sqrt((o**2).mean())*10**(-15/20);o=np.tanh(pers(o,-9,2.2,.01,.15)*1.15)
    f=int(1.6*SR);n=int(sec*SR);o=o[:n];o[-f:]*=np.linspace(1,0,f)[:,None]**1.5;o*=.89/np.abs(o).max();sf.write(naam+'.wav',o,SR)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',naam+'.wav','-b:a','112k','-map_metadata','-1',naam+'.mp3'],check=True)
    v=sum(B.b[k]*mix[k] for k in('stem','koor','praat') if k in B.b)[:n];m=sum(B.b[k]*mix[k] for k in B.b if k not in('stem','koor','praat','galm') and k in mix)[:n];ac=np.abs(v).max(1)>.02;print(naam,'sec',sec,'stem/muziek dB',round(20*np.log10(np.sqrt((v[ac]**2).mean()/(m[ac]**2).mean())),1));sf.write(naam+'_stem.wav',v/np.abs(v).max()*.8,SR)
def thema():
    b=60/126;h=b/2;bar=4*b;TR=-5;V=4;plan=[('i',4),('V1',8),('R',16),('t',2),('V2',8),('R',16),('S',4)];B=Band(63*bar);J=[];wie=[];regels=[];ak={};x0=0;deel=[]
    for d,n in plan:
        deel.append((d,x0,n));t0=x0*bar
        L={'V1':V1,'V2':V2,'R':REF,'S':REF[6:]}.get(d,[])
        for r,(t,ph,o,nt,c) in enumerate(L):
            s=t0+r*2*bar;ts=[s+q*h for q in o];e=s+16*h if o[-1]>12 else s+(o[-1]+3)*h;e=min(e,s+15.6*h);no=[z+TR for z in nt];ak[x0+r*2],ak[x0+r*2+1]=c
            J.append(('m',(PIM,ph,ts,e,[z-12 for z in no]),dict(rek=9,r=1.05,seed=len(J))));wie.append(('stem',1,0))
            if d in'RS':
                for q,(k,fo,oct,p,g) in enumerate([(NAT,1.24,0,-.65,.34),(NAT,1.16,0,.65,.3),(RON,1.04,-12,.4,.3),(RDH,1.1,-3,-.35,.2)]):
                    # derde stem: onderstem in de toonladder
                    n2=no if oct==0 else [z-12 for z in no] if oct==-12 else [z+TR-12-(3 if z%12 in(0,5,7) else 4) for z in nt]
                    J.append(('m',(k,ph,[z+.01*(q-1.5) for z in ts],e,n2),dict(rek=9,r=fo,seed=91+len(J))));wie.append(('koor',g,p))
            i=0;w=[]
            for a,z in zip(t.split(),ph.split()):w.append([round(ts[i],3),a]);i+=len(kernen(z))
            assert i==len(ts),(t,i,len(ts));regels.append(w)
        x0+=n
    for d,c in((0,['C','Am','F','G']),(3,['F','G'])):
        for i,q in enumerate(c):ak[deel[d][1]+i]=q
    tot=x0
    # intro-roep
    for k,(fo,p) in enumerate(((1.1,-.4),(1.25,.4),(1.0,0))):J.append(('m',((NAT,PIM,RON)[k],'hˈeː!',[deel[0][1]*bar+15*h],deel[0][1]*bar+17*h),dict(rek=2,r=(1.25,1.1,1.0)[k])));wie.append(('koor',.4,p))
    KS=[]
    for d,s,n in deel:
        for m in range(s,s+n):
            t=m*bar;c=ak.get(m,'C');vol=d in'RS' and d!='S' or d=='S'
            for hf in(0,1):
                cc=c.split('/')[min(hf,len(c.split('/'))-1)];ro,ch=AK[cc];th=t+hf*2*b;ch=[z+TR for z in ch]
                for q in range(4):# ukelele: neer neer op op
                    if q in(0,1,3) or vol:
                        for z,m2 in enumerate((ch if q%2==0 else ch[::-1])+([ch[0]+12] if q%2==0 else [])):B.zet('uke',th+q*h+z*.011+(.012 if q%2 else 0),uke(m2),.20 if q%2==0 else .13,-.3)
                r=ro+TR
                for q,m2 in((0,r),(2,r+7 if hf else r),(3,r+(12 if hf else 7))):
                    if not(d=='i' and m<s+2):B.zet('bas',th+q*h,bas(m2 if m2<52 else m2-12,h*(1.7 if q==0 else .85)),.5)
                if vol:
                    for m2 in ch:B.zet('pad',th,pad(m2,2*b),.10,.0)
                    for q in(1,3):
                        for m2 in ch:B.zet('pia',th+q*h,pia(m2+12,h*.5),.12,.35)
            if d=='i' and m<s+2:
                for q in(1,3):B.zet('dr',t+q*b,klap(),.45,.2)
            else:
                ks=(0,4,5) if d[0]=='V' else (0,2,4,6) if vol else (0,4)
                for q in ks:B.zet('dr',t+q*h,kick(),.62);KS.append(t+q*h)
                for q in(2,6):B.zet('dr',t+q*h,clap(),.42 if vol else .26,-.1);B.zet('dr',t+q*h,snare(),.3 if vol else .17)
                for q in range(8):B.zet('dr',t+q*h,hat(1 if vol and q%2 else 0),.16 if q%2 else .11,.25)
                if vol:
                    for q in range(16):B.zet('dr',t+q*h/2,shak(),.12+.08*(q%4==2),-.4)
            if m==s+n-1 and d in('i','V1','t','V2'):
                for q in range(4):B.zet('dr',t+(12+q)*h/2,snare(),.16+.07*q)
        if d in('R','V1','V2','S'):B.zet('dr',s*bar,crash(),.34 if d in'RS' else .18,.1)
        # klokkenspel: intro en tussenspel melodie, refrein antwoordjes
        if d in('i','t'):
            M=[(0,67),(1,67),(2,69),(4,67),(8,72),(9,72),(10,71),(12,69),(16,69),(18,72),(20,69),(22,72),(24,71),(26,74),(28,79)] if d=='i' else [(0,69),(2,72),(4,69),(6,72),(8,71),(10,74),(12,79)]
            for q,m2 in M:B.zet('klok',s*bar+q*h,klok(m2+12+TR),.3,.25);B.zet('fl',s*bar+q*h,koper(m2+TR,h*.9),.13,-.3)
        if d=='R':
            for r in range(8):
                for q,m2 in((13,76),(14,79),(15,84)):B.zet('klok',(s+r*2)*bar+q*h,klok(m2+TR),.2,.4)
                for q in(0,3,6):
                    for m2 in AK[ak[s+r*2].split('/')[0]][1]:B.zet('fl',(s+r*2)*bar+q*h,koper(m2+TR,h*.6),.06,.3)
    # slot
    e=tot*bar
    for z,m2 in enumerate((48,60,64,67,72)):B.zet('uke',e+z*.02,uke(m2+TR),.35,-.2);B.zet('pia',e,pia(m2+TR,1.8),.2);B.zet('fl',e,koper(m2+TR,.5),.1)
    B.zet('dr',e,kick(),.7);B.zet('dr',e,crash(),.4);B.zet('bas',e,bas(36+TR,1.4),.5)
    for z,m2 in enumerate((72,76,79,84,88)):B.zet('klok',e+.12*z+.1,klok(m2+TR),.25,.3)
    for (y,t0),(k,g,p) in zip(rend(J),wie):B.zet(k,t0,y/ (np.sqrt((y**2).mean())+1e-6)*.09,g,p)
    B.b['stem']=stemklank(B.b['stem']);B.b['koor']=stemklank(B.b['koor'])
    B.b['galm']=galm(B.b['stem']*.8+B.b['koor']*1.1,1.0)*.16+galm(B.b['klok']+B.b['uke']*.3+B.b['pia']*.5,1.4)*.2+echo(B.b['stem'],b*.75,.28,2)*.35
    for k in('uke','bas','pad','pia'):B.b[k]=duik(B.b[k],KS,.14,.35)
    for k in('uke','pad','fl','pia'):B.b[k]=piek(B.b[k],2600,-5,.7)
    klaar(B,dict(stem=2.5,koor=.95,dr=.62,bas=.55,uke=.85,pad=.7,pia=.7,klok=.6,fl=.7,galm=1),'themalied',e+3.2,6)
    return dict(bpm=126,duur=round(e+3.2,2),regels=regels)
def rap():
    rph='';rts=[]
    b=60/104;z16=b/4;bar=4*b;sw=lambda q:q*z16+(z16*.16 if q%2 else 0)
    J=[];wie=[];regels=[];namen=[];m=4;deel=[('i',0,4)];cur=[];txt=[]
    def hook(m0,laatste):
        for i,(t,ph,nt) in enumerate(HOOK):
            s=(m0+i)*bar;ts=[s+q*z16 for q in(0,2,4,6,8,10,12)];e=s+14.6*z16
            for q,(k,fo,p,g,oc) in enumerate([(PIM,1.06,0,1.0,-12),(NAT,1.24,-.7,.4,0),(NAT,1.15,.7,.34,0),(RON,1.03,.3,.4,-12),(RDH,1.1,-.3,.3,-12)]):J.append(('m',(k,ph,[x+.009*(q-2)*(q>0) for x in ts],e,[x+oc for x in nt]),dict(rek=9,r=fo,seed=len(J),vib=.05)));wie.append(('koor' if q else 'stem',g,p))
            n=0;w=[]
            for a,z in zip(t.split(),ph.split()):w.append([round(ts[n],3),a]);n+=len(kernen(z))
            assert n==7,(t,n);regels.append(w)
            for k,(sk,fo,p) in enumerate(((RON,1.08,-.7),(NAT,1.25,.7))):J.append(('m',(sk,'hˈeː!',[s+14*z16],s+15.7*z16),dict(rek=1.8,r=fo)));wie.append(('koor',.3,p))
    for x in VERS:
        if x=='HOOK':hook(m,0);deel.append(('H',m,4));m+=4
        elif x=='/':
            J.append(('m',(PIM,rph+'!',rts,rts[-1]+2.3*z16),dict(rek=1.45,ls=1.1,r=1.07,seed=len(J),ns=.667)));wie.append(('stem',1,0));rph='';rts=[]
            txt=sorted(cur,key=lambda c:c[0]);regels.append([[round(a,3),c] for a,c in txt]);cur=[];
            if deel[-1][0]=='V' and deel[-1][1]+deel[-1][2]==m:deel[-1]=('V',deel[-1][1],deel[-1][2]+2)
            else:deel.append(('V',m,2))
            m+=2
        else:
            nm=isinstance(x,list);ph=N[x[0]] if nm else x[1];o=[x[1]+q for q in (PS.get(x[0]) or P[len(kernen(ph))])] if nm else x[2];s=m*bar;ts=[s+sw(q) for q in o];e=ts[-1]+2.3*z16
            rph+=(', ' if rph else '')+ph;rts+=ts;cur.append((ts[0] if nm is False else s+sw(x[1]),x[0]))
            if nm:namen.append([round(s+sw(x[1]),3),x[0]])
            # dubbel op het laatste woord van de regel
            if o[-1]>=26 or x[0]=='Jona!':
                for k,(sk,fo,p) in enumerate(((NAT,1.18,-.6),(RON,1.02,.6))):J.append(('m',(sk,ph+'!',[z+.012*(k+1) for z in ts],e),dict(rek=1.5,r=fo,seed=len(J))));wie.append(('koor',.4,p))
    tot=m;deel.append(('o',m,3));B=Band((tot+5)*bar)
    PR=[(1*bar+.3*b,'jˈoː! dˈɪt ɪs də rˈɛp fɑn jˈoːnaː!','Yo! Dit is de rap van Jona!'),(2*bar+2.2*b,'zˈɛs ɛn zˈeːvəntəx bˈeːstʲəs! dˈaːr ɣˈaːn ʋə!','Zesenzeventig beestjes! Daar gaan we!'),((tot)*bar+.2*b,'pfˈuː! zˈɛs ɛn zˈeːvəntəx! ɪk bɛn hˈeːləmaːl bˈœytən ˈaːdəm!','Pfoe! Zesenzeventig! Ik ben helemaal buiten adem!')]
    for t,ph,tx in PR:J.append(('p',(PIM,ph,1.0,1.07),{}));wie.append(('praat',t,tx));
    regels.extend([[round(t,3),tx]] for t,_,tx in PR)
    KS=[];G=[('Am',45),('Am',45),('F',41),('G',43)];ri=[(0,69),(3,72),(6,76),(8,74),(11,72),(14,69)]
    for d,s,n in deel:
        for q0 in range(n):
            mm=s+q0;t=mm*bar;k4=mm%4;c,ro=G[k4];ch=AK[c][1];vol=d=='H'
            if d=='o' and q0>0:continue
            if d=='o':
                B.zet('dr',t,kick(),.8);B.zet('dr',t,crash(),.35);B.zet('bas',t,b808(33,2.0),.6);[B.zet('kop',t,koper(x,.35),.16) for x in(57,64,69,72)];continue
            fill=q0==n-1;dun=d=='i' and q0<2
            if not dun:
                for q in((0,6,7,10) if k4%2==0 else(0,3,8,10)):B.zet('dr',t+sw(q),kick(.95),.72);KS.append(t+sw(q));
                for q,l in(((0,5.5),(6,1),(7,2.5),(10,5)) if k4%2==0 else((0,2.6),(3,4),(8,2),(10,5))):B.zet('bas',t+sw(q),b808(ro-12+(12 if q==7 else 0),l*z16),.52)
            for q in(4,12):B.zet('dr',t+sw(q),clap(),.55);B.zet('dr',t+sw(q),snare(),.35)
            for q in range(16):
                if q%2==0 or (q in(7,15) and k4 in(1,3)):B.zet('dr',t+sw(q),hat(1 if q==14 else 0),.17 if q%4==2 else .12,.25)
            if k4==3:[B.zet('dr',t+(14+x/3)*z16,hat(0),.13,.3) for x in range(6)]
            for q,m2 in ri:# rijtje: klein getokkel
                mm2=m2 if c=='Am' else {69:69,72:72,76:77,74:74}[m2] if c=='F' else {69:67,72:71,76:74,74:74}[m2]
                B.zet('tok',t+sw(q),uke(mm2),.32 if not vol else .2,-.35);B.zet('tok',t+sw(q),piep(mm2+12,.1),.10,.4)
            for x in ch:B.zet('pad',t,pad(x-12 if x>64 else x,bar),.10 if not vol else .15)
            if vol or d=='i' and q0>=2:
                for q,l in((0,1.5),(3,1.5),(6,2),(14,1.6)):
                    for x in ch:B.zet('kop',t+sw(q),koper(x,l*z16),.10,.2)
            if fill and not vol:
                for q in(12,13,14,15):B.zet('dr',t+q*z16,snare(),.18+.06*(q-12))
        if d in'HV':B.zet('dr',s*bar,crash(),.3,.1)
    # effectjes die bij de tekst horen
    dl=dict((a[1],a[0]) for r in regels for a in r)
    for tx in('Boem! Boem!',):
        for q in(0,4):B.zet('dr',dl[tx]+q*z16,b808(28,.5),.5);B.zet('dr',dl[tx]+q*z16,crash(),.25)
    out=rend(J)
    for (y,t0),w in zip(out,wie):
        g=.09/(np.sqrt((y**2).mean())+1e-6)
        if w[0]=='praat':B.zet('praat',w[1],y*g,1);print('praat',w[2],round(w[1],2),'tot',round(w[1]+len(y)/SR,2),'maat',round((w[1]+len(y)/SR)/bar,2))
        else:B.zet(w[0],t0,y*g,w[1],w[2])
    for k in('stem','koor','praat'):B.b[k]=stemklank(B.b[k])
    B.b['galm']=galm(B.b['stem']*.45+B.b['koor']+B.b['praat']*.5,.7)*.13+galm(B.b['tok']+B.b['kop'],1.0)*.15+echo(B.b['koor'],b*.75,.3,2)*.4
    for k in('bas','pad','kop','tok'):B.b[k]=duik(B.b[k],KS,.15,.4)
    for k in('tok','pad','kop'):B.b[k]=piek(B.b[k],2600,-5,.7)
    klaar(B,dict(stem=2.7,koor=.95,praat=2.5,dr=.62,bas=.6,tok=.6,pad=.6,kop=.62,galm=1),'beestjesrap',(tot+2.6)*bar,4.5)
    regels.sort(key=lambda r:r[0][0]);return dict(bpm=104,duur=round((tot+2.6)*bar,2),regels=regels,namen=sorted(namen))
if __name__=='__main__':
    k=sys.argv[1];json.dump({'thema':thema,'rap':rap}[k](),open(k+'.json','w'),ensure_ascii=False);print(k,'klaar')
