# ---- namen: klankschrift en plek van elke lettergreep in zestiende noten (min = opmaat)
N={'Dommelbloem':'dˈɔməlblum','Stegobloem':'stˈeːɣoːblum','Zeilosaurus':'zˈɛɪloːsˌʌʊrɵs','Sokkamon':'sˈɔkaːmɔn','Gaapjak':'ɣˈaːpjɑk','Slakkamon':'slˈɑkaːmɔn','Slangemon':'slˈɑŋəmɔn','Stroomamon':'strˈoːmaːmɔn','Bubbeldraak':'bˈɵbəldraːk','Ritsspook':'rˈɪtspoːk','Pluisbol':'plˈœysbɔl','Taartbij':'tˈaːrtbɛɪ','Emmerkrab':'ˈɛmərkrɑp','Parakwal':'pˈaːraːkʋɑl','Sokvis':'sˈɔkfɪs','Theedraak':'tˈeːdraːk','Toostie':'tˈoːsti','Popkip':'pˈɔpkɪp','Slaapschaap':'slˈaːpsxaːp','Toetermol':'tˈutərmɔl','Stoelamon':'stˈulaːmɔn','Slabberieonio':'slˈɑbəriˈoːniˌoː','Bekermon':'bˈeːkərmɔn','Vulcanomon':'vɵlkˈaːnoːmɔn','Huismon':'hˈœysmɔn','Plonshoorn':'plˈɔnshoːrn','Diplomon':'dˈiploːmɔn','Stokstaartie':'stˈɔkstaːrti','Automon':'ˈʌʊtoːmɔn','Kerstballetje':'kˈɛrstbɑlətʲə','Cadeaubonbon':'kaːdˈoːbɔmbɔn','Bomamon':'bˈɔmaːmɔn','Trainamon':'trˈeːnaːmɔn','Diramon':'dˈiraːmɔn','Pandamon':'pˈɑndaːmɔn','Paddenstoelie':'pˈɑdənstuli','Chipsamon':'ʃˈɪpsaːmɔn','Potloodamon':'pˈɔtloːdaːmɔn','Kerstmanamon':'kˈɛrstmɑnaːmɔn','Kerstboomamon':'kˈɛrstboːmaːmɔn','Kasteelamon':'kɑstˈeːlaːmɔn','Pietje Pietje':'pˈitʲə pˈitʲə','Boekje':'bˈukjə','Poesje Poesje':'pˈuʃə pˈuʃə','Puzzel':'pˈɵzəl','Plantamon':'plˈɑntaːmɔn','Lampamon':'lˈɑmpaːmɔn','Boomamon':'bˈoːmaːmɔn','Vuurwerkamon':'vˈyːrʋɛrkaːmɔn','Liedjesamon':'lˈitʲəsaːmɔn','Dartamon':'dˈɑrtaːmɔn','Toetjesmon':'tˈutʲəsmɔn','Magneetamon':'mɑxnˈeːtaːmɔn','Spinnenbakker':'spˈɪnəbˌɑkər','Trompetamon':'trɔmpˈɛtaːmɔn','Raceautomon':'rˈeːsʌʊtoːmɔn','Stiftamon':'stˈɪftaːmɔn','Stickeramon':'stˈɪkəraːmɔn','Flying Kiwi':'flˈɑjɪŋ kˈiʋi','Opa Skittelteen':'ˈoːpaː skˈɪtəltˌeːn','Trampolinamon':'trɑmpoːlˈinaːmɔn','Vossie':'vˈɔsi','Stuiterballamon':'stˈœytərbˌɑlaːmɔn','Paardamon':'pˈaːrdaːmɔn','Beramon':'bˈeːraːmɔn','Tijgeramon':'tˈɛɪɣəraːmɔn','Schroefmachinamon':'sxrˈufmaːʃˌinaːmɔn','Vissamon':'vˈɪsaːmɔn','Gereedschapskistamon':'ɣərˈeːtsxɑpskˌɪstaːmɔn','Wolkamon':'ʋˈɔlkaːmɔn','Banana':'baːnˈaːnaː','Badeendamon':'bˈɑteːndaːmɔn','Walvisamon':'ʋˈɑlfɪsaːmɔn','Inktvisamon':'ˈɪŋktfɪsaːmɔn','Zeepaardamon':'zˈeːpaːrdaːmɔn','Bootamon':'bˈoːtaːmɔn'}
P={2:[0,2],3:[0,2,4],4:[0,2,4,6],5:[0,2,3,4,6],6:[0,2,3,4,6,8]}
PS={'Slabberieonio':[0,2,3,4,6,8],'Opa Skittelteen':[0,2,4,6,8],'Pietje Pietje':[0,2,4,6],'Poesje Poesje':[0,2,4,6],'Flying Kiwi':[0,2,4,6],'Spinnenbakker':[0,2,4,6],'Kerstballetje':[0,2,3,4],'Stokstaartie':[0,2,4],'Banana':[-1,0,2],'Vulcanomon':[-1,0,2,4],'Cadeaubonbon':[-1,0,2,4],'Kasteelamon':[-1,0,2,4],'Magneetamon':[-1,0,2,4],'Trompetamon':[-1,0,2,4],'Trampolinamon':[0,1,2,4,6],'Raceautomon':[0,2,4,6],'Gereedschapskistamon':[-1,0,2,3,4,6],'Schroefmachinamon':[0,2,3,4,6]}
# ---- vulzinnetjes: (tekst, klank, plekken)
def v(t,p,*o):return (t,p,list(o))
VERS=[
 ['Dommelbloem',0],['Stegobloem',8],['Plantamon',16],['Boomamon',24],'/',
 ['Paddenstoelie',0],['Pandamon',8],v('lekker dansen in de zon!','lˈɛkər dˈɑnsən ɪn də zˈɔn',16,18,20,22,24,26,28),'/',
 ['Vossie',0],['Tijgeramon',8],['Beramon',16],['Paardamon',24],'/',
 ['Diramon',0],['Stokstaartie',8],v('springt tot boven de ballon!','sprˈɪŋt tɔt bˈoːvən də bɑlˈɔn',16,18,20,22,24,26,28),'/',
 ['Poesje Poesje',0],['Pietje Pietje',8],['Slaapschaap',16],['Pluisbol',24],'/',
 ['Popkip',0],['Theedraak',8],v('en die gekke, gekke','ɛn di ɣˈɛkə ɣˈɛkə',14,15,16,18,20,22),['Toetermol',24],'/',
 'HOOK',
 ['Banana',0],['Flying Kiwi',8],['Toetjesmon',16],['Chipsamon',24],'/',
 ['Taartbij',0],['Toostie',8],['Spinnenbakker',16],v('lekker, lekker!','lˈɛkər lˈɛkər',24,26,28,30),'/',
 ['Opa Skittelteen',0],v('die danst op één been!','di dˈɑnst ɔp ˈeːn bˈeːn',14,16,20,24,28),'/',
 ['Slabberieonio',0],v('die kwijlt en roept: yo, yo, yo!','di kʋˈɛɪlt ɛn rˈupt jˈoː jˈoː jˈoː',14,16,18,20,24,26,28),'/',
 'HOOK',
 ['Sokvis',0],['Vissamon',8],['Walvisamon',16],['Inktvisamon',24],'/',
 ['Zeepaardamon',0],['Badeendamon',8],v('varen maar met','vˈaːrən mˈaːr mɛt',16,18,20,22),['Bootamon',24],'/',
 ['Emmerkrab',0],v('en','ɛn',6),['Parakwal',8],['Plonshoorn',16],v('spettert overal!','spˈɛtərt ˈoːvərɑl',20,22,24,26,28),'/',
 ['Bekermon',0],['Bomamon',8],['Slangemon',16],v('en','ɛn',22),['Automon',24],'/',
 v('Raam op!','rˈaːm ˈɔp',0,4),v('Raam op!','rˈaːm ˈɔp',8,12),v('Kijk, daar komt','kˈɛɪk dˈaːr kˈɔmt',16,18,20),['Vulcanomon',24],'/',
 ['Sokkamon',0],['Slakkamon',8],['Huismon',16],['Diplomon',24],'/',
 ['Zeilosaurus',0],['Trainamon',8],v('Boem! Boem!','bˈum bˈum',16,20),['Vuurwerkamon',24],'/',
 ['Stroomamon',0],['Lampamon',8],['Magneetamon',16],['Raceautomon',24],'/',
 'HOOK',
 ['Bubbeldraak',0],v('en','ɛn',6),['Ritsspook',8],['Gaapjak',16],v('die is er ook!','di ˈɪs ər ˈoːk',22,24,26,28),'/',
 ['Potloodamon',0],['Stiftamon',8],['Stickeramon',16],['Dartamon',24],'/',
 ['Boekje',0],['Puzzel',8],['Kasteelamon',16],['Stoelamon',24],'/',
 ['Trompetamon',0],['Liedjesamon',8],['Stuiterballamon',16],['Trampolinamon',24],'/',
 ['Schroefmachinamon',0],['Gereedschapskistamon',8],['Wolkamon',16],v('weg is de zon!','ʋˈɛx ɪs də zˈɔn',24,26,27,28),'/',
 ['Kerstballetje',0],['Cadeaubonbon',8],['Kerstmanamon',16],['Kerstboomamon',24],'/',
 v('Wie heeft dit hele spel bedacht?','ʋˈi heːft dɪt hˈeːlə spˈɛl bədˈɑxt',0,2,3,4,6,8,10,12),v('Jona!','jˈoːnaː',16,19),v('Jona!','jˈoːnaː',24,27),'/',
 v('Jona heeft de superkracht!','jˈoːnaː hˈeːft də sˈypərkrɑxt',0,2,4,6,8,10,12),v('Jona!','jˈoːnaː',16,19),v('Jona!','jˈoːnaː',24,27),'/',
 'HOOK']
