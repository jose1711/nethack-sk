"""python3 testy/veci2.py [pohlavie] - kopanie, krádeže, zvádzanie, teleport, jazda, hudba, kopanie dier a inventár v skutočnej hre; EN = zvyšok angličtiny"""
from veci import *
OK='hjklyubn'
def prisera(s,m,n=6,co='s'):
    s.h.k('#wizgenesis\r'); s.k(m+'\r'); [s.k('m'+co) for _ in range(n)]
def cizmy(s): x=s.z('blessed +3 kicking boots'); s.k('W'+x)
def kop(s):
    cizmy(s)
    for co in['chest','100 gold pieces','dagger','boulder','corpse of a newt','heavy iron ball','potion of water','large box']: x=s.z(co); s.k('d'+x); s.k('h'); s.k('\x04l'); s.k('l'); s.k('l'); s.k('\x04h')
def kop2(s):
    cizmy(s)
    for t in['sink','throne','fountain','tree','grave','altar','iron bars','ladder up','pool','lava','ice','web','pit']: s.z(t); s.k('\x04.'); s.k('h'); [s.k('\x04l') for _ in range(5)]; s.k('l'); s.k('k')
def kop3(s):
    cizmy(s)
    for m in['peaceful watchman','shopkeeper','bat','floating eye','ghost','snake']: prisera(s,m,1); [s.k('\x04'+d) for d in OK]
def nymfy(s):
    for co in['cloak of protection','small shield','helmet','elven boots']: x=s.z(co); s.k('W'+x)
    for m in['hostile water nymph']*4+['hostile leprechaun','hostile monkey','hostile monkey','hostile violet fungus','hostile gelatinous cube']: prisera(s,m,7)
def demoni(s):
    for co in['ring of adornment','ring of light','cloak of protection','leather gloves']: s.z(co)
    for m in['hostile incubus','hostile incubus','hostile succubus','hostile succubus','hostile incubus']: prisera(s,m,6)
def utoky(s,co=('floating eye','rotting corpse','giant beetle','giant mimic','owlbear')):
    x=s.z('blessed +5 long sword'); s.k('w'+x)
    for m in co: prisera(s,'hostile '+m,2); [s.k('F'+d) for d in OK]
def utoky2(s): utoky(s,('trapper','black pudding','baby blue dragon','python','rope golem'))
def telep(s):
    s.k('\x14'); s.k('.'); s.k(','); s.k('\x1b'); s.k('#teleport\r'); s.k('.'); s.k('.')
    for c in['ring of teleport control','ring of teleportation']: s.p('P',c,'r')
    s.k('\x14'); s.k('.'); s.k('.'); s.p('r','cursed scroll of teleportation'); s.k('3\r'); s.k('\x16'); s.k('0\r'); s.k('n'); s.k('\x16'); s.k('5\r')
    for t in['teleportation trap','level teleporter','magic trap','magic portal']: s.z(t); s.k('>'); s.k('h'); s.k('l'); s.k('\x1b'); s.k('2\r')
    prisera(s,'hostile tengu',8); prisera(s,'hostile quantum mechanic',6)
    for d in'hj': x=s.z('wand of teleportation'); s.k('z'+x); s.k(d)
    s.k('\x16'); s.k('-12\r'); s.k('y')
def hudba(s):
    prisera(s,'hostile water moccasin',1); prisera(s,'peaceful soldier',1)
    for i in'wooden flute,magic flute,tooled horn,frost horn,fire horn,horn of plenty,wooden harp,magic harp,bugle,leather drum,drum of earthquake,wooden harp'.split(','):
        x=s.z(i); s.k('a'+x); s.k('y'); s.k('h'); s.k('a'+x); s.k('n'); s.k('CDE\r')
def diery(s):
    for i in['pick-axe','wand of digging','wand of digging','dwarvish mattock']: x=s.z(i); s.k(('z' if 'wand' in i else 'a')+x); s.k('>'); s.k('\x1b')
    for t in['altar','fountain','throne','sink','grave','iron bars','ladder up','pool']: s.z(t); x=s.z('wand of digging'); s.k('z'+x); s.k('>'); s.k('<'); s.k('\x1b')
def inv(s):
    s.z('2 blessed scrolls of light'); x=s.z('5 darts'); s.k('#adjust\r'); s.k(x); s.k('Q'); s.k('#adjust\r'); s.k('2'+x); s.k('Z')
    for t in['altar','fountain','sink','throne']: s.z(t); s.k(':')
    for c in['Iu','Ix','IX','IB','IU','IC','IP','I$','$','*','a-','w-','Q-','d$','e*']:
        for q in c: s.k(q)
        s.k('\x1b')
    s.k('#call\r'); s.k('o'); s.k('a'); s.k('\x1b'); x=s.z('scroll of identify'); s.k('r'+x); s.k('\x1b'); s.p('P','blindfold'); s.k(':')
    x=s.z('5 daggers'); s.k('d'+x); s.k(':'); s.z('stinking cloud'); s.k('r'+s.z('scroll of stinking cloud')); s.k('.'); s.k(':')
def kon(s):
    for i in['ring of levitation']: s.z(i)
    s.h.k('#wizgenesis\r'); s.k('tame saddled horse\r'); 
    for d in OK: s.k('#ride\r'); s.k(d); s.k('\x1b')
    s.k('\x04h'); [s.k(c) for c in'hhll']; s.k('#ride\r'); s.z('saddle')
    for m in['lichen','bat']: prisera(s,m,1); [(s.k('#ride\r'),s.k(d)) for d in OK]; [(s.k('a'+s.z('saddle')),s.k(d)) for d in'hl']
    s.k('a'+s.z('saddle')); s.k('.')
R=[kop,kop2,kop3,utoky2,nymfy,demoni,utoky,telep,hudba,diery,inv,kon]
def bez(f): s=S('Knight' if f is kon else 'Valkyrie'); f(s); return f.__name__,s.v
if __name__=='__main__':
    with ThreadPoolExecutor(12) as ex:
        for n,v in ex.map(bez,R):
            print('##',n); [print('EN' if len(EN.findall(x))>1 else '  ',x[:230]) for x in v]
