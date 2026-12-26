#!/usr/bin/env python3
"""Zostaví dat/lang_sk.po zo slovníka, názvov a hlášok."""
import re,sys,glob,os; sys.path.insert(0,'..'); sys.path.insert(0,'.')
import tvary; from tvary import END,adjpl,ending
SRC='../src'
N=tvary.load('podstatne_mena.txt')
def it():
    out={}; 
    for b in open(SRC+'/dat/lang_it.po',encoding='utf-8').read().split('\n\n'):
        d={};k=None
        for l in b.split('\n'):
            if l.startswith('#'): continue
            m=re.match(r'(msgctxt|msgid_plural|msgid|msgstr(?:\[\d\])?) "(.*)"$',l)
            if m: k=m[1]; d[k]=m[2]
            elif l.startswith('"') and k: d[k]+=l[1:-1]
        if 'msgid' in d: out[(d.get('msgctxt'),d['msgid'])]=d.get('msgid_plural')
    return out
IT=it(); PO=[]; seen=set(); warn=[]; used={}
def q(s): # dlhé texty po riadkoch, hra číta riadok PO najviac 2560 bajtov
    return '"'+s+'"' if len(s)<1000 or '\\n' not in s else '""\n'+'\n'.join('"'+x+'"' for x in re.findall(r'.*?\\n|.+$',s))
def add(ctx,mid,forms,plural=None):
    key=(ctx,mid)
    if key in seen: warn.append(f'dvakrát: {key}'); return
    seen.add(key)
    for x in (mid,*forms):
        if re.search(r'(?<!\\)(?:\\\\)*"',x): warn.append(f'úvodzovka bez \\: {x}')
    if not (ctx or '').startswith('typed') and ctx not in('grammar','decl','decl s','decl p','decl g','food','missile') and key not in(('zap','wand'),('zap','spell')) and key not in IT and not (ctx is None and NAVYSE.match(mid)): warn.append(f'neznámy msgid: {key}')
    t=[]
    if ctx!='quest' and not (ctx or '').startswith('typed') and re.search(r'%[^%{ ]',mid): t.append('#, c-format')
    if ctx: t.append('msgctxt '+q(ctx))
    t.append('msgid '+q(mid))
    if len(forms)>1 or plural:
        t.append('msgid_plural '+q(plural or mid+'s'))
        t+= [f'msgstr[{i}] {q(f)}' for i,f in enumerate(forms)]
    else: t.append('msgstr '+q(forms[0]))
    PO.append('\n'.join(t))
OKADJ={'m':('ý','y','í','i','oj'),'i':('ý','y','í','i','oj'),'f':('á','a'),'n':('é','e')}
def phrase(p):
    """-> (rod, sg, rod pl, pl)"""
    w=p.split()
    for i,x in enumerate(w):
        n=N.get(x) or N.get(x[0].lower()+x[1:])
        if n: break
    else: return NEM.append(p) or ('f',p,'f',p)
    used[n.lemma]=n
    cap=lambda s:(s[0].upper()+s[1:]) if x[0].isupper() else s
    if n.adj: g=gp='f'; nompl=adjpl(x,'f','f')
    else: g,gp,nompl=n.sg or n.pl,n.pl,cap(n.P[0])
    pre=[a for a in w[:i]]
    for a in pre:
        if a in INV: continue
        if not a.endswith(OKADJ[g]): warn.append(f'zhoda? {p}')
    pl=' '.join([a if a in INV else adjpl(a,g,gp) for a in pre]+[nompl]+w[i+1:])
    if not n.adj and n.S is None:  # pomnožné
        return gp+'+',p,gp,p
    return g,p,gp,pl
NEM=[]
INV={'veľmi','úplne','sa'}
def noun(ctx,mid,p,mplural=True):
    if '/' in p and ctx=='monster':
        a,b=(phrase(x) for x in p.split('/')); 
        add(ctx,mid,[f'{{{a[0]}}}{a[1]}|{{{b[0]}}}{b[1]}',f'{{{a[2]}}}{a[3]}|{{{b[2]}}}{b[3]}'],IT.get((ctx,mid))); return
    g,s,gp,pl=phrase(p)
    pp=IT.get((ctx,mid))
    if (ctx in('body','garment','liquid','terrain','feature','trap','zap','food','missile') and g.endswith('+')) or (ctx in('body','garment','liquid','terrain','color','feature','trap','zap','food','missile') and not pp): add(ctx,mid,[f'{{{g}}}{s}'])
    else: add(ctx,mid,[f'{{{g}}}{s}',f'{{{gp}}}{pl}'],pp)