HOOK=[('Wiebel, wiebel, wiebelbeest!','ʋˈibəl ʋˈibəl ʋˈibəlbˌeːst',[69,69,72,72,74,72,69]),('Kom maar dansen op ons feest!','kˈɔm maːr dˈɑnsən ɔp ɔns fˈeːst',[69,69,72,72,74,76,69]),('Wiebel hoog en wiebel laag!','ʋˈibəl hˈoːx ɛn ʋˈibəl lˈaːx',[69,72,76,74,72,69,64]),('Alle beestjes doen het graag!','ˈɑlə bˈeːstʲəs dˈun hɛt ɣrˈaːx',[67,67,69,69,72,74,69])]
# ---- themalied: (tekst, klank, plekken in achtsten, noten, akkoorden)
A2=[0,2,4,7,8,10,12];A4=[0,2,4,6,8,10,12];A5=[0,1,2,4,8,10,12];D=[0,2,3,4,6,7,8,10,11,12]
C_,G_,Am,F_,Dm='C','G','Am','F','Dm'
V1=[('Stap in de boot en vaar met me mee,','stˈɑp ɪn də bˈoːt ɛn vˈaːr mɛt mə mˈeː',[0,2,3,4,7,8,10,11,12],[64,64,65,67,67,69,67,65,69],[C_,F_]),
 ('over de bergen en over de zee!','ˈoːvər də bˈɛrɣən ɛn ˈoːvər də zˈeː',D,[67,65,64,67,64,64,62,64,65,67],[C_,G_]),
 ('Achter een boom, onder een steen,','ˈɑxtər ən bˈoːm ˈɔndər ən stˈeːn',[0,2,3,4,8,10,11,12],[69,69,67,69,72,72,71,69],[Am,F_]),
 ('beestjes, beestjes om je heen!','bˈeːstʲəs bˈeːstʲəs ˈɔm jə hˈeːn',[0,2,4,6,8,10,12],[67,64,67,72,71,72,74],[C_,G_])]
