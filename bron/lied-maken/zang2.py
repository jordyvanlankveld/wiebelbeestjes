"""Stem zonder uitrekken achteraf: het stemmodel krijgt per klank de gewenste duur mee en spreekt het dan vanzelf op de maat uit.
Zingen: daarna alleen de toonhoogte verleggen met PSOLA (knipt echte trillingen uit de opname, geen namaakstem)."""
import re,json,numpy as np,onnxruntime as ort,scipy.signal as ss,pyworld as pw
SR=44100;KL=re.compile(r'(ɛɪ|œy|ʌʊ|[aɑeɛəiɪoɔuyɵøʏʌœʊæ])ː?')
kernen=lambda ph:[m.span() for m in KL.finditer(ph)]
_m={}
def mod(k):
    if k not in _m:
        o=ort.SessionOptions();o.intra_op_num_threads=1;j=json.load(open(f'm/{k}.json'));_m[k]=(ort.InferenceSession(f'm/{k}.onnx',o),ort.InferenceSession(f'm/{k}.v.onnx',o),j)
    return _m[k]
def ids(k,ph):
    M=mod(k)[2]['phoneme_id_map'];p=M['_'][0];I=[M['^'][0],p];own=[-1,-1]
    for n,c in enumerate(ph):
        if c not in M:raise SystemExit(f'klank {c!r} ontbreekt: {ph}')
        I+=[M[c][0],p];own+=[n,n]
    return I+[M['$'][0]],own+[len(ph)]
def duur(k,ph,ls,nw=.35):
    I,own=ids(k,ph);a,w=mod(k)[0].run(None,{'input':np.array([I],np.int64),'input_lengths':np.array([len(I)]),'scales':np.array([.5,ls,nw],np.float32)});return I,np.array(own),w.squeeze().astype(float)
def spreek(k,I,w,ns=.6):return mod(k)[1].run(None,{'input':np.array([I],np.int64),'input_lengths':np.array([len(I)]),'scales':np.array([ns,1,.4],np.float32),'duur':w.reshape(1,1,-1).astype(np.float32)})[0].squeeze().astype(np.float64)
def hersample(y,r):# r>1: hoger en jonger
    q=round(r*200);return ss.resample_poly(y,400,q)