def lines(f):
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if l and not l.startswith('#'): yield l
# texty, ktoré upstream do katalógu nedáva (doplnené v zdrojákoch alebo zhodné s taliančinou)
NAVYSE=re.compile(r'Unknown direction|More info about|aborted$|use .%s., |%s \w+[.!]$|%s (buzzes|wails|imitates|mumbles|threatens|wants|asks|curses|talks|discusses|complains|cajoles)|--More--|.*OPTIONS=!tutorial|your configuration file|Who are you|Enter a name|\(end\)|Entering the tut|Note that your AC|.*(Wilt thou|dost thou|worth of damage!|no free library!|to stash in %s|You owe%s %ld|Yendorian Fuel|Emptying that will|Usage fee,)|(Whoa|Watch it|Hey)!  $|Ahem.  $| an additional$')
for c,k in (('status','Co:'),('status','In:'),('status','Tutorial:')): IT[(c,k)]=None
# --- gramatika ---
G=lambda k,v:add('grammar',k,[v])
G('genders','m f n i'); G('agreement','ms fs ns is mp fp np ip')
G('agreement 4','ms+is fs ns mp+fp+np+ip'); G('agreement 5','ms+is fs ns mp fp+np+ip')
G('phonology','x=x'); G('cases','nom gen dat acc loc ins'); G('many','5 gen')
G('vocalize','s=so:s,z,š,ž z=zo:s,z,š,ž v=vo:v,f,zv,sv k=ku:k,g')
G('contractions','x+x=x')
A=lambda f:' '.join(f'{c}={v}' for c,v in f.items())
none={c:'' for c in 'ms fs ns is mp fp np ip'.split()}
G('article the',A(none)); G('article a',A(none))
G('article your',A(dict(ms='tvoj',fs='tvoja',ns='tvoje',**{'is':'tvoj'},mp='tvoji',fp='tvoje',np='tvoje',ip='tvoje')))
G('article svoj',A(dict(ms='svoj',fs='svoja',ns='svoje',**{'is':'svoj'},mp='svoji',fp='svoje',np='svoje',ip='svoje')))
G('article this',A(dict(ms='tento',fs='táto',ns='toto',**{'is':'tento'},mp='títo',fp='tieto',np='tieto',ip='tieto')))
for c in 'ms fs ns is mp fp np ip many'.split(): G('endings '+c,END[c])
for w in sorted(INV|{'niekoľko'}): add('decl',w,['-'])
# --- názvy ---
def neu(a): return a[:-1]+{'ý':'é','y':'e','í':'ie','i':'e'}[a[-1]]
def genpl(a): return a[:-1]+{'ý':'ých','y':'ych','í':'ích','i':'ich'}[a[-1]]
for l in lines('prisery.txt'): noun('monster',*l.split('=',1))
HALU=list(lines('halucinacie.txt')); assert len(HALU)<=100 # BOGUSMONSIZE v do_name.c
for i,l in enumerate(HALU,1): k=('B' if l[0].isupper() else 'b')+f'ogusmon {i}'; IT[('monster',k)]=k.replace('mon','mons'); noun('monster',k,l) # veľké B = vlastné meno
C=dict(gray='sivý',gold='zlatý',silver='strieborný',red='červený',white='biely',orange='oranžový',black='čierny',blue='modrý',green='zelený',yellow='žltý',violet='fialový')
C['yellowish brown']='žltohnedý'
objs={}
for l in lines('predmety.txt'): k,v=l.split('=',1); objs[k]=v
for c in 'gray gold silver red white orange black blue green yellow'.split():
    objs[f'{c} dragon scale mail']=neu(C[c])+' dračie brnenie'
    objs[f'set of {c} dragon scales']='súprava '+genpl(C[c])+' dračích šupín'
def fam(txt,fmt,t):
    for x in txt.strip().split('\n'):
        k,v=x.split('='); objs[fmt%k]=t%v