V2=[('Duik naar beneden, een schat in het zand,','dˈœyk naːr bənˈeːdən ən sxˈɑt ɪn hɛt zˈɑnt',D,[64,64,65,67,67,67,69,67,65,69],[C_,F_]),
 ('dan met een plons weer terug naar het land!','dˈɑn mɛt ən plˈɔns ʋeːr tərˈɵx naːr hɛt lˈɑnt',D,[67,65,64,67,64,64,62,64,65,67],[C_,G_]),
 ('Geef ze een appel, dan worden ze groot,','ɣˈeːf zə ən ˈɑpəl dɑn ʋˈɔrdən zə ɣrˈoːt',D,[69,69,67,69,69,69,72,72,71,69],[Am,F_]),
 ('draken en paarden, een lachende boot!','drˈaːkən ɛn pˈaːrdən ən lˈɑxəndə bˈoːt',D,[67,67,65,64,67,72,71,71,72,74],[C_,G_])]
REF=[('Wiebelbeestjes, wiebel met mij!','ʋˈibəlbˌeːstʲəs ʋˈibəl mɛt mˈɛɪ',[0,1,2,4,8,9,10,12],[67,67,69,67,72,72,71,69],[C_,Am]),
 ('Groot of klein, jij hoort erbij!','ɣrˈoːt ɔf klˈɛɪn jɛɪ hˈoːrt ərbˈɛɪ',A2,[69,69,72,69,71,69,67],[F_,G_]),
 ('Gooi de bal en geef een zoen,','ɣˈoːj də bˈɑl ɛn ɣˈeːf ən zˈun',A2,[67,67,72,72,76,74,72],[C_,Am]),
 ('samen kun je alles doen!','sˈaːmən kˈɵn jə ˈɑləs dˈun',A4,[72,72,69,69,71,72,74],[F_,G_]),
 ('Wiebelbeestjes, hop, hop, hop!','ʋˈibəlbˌeːstʲəs hˈɔp hˈɔp hˈɔp',A5,[67,67,69,67,69,72,76],[C_,Am]),
 ('Komt er vuur? Dan: raam, raam op!','kˈɔmt ər vˈyːr dɑn rˈaːm rˈaːm ˈɔp',A2,[72,72,69,69,71,71,74],[F_,G_]),
 ('Wiebelbeestjes, jij en ik,','ʋˈibəlbˌeːstʲəs jˈɛɪ ɛn ˈɪk',A5,[67,67,69,67,72,71,69],[C_,Am]),
 ('vrienden in een ogenblik!','vrˈindən ɪn ən ˈoːɣənblˌɪk',A4,[69,69,72,69,71,74,72],[F_,'G/C'])]

