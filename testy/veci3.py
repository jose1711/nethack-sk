"""python3 testy/veci3.py [pohlavie] - trón a sedenie, rozhovory, premeny, kúzla, krištáľová guľa, hľadanie, lampy, vajcia, choroby a príšery s predmetmi v skutočnej hre; EN = zvyšok angličtiny"""
from veci import *; from veci2 import prisera,OK
def pol(s,m): s.k('#polyself\r'); s.k(m+'\r')
def tron(s):
    s.z('throne')
    for i in range(1,14): s.k('#sit\r'); s.k(f'{i}\r'); s.k('\x1b'); s.k('\x1b'); s.z('throne')
def sed(s):
    for t in['altar','fountain','sink','grave','ladder up','ice','lava','pool','web','bear trap','pit','boulder']: s.z(t); s.k('#sit\r'); s.k('\x04l') if t in('web','bear trap','pit') else 0
    for c in['cream pie','dagger','corpse of a newt','towel']: x=s.z(c); s.k('d'+x); s.k('#sit\r'); s.k('\x04l'); s.k('l')
def chat(s,ms=('peaceful vampire','peaceful werewolf','peaceful dog','peaceful kitten','peaceful gnome','peaceful dwarf','peaceful hobbit','peaceful elf','peaceful archeologist','peaceful tourist')):
    for m in ms:
        prisera(s,m,0)
        for d in OK: s.k('#chat\r'); s.k(d); s.k('\x1b')
        [s.k('\x04'+d) for d in'hl']
def chat2(s): chat(s,('peaceful Death','peaceful nurse','peaceful soldier','peaceful watchman','peaceful djinni','peaceful giant','peaceful ghost','hostile skeleton','peaceful horse','peaceful raven'))
def chat3(s):
    for c in'.<>': s.k('#chat\r'); s.k(c)
    s.z('fedora'); chat(s,('hostile succubus','peaceful Keystone Kop','peaceful prisoner','peaceful orc','peaceful guardian naga','peaceful unicorn','peaceful bat','peaceful shrieker'))
def premena(s,ms=('red dragon','vampire','giant spider','lurker above','nurse','cockatrice','mind flayer','umber hulk')):
    for c in['leather armor','cloak of protection','T-shirt','elven boots','leather gloves','helmet']: x=s.z(c); s.k('W'+x)
    s.p('P','ring of polymorph control')
    for m in ms:
        pol(s,m); prisera(s,'hostile newt',0)
        for c in['#monster\r','#sit\r']: s.k(c); s.k('l'); s.k('\x1b')
    s.k('#polyself\r'); s.k('zzz\r'); s.k('Wizard of Yendor\r'); s.k('human\r')
def premena2(s): premena(s,('white unicorn','water nymph','kobold','werewolf','floating eye','ghost','gelatinous cube','fire elemental','jellyfish','snake'))
def kuzla(s):
    for c in'light,sleep,force bolt,detect monsters,protection,remove curse,healing,fireball,clairvoyance,jumping,cure blindness,magic missile'.split(','): x=s.z('blessed spellbook of '+c); s.k('r'+x); [s.k('s') for _ in range(20)]; s.k('r'+x)
    for c in'abcdefghijkl': s.k('Z'); s.k(c); s.k('l'); s.k('.'); s.k('\x1b')
    s.k('+'); s.k('a'); s.k('b'); s.k('\x1b'); s.k('+'); s.k('+'); s.k('\x1b')
    for c in['spellbook of blank paper','cursed spellbook of finger of death','novel','Book of the Dead','cursed spellbook of dig']: s.p('r',c)
def gula(s):
    for i in range(7): x=s.z('blessed crystal ball'); s.k('a'+x); s.k(')*!$^>_'[i]); [s.k('s') for _ in range(4)]
    for i in range(4): x=s.z('cursed crystal ball'); s.k('a'+x); s.k('$')
    for c in'confused,normal'.split(','):
        for z in['gold detection','food detection']:
            for b in['cursed','uncursed','blessed']: s.p('r',f'{b} scroll of {z}')
        s.p('q','potion of confusion')
    for c in['object detection','monster detection']:
        for b in['cursed','blessed']: s.p('q',f'{b} potion of {c}')
    s.k('#terrain\r'); s.k('a'); s.k('\r'); s.k('\x06'); s.p('z','wand of secret door detection'); s.k('s')
def lampy(s):
    for c in['oil lamp','brass lantern','3 tallow candles','potion of oil']: x=s.z(c); s.k('a'+x)
    s.k('W'+s.z('blessed +7 plate mail'))
    for _ in range(60): s.k('n60s'); [s.k('F'+d) for d in 'hl']
def choroby(s):
    for c in['slime mold','glob of green slime','tin of spinach','rotten egg','cockatrice egg']: s.z(c)
    for v in['stoned','slimed','sick','strangled','vomiting']: s.k('#wizintrinsic\r'); s.k(':'); s.k(v+'\r'); s.k('\r'); s.k('\r'); [s.k('n1s') for _ in range(14)]; s.k('#pray\r')
    s.k('P'+s.z('amulet of strangulation')); [s.k('s') for _ in range(8)]
    s.k('e'+s.z('glob of green slime')); [s.k('s') for _ in range(12)]; s.k('q'+s.z('cursed potion of sickness')); s.k('e'+s.z('partly eaten lizard corpse')); [s.k('s') for _ in range(12)]
    x=s.z('ring of levitation'); s.k('P'+x); s.k('q'+s.z('cursed potion of levitation')); [s.k('s') for _ in range(12)]; s.k('W'+s.z('gauntlets of fumbling')); [s.k(c) for c in'hljkhljkhljk']
def musle(s):
    for m in['hostile soldier','hostile gnome king','hostile Woodland-elf','hostile hill orc','hostile kobold shaman','hostile dwarf']: 
        for c in['wand of striking','potion of healing','scroll of teleportation','tooled horn','wand of digging','bullwhip','potion of invisibility','expensive camera','potion of acid']: x=s.z(c); s.k('d'+x)
        prisera(s,m,6); s.k('\x04l'); [s.k('s') for _ in range(6)]
R=[tron,sed,chat,chat2,chat3,premena,premena2,kuzla,gula,lampy,choroby,musle]
def bez(f): s=S('Wizard' if f is kuzla else 'Valkyrie'); f(s); return f.__name__,s.v
if __name__=='__main__':
    with ThreadPoolExecutor(12) as ex:
        for n,v in ex.map(bez,R):
            print('##',n)
            for l in v: print('EN' if EN.search(l) else '  ',l)