fam("""adornment=ozdoby
gain strength=získania sily
gain constitution=získania odolnosti
increase accuracy=zvýšenia presnosti
increase damage=zvýšenia škody
protection=ochrany
regeneration=regenerácie
searching=hľadania
stealth=nenápadnosti
sustain ability=udržania schopností
levitation=levitácie
hunger=hladu
aggravate monster=dráždenia príšer
conflict=sváru
warning=varovania
poison resistance=odolnosti voči jedu
fire resistance=odolnosti voči ohňu
cold resistance=odolnosti voči mrazu
shock resistance=odolnosti voči elektrine
free action=voľného pohybu
slow digestion=pomalého trávenia
teleportation=teleportácie
teleport control=ovládania teleportácie
polymorph=premeny
polymorph control=ovládania premeny
invisibility=neviditeľnosti
see invisible=videnia neviditeľného
protection from shape changers=ochrany pred meničmi podoby""",'ring of %s','prsteň %s')
fam("""wooden=drevený
granite=žulový
opal=opálový
clay=hlinený
coral=koralový
black onyx=ónyxový
moonstone=mesačný
jade=nefritový
bronze=bronzový
agate=achátový
topaz=topásový
sapphire=zafírový
ruby=rubínový
diamond=diamantový
pearl=perlový
iron=železný
brass=mosadzný
copper=medený
twisted=skrútený
steel=oceľový
silver=strieborný
gold=zlatý
ivory=slonovinový
emerald=smaragdový
wire=drôtený
engagement=zásnubný
shiny=lesklý
tiger eye=tigrí""",'%s ring','%s prsteň')
fam("""ESP=telepatie
life saving=záchrany života
strangulation=škrtenia
restful sleep=pokojného spánku
change=zmeny
unchanging=nemennosti
reflection=odrazu
magical breathing=čarovného dýchania
guarding=stráženia
flying=lietania""",'amulet of %s','amulet %s')
fam("""circular=kruhový
spherical=guľový
oval=oválny
triangular=trojuholníkový
pyramidal=ihlanový
square=štvorcový
concave=vydutý
hexagonal=šesťuholníkový
octagonal=osemuholníkový
perforated=dierovaný
cubical=kockový""",'%s amulet','%s amulet')
fam("""gain ability=získania schopností
restore ability=obnovy schopností
confusion=zmätku
blindness=slepoty
paralysis=ochromenia
speed=rýchlosti
levitation=levitácie
hallucination=halucinácií
invisibility=neviditeľnosti
see invisible=videnia neviditeľného
healing=liečenia
extra healing=silného liečenia
gain level=získania úrovne
enlightenment=osvietenia
monster detection=odhalenia príšer
object detection=odhalenia predmetov
gain energy=získania energie
sleeping=spánku
full healing=úplného uzdravenia
polymorph=premeny
booze=chľastu
sake=saké
sickness=choroby
fruit juice=ovocnej šťavy
acid=kyseliny
oil=oleja
water=vody
holy water=svätenej vody
unholy water=neposvätenej vody""",'potion of %s','elixír %s')
fam("""ruby=rubínový
pink=ružový
orange=oranžový
yellow=žltý
emerald=smaragdový
dark green=tmavozelený
cyan=azúrový
sky blue=blankytný
brilliant blue=žiarivomodrý
magenta=purpurový
purple-red=fialovočervený
puce=gaštanový
milky=mliečny
swirly=vírivý
bubbly=bublinkový
smoky=dymový
cloudy=zakalený
effervescent=šumivý
black=čierny
golden=zlatý
brown=hnedý
fizzy=perlivý
dark=tmavý
white=biely
murky=kalný
clear=číry""",'%s potion','%s elixír')
fam("""enchant armor=očarovania zbroje
destroy armor=zničenia zbroje
confuse monster=zmätenia príšery
scare monster=zastrašenia príšery
remove curse=zrušenia kliatby
enchant weapon=očarovania zbrane
create monster=stvorenia príšery
taming=ochočenia
genocide=genocídy
light=svetla
teleportation=teleportácie
gold detection=odhalenia zlata
food detection=odhalenia jedla
identify=identifikácie
magic mapping=čarovného mapovania
amnesia=amnézie
fire=ohňa
earth=zeme
punishment=trestu
charging=nabitia
stinking cloud=smradľavého oblaku
mail=pošty""",'scroll of %s','zvitok %s')
objs['scroll of blank paper']='nepopísaný zvitok'
fam("""dig=kopania
magic missile=čarovnej strely
fireball=ohnivej gule
cone of cold=mrazivého kužeľa
sleep=spánku
finger of death=prsta smrti
light=svetla
detect monsters=odhalenia príšer
healing=liečenia
knock=odomknutia
force bolt=silovej strely
confuse monster=zmätenia príšery
cure blindness=vyliečenia slepoty
drain life=vysatia života
slow monster=spomalenia príšery
wizard lock=čarovného zámku
create monster=stvorenia príšery
detect food=odhalenia jedla
cause fear=vyvolania strachu
clairvoyance=jasnovidectva
cure sickness=vyliečenia choroby
charm monster=očarenia príšery
haste self=zrýchlenia
detect unseen=odhalenia skrytého
levitation=levitácie
extra healing=silného liečenia
restore ability=obnovy schopností
invisibility=neviditeľnosti
detect treasure=odhalenia pokladu
remove curse=zrušenia kliatby
magic mapping=čarovného mapovania
identify=identifikácie
turn undead=zahnania nemŕtvych
polymorph=premeny
teleport away=odteleportovania
create familiar=stvorenia spoločníka
cancellation=zrušenia mágie
protection=ochrany
jumping=skákania
stone to flesh=premeny kameňa na mäso
chain lightning=reťazového blesku""",'spellbook of %s','kniha kúzla %s')
objs['spellbook of blank paper']='nepopísaná kniha'
fam("""parchment=pergamenová
vellum=velínová
ragged=ošúchaná
dog eared=dodrbaná
mottled=fľakatá
stained=zašpinená
cloth=plátená
leathery=kožená
white=biela
pink=ružová
red=červená
orange=oranžová
yellow=žltá
velvet=zamatová
light green=svetlozelená
dark green=tmavozelená
turquoise=tyrkysová
cyan=azúrová
light blue=svetlomodrá
dark blue=tmavomodrá
indigo=indigová
magenta=purpurová
purple=nachová
violet=fialová
tan=béžová
plaid=károvaná
light brown=svetlohnedá
dark brown=tmavohnedá
gray=sivá
wrinkled=pokrčená
dusty=zaprášená
bronze=bronzová
copper=medená
silver=strieborná
gold=zlatá
glittering=trblietavá
shining=žiarivá
dull=matná
thin=tenká
thick=hrubá
checkered=šachovnicová
plain=obyčajná""".replace('dodrbaná','zohnutá'),'%s spellbook','%s kniha kúziel')
fam("""light=svetla
secret door detection=odhalenia tajných dverí
enlightenment=osvietenia
create monster=stvorenia príšery
wishing=želaní
stasis=strnulosti
nothing=ničoho
striking=úderu
make invisible=zneviditeľnenia
slow monster=spomalenia príšery
speed monster=zrýchlenia príšery
undead turning=zahnania nemŕtvych
polymorph=premeny
cancellation=zrušenia mágie
teleportation=teleportácie
opening=otvárania
locking=zamykania
probing=skúmania
digging=kopania
magic missile=čarovnej strely
fire=ohňa
cold=mrazu
sleep=spánku
death=smrti
lightning=blesku""",'wand of %s','prútik %s')
fam("""glass=sklenený
balsa=balzový
crystal=krištáľový
maple=javorový
pine=borovicový
redwood=sekvojový
oak=dubový
ebony=ebenový
marble=mramorový
tin=cínový
brass=mosadzný
copper=medený
silver=strieborný
platinum=platinový
iridium=irídiový
zinc=zinkový
aluminum=hliníkový
uranium=uránový
iron=železný
steel=oceľový
hexagonal=šesťhranný
short=krátky
runed=runový
long=dlhý
curved=zahnutý
forked=rozvetvený
spiked=ostnatý
jeweled=vykladaný""",'%s wand','%s prútik')
for c in ['white','red','orange','blue','black','green','yellow','yellowish brown','violet']:
    objs[f'{c} gem']=C[c]+' drahokam'; objs[f'worthless piece of {c} glass']='bezcenné '+neu(C[c])+' sklíčko'
