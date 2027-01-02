"""Controleert de rap: rijmen de regels per twee, staat elk beestje er precies één keer in en vallen er geen lettergrepen over elkaar?"""
import re
from tekst import *
from zang2 import kernen
K=r'(?:ɛɪ|œy|ʌʊ|ɑu|[aɑeɛiɪoɔuʊyʏøœəɵʌɐ])ː?';eind=lambda p:re.findall(K+r'[^aɑeɛiɪoɔuʊyʏøœəɵʌɐː]*$',re.sub('[ˈˌ !?.,]','',p))[0].replace('iːr','ir')
R=[];r=[];fout=0
for x in VERS:
    if x=='HOOK':R.append(None)
    elif x=='/':R.append(r);r=[]
    else:r.append(x)
paar=[];namen=[]
for r in R:
    if r is None:assert not paar,'losse regel voor het refrein';print();continue
    bezet=[]
    for x in r:
        nm=isinstance(x,list);p=N[x[0]] if nm else x[1];o=[x[1]+q for q in(PS.get(x[0]) or P[len(kernen(p))])] if nm else x[2]
        if len(o)!=len(kernen(p)):fout+=1;print('AANTAL',x[0],len(o),len(kernen(p)))
        bezet+=o;namen+=[x[0]]*nm
    if bezet!=sorted(set(bezet)) or max(bezet)>31:fout+=1;print('OVERLAP',[x[0] for x in r],bezet)
    E=[eind(N[x[0]] if isinstance(x,list) else x[1]) for x in r];paar.append((' | '.join(x[0] for x in r),E[-1],E[-1] in E[:-1]))
    if len(paar)==2:
        ok=paar[0][1]==paar[1][1] or all(q[2] for q in paar)# samen, of elk binnen de eigen regel;fout+=not ok
        for q in paar:print('  ' if ok else 'X ',q[0],'  ~'+q[1])
        paar=[]
dubbel={n for n in namen if namen.count(n)>1};print('namen',len(namen),'dubbel',dubbel,'vanzelf toegevoegd',NIEUW,'| fouten',fout)
