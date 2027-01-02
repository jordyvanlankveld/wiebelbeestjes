"""Spreekt alle zinnetjes van het spel in met de rapstem en pakt ze in: stem.mp3 (alle stukjes achter elkaar) + stem.js (waar elk stukje zit)."""
import json,re,subprocess,sys,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
import scipy.signal as ss
D='/tmp/claude-0/s/853247216744/scratchpad/lied/';O='/home/user/wiebelbeestjes/';PIM='nl_NL-pim-medium';R=1.07
from tekst import N
EV={'Zwembadamon':'zʋˈɛmbɑdaːmɔn','Piratenschatamon':'piːrˈaːtənsxˌɑtaːmɔn','Sterrenkokamon':'stˈɛrənkɔkaːmɔn','Vuilniswagamon':'vˈœylnɪsʋaːɣaːmɔn','Toverstokkamon':'tˈoːvərstɔkaːmɔn','Kunstschaatsamon':'kˈɵnstsxaːtsaːmɔn','Genkorkoning':'ɣˈɛŋkɔrkˌoːnɪŋ','Wc-troonamon':'ʋeːsˈeːtroːnaːmɔn','Dokteramon':'dˈɔktəraːmɔn','Parijsamon':'paːrˈɛɪsaːmɔn','Rolschaatsamon':'rˈɔlsxaːtsˌaːmɔn','Poortamon':'pˈoːrtaːmɔn','Krokodrakamon':'krˈoːkoːdrˌaːkaːmɔn','Sandwichamon':'sˈɛntʋɪtʃaːmɔn','Bloemengiraffamon':'blˈumənɣirˌɑfaːmɔn','Discozebramon':'dˈɪskoːzeːbraːmɔn','Zonnebloemleeuwamon':'zˈɔnəblumleːuaːmɔn','Grasbolletjamon':'ɣrˈɑsbɔlətʲaːmɔn','Raketdozamon':'raːkˈɛtdoːzaːmɔn','Bloemenluier':'blˈumənlœyər','Kleurbekermon':'klˈøːrbeːkərmɔn','Drakenvliegeramon':'drˈaːkənvliɣəraːmɔn','Luchtschipamon':'lˈɵxtsxɪpaːmɔn','Dommeltuin':'dˈɔməltœyn','Stegoboeket':'stˈeːɣoːbukˌɛt','Zeilotitan':'zˈɛɪloːtˌitɑn','Laarzamon':'lˈaːrzaːmɔn','Geeuwgigant':'ɣˈeːuɣiɣˌɑnt','Vuurwerkslak':'vˈyːrʋɛrkslɑk','Zeeslangemon':'zˈeːslɑŋəmɔn','Donderamon':'dˈɔndəraːmɔn','Bruisdraak':'brˈœysdraːk','Dubbelrits':'dˈɵbəlrɪts','Bruiloftsbij':'brˈœylɔftsbɛɪ','Kasteelkrab':'kɑstˈeːlkrɑp','Paradijskwal':'paːraːdˈɛɪskʋɑl','Stoomdraak':'stˈoːmdraːk','Tostitoren':'tˈɔstitoːrən','Popcornpauw':'pˈɔpkɔrnpʌʊ','Droomschaap':'drˈoːmsxaːp','Fanfaremol':'fɑnfˈaːrəmɔl','Troonamon':'trˈoːnaːmɔn','Slabberieonissimo':'slˌɑbərioːnˈɪsimoː','Fonteinamon':'fɔntˈɛɪnaːmɔn','Uitbarstomon':'ˈœytbɑrstoːmɔn','Paleismon':'paːlˈɛɪsmɔn','Stormhoorn':'stˈɔrmhoːrn','Diplovlamon':'dˈiploːvlaːmɔn','Springstaartie':'sprˈɪŋstaːrti','Brandweermon':'brˈɑntʋeːrmɔn','Kerstboomreus':'kˈɛrstboːmrøːs','Bonbonboeket':'bɔmbˈɔnbukˌɛt','Plensbomamon':'plˈɛnsbɔmaːmɔn','Rakettreinamon':'raːkˈɛttrɛɪnaːmɔn','Olifantamon':'ˈoːlifɑntaːmɔn','Houthakkermon':'hˈʌʊthɑkərmɔn','Paprikachipsamon':'pˈaːprikaːʃˌɪpsaːmɔn','Arrensleemon':'ˈɑrəsleːmɔn','Kaarsjesboomamon':'kˈaːrʃəsboːmaːmɔn','Ridderkasteelamon':'rˈɪdərkɑstˌeːlaːmɔn','Tijgerpoesje':'tˈɛɪɣərpuʃə','Puzzeldraak':'pˈɵzəldraːk','Discolampamon':'dˈɪskoːlɑmpaːmɔn','Nieuwjaarsamon':'nˈiujaːrsaːmɔn','Concertamon':'kɔnsˈɛrtaːmɔn','Dartkampioenamon':'dˈɑrtkɑmpijˌunaːmɔn','Toetjestorenmon':'tˈutʲəstoːrənmɔn','Magneetrobotamon':'mɑxnˈeːtroːbɔtaːmɔn','Meesterspinnenbakker':'mˈeːstərspˌɪnəbɑkər','Fanfaramon':'fɑnfˈaːraːmɔn','Raketraceamon':'raːkˈɛtreːsaːmɔn','Straalkiwi':'strˈaːlkiʋi','Opa Glitterteen':'ˈoːpaː ɣlˈɪtərtˌeːn','Springkasteelamon':'sprˈɪŋkɑstˌeːlaːmɔn','Tovervossie':'tˈoːvərvˌɔsi','Bloemstuiteramon':'blˈumstœytəraːmɔn','Ridderpaardamon':'rˈɪdərpaːrdaːmɔn','Brombeeramon':'brˈɔmbeːraːmɔn','Sabeltandtijgeramon':'sˈaːbəltɑntɛɪɣəraːmɔn','Boorrobotamon':'bˈoːrroːbɔtaːmɔn','Diepzeevissamon':'dˈipzeːvˌɪsaːmɔn','Klusrobotamon':'klˈɵsroːbɔtaːmɔn','Onweerswolkamon':'ˈɔnʋeːrsʋˌɔlkaːmɔn','Bananentrosamon':'baːnˈaːnətrˌɔsaːmɔn','Narwalamon':'nˈɑrʋɑlaːmɔn','Zeedraakamon':'zˈeːdraːkaːmɔn','Raderbootamon':'rˈaːdərboːtaːmɔn'}
MV={'Wateraanval':'ʋˈaːtəraːnvɑl','Badaanval':'bˈɑtaːnvɑl','Schattenaanval':'sxˈɑtənaːnvɑl','Keukenaanval':'kˈøːkənaːnvɑl','Prullenbakaanval':'prˈɵlənbɑkaːnvɑl','Stokkenaanval':'stˈɔkənaːnvɑl','Schaatsenaanval':'sxˈaːtsənaːnvɑl','Tunnelaanval':'tˈɵnəlaːnvɑl','Wc-papieraanval':'ʋeːsˈeːpaːpiːraːnvɑl','Corona-aanval':'koːrˈoːnaːˌaːnvɑl','Croissantjesaanval':'krʋɑsˈɑntʲəsaːnvɑl','Schoenenaanval':'sxˈunənaːnvɑl','Hekkenaanval':'hˈɛkənaːnvɑl','Krokodillenaanval':'kroːkoːdˈɪlənaːnvɑl','Broodaanval':'brˈoːtaːnvɑl','Bladerstorm':'blˈaːdərstɔrm','Bloemenregen':'blˈumənreːɣən','Wolkjesregen':'ʋˈɔlkjəsreːɣən','Pakjesregen':'pˈɑkjəsreːɣən','Potlodenaanval':'pˈɔtloːdənaːnvɑl','Dozenaanval':'dˈoːzənaːnvɑl','Ballonnenaanval':'bɑlˈɔnənaːnvɑl','Verenaanval':'vˈeːrənaːnvɑl','Badschuimaanval':'bˈɑtsxœymaːnvɑl','Bananenaanval':'baːnˈaːnənaːnvɑl','Berenaanval':'bˈeːrənaːnvɑl','Blaadjesstorm':'blˈaːtʲəstɔrm','Bliksemstoot':'blˈɪksəmstoːt','Boe-rits':'bˈurɪts','Boomstamscheur':'bˈoːmstɑmsxøːr','Buikvuur':'bˈœykvyːr','Chipsaanval':'ʃˈɪpsaːnvɑl','Cadeautjesregen':'kaːdˈoːtʲəsreːɣən','Fluitconcert':'flˈœytkɔnsɛrt','Flying Kiwi-aanval':'flˈɑjɪŋ kˈiʋiaːnvɑl','Fonteinaanval':'fɔntˈɛɪnaːnvɑl','Lavafontein':'lˈaːvaːfɔntˌɛɪn','Magneetaanval':'mɑxnˈeːtaːnvɑl','Paraplusprong':'pˈaːraːplysprɔŋ','Raceautoaanval':'rˈeːsʌʊtoːaːnvɑl','Reuzengaap':'rˈøːzənɣaːp','Schoorsteenvuur':'sxˈoːrsteːnvyːr','Slurfspuit':'slˈɵrfspœyt','Spinnenbakaanval':'spˈɪnəbɑkaːnvɑl','Skittelteenaanval':'skˈɪtəlteːnaːnvɑl','Stickeraanval':'stˈɪkəraːnvɑl','Stuiterbalaanval':'stˈœytərbɑlaːnvɑl','Tijgeraanval':'tˈɛɪɣəraːnvɑl','Tjoeketjoekvuur':'tjˈukətjukvyːr','Toastlancering':'tˈoːstlɑnsˌeːrɪŋ','Toetertoeter':'tˈutərtutər','Toetjesaanval':'tˈutʲəsaːnvɑl','Trampolineaanval':'trɑmpoːlˈinə aːnvɑl','Vuur en water':'vˈyːr ɛn ʋˈaːtər','Vuurbubbels':'vˈyːrbɵbəls','Vuurhanden':'vˈyːrhɑndən','Vuursokkenworp':'vˈyːrsɔkənʋɔrp','Vuurwerkaanval':'vˈyːrʋɛrkaːnvɑl','Vuurwerkshow':'vˈyːrʋɛrkʃoː','Vuurregen':'vˈyːreːɣən','Vuurzeil':'vˈyːrzɛɪl','Zandkanon':'zˈɑntkaːnɔn','Zigzag':'zˈɪxzɑx'}
RP={'Spetter spetter!':'spˈɛtər spˈɛtər!','Tadaa!':'taːdˈaːː!','Aan tafel!':'aːn tˈaːfəl!','Bah bah!':'bˈɑː bˈɑː!','Woesj!':'ʋˈuːʃ!','Zwier zwier!':'zʋˈiːr zʋˈiːr!','Hup, weg!':'hˈɵp, ʋˈɛx!','Doortrekken!':'dˈoːrtrɛkən!','Hatsjoe!':'hɑtʃˈuː!','Oe la la!':'ˈu lɑ lˈaː!','Stap, stap, stap!':'stˈɑp, stˈɑp, stˈɑp!','Klepperdeklep!':'klˈɛpərdəklˌɛp!','Hap hap hap!':'hˈɑp hˈɑp hˈɑp!','Knapperdeknap!':'knˈɑpərdəknˌɑp!','Iehaaa!':'ihˈaːː!','Groaaar!':'xroˈaːːr!','Hoog hoog!':'hˈoːx hˈoːx!','Bèèè!':'bˈɛːː!','Mmm!':'mːˈɵmːː!','Bzzz!':'bzːzːˈɵzː!','Grrrauw!':'xrrˈʌʊː!','Rrrrt!':'trrrˈɵrrt!','Woehoeee!':'ʋuhˈuːː!','Broemmm!':'brˈumːː!','Banana banana!':'baːnˈaːnaː baːnˈaːnaː!','Blub blub!':'blˈɵp blˈɵp!','Miauw!':'mijˈʌʊː!','Hihihi!':'hˈi hi hˈi!','Hahaha!':'hˈaː haː hˈaː!','BOE!':'bˈuːː!','Toet toet!':'tˈut tˈut!','Hap!':'hˈɑp!'}
def lijst():
    from piper.phonemize_espeak import EspeakPhonemizer
    P=EspeakPhonemizer();es=lambda t:''.join(sum(P.phonemize('nl',t),[]));d=json.load(open(D+'namen.json'));A={**N}
    def fix(p):
        if 'mˈɔn' in p or 'mˌɔn' in p:p=p.replace('mˈɔn','mɔn').replace('mˌɔn','mɔn');p=p if 'ˈ' in p else p.replace('ˌ','ˈ',1)
        return p
    for c in d['C']:A[c['e']]=EV.get(c['e']) or re.sub('ɣ(?=[bdfɡkmnpstvz])','x',fix(es(c['e'])))
    WD=dict(Graseiland='ɣrˈɑsɛɪlɑnt',Superraak='sypərrˈaːk',Watereiland='ʋˈaːtərɛɪlɑnt',Onderwatereiland='ɔndərʋˈaːtərɛɪlɑnt',Bloemenweide='blˈumənʋˌɛɪdə',Schelpenstrand='sxˈɛlpənstrɑnt',Knetterberg='knˈɛtərbɛrx',Sneeuwland='snˈeːulɑnt',Vliegeiland='vlˈixɛɪlɑnt',luchtballon='lˈɵxtbɑlɔn',Luchtballon='lˈɵxtbɑlɔn',controller='kɔntrˈoːlər',appels='ˈɑpəls')
    al={**A,**WD};rx=re.compile(r'(?<![A-Za-z])('+'|'.join(sorted(map(re.escape,al),key=len,reverse=True))+r')(?![a-z])')
    def ph(t):# namen vervangen door hun eigen klanken
        o='';
        for i,x in enumerate(rx.split(t)):
            if i%2:o+=al[x]
            elif x.strip(' !?.,'):
                m=re.match(r'^(\s*[!?.,]*\s*)(.*?)(\s*)$',x,re.S);e=es(m[2]);e=e if m[2][-1] not in',' or e.endswith(',') else e+',';o+=m[1]+e+m[3]
            else:o+=x
        return re.sub(r'\s+',' ',o).strip()
    def mv(m):
        if m in MV:return MV[m]
        p=es(m).replace('jɛs','jəs').replace('ʲɛs','ʲəs').replace('ɛnr','ənr').replace('ɛnˈ','ənˈ').replace('ɾ','r').replace('yr','yːr').replace('ɔː','oː');p=re.sub('aːnvˌ?ɑl','aːnvɑl',p.replace('ˌaːn','aːn'));k=0;o=''
        for ch in p:
            if ch in'ˈˌ':o+='ˈ' if k==0 else ('' if k>1 else 'ˌ');k+=1
            elif ch==' ':k=0;o+=ch
            else:o+=ch
        return o
    Q=[]# (sleutel, klanken, van, tot): stukje uit een hele zin geknipt
    def heel(t,p=None):Q.append((t,p or ph(t),None,None))
    def eind(t,p):v='zˈɛx sˈɔkaːmɔn ';Q.append((t,v+p,len(v),None))
    for n in[c['n'] for c in d['C']]+[c['e'] for c in d['C']]:
        a=A[n];Q.append((n,a+' dˈut hɛt xrˈaːx!',0,len(a)));heel(n+'!',a+'!');heel(n+', kom op!',a+', kɔm ˈɔp!')
    for c in d['C']:heel('Daar is '+c['n']+'!','dˈaːr ɪs '+A[c['n']]+'!')
    Q.append(('Mega-','mˈeːɣaː sˈɔkaːmɔn!',0,len('mˈeːɣaː')))
    Q.append(('Super-','sˈypər sˈɔkaːmɔn!',0,len('sˈypər')))
    M={c['m'] for c in d['C']}|{c['twee']['m'] for c in d['C'] if c.get('twee')}|{a[0] for v in d['T2'].values() for a in v}|{a[1] for a in d['AV']}|{'Sterrenregen'}
    for m in sorted(M):eind('doet '+m+'!','dut '+mv(m)+'!')
    na={c['na'] for c in d['C'] if c.get('na')}|{c['twee']['na'] for c in d['C'] if c.get('twee') and c['twee'].get('na')}
    for t in sorted(na)+['duikt onder de grond!','loopt weer mee!','vaart!','is jouw eerste vriend!','maakt een schild!','doet een dansje!','krijgt nieuwe kracht!','schrikt!','moet zo lachen, die slaat een beurt over!','durft even niets te doen!','vindt het zo lief, die doet even niets!','is weer sterk!','is moe!','is jouw vriend!','krijgt een hartje!','wacht op je aan land!','gaat mee!']:eind(t,ph(t))
    for t in('kietelt','is nu'):v='zˈɛx sˈɔkaːmɔn ';p=ph(t);Q.append((t,v+p+' plˈɑntaːmɔn!',len(v),len(v+p)))
    p=ph('Wat gebeurt er met');Q.append(('Wat gebeurt er met',p+' plˈɑntaːmɔn?',0,len(p)))
    SN={'Jona':'jˈoːnaː','Kapitein Vuur':'kˌɑpitˈɛɪn vˈyːr','Ninja Bliksem':'nˈɪnjaː blˈɪksəm','Turbo Tijger':'tˈɵrboː tˈɛɪɣər','Koning Kiwi':'kˈoːnɪŋ kˈiʋi','Dino Donder':'dˈinoː dˈɔndər','Ridder Raket':'rˈɪdər raːkˈɛt','Super Banaan':'sˈypər baːnˈaːn','Drakenbaas':'drˈaːkənbaːs','Piraat Pindakaas':'pirˈaːt pˈɪndaːkaːs','Prinses Glitter':'prɪnsˈɛs xlˈɪtər','Professor Pannenkoek':'proːfˈɛsɔr pˈɑnəkuk','Robot Ronnie':'rˈoːbɔt rˈɔni','DJ Wiebel':'dˈiːdʒeː ʋˈibəl','Coole Krokodil':'kˈulə kroːkoːdˈɪl','Sterrenheld':'stˈɛrənhɛlt','Meester Magneet':'mˈeːstər mɑxnˈeːt','Koningin Konfetti':'koːnɪŋˈɪn kɔnfˈɛti','Turbo Toetje':'tˈɵrboː tˈutʲə'}
    # namen om uit te kiezen bij samen spelen; nieuwe namen in het spel komen er vanzelf bij
    for n in re.findall(r"\['([^']+)','\w+'\]",re.search(r'const NAMEN=(.*?\]\]);',open(O+'index.html').read())[1]):
        a=SN.get(n) or es(n);Q.append((n,a+' ɪs aːn də bˈøːrt!',0,len(a)));heel(n+'!',a+'!');print('naam',n,a)
    for t in('kies een beestje!','is aan de beurt!','wint!'):eind(t,ph(t))
    for w in'12':[heel('Speler '+w+x) for x in(' is aan de beurt!',' wint!',', kies een beestje!')]
    for r in sorted({c['roep'].strip() for c in d['C'] if c.get('roep')}|{'Hihihi!','Hahaha!','BOE!','Hap!'}):heel(r,RP.get(r))
    B=[next(c for c in d['C'] if c['n']==n)['e'] for n in re.findall(r"baas:'([^']+)'",open(O+'index.html').read())]
    for e in B:heel('De Reuzen-'+e+' bewaakt de weg!',es('De')+' rˈøːzən '+A[e]+' bəʋˈaːkt də ʋˈɛx!')
    for w in d['W']:heel(w+'!');heel('Die woont op '+w+'.')
    for w in d['W'][1:4]:heel('De brug naar '+w+' is open!')
    for t in ['Die woont bij de steiger.','Die woont in de zee.','Klik één keer met de muis op het liedje!','Het liedje wil nog niet.','Probeer het nog eens!','Een schat!','Vijf appels voor jou!','Vaar in de draaikolk om te duiken!','Stap maar in,','Daar gaan we!','Diep onder water!','Omhoog!','Naar boven!','Je hebt een bootje nodig!','Bootamon wacht bij de steiger.','De muziek gaat met je mee!','Loop maar naar het grote rad!','Kies je eerste vriend!','Zoek de beestjes!','Of ga varen!','Kijk, bij de steiger wacht Bootamon!','Daar is Bubbeldraak, met zijn vriendje Ritsspook!','Daar is Ritsspook, met zijn vriendje Bubbeldraak!','Dubbel zo sterk!','Boem!','Superraak!','De volgende aanval is dubbel zo sterk!','Dikke knuffel!','Lava!','Zet het huis erop!','Vuur!','Raam op!','Goed zo!','Het huis zit erop, de lava kan er niet uit!','Boing!','Het schild houdt alles tegen!','Het vuur komt er niet door!','Au, heet!','Volgende keer: huis erop!','Volgende keer: raam op!','Een appel.','Hoera!','Alle reuzen zijn je vriend.','Jij bent de allerbeste!','De reus is je vriend!','Houd vast, en laat los bij groen!','Loop het water in, dan vaart Bootamon je overal heen!','Wauw!','De appels zijn op.','Zoek er nog een paar!','Mmm, lekker!','De controller doet het!','Kies een liedje!']+MIS:
        heel(t,{'Mmm, lekker!':'mːˈɵmː, lˈɛkər!','Een schat!':'ən sxˈɑt!','Een appel.':'ən ˈɑpəl!','Boem!':'bˈum!','Raam op!':'rˈaːm ˈɔp!'}.get(t))
    # alle vaste zinnen die in het spel staan, ook nieuwe, komen er vanzelf bij
    hh=open(O+'index.html').read();al2={q[0] for q in Q}
    for m in re.findall(r"say\((?=([^\n]{0,420}))",hh):
        for z in re.findall(r"'([^'<>]*[!?.])'",re.split(r",1\)|\)[};]",m)[0]):
            for x in re.findall(r'[^!?.]+[!?.]+',z):
                x=x.strip()
                if len(x)>3 and re.match('[A-Z]',x) and x not in al2 and not any(k.startswith(x) or x in k for k in al2):al2.add(x);heel(x);print('nieuwe zin',x)
    s={};[s.setdefault(q[0],q) for q in Q];return list(s.values())