for (c,m) in list(IT):
    if c=='object' and m.startswith('scroll labeled '): objs[m]='zvitok s nápisom '+m[15:]
for k,v in objs.items(): noun('object',k,v)
def nf(k,g,s,p): add('object',k,[f'{{{g}}}{s}',f'{{{g}}}{p}'],IT.get(('object',k)))
nf('%s corpse','f','mŕtvola %{@gen}1$s','mŕtvoly %{@gen}1$s'); nf("%s's corpse",'f','mŕtvola %{@gen}1$s','mŕtvoly %{@gen}1$s')
nf('%s egg','n','vajce %{@gen}1$s','vajcia %{@gen}1$s')
for a,b,c in (('','',''),('historic ','historická ','historické '),('empty ','prázdna ','prázdne '),('empty historic ','prázdna historická ','prázdne historické ')):
    nf(a+'statue of %s','f',b+'socha %{@gen}1$s',c+'sochy %{@gen}1$s')
nf('figurine of %s','f','figúrka %{@gen}1$s','figúrky %{@gen}1$s')
T={'':('','mäsom'),'rotten ':('zhnitá ','mäsom'),'homemade ':('domáca ','mäsom')}
def tin(k,adj,what):
    pl=adjpl(adj.strip(),'f','f')+' ' if adj else ''
    for m in ('',' meat'):
        nf(k+m,'f',adj+'konzerva '+what,pl+'konzervy '+what)
for a,(b,_) in T.items(): tin(a+'tin of %s',b,'s mäsom %{:z@gen}1$s')
tin('tin of soup made from %s','','s polievkou %{:z@gen}1$s')
for a,b in {'french fried':'vyprážaným','pickled':'nakladaným','boiled':'vareným','smoked':'údeným','dried':'sušeným','deep fried':'fritovaným','szechuan':'sečuánskym','broiled':'grilovaným','stir fried':'restovaným','sauteed':'opekaným','candied':'kandizovaným','pureed':'mixovaným'}.items():
    tin(f'tin of {a} %s','',('so' if b[0] in 'sš' else 's')+f' {b} mäsom %{{:z@gen}}1$s')
# --- šablóny ---
SH={'ý':'%{1:ý|á|é|í|é}','y':'%{1:y|a|e|i|e}','í':'%{1:í|ia|ie|í|ie}','úci':'%{1:úci|úca|úce|úci|úce}'}
def adj(ctx,mid,a,pre=''):
    e='úci' if a.endswith('úci') else a[-1]; add(ctx,mid,[pre+a[:-len(e)]+SH[e]+' %1$s'])
for k,v in {'small':'malý','medium':'stredný','large':'veľký','partly used':'použitý','first':'prvý','second':'druhý','third':'tretí','fourth':'štvrtý','fifth':'piaty','sixth':'šiesty','seventh':'siedmy','eighth':'ôsmy','ninth':'deviaty','tenth':'desiaty','cracked':'prasknutý','rotted':'zhnitý','burnt':'obhorený','rusty':'zhrdzavený','corroded':'skorodovaný','fixed':'spevnený','tempered':'tvrdený','rustproof':'nehrdzavejúci','corrodeproof':'nekorodujúci','rotproof':'nehnijúci','fireproof':'ohňovzdorný','uncursed':'neprekliaty','blessed':'požehnaný','cursed':'prekliaty','poisoned':'otrávený','greased':'namastený','diluted':'zriedený','partly eaten':'nadjedený','empty':'prázdny','locked':'zamknutý','unlocked':'odomknutý','broken':'vylomený','trapped':'nastražený'}.items():
    adj('objnam',k+' %s',v)
    if k in('cracked','rotted','burnt','rusty','corroded'):
        adj('objnam','very '+k+' %s',v,'veľmi '); adj('objnam','thoroughly '+k+' %s',v,'úplne ')
