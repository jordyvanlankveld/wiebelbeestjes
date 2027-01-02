import re,numpy as np,pyworld as pw,scipy.signal as ss
from stem import spreek
SR=44100
KL=re.compile(r'(ɛɪ|œy|ʌʊ|[aɑeɛəiɪoɔuyɵøʏʌœʊ])ː?')
KLINK=set('aɑeɛəiɪoɔuyɵøʏʌœʊː')
def kernen(ph):return [m.span() for m in KL.finditer(ph)]
def maak(k,ph,doel,eind,noten=None,rek=1.5,ls=1.0,pitch=1.0,leven=1.25,formant=1.0,seed=0,vib=1,kracht=1.35,mede=1.5):
    """Laat stem k de klanken ph zingen (noten) of rappen: klinker i begint precies op doel[i] (sec). Geeft geluid op 44,1 kHz en de starttijd."""
    import onnxruntime;K=kernen(ph);assert len(K)==len(doel),(ph,len(K),len(doel))
    a,sr,seg,tot=spreek(k,ph,ls);fp=5.0
    f,t=pw.harvest(a,sr,f0_floor=60,f0_ceil=500,frame_period=fp);f=pw.stonemask(a,f,t,sr);sp=pw.cheaptrick(a,f,t,sr);ap=pw.d4c(a,f,t,sr)
    B=[(seg[x][1],seg[y-1][2]) for x,y in K]
    # stukjes: (bron begin, bron eind, doel begin, doel eind); None = stilte
    st=[];o0=seg[0][1];kop=min(B[0][0]-o0,.2);st.append((B[0][0]-kop,B[0][0],doel[0]-kop,doel[0]))
    for i,(b,e) in enumerate(B):
        nx=B[i+1][0] if i+1<len(B) else seg[-1][2];T=(doel[i+1] if i+1<len(B) else eind)-doel[i];vd=e-b;cd=nx-e;last=i+1==len(B)
        tus=ph[K[i][1]:K[i+1][0]] if not last else ph[K[i][1]:]
        cd2=min(cd,max(.045,min(.24,T*.5)));V=T-cd2;gat=0
        if V>vd*rek and (' ' in tus or last):gat=V-vd*rek;V=vd*rek
        if last and noten is None:pass
        d=doel[i];st.append((b,e,d,d+V))
        if ' ' in tus:
            w=K[i][1]+tus.index(' ');m=seg[w][1];m2=seg[w][2];r=cd2/cd if cd>0 else 1
            if gat==0:st.append((e,nx,d+V,d+V+cd2))
            else:
                st.append((e,m,d+V,d+V+(m-e)*r));st.append((m,nx,d+T-(nx-m)*r,d+T))
        elif cd>0:st.append((e,nx,d+V,d+V+cd2))
    t0=st[0][2];t1=st[-1][3]+.03;n=int((t1-t0)*1000/fp)+1;src=np.zeros(n);aan=np.zeros(n)
    for s0,s1,d0,d1 in st:
        i0=int(np.ceil((d0-t0)*1000/fp));i1=min(n,int(np.ceil((d1-t0)*1000/fp)))
        if i1>i0:src[i0:i1]=(s0+(np.arange(i0,i1)*fp/1000+t0-d0)/max(d1-d0,1e-6)*(s1-s0))*1000/fp;aan[i0:i1]=1
    src=np.clip(src,0,len(f)-1.001);i=src.astype(int);w=(src-i)[:,None]
    S=np.exp(np.log(sp[i])*(1-w)+np.log(sp[i+1])*w);A=ap[i]*(1-w)+ap[i+1]*w;v0=f[np.round(src).astype(int)]
    tt=np.arange(n)*fp/1000+t0;kl=np.zeros(n,bool)
    for (b,e),(s0,s1,d0,d1) in zip(B,[x for x in st if any(abs(x[0]-q[0])<1e-9 and abs(x[1]-q[1])<1e-9 for q in B)]):kl|=(tt>=d0+.012)&(tt<d1-.008)
    if noten is not None:
        hz=np.zeros(n)
        for j,d in enumerate(doel):hz[tt>=d-.03]=noten[j]
        hz[tt<doel[0]-.03]=noten[0];g=np.hanning(13);hz=np.convolve(np.pad(hz,6,'edge'),g/g.sum(),'valid')
        vb=np.zeros(n)
        for j,d in enumerate(doel):
            e=doel[j+1] if j+1<len(doel) else eind
            m=(tt>=d)&(tt<e);vb[m]=np.clip((tt[m]-d-.22)/.25,0,1)*.32*vib
        rng=np.random.default_rng(seed);dr=np.cumsum(rng.normal(0,.012,n));dr-=np.convolve(dr,np.ones(80)/80,'same')
        hz=440*2**((hz+vb*np.sin(2*np.pi*5.6*tt+seed)+dr-69)/12)*pitch;F0=np.where((v0>0)|kl,hz,0)
        A=np.where(kl[:,None],np.minimum(A,.35+.6*A**2),A)
    else:
        med=np.median(f[f>0]);vv=np.interp(np.arange(n),np.where(v0>0)[0],v0[v0>0]);r=(vv/med)**leven
        for j,d in enumerate(doel):  # klemtoon omhoog
            if ph[max(0,K[j][0]-4):K[j][0]].find('ˈ')>=0:r*=1+.10*np.exp(-((tt-d-.05)/.07)**2)
        F0=np.where((v0>0)|kl,med*pitch*r,0)
    if formant!=1:
        q=np.arange(S.shape[1])/formant;q=np.clip(q,0,S.shape[1]-1.001);b=q.astype(int);x=q-b;S=np.exp(np.log(S[:,b])*(1-x)+np.log(S[:,b+1])*x);A=A[:,b]*(1-x)+A[:,b+1]*x
    mk=np.convolve(np.pad(((~kl)&(aan>0)).astype(float),3,'edge'),np.ones(7)/7,'valid');S=S*(1+mk[:,None]*(mede**2-1))  # medeklinkers wat harder
    S=S*(np.convolve(np.pad(aan,2,'edge'),np.ones(5)/5,'valid')[:,None]**2+1e-9)
    y=pw.synthesize(np.ascontiguousarray(F0),np.ascontiguousarray(S),np.ascontiguousarray(np.clip(A,1e-6,1)),sr,fp)
    # medeklinkers zonder stem (p t k s f) rechtstreeks uit de opname, die zijn veel scherper
    un=(F0==0)&(aan>0);h=sr*fp/1000;y=y[:int(n*h)];i=0
    while i<n:
        if un[i]:
            j=i
            while j<n and un[j] and (j==i or 0<=src[j]-src[j-1]<4):j+=1
            j=max(j,i+1)
            if j-i>=3:
                L=int((j-i+1)*h);e1=int(min(src[min(j,n)-1]+1,len(f))*h);b1=max(0,e1-L);z=a[b1:e1]*kracht;q=int(i*h)-int(h*.5);q=max(0,q);z=z[:max(0,len(y)-q)]
                if len(z)>80:
                    w=np.ones(len(z));m=min(66,len(z)//3);w[:m]=np.linspace(0,1,m);w[-m:]=np.linspace(1,0,m);y[q:q+len(z)]=y[q:q+len(z)]*(1-w)+z*w
            i=j
        else:i+=1
    y=ss.resample_poly(y,SR//50,sr//50)
    return y,t0
def praat(k,ph,ls=1.0,pitch=1.0,leven=1.3,formant=1.0):
    a,sr,seg,_=spreek(k,ph,ls);f,t=pw.harvest(a,sr);sp=pw.cheaptrick(a,f,t,sr);ap=pw.d4c(a,f,t,sr);m=np.median(f[f>0]);F=np.where(f>0,m*pitch*(np.maximum(f,1)/m)**leven,0)
    if formant!=1:
        q=np.clip(np.arange(sp.shape[1])/formant,0,sp.shape[1]-1.001);b=q.astype(int);x=q-b;sp=np.ascontiguousarray(np.exp(np.log(sp[:,b])*(1-x)+np.log(sp[:,b+1])*x))
    return ss.resample_poly(pw.synthesize(F,sp,ap,sr),SR//50,sr//50)