MIS=re.findall(r"miss\('([^']*)'\)",open(O+'index.html').read());MIS=[x.strip() for m in MIS for x in re.findall(r'[^!?.]+[!?.]+',m)]
def maak1(q):
    from zang2 import duur,spreek,mod;from klank import piek,hp,SR
    t,p,a,b=q;p=''.join(c for c in p if c in mod(PIM)[2]['phoneme_id_map']);I,own,w=duur(PIM,p,1.04*R);y=spreek(PIM,I,w,.55);c=np.concatenate([[0],np.cumsum(w)])*256
    i0=0 if a in(None,0) else int(c[np.where(own>=a)[0][0]]);i1=len(y) if b is None else int(c[np.where(own<b)[0][-1]+1]);ref=np.sqrt((y[np.abs(y)>.02]**2).mean()) if (np.abs(y)>.02).any() else .1;z=y[i0:i1].copy()
    # stilte aan de randen weg
    e=np.abs(z)>.012;ix=np.where(e)[0]
    if len(ix):
        s=max(0,ix[0]-160) if a in(None,0) else 0;f=min(len(z),ix[-1]+500) if b is None else len(z);z=z[s:f]
    n=min(70,len(z)//4);z[:n]*=np.linspace(0,1,n);z[-n:]*=np.linspace(1,0,n);z=ss.resample_poly(z*(.11/ref),240000,int(220500*R));z=ss.sosfilt(ss.butter(2,110,'high',fs=24000,output='sos'),z);z=np.tanh(z*1.5)/1.5*1.7;z=np.clip(z,-.97,.97)
    r=subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar','24000','-ac','1','-i','-','-codec:a','libmp3lame','-b:a','56k','-map_metadata','-1','-id3v2_version','0','-f','mp3','-'],input=z.astype(np.float32).tobytes(),capture_output=True);assert r.returncode==0,r.stderr
    return t,r.stdout,round(len(z)/24000,3)
if __name__=='__main__':
    Q=lijst();print(len(Q),'stukjes')
    with ProcessPoolExecutor(4) as x:U=list(x.map(maak1,Q,chunksize=8))
    off=0;J={};B=b''
    for t,m,d in U:J[t]=[off,len(m),d];off+=len(m);B+=m
    open(O+'stem.mp3','wb').write(B);open(O+'stem.js','w').write('/* De spelstem: stem.mp3 bestaat uit losse stukjes; hier staat per stukje tekst waar het begint, hoe lang het is (bytes) en hoeveel seconden het duurt. */\nconst STEM='+json.dumps(J,ensure_ascii=False,separators=(',',':')).replace('],"','],\n"')+';\n');print('bytes',off,'sec',round(sum(u[2] for u in U)),'langste',max(U,key=lambda u:u[2])[0::2])