adj('objnam','very large %s','veľký','veľmi ')
adj('objnam','an unpaid %s','nezaplatený')
O=lambda k,v:add('objnam',k,[v])
O('%+d %s','%1$+d %2$s'); O('%ld %s','%1$ld %2$s'); O('%s (%d:%d)','%1$s (%2$d:%3$d)')
O('some %s','niekoľko %1$s'); O('%s named %s','%1$s menom %2$s'); O('%s called %s','%1$s typu %2$s')
O("%s's %s",'%2$s, čo patrí %{@dat}1$s'); O('your %s','%{your}1$s')
O('%s and its contents','%1$s s obsahom'); O('the contents of %s','obsah %{@gen}1$s')
O('%s containing %ld item','%1$s (vnútri %2$ld predmet)'); O('%s containing %ld items','%1$s (vnútri %2$ld %{2:predmet|predmety|predmetov})')
for k,v in {'being worn; slippery':'na sebe; klzké','being donned; slippery':'práve si obliekaš; klzké','being doffed; slippery':'práve si vyzliekaš; klzké','chained to you':'pripútané k tebe','attached to you':'pripevnené k tebe','laid by you':'toto si zniesla ty','no charge':'zadarmo','embedded in your skin':'zarastené v koži','tethered to right hand':'na remeni v pravej ruke','tethered to left hand':'na remeni v ľavej ruke','tethered to hands':'na remeni v rukách','wielded in right hand':'v pravej ruke','wielded in left hand':'v ľavej ruke','being worn':'na sebe','being donned':'práve si obliekaš','being doffed':'práve si vyzliekaš','weapon in right hand':'zbraň v pravej ruke','weapon in left hand':'zbraň v ľavej ruke','weapon in hands':'zbraň v oboch rukách','wielded':'v ruke','alternate weapon; not wielded':'náhradná zbraň; nie je v ruke','alternate weapons; not wielded':'náhradné zbrane; nie sú v ruke','in quiver':'v tulci','in quiver pouch':'vo vrecku tulca','at the ready':'pripravené','lit':'svieti','on left hand':'na ľavej ruke','on right hand':'na pravej ruke'}.items(): O(f'%s ({k})',f'%1$s ({v})')
O('%s (attached to %s)','%1$s (pripnuté %{:k@dat}2$s)')
O('%s (%d of 7 candle attached)','%1$s (%2$d sviečka zo 7)'); O('%s (%d of 7 candles attached)','%1$s (%2$d %{2:sviečka|sviečky|sviečok} zo 7)')
O('%s (%d of 7 candle, lit)','%1$s (%2$d sviečka zo 7, svieti)'); O('%s (%d of 7 candles, lit)','%1$s (%2$d %{2:sviečka|sviečky|sviečok} zo 7, svieti)')
O('%s (unpaid, %ld %s)','%1$s (nezaplatené, %2$ld %3$s)'); O('%s (contents, %ld %s)','%1$s (obsah, %2$ld %3$s)'); O('%s (for sale, %ld %s)','%1$s (na predaj, %2$ld %3$s)')
O('%s with text \\"%s\\"','%1$s s nápisom \\"%2$s\\"'); O('%s labeled \\"%s\\"','%1$s s nápisom \\"%2$s\\"'); O('%s with %s motif','%1$s (motív: %2$s)')
IT[('monnam','peaceful %s')]=None
for k,v in {'bite-covered':'dohryzený','hurtling':'letiaci','falling':'padajúci','high':'vysoký','renegade':'odpadlícky','guardian':'strážny','blinded':'oslepený','poor':'úbohý','immobile':'nehybný','angry':'nahnevaný','beautiful':'krásny','plain':'obyčajný','blind':'slepý','sleeping':'spiaci','invisible':'neviditeľný','saddled':'osedlaný','peaceful':'mierumilovný'}.items():
    if v.endswith('iaci'): add('monnam',k+' %s',[v[:-4]+'%{1:iaci|iaca|iace|iaci|iace} %1$s'])
    else: adj('monnam',k+' %s',v)
for c,k in (('monname','poor %s'),('monname','peaceful %s'),(None,'Resuming regular play.'),(None,'Resetting time to move #%ld.')): IT[(c,k)]=None
IT[('monnam','%s called %s')]=None; add('monnam','%s called %s',['%1$s menom %2$s'])
for k in ('poor %s','peaceful %s'): add('monname',k,['%1$s']) # meno sa neskloňuje, prívlastok by sa nezhodoval
add('monnam','%s of %s',['%1$s (boh: %2$s)'])
P=lambda k,v:add('pronoun',k,[v])
IT.update({('pronoun','She'):None,('pronoun','He'):None}); P('She','{f}Ona'); P('He','{m}On'); P('it','{n}niečo'); P('someone','{m}niekto'); P('something','{n}niečo'); used['niečo']=N['niečo']; used['niekto']=N['niekto']
for k in('himself','itself'): P(k,'{m}seba')
P('herself','{f}seba'); P('themselves','{m}seba')
add('currency','zorkmid',['{i}zorkmid','{i}zorkmidy'],'zorkmids'); used['zorkmid']=N['zorkmid']
for w in 'obchod predajňa antikvariát lahôdky klenotníctvo železiarstvo'.split(): used[w]=N[w] # skloňovanie typov obchodov
add('currency','gold piece',['{f}zlatka','{f}zlatky'],'gold pieces')
IT.setdefault(('trap','hidden trap'))
for w in 'ball of cold|ball of lightning|burning oil|death field|disintegration field|explosion|fireball|magical blast|poison gas cloud|splash of acid|tower of flame'.split('|'): IT.setdefault(('explosion',w))
for l in lines('slova.txt'):
    c,k,v=re.match(r'(\w+):(.*?)=(.*)',l).groups()
    if c=='color':
        e=v[-1]; b=v[:-1]; add(c,k,['|'.join(b+x for x in SH[e][4:-1].split('|'))])
    elif c in('artifact',): g,s=v.split(' ',1); add(c,k,[f'{{{g}}}{s}'])
    else: noun(c,k,v)
