import numpy as np,scipy.signal as ss,functools
SR=44100;R=np.random.default_rng(7)
hz=lambda m:440*2**((m-69)/12)
def env(n,a,d,pw=1):t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)**pw
def bp(x,lo,hi,o=2):return ss.sosfilt(ss.butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def hp(x,f,o=2):return ss.sosfilt(ss.butter(o,f,'high',fs=SR,output='sos'),x)
def lp(x,f,o=2):return ss.sosfilt(ss.butter(o,f,'low',fs=SR,output='sos'),x)
T=lambda d:np.arange(int(d*SR))/SR
@functools.lru_cache(None)
def kick(p=1.0):
    t=T(.42);f=48*p+130*np.exp(-t/.028);return np.tanh(1.7*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.13))+.25*hp(R.normal(0,1,len(t)),2500)*np.exp(-t/.004)
@functools.lru_cache(None)
def snare():t=T(.3);return .8*np.sin(2*np.pi*(185+60*np.exp(-t/.02))*t)*np.exp(-t/.07)+.55*bp(R.normal(0,1,len(t)),900,9000)*np.exp(-t/.085)
@functools.lru_cache(None)
def clap():
    t=T(.35);e=sum((t>=d)*np.exp(-np.maximum(0,t-d)/.009) for d in(0,.011,.023))*.7+(t>=.03)*np.exp(-np.maximum(0,t-.03)/.09)*.8;return bp(R.normal(0,1,len(t)),900,5200)*e
@functools.lru_cache(None)
def hat(o=0):t=T(.35 if o else .09);return hp(R.normal(0,1,len(t)),7200,3)*np.exp(-t/(.11 if o else .02))*.5
@functools.lru_cache(None)
def shak():t=T(.1);return bp(R.normal(0,1,len(t)),4500,11000)*np.sin(np.pi*np.minimum(1,t/.09))**2*.3
@functools.lru_cache(None)
def klap():# vingerknip
    t=T(.12);return bp(R.normal(0,1,len(t)),1800,3600)*np.exp(-t/.014)*1.4+.5*np.sin(2*np.pi*2300*t)*np.exp(-t/.012)
@functools.lru_cache(None)
def crash():t=T(2.6);return hp(R.normal(0,1,len(t)),4200)*np.exp(-t/.75)*.4
@functools.lru_cache(None)
def uke(m):# tokkel
    t=T(1.1);f=hz(m);y=0
    for k in range(1,15):
        if f*k<15000:y=y+np.sin(2*np.pi*f*k*(1+.00012*k*k)*t+k)*abs(np.sin(np.pi*k*.21))/k**.9*np.exp(-t/(.42/(1+.32*k)))
    return y*np.minimum(1,t/.002)*.6
@functools.lru_cache(None)
def klok(m):t=T(1.6);f=hz(m);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/d) for r,a,d in((1,.6,.6),(2.76,.28,.22),(5.4,.14,.09),(2,.12,.4)) if f*r<18000)*np.minimum(1,t/.001)
@functools.lru_cache(None)
def bas(m,d):t=T(d+.06);f=hz(m);y=sum(np.sin(2*np.pi*f*k*t)*a for k,a in((1,1),(2,.45),(3,.22),(4,.1)));return np.tanh(1.3*y*np.exp(-t/.55))*np.minimum(1,t/.004)*np.clip((d+.05-t)/.05,0,1)
@functools.lru_cache(None)
def b808(m,d):t=T(d+.08);f=hz(m)*(1+.6*np.exp(-t/.018));return np.tanh(2.1*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.9))*np.minimum(1,t/.003)*np.clip((d+.07-t)/.07,0,1)
def zaag(f,t,top):n=int(min(40,top/f));return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,n+1))
@functools.lru_cache(None)
def koper(m,d):
    t=T(d+.1);f=hz(m);v=1+.004*np.sin(2*np.pi*5.5*t)*np.clip((t-.2)/.2,0,1);ph=np.cumsum(f*v)/SR;b=np.minimum(1,t/.05)*(.55+.45*np.exp(-t/.25))
    y=0
    for k in range(1,18):
        if f*k<9000:y=y+np.sin(2*np.pi*ph*k)/k**.8*b**(k*.42)
    return y*np.minimum(1,t/.012)*np.clip((d+.09-t)/.09,0,1)*.45