# ---- NIEUWE BEESTJES: staan ze in het spel maar nog niet in VERS, dan krijgen ze hier vanzelf een plek in de rap ----
import json as _j,os as _o,re as _r
def getal(n):
    e=['nul','een','twee','drie','vier','vijf','zes','zeven','acht','negen','tien','elf','twaalf','dertien','veertien','vijftien','zestien','zeventien','achttien','negentien'];t=['','','twintig','dertig','veertig','vijftig','zestig','zeventig','tachtig','negentig']
    if n<20:return e[n]
    if n<100:return (e[n%10]+('ën' if e[n%10].endswith('e') else 'en') if n%10 else '')+t[n//10]
    return ('' if n<200 else e[n//100])+'honderd'+(getal(n%100) if n%100 else '')
_f=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'namen.json');NIEUW=[]
if _o.path.exists(_f):
    _C=[c['n'] for c in _j.load(open(_f))['C']];_in={x[0] for x in VERS if isinstance(x,list)};NIEUW=[n for n in _C if n not in _in];AANTAL=len(_C);GETAL=getal(AANTAL)
    from piper.phonemize_espeak import EspeakPhonemizer as _E
    _P=_E();_es=lambda t:''.join(sum(_P.phonemize('nl',t),[]))
    GETALK=_es(GETAL).replace('zˌeːvənt','zˈeːvənt')
    if AANTAL==76:GETALK='zˈɛs ɛn zˈeːvəntəx'
    def _kern(p):return len(_r.findall('(?:ɛɪ|œy|ʌʊ|ɑu|[aɑeɛiɪoɔuʊyʏøœəɵʌɐ])ː?',p))
    N.update({'Wc-papiermon':'ʋeːsˈeːpaːpiːrmɔn'},Badamon='bˈɑdaːmɔn',Schatkistamon='sxˈɑtkɪstaːmɔn',Kokamon='kˈɔkaːmɔn',Prullenbakkamon='prˈɵlənbɑkaːmɔn',Stokkamon='stˈɔkaːmɔn',Schaatsamon='sxˈaːtsaːmɔn',Genkormon='ɣˈɛŋkɔrmɔn',Coronamon='koːrˈoːnaːmɔn',Croissantjesmon='krʋɑsˈɑntʲəsmɔn',Schoenamon='sxˈunaːmɔn',Hekkenmon='hˈɛkənmɔn',Krokodillenmon='kroːkoːdˈɪlənmɔn',Broodtamon='brˈoːtaːmɔn',Giraffamon='ɣirˈɑfaːmɔn',Graszebramon='ɣrˈɑsseːbraːmɔn',Grasleeuwamon='ɣrˈɑsleːuaːmɔn',Graspolletje='ɣrˈɑspɔlətʲə',Dozamon='dˈoːzaːmɔn',Viezeluier='vˈizəlˌœyər',Ballonamon='bɑlˈɔnaːmɔn',Vliegeramon='vlˈiɣəraːmɔn')
    for n in NIEUW:
        if n not in N:
            p=_es(n)
            if n.endswith('mon'):p=_r.sub('m[ˈˌ]?ɔn$','mɔn',p.replace('mˈɔn','mɔn').replace('mˌɔn','mɔn'));p=_r.sub('ɑmɔn$','aːmɔn',p)
            if 'ˈ' not in p:p=p.replace('ˌ','ˈ',1) if 'ˌ' in p else 'ˈ'+p
            p=_r.sub('ɣ(?=[bdfɡkmnpstvz])','x',p);p=_r.sub('^ˈ([^aeiouyɑɛɪɔʊʏøœəɵʌ]+)',r'\1ˈ',p);N[n]=p
        if n not in PS and _kern(N[n]) not in P:PS[n]=[0,1,2,3,4,5,6,7,8,9][:_kern(N[n])]
    _r2=[];_q=NIEUW[:]
    while _q:
        k=_q[:4];_q=_q[4:]
        if len(k)==4:_r2+=[[k[0],0],[k[1],8],[k[2],16],[k[3],24],'/']
        elif len(k)==3:_r2+=[[k[0],0],[k[1],8],[k[2],16],v('hoera!','hurˈaː',26,28),'/']
        elif len(k)==2:_r2+=[[k[0],0],[k[1],8],v('die horen er ook bij!','di hˈoːrən ər ˈoːk bˈɛɪ',16,18,20,22,24,28),'/']
        else:_r2+=[[k[0],0],v('die is er nu ook bij!','di ˈɪs ər nˈy ˈoːk bˈɛɪ',14,16,18,20,24,28),'/']
    _i=next(i for i,x in enumerate(VERS) if isinstance(x,tuple) and x[0].startswith('Wie heeft'));VERS[_i:_i]=_r2