def psola(x,sr,F):
    """F: functie tijd->toonhoogte (Hz). Ruis (s, t, k) blijft onaangeraakt."""
    f,t=pw.harvest(x,sr,f0_floor=65,f0_ceil=420,frame_period=5);f=pw.stonemask(x,f,t,sr);n=len(x);xl=ss.sosfiltfilt(ss.butter(2,900,'low',fs=sr,output='sos'),x);f0=lambda i:f[min(len(f)-1,int(i/sr*200))]
    mk=[];pr=[];v=f>0;i=0;runs=[]
    while i<len(f):
        if v[i]:
            j=i
            while j<len(f) and v[j]:j+=1
            if j-i>=4:runs.append((int(i*sr/200),min(n-1,int(j*sr/200))))
            i=j
        else:i+=1
    pol=1 if ss.lfilter([1],[1],xl**3).sum()>0 else -1;xx=xl*pol
    y=np.zeros(n);W=np.zeros(n);vo=np.zeros(n,bool)
    for a,b in runs:
        vo[a:b]=True;P=sr/max(60,f0((a+b)//2));c=a+int(np.argmax(xx[a:min(b,a+int(2.2*P))]));M=[c]
        c0=c
        while True:# vooruit
            P=sr/max(60,f0(c) or sr/P);l=int(c+.8*P);r=int(c+1.22*P)
            if r>=b:break
            c=l+int(np.argmax(xx[l:r]));M.append(c)
        c=c0
        while True:
            P=sr/max(60,f0(c) or sr/P);l=int(c-1.22*P);r=int(c-.8*P)
            if l<=a:break
            c=l+int(np.argmax(xx[l:r]));M.insert(0,c)
        M=np.array(M)
        if len(M)<3:vo[a:b]=False;continue
        Pm=np.gradient(M).clip(sr/450,sr/62);s=float(M[0]);
        while s<b:
            i=int(np.argmin(np.abs(M-s)));P=int(Pm[i]);T=sr/F(s/sr);h=int(min(P,max(T,P*.75)) if T<P else P);g0=M[i]-h;g1=M[i]+h
            if g0>=0 and g1<n:
                w=np.hanning(2*h+1)[:-1];p=int(round(s))-h
                if p>=0 and p+2*h<n:y[p:p+2*h]+=x[g0:g1]*w;W[p:p+2*h]+=w
            s+=T
    y=np.where(W>.05,y/np.maximum(W,.55),0)
    m=ss.sosfiltfilt(ss.butter(1,90,'low',fs=sr,output='sos'),vo.astype(float)).clip(0,1);return y*m+x*(1-m)
def maak(k,ph,doel,eind,noten=None,rek=1.5,ls=1.1,r=1.0,seed=0,vib=.16,ns=.6,kort=.34):
    """Klinker i begint precies op doel[i] (s). r = jonger/hoger door iets sneller af te spelen (de duur wordt vooraf aangepast)."""
    ort.set_seed(1000+seed) if hasattr(ort,'set_seed') else None
    K=kernen(ph);assert len(K)==len(doel),(ph,len(K),len(doel));sr=mod(k)[2]['audio']['sample_rate'];FR=256/sr/r
    I,own,w=duur(k,ph,ls);D=[x/FR for x in doel];E=eind/FR;nt=w.copy();grp=lambda a,b:np.where((own>=a)&(own<b))[0]
    pre=np.where(own<K[0][0])[0];kop=nt[pre].sum()
    for i,(a,b) in enumerate(K):
        V=grp(a,b);last=i+1==len(K);C=grp(b,K[i+1][0]) if not last else np.where(own>=b)[0];T=(D[i+1] if not last else E)-D[i];vd,cd=w[V].sum(),w[C].sum();tus=ph[b:K[i+1][0]] if not last else ph[b:]
        gr=[c for c in C if own[c]<len(ph) and own[c]>=0 and ph[own[c]] in ' ,!?.' ];rust=w[gr].sum();mk=cd-rust
        if last:
            nt[V]=w[V]*max(.6,min(rek,(T-mk*.6)/vd));continue
        cm=min(mk,max(3.2*len([c for c in tus if c not in 'ˈˌ ,!?.ː']),T*.46));V2=T-cm
        if gr:
            v2=min(V2-1.0*bool(rust),vd*rek);g=max(0,V2-v2);nt[gr]=0;nt[gr[-1]]=g
        else:v2=V2
        nt[V]=w[V]*v2/vd;cc=[c for c in C if c not in gr]
        if cc and mk>0:nt[cc]=w[cc]*cm/mk
    # afronden zonder verloop
    c=np.concatenate([[0],np.cumsum(nt)]);off=D[0]-kop;fr=off-np.floor(off);q=np.round(c+fr);wi=np.diff(q);t0=np.floor(off)*FR
    y=spreek(k,I,wi,ns)
    if noten is not None:
        N=[z-12*np.log2(r) for z in noten];tb=np.array([(d-np.floor(off))*FR*r for d in D]);te=(E-np.floor(off))*FR*r;te=np.append(tb[1:],te)
        tt=np.arange(0,len(y)/sr+.05,.004);hz=np.full(len(tt),N[0],float)
        for d,z in zip(tb,N):hz[tt>=d-.035]=z
        g=np.hanning(17);hz=np.convolve(np.pad(hz,8,'edge'),g/g.sum(),'valid');vb=np.zeros(len(tt))
        for d,e in zip(tb,te):m=(tt>=d)&(tt<e);vb[m]=np.clip((tt[m]-d-.26)/.3,0,1)
        rn=np.random.default_rng(seed);dr=ss.lfilter([.04],[1,-.96],rn.normal(0,.5,len(tt)));hz=440*2**((hz+vb*vib*np.sin(2*np.pi*5.3*tt+seed)+dr*.35-69)/12)
        y=psola(y,sr,lambda s:float(hz[min(len(hz)-1,int(s/.004))]))
    y=hersample(y,r);return y,t0
def praat(k,ph,ls=1.0,r=1.0,ns=.6):
    I,own,w=duur(k,ph,ls*r);return hersample(spreek(k,I,w,ns),r)