@functools.lru_cache(None)
def pad(m,d):t=T(d+.5);y=sum(zaag(hz(m)*q,t,2400) for q in(.9965,1.0035,1.0));return lp(y,1500)*np.clip(t/.25,0,1)*np.clip((d+.5-t)/.5,0,1)*.2
@functools.lru_cache(None)
def pia(m,d):
    t=T(d+.35);f=hz(m);y=sum(np.sin(2*np.pi*f*k*(1+.0003*k*k)*t)*np.exp(-t/(1.1/(1+.5*k)))/k**1.25 for k in range(1,11) if f*k<12000);return y*np.minimum(1,t/.002)*np.clip((d+.35-t)/.3,0,1)*.6
@functools.lru_cache(None)
def piep(m,d):t=T(d+.03);return np.sign(np.sin(2*np.pi*hz(m)*t))*np.exp(-t/.16)*np.clip((d+.03-t)/.03,0,1)*.25
class Band:
    def __init__(s,sec):s.n=int(sec*SR);s.b={}
    def baan(s,k):return s.b.setdefault(k,np.zeros((s.n,2)))
    def zet(s,k,t,y,g=1.0,p=0.0):
        i=int(t*SR);y=np.asarray(y)
        if i<0:y=y[-i:];i=0
        y=y[:max(0,s.n-i)]
        if len(y):b=s.baan(k);b[i:i+len(y),0]+=y*g*np.cos((p+1)*np.pi/4)*1.414;b[i:i+len(y),1]+=y*g*np.sin((p+1)*np.pi/4)*1.414
def galm(x,sec=1.1,toon=5200,seed=3):
    r=np.random.default_rng(seed);t=T(sec*1.6);o=np.zeros_like(x)
    for c in(0,1):
        h=lp(hp(r.normal(0,1,len(t)),320),toon)*np.exp(-t*3.2/sec);h[:int(.012*SR)]=0;h/=np.sqrt((h**2).sum());o[:,c]=ss.fftconvolve(x[:,c],h)[:len(x)]
    return o
def echo(x,d,fb=.35,n=3):
    o=np.zeros_like(x);k=int(d*SR)
    for i in range(1,n+1):o[k*i:]+=(x[:-k*i][:,::-1] if i%2 else x[:-k*i])*fb**i
    return o
def pers(x,dr=-22,ra=3.5,at=.006,rl=.12):# compressor
    m=np.abs(x).max(1) if x.ndim>1 else np.abs(x);q=32;p=m[:len(m)//q*q].reshape(-1,q).max(1);a=np.exp(-q/SR/at);r=np.exp(-q/SR/rl);e=np.zeros(len(p));c=0.
    for i,v in enumerate(p):c=(a if v>c else r)*c+(1-(a if v>c else r))*v;e[i]=c
    db=20*np.log10(e+1e-6);g=10**(-np.maximum(0,db-dr)*(1-1/ra)/20);g=np.interp(np.arange(len(m)),np.arange(len(p))*q,g);return x*(g[:,None] if x.ndim>1 else g)
def piek(x,f,db,q=1.0):
    A=10**(db/40);w=2*np.pi*f/SR;al=np.sin(w)/2/q;b=[1+al*A,-2*np.cos(w),1-al*A];a=[1+al/A,-2*np.cos(w),1-al/A];return ss.lfilter(b,a,x,axis=0)
def stemklank(x):x=np.stack([hp(x[:,c],130) for c in(0,1)],1);x=piek(x,320,-2,.9);x=piek(x,3000,2.5,.8);x=piek(x,8000,3,.6);return pers(x)
def duik(b,ts,d=.16,diep=.45):# muziek even zachter bij de basdrum
    g=np.ones(b.shape[0]);n=int(d*SR);w=1-diep*(1-np.linspace(0,1,n))**1.5
    for t in ts:i=int(t*SR);e=min(len(g),i+n);g[i:e]=np.minimum(g[i:e],w[:e-i]) if e>i else g[i:e]
    return b*g[:,None]
AK={'C':(48,[60,64,67]),'G':(43,[59,62,67]),'Am':(45,[60,64,69]),'F':(41,[60,65,69]),'Dm':(38,[62,65,69]),'E':(40,[59,64,68]),'Em':(40,[59,64,67])}