# --- hlášky ---
CASE=dict(g='gen',d='dat',a='acc',l='loc',i='ins')
def expand(mid,t):
    mid=mid or '%s%s%s'
    t=re.sub(r'(\{\^?(\d)\}) je ',r'\1 %{\2:je|je|je|sú} ',t)
    conv=re.findall(r'%([-+#0 ]*\d*l*[a-zA-Z])',mid.replace('%%',''))
    def arg(m):
        cap,kind,prep,n,c=m.groups(); n=int(n)
        if n>len(conv): raise SystemExit(f'zlý argument: {mid}')
        if conv[n-1]!='s' or c in('p','c','n'): return f'%{n}${conv[n-1]}'
        op=(cap or '')+(kind or '')+(prep and ':'+prep[:-1] or '')+('@'+CASE[c] if c else '')
        return '%{'+(op or '@nom')+'}'+f'{n}$s'
    t=re.sub(r'\{(\^?)(svoj|your|this)?(\w+:)?(\d)([gdaliupcn]?)\}',arg,t)
    E={'':'|a|o|i','o':'ol|la|lo|li','ý':'ý|á|é|í|é','y':'y|a|e|i|e','í':'í|ia|ie|í|ie'}; U={'':'|a','o':'ol|la','ý':'ý|á','y':'y|a','í':'í|ia','ým':'ým|ou'}
    t=re.sub(r'(\w*)š\[iel\]',r'%{u:\1šiel|\1šla}',t)
    def sel(m):
        stem,k,e=m.groups(); T=U if k=='u' else E
        if e=='' and re.search(r'[^aáäeéiíoóôuúyý]ol$',stem) and stem.lower() not in('bol','nebol'): return stem[:-2]+'%{'+k+':'+T['o']+'}'
        return stem+'%{'+k+':'+T[e]+'}'
    return re.sub(r'(\w*)\[([u\d])([^\W\d]*)\]',sel,t)
for l in lines('smrti.txt'):
    c,r=l.split('|',1); k,v=r.split('=>',1); IT.setdefault((c,k)); add(c,k,[expand(k,v)])
BOH=[l.split('=') for l in lines('bohovia.txt')]
for k,v in BOH:
    IT.setdefault(('god',k)); add('god',k,[v])
    w=v.split(); w[0]=N[w[0]].S[1] if w[0] in N else w[0]
    if k[0].isupper() and k!='Tooth Fairy': IT.setdefault(('killer','the wrath of '+k)); add('killer','the wrath of '+k,['{i}hnev '+' '.join(w)])
for l in lines('pojmy.txt'):
    c,r=l.split('|',1); k,v=r.split('=',1)
    if c=='cmdmenu': IT.setdefault((c,k))
    m=re.match(r'(.*)<(.)>$',v)
    if m and c in('raceadj','align','gender'): v='|'.join(m[1]+x for x in SH[m[2]][4:-1].split('|'))
    elif c!='plsel': v=expand('',v)
    if c=='status':
        t=[x for x in ('status','status1','status2') if (x,k) in IT]
        if not t: warn.append(f'neznámy stav {k}')
        for x in t: add(x,k,[v])
    else: add(c,k,[v])
for l in lines('hodnosti.txt'):
    k,v=l.split('='); m,f=v.split('/')
    add('rank',k,['|'.join(x for x in ('{m}'+m if m else '','{f}'+f) if x)])
# texty mimo talianskeho katalógu: povolené, ak ich zdrojáky naozaj obsahujú
ZDROJ=re.sub(r'"\s*"','',''.join(open(f'../src/src/{f}.c').read() for f in('cmd','getpos','options','zap','pickup','pager')))
for l in lines('prikazy.txt'):
    k,v=l.split('=',1)
    if '"'+k+'"' not in ZDROJ: warn('neznámy príkaz: '+k)
    IT.setdefault((None,k)); add(None,k,[v])
IT.setdefault((None,' in area')); add(None,' in area',[' v oblasti']) # skladá strsubst()
for l in [*lines('hlasky_skladane.txt'),*lines('hlasky_skladane2.txt'),*lines('hlasky_kronika.txt'),*lines('hlasky_mimo.txt'),*lines('hlasky_ovladanie.txt'),*lines('hlasky_ladenie.txt')]: IT.setdefault((None,l.split('=>')[0]))
IT.setdefault((None,'%s%s: unknown extended command.'))
add(None,'#terrain encodings:',['#terrain – kódy terénu:']) # v hlasky_*.txt by # bol komentár
for k,v in (('confused','zmätenosť'),('stunned','omráčenie')): IT[('property',k)]=None; add('property',k,[v]) # názov stavu; inde „zmätene“
# hodnoty v zozname volieb; slová, ktoré sa píšu do nastavení (full, run…), ostávajú
for k,v in dict([l.split('=') for l in """false=nie
true=áno
off=vypnuté
on=zapnuté
disabled=vypnuté
enabled=zapnuté
included=áno
excluded from build=nie je v tomto zostavení
unknown=neznáme
(none)=(nič)
none=nič
by order of discovery within each class=podľa poradia objavenia v každej triede
3 top/2 around=3 najlepšie/2 okolo
full compass=úplný kompas""".split('\n')]).items(): IT[('option',k)]=None; add('option',k,[v])
for k,v in (('0=off','0=vypnuté'),('1=on, O/S adjusted','1=zapnuté, systém prispôsobený'),('2=on, O/S unchanged','2=zapnuté, systém bez zmeny'),('2=auto','2=automaticky'),('1=on','1=zapnuté')): IT[('option',k)]=None; add('option',k,[v])
VOLBY=ZDROJ+re.sub(r'"\s*"','',''.join(open('../src/'+f).read() for f in('include/optlist.h','util/mdlib.c','src/mdlib.c') if os.path.exists('../src/'+f)))
for l in lines('hlasky_volby.txt'):
    k=l.split('=>')[0]
    if '"'+k+'"' in VOLBY: IT.setdefault((None,k))
for l in lines('hlasky_pomoc.txt'):
    k=l.split('=>')[0]
    if '"'+k+'"' in ZDROJ: IT.setdefault((None,k))
for l in lines('tutorial.txt'): k,v=l.split('=>'); IT[(None,k)]=None; add(None,k,[v])
LEG=open('uvod_legacy.txt').read().rstrip('\n').split('\n====\n')
for (c,k) in list(IT):
    if c=='quest' and k.startswith('It is written in the Book'):
        add(c,k,[expand('',LEG[0 if 'newly trained' in k else 1].replace('\n','\\n'))])
