"""python3 testy/veci5.py - hádzanie, rytie, písanie, padací most, výstroj príšer, pomenúvanie, prezeranie okolia a záver hry v skutočnej hre; EN = zvyšok angličtiny"""
from veci import *; import re; from veci2 import prisera,OK
def hadzanie(s):
    x=s.z('blessed +2 aklys'); s.k('w'+x); [s.k('t'+x+d) for d in 'l<>']; x=s.z('blessed rustproof +3 boomerang'); [s.k('t'+x+d) for d in 'lh']
    for i in['expensive camera','egg','cream pie','dagger','blessed +2 Mjollnir','2 potions of sickness','melon']: x=s.z(i); s.k('t'+x+'<'); s.k('t'); s.k('\x1b')
    x=s.z('200 gold pieces'); s.k('t$<'); s.k('t$l'); s.k('t$.')
def jednorozec(s):
    for g in['ruby','worthless piece of red glass','rock','emerald']: prisera(s,'gray unicorn',0); x=s.z(g); [s.k('t'+x+d) for d in 'lhjk']
    prisera(s,'hostile soldier ant',0); x=s.z('30 darts'); s.k('n9t'+x+'l'); s.k('t'+s.z('cockatrice corpse')+'l')
def rytie(s):
    for w in['wand of digging','wand of fire','wand of lightning','wand of slow monster','wand of speed monster','wand of sleep','wand of striking','wand of cold','wand of nothing','wand of cancellation']:
        x=s.z(w); s.k('E'+x); s.k('n'); s.k('Elbereth\r'); s.k('\x1b'); s.k('s')
def rytie2(s):
    s.k('E-'); s.k('ahoj\r'); s.k('E-'); s.k('y'); s.k('svet\r'); s.k(':'); s.k('E-'); s.k('n'); s.k('\x1b')
    for w in['magic marker','athame','2 daggers','cursed -3 dagger','towel','scroll of light','hard gem','loadstone','potion of water','axe']: x=s.z(w); s.k('E'+x); s.k('y'); s.k('skúška\r'); [s.k('s') for _ in range(2)]
    s.k(':'); s.z('grave'); s.k('E-'); s.k('n'); s.k('rip\r')
def pisanie(s):
    m=s.z('blessed magic marker (0:90)'); s.k('r'+s.z('scroll of light'))
    for t,n in(('blank scroll','svetla'),('blank scroll','zvitok svetla'),('blank scroll','identify'),('blank scroll','očarovania zbrane'),('blank scroll','blbosť'),('blank spellbook','spánku'),('blank spellbook','kniha kúziel spánku'),('blank spellbook','light'),('scroll of light','x'),('novel','x'),('blank scroll','sex')): x=s.z(t); s.k('a'+m); s.k(x); s.k(n+'\r'); s.k('\x1b')
def most(s):
    s.k('#wizloaddes\r'); s.k('most.lua\r',.6); s.k('\x06'); w=s.z('wand of opening'); l=s.z('wand of locking'); f=s.z('wand of striking'); s.k('_'); s.k('<'); s.k('.'); s.k('.'); [s.k('L') for _ in range(6)]
    for x in(w,l,w): s.k('z'+x+'l')
    prisera(s,'hostile hill orc',0); [s.k('l') for _ in range(2)]; s.k('z'+l+'l'); s.k('z'+w+'l'); [s.k('L') for _ in range(3)]
    prisera(s,'hostile fog cloud',0); prisera(s,'hostile hill giant',0); s.k('z'+l+'l'); s.k('z'+w+'l'); s.k('z'+f+'l'); s.k('s')
def vystroj(s):
    for m in['hostile soldier','hostile Woodland-elf','hostile dwarf']:
        for i in['cloak of protection','plate mail','helmet','small shield','leather gloves','high boots']: s.z(i); s.k('d'); s.k('\x1b')
        prisera(s,m,3); [(s.k('z'+s.z('wand of polymorph')+d)) for d in OK]; [s.k('s') for _ in range(3)]
def mena(s):
    prisera(s,'peaceful Izchak',0); prisera(s,'peaceful newt',0); prisera(s,'peaceful Death',0)
    for d in OK[:4]: s.k('Cm'+d+'.'); s.k('Fred\r'); s.k('\x1b')
    for i in['Excalibur','novel','2 daggers','potion of light']: x=s.z(i); s.k('Ci'+x); s.k('Meno\r'); s.k('Co'+x); s.k('Druh\r'); s.k('\x1b')
    s.k('Cf'); s.k('.'); s.k('\x1b'); s.k('Cm.'); s.k('\x1b'); s.k('C'); s.k('\x1b')
def okolie(s):
    s.k('E-'); s.k('ahoj\r'); s.z('bear trap'); s.k('l'); s.z('altar'); prisera(s,'hostile hidden piercer',0); s.z('dagger')
    s.k('/'); s.k('\x1b')
    for c in 'mMoOtTeE': s.k('/'+c); s.k('\x1b')
    for d in ['.',*OK]: s.k(';'+(d if d=='.' else d+'.')); s.k('\x1b')
    s.k('^'); s.k('l')
def gula(s):
    x=s.z('cursed scroll of punishment'); s.k('r'+x); [s.k(c) for c in 'llll']; s.k('n20;'); s.z('pit'); [s.k(c) for c in 'hhhh']; s.k(':'); s.z('web'); [s.k(c) for c in 'llll']; b=s.k(','); s.k('>'); [s.k('t'+s.z('dagger')+'l')]
def zaver(s,uvod):
    for i in['3 rubies','2 worthless pieces of red glass','blessed Sting','Bell of Opening','blessed potion of oil']: s.z(i)
    t=uvod()
    for _ in range(30):
        s.v.append(' / '.join(re.sub(' +',' ',q).strip() for q in t.split('\n') if re.search('[a-zá-ž]{3}',q))[:1500])
        r=t.split('\n')[0]; t=s.h.k('n' if 'pamäte' in t else 'y' if '[yn' in t else '\r',.15)
def koniec(s): zaver(s,lambda:s.h.k('#quit\r',.2))
def unik(s):
    s.k('#wizloaddes\r'); s.k('most.lua\r',.6); s.k('_'); s.k('<'); s.k('.'); s.k('.')
    zaver(s,lambda:s.h.k('<',.2))
R=[hadzanie,jednorozec,rytie,rytie2,pisanie,most,vystroj,mena,okolie,gula,koniec,unik]
def bez(f):
    s=S('Valkyrie')
    try: f(s)
    except Exception as e: s.v.append('CHYBA '+repr(e)[:80])
    return f.__name__,s.v
if __name__=='__main__':
    with ThreadPoolExecutor(len(R)) as ex:
        for n,v in ex.map(bez,R):
            print('##',n)
            for l in v: print('EN' if len(EN.findall(l))>1 else '  ',l[:1500 if n in('koniec','unik') else 230])
