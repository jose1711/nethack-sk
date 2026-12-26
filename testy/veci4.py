"""python3 testy/veci4.py [pohlavie] - artefakty, zručnosti, prehľad podzemia, trezor, kňaz, výbuchy, kúzla príšer, Čarodejník, démoni a hádzanie v skutočnej hre; EN = zvyšok angličtiny"""
from veci import *; from veci2 import prisera,OK
def artefakty(s):
    prisera(s,'hostile hill orc',0); prisera(s,'hostile hill orc',0)
    for a in['Sting','Orcrist','Magicbane','Mjollnir','Excalibur','Vorpal Blade','Fire Brand','Frost Brand','Stormbringer','Sunsword']:
        x=s.z('blessed '+a); s.k('w'+x); [s.k('F'+d) for d in OK]; prisera(s,'hostile kobold',0); s.k('s')
    s.k('\\'); s.k('\x1b')
def vzyvanie(s):
    for a in['Orb of Detection','Heart of Ahriman','Staff of Aesculapius','Orb of Fate','Eye of the Aethiopica','Mitre of Holiness','Longbow of Diana','Master Key of Thievery','Eyes of the Overworld','Yendorian Express Card']:
        for n in range(2): x=s.z('blessed '+a if n==0 else a) if n==0 else x; s.k('#invoke\r'); s.k(x); s.k('\x1b')
def zrucnosti(s):
    s.k('#enhance\r'); s.k('\x1b'); s.k('#overview\r'); s.k('\x1b')
    for t in['throne','fountain','sink','grave','tree','altar']: s.z(t); s.k('\x04l'); s.k('l')
    s.k('#overview\r'); s.k('\x1b'); s.k('#annotate\r'); s.k('domček\r'); s.k('\x16'); s.k('5\r'); s.k('#overview\r'); s.k('\x1b'); s.k('\x16'); s.k('?'); s.k('\x1b'); s.k('\x0f'); s.k('\x1b')
    for i in['3 daggers','two-handed sword','small shield','cursed dagger','lance']: x=s.z(i); s.k('w'+x); s.k('Q'+x); s.k('W'+x); s.k('X'); s.k('x'); s.k('\x1b')
def zbrane(s):
    for i in['elven dagger','cursed tin opener','dagger','dart','worm tooth']:
        x=s.z(i); s.k('w'+x)
        for z in['blessed scroll of enchant weapon']*4+['cursed scroll of enchant weapon','scroll of remove curse']: s.k('r'+s.z(z))
    s.k('w-'); s.k('r'+s.z('scroll of enchant weapon')); s.k('r'+s.z('cursed scroll of enchant weapon'))
def objavy(s):
    for i in['potion of healing','pink potion','scroll of identify','scroll labeled FOOBAR','wand of sleep','ring of hunger','spellbook of sleep','high boots','small shield','amulet of life saving','ruby','dwarvish iron helm','Bell of Opening','cloak of protection']: s.z(i)
    x=s.z('scroll of light'); s.k('#name\r'); s.k('o'); s.k(x); s.k('skúška\r'); [s.k('r'+s.z('blessed scroll of identify')) for _ in range(2)]
    s.k('\\'); [s.k(' ') for _ in range(4)]; s.k('m\\'); s.k('\x1b'); s.k('`'); s.k('a'); s.k('\x1b')
def prehlad(s):
    for l in['oracle','bigrm','medusa','castle','valley']: s.k('\x16'); s.k(l+'\r'); [s.k('\x1b') for _ in range(2)]
    s.k('#overview\r'); [s.k(' ') for _ in range(3)]; s.k('\x1b'); s.k('#annotate\r'); s.k('peklo\r'); s.k('#annotate\r'); s.k('\x1b')
def elixiry(s):
    for m in['newt','kobold','peaceful pony']:
        prisera(s,m,0); [(s.k('t'+s.z('potion of '+e)),s.k('l'),s.k('t'),s.k('\x1b')) for e in['acid','water','sleeping']]
    x=s.z('potion of sickness'); s.k('t'+x); s.k('<'); prisera(s,'hostile soldier ant',3)
def straz(s):
    prisera(s,'peaceful guard',1); prisera(s,'hostile aligned cleric',8); prisera(s,'hostile kobold shaman',8); prisera(s,'hostile Angel',3); prisera(s,'hostile golden naga',5)
def cernokn(s): prisera(s,'hostile orc shaman',8); prisera(s,'Wizard of Yendor',12); prisera(s,'hostile Orcus',4); prisera(s,'hostile arch-lich',8)
def demoni(s):
    for m in['Juiblex','Baalzebub','Asmodeus','Dispater','Yeenoghu']: prisera(s,'peaceful '+m,1); s.k('#chat\r'); s.k('l'); s.k('0\r')
    x=s.z('100000 gold pieces'); prisera(s,'hostile water demon',4); prisera(s,'hostile balrog',4)
def vybuchy(s):
    for m in['gas spore','flaming sphere','freezing sphere','shocking sphere','newt','kobold','acid blob']: prisera(s,'hostile '+m,1)
    for c in['wand of fire','wand of cold','wand of lightning','wand of digging']: x=s.z(c); s.k('#force\r'); s.k('\x1b'); s.k('a'+x); s.k('y')
    x=s.z('2 cursed scrolls of fire'); s.k('r'+x); s.k('.'); x=s.z('blessed scroll of fire'); s.k('r'+x); s.k('.'); s.k('.')
def boje(s):
    for m in['hostile red dragon','hostile blue dragon','hostile soldier','hostile hill giant','hostile fog cloud','hostile vampire','hostile chameleon']: prisera(s,m,4); [s.k('F'+d) for d in OK]
def mreze(s):
    for t in['iron bars','iron bars','door','web']: s.z(t); [s.k(c) for c in'hl']
def obludy(s):
    for m in['hostile rust monster','hostile rock mole','hostile purple worm','hostile giant spider','hostile leprechaun','hostile gelatinous cube','hostile black pudding','hostile gremlin']: prisera(s,m,6)
def sliz(s):
    for g in['glob of green slime','glob of gray ooze','glob of green slime']: x=s.z(g); s.k('d'+x)
    [s.k('n20s') for _ in range(4)]
R=[artefakty,vzyvanie,zrucnosti,zbrane,objavy,prehlad,elixiry,straz,cernokn,demoni,vybuchy,boje,mreze,obludy,sliz]
def bez(f): s=S('Valkyrie'); f(s); return f.__name__,s.v
if __name__=='__main__':
    with ThreadPoolExecutor(len(R)) as ex:
        for n,v in ex.map(bez,R):
            print('##',n)
            for l in v: print('EN' if len(EN.findall(l))>1 else '  ',l[:230])