import questy
QO=questy.original(); QV={}; HOTOVO=set()
esc=lambda s:s.replace('\\','\\\\').replace('"','\\"').replace('\t','\\t').replace('\n','\\n')
def riadok(l,z): # dĺžka riadka po dosadení
    l=re.sub(r'%\{[ud]:([^|}]*)\|([^}]*)\}',lambda m:max(m[1],m[2],key=len),l)
    return len(re.sub(r'%[a-zA-Z](\{\w\})?','x'*z,l))
for r,L in QO.items():
    P=questy.preklad(r)
    for i,t in P.items():
        if i>len(L): warn.append(f'questy/{r}.txt #{i}: také číslo nie je'); continue
        k,o=L[i-1]; w=f'questy/{r}.txt #{i} ({k})'
        if QV.setdefault(o,t)!=t: warn.append(w+': dvakrát a inak')
        for x in re.findall(r'%(?!\{)(.)',t):
            if x not in re.findall(r'%(.)',o) and x!='c' and not(x=='r' and re.search('%[cR]',o)): warn.append(f'{w}: %{x} nie je v origináli')
        if re.search(r'%[a-zA-Z][aAhHiIjJpPsSt]|%[^dD]\{\w\}|\[u',t): warn.append(w+': zlý kód')
        if '\n' in o:
            for l in t.split('\n'):
                if riadok(l,9)>79: warn.append(f'{w}: dlhý riadok: {l}')
        elif re.search(r'^\[',o) and t[:1]!='[': warn.append(w+': chýba [')
for r,L in QO.items():
    for i,(k,o) in enumerate(L,1):
        e=esc(o)
        if ('quest',e) not in IT or o in HOTOVO or o.startswith('It is written in the Book'): continue
        HOTOVO.add(o)
        if o in QV: add('quest',e,[esc(QV[o])])
        else: warn.append(f'questy/{r}.txt #{i} ({k}): chýba')
ATR=dict(strength='Sila',intelligence='Inteligencia',wisdom='Múdrosť',dexterity='Obratnosť',constitution='Odolnosť',charisma='Charizma')
CAST=dict(day='d',hour='h',minute='min',second='s')
UR={'no skill with':'žiadna','unskilled in':'nevycvičená','basic skill with':'základná','skilled in':'dobrá','expert skill with':'vynikajúca','master skill with':'majstrovská','grand master skill with':'veľmajstrovská'}
def gener(k):
    n=[0]
    def a(): n[0]+=1; return f'%{n[0]}$s'
    m=re.match(r' Your (\w+) (?:is|was) %s(?: \((current|final); (.*)\))?\.$',k)
    if m and m[1] in ATR:
        t=f' {ATR[m[1]]}: {a()}'
        if m[3]: t+=' (teraz; '+', '.join({'peak':'maximum','base':'základ','limit':'hranica','innate limit':'vrodená hranica'}[x.split(':')[0]]+': '+a() for x in m[3].split(', '))+')'
        return t+'.'
    m=re.match(r' Total elapsed playing time (?:is|was) (.*)\.$',k)
    if m: return ' Celkový čas hry: '+' '.join(f'{a()} '+CAST[u] for u in re.findall(r'%s (\w+?)s?\b',m[1]))+'.'
    m=re.match(r' You (?:have|had|are|were) (.*?) %s( and (?:can|could).*)?\.$',k)
    if m and m[1] in UR: return f' Zručnosť ({a()}): {UR[m[1]]}'+(', dá sa zlepšiť' if m[2] else '')+'.'
for (c,k) in list(IT):
    if c is None and k[:1]==' ':
        try: g=gener(k)
        except KeyError as e: warn.append(f'? {k} {e}'); continue
        if g: add(None,k,[g])
lc=lambda s:s[0].lower()+s[1:]
msgs={}
for f in sorted(glob.glob('hlasky_*.txt')):
    for l in lines(f):
        k,v=l.split('=>',1)
        if k in msgs: warn.append('hláška dvakrát: '+k)
        msgs[k]=v
def sen(v):
    m=re.match(r'(Počuješ|Cítiš|Vidíš)( sa)?([ ,].*)$',v)
    return f'Sníva sa ti, že{m[2] or ""} {m[1].lower()}{m[3]}' if m else 'Sníva sa ti: '+v
for k,v in list(msgs.items()):
    if k.startswith('You '):
        d='You dream that you '+k[4:]
        if (None,d) in IT and d not in msgs: msgs[d]=sen(v)
        if k.startswith('You hear '):
            d='You barely hear '+k[9:]
            if (None,d) in IT and d not in msgs and v.startswith('Počuješ'): msgs[d]='Sotva p'+v[1:]
        if k.startswith('You see '):
            d='You sense '+k[8:]
            if (None,d) in IT and d not in msgs and v.startswith('Vidíš'): msgs[d]='Cítiš'+v[5:]
for k,v in msgs.items(): add('rolefmt' if ('rolefmt',k) in IT else None,k,[expand(k,v)])
# --- tvary ---
tab={'decl s':{},'decl p':{},'decl g':{}}
def dec(t,k,row,src):
    v=','.join(row)
    if tab[t].setdefault(k,v)!=v: warn.append(f'kolízia {t} {k}: {tab[t][k]} / {v} ({src})')
