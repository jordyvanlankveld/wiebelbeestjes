# luistert het hele lied terug in stukjes en vergelijkt met de tekst
import sys,json,difflib,re,soundfile as sf
from hoor import *
f,j,d,n=sys.argv[1],json.load(open(sys.argv[2])),int(sys.argv[3]),int(sys.argv[4]);a,sr=sf.read(f);a=a.mean(1);r=oor('small',1);q=lambda s:re.sub('[^a-z ]','',s.lower());sc=[]
L=sorted(j['regels'],key=lambda r:r[0][0])
sel=[i for i in range(len(L)) if len(sys.argv)<6 or any(k in ' '.join(w[1] for w in L[i]) for k in sys.argv[5].split('|'))]
for i in sel[d::n]:
    t0=L[i][0][0]-.5;t1=min(L[i+1][0][0]-.05 if i+1<len(L) else len(a)/sr,t0+8);z=np.concatenate([a[int(max(0,t0)*sr):int(t1*sr)],np.zeros(sr//2)]);t=' '.join(w[1] for w in L[i]);
    if len(z)<sr or not np.isfinite(z).all() or np.abs(z).max()==0:print('RAAR',t,t0,t1,len(z));continue
    h=hoor(r,z,sr);s=difflib.SequenceMatcher(None,q(t),q(h)).ratio();sc.append(s);print(f'{s:.2f} {t} => {h}',flush=True)
print('GEMIDDELD',round(float(np.mean(sc)),2))