for n in N.values():
    if n.adj: continue
    if n.S: dec('decl s',n.S[0],n.S[1:],n.lemma)
    dec('decl p',n.P[0],n.P[1:],n.lemma)
    g=n.P[1]; dec('decl g',g,[g,n.P[2],g,n.P[4],n.P[5]],n.lemma)
for t in tab:
    for k,v in tab[t].items(): add(t,k,[v])
# slová, ktoré hra prijme od hráča (želania, genocída, premena)
import zelania
PRI=dict(l.split('=',1) for l in lines('prisery.txt'))
ART={m[2]:m[3] for m in (re.match(r'(\w+):(.*?)=(?:[mfni]\+? )?(.*)',l) for l in lines('slova.txt')) if m and m[1]=='artifact'}
TY,tk=zelania.tabulka('zelania.txt',N,INV,objs,PRI,ART)
for c,k,v in TY: add(c,k,[v])
hdr='''# NetHack 5.0	lang_sk.po
# Slovenský preklad.  NetHack may be freely redistributed.
# Generované z ../sk/ skriptom zostav.py.

msgid ""
msgstr ""
"Project-Id-Version: nethack-sk\\n"
"Language: sk\\n"
"MIME-Version: 1.0\\n"
"Content-Type: text/plain; charset=UTF-8\\n"
"Content-Transfer-Encoding: 8bit\\n"
'''
open(SRC+'/dat/lang_sk.po','w',encoding='utf-8').write(hdr+'\n'+'\n\n'.join(PO)+'\n')
# celé textové súbory (pomocník): dat/<meno>.sk použije hra namiesto dat/<meno>
for f in sorted(os.listdir('subory')):
    t=open('subory/'+f,encoding='utf-8').read(); open(f'{SRC}/dat/{f}.sk','w',encoding='utf-8').write(t)
    for i,l in enumerate(t.split('\n'),1):
        if not f.startswith(('rumors','epitaph','engrave')) and len(l)>79 or '\t' in l: warn.append(f'subory/{f}:{i}: priširoký riadok alebo tabulátor')
# encyklopédia: dat/data.base.sk, z nej makedefs urobí data.sk
import encyklopedia
NAZ=[]
for b in PO:
    m=re.match(r'(?:#.*\n)*msgctxt "(monster|object|artifact|feature|terrain|trap)"\nmsgid "(.*)"\n(?:msgid_plural .*\n)?msgstr(?:\[0\])? "\{\w\+?\}([^|{%"]+)',b)
    if m: NAZ.append((m[2],m[3]))
for l in open('prisery.txt',encoding='utf-8'):  # ženské mená príšer
    if '/' in l and l[0]!='#':
        e,s=l.rstrip('\n').split('=',1)
        for x in s.split('/'):
            if x: NAZ.append((e.split('/')[0],x))
for l in open('bohovia.txt',encoding='utf-8'):
    if '=' in l and l[0]!='#': NAZ.append(tuple(l.rstrip('\n').split('=',1)))
for l in open('pojmy.txt',encoding='utf-8'):
    c,_,r=l.rstrip('\n').partition('|')
    if '=' in r and (c in('race','dungeon') or c=='questword' and re.match('[Tt]he ',r)):
        e,s=r.split('=',1)
        for x in s.split('|'): NAZ.append((re.sub('^[Tt]he ','',e),re.sub(r'^\{.*?\}','',x)))
print('želania:',len(TY),'tvarov, dvojznačné:',len(tk),'; '.join(f'{a} = {b} / {c}' for a,b,c in tk[:400]) if '-z' in sys.argv else '(výpis: -z)')
ep,ev,ew=encyklopedia.generuj(NAZ,SRC+'/dat/data.base.sk'); warn+=ew
# jednotnosť výrazov (jednotne.txt)
VETY=[l.rstrip('\n').split('=>',1) for f in sorted(glob.glob('hlasky_*.txt')) for l in open(f,encoding='utf-8') if '=>' in l and l[0]!='#']
PRAV=[l.rstrip('\n') for l in open('jednotne.txt',encoding='utf-8') if l[0]!='#' and l.strip()]
OKDV={l.split('=',1)[1] for l in PRAV if l.startswith('dvojica=')}; DV={}
for l in PRAV:
    if l.startswith('dvojica='): continue
    en,zle,ok=l.split('=>')
    for a,b in VETY:
        if re.search(en,a,re.I) and re.search(zle,b,re.I): warn.append(f'jednotnosť: {a} => {b} (použi: {ok})')
for a,b in VETY:
    k=re.sub(r'[.!?]+$','',a); v=re.sub(r'[.!?]+$','',b).replace('zasiah[1o]','zasiahol[1]')
    if DV.setdefault(k,v)!=v and k not in OKDV: warn.append(f'jednotnosť, líši sa len koncom: {k} => {DV[k]} / {v}')
from collections import Counter
cnt=Counter(c or 'hlášky' for c,_ in seen); tot=Counter(c or 'hlášky' for c,_ in IT)
print('položiek',len(PO)); print(f'encyklopédia: {ep}/{ev} hesiel, {len(NAZ)} názvov'); print(', '.join(f'{k}: {v}/{tot[k]}' for k,v in cnt.items() if k in tot and k!='grammar'))
for c in('monster','object','objnam','monnam'):
    m=[k for (x,k) in IT if x==c and (x,k) not in seen]
    if m: print('chýba',c,len(m),m[:25])
warn.sort(key=lambda w:not w.startswith('jednotnosť')); print(len(warn),'upozornení'); print('\n'.join(warn[:60]))
print('NEMÁM MENO:',NEM) if NEM else None
