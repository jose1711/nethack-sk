"""python3 testy/veci.py [pohlavie] - zdvíhanie, nádoby, drez, schody, balvany, obliekanie a nástroje v skutočnej hre (skupiny bežia naraz); EN = zvyšok angličtiny"""
import sys; sys.path.insert(0,sys.path[0]+'/..'); from hraj import *
from concurrent.futures import ThreadPoolExecutor
poh=(sys.argv[1:]+['female'])[0]
EN=re.compile(r"\b(the|you|your|is|are|of|and|with|to|it|this|that|from|on|has|have|a|an|for|off)\b",re.I)
class S:
    def __init__(s,rola='Valkyrie'):
        s.h=Hra(f'role:{rola},race:human,gender:{poh},align:neutral,!tips,!autopickup,verbose',cols=150,rows=45,lua=['zaciatok','most']); s.v=[]; s.k('\r'); s.k('#wizloaddes\r'); s.k('zaciatok.lua\r',.6)
    def k(s,x,w=.12):
        t=s.h.k(x,w)
        for _ in range(12):
            l=' '.join(q.strip(' x') for q in t.split('\n')[:3] if re.search('[a-zá-ž]{3}',q))
            if l and l not in s.v: s.v.append(l)
            if '--Viac--' in t or '(koniec)' in t or re.search(r'\(\d+ z \d+\)',t): t=s.h.k('\r',w)
            elif '[yn' in t.split('\n')[0]: t=s.h.k('n' if 'omrieť' in t else 'y',w)
            else: break
        return t
    def z(s,co):
        s.h.k('\x17',.12); t=s.k(co+'\r'); m=re.findall(r'(?:^|\s)([a-zA-Z]) - ',' '.join(t.split('\n')[:3])); return m[-1] if m else 'a'
    def p(s,prik,co,po=''):
        x=s.z(co); s.k(prik+x); [s.k(c) for c in po]; s.k('\x1b'); return x
def nastroje(s):
    for co,po in [('expensive camera','l'),('towel',''),('cursed towel',''),('stethoscope','.'),('stethoscope','l'),('tin whistle',''),('magic whistle',''),('leash','l'),('mirror','.'),('mirror','l'),('bell',''),('oil lamp',''),('brass lantern',''),('5 candles',''),('candelabrum of invocation',''),('can of grease','a'),('figurine of a newt','.'),('tinning kit',''),('bullwhip','l'),('bullwhip','.'),('grappling hook','l'),('lance','l'),('cream pie',''),('wand of nothing','y'),('spellbook of light',''),('land mine',''),('beartrap',''),('potion of oil',''),('100 gold pieces',''),('lump of royal jelly','a'),('touchstone','a'),('drum','')]: s.p('a',co,po)
def oblek(s):
    for co in 'cloak of protection,elven cloak,elven boots,speed boots,levitation boots,gauntlets of fumbling,gauntlets of power,helm of brilliance,dunce cap,fedora,T-shirt,plate mail,silver dragon scale mail,small shield'.split(','): x=s.p('W',co); s.k('W'+x); s.k('T'+x); s.k('T'); s.k('\x1b')
    for co in 'amulet of strangulation,amulet of flying,amulet of change,amulet of magical breathing,ring of invisibility,ring of see invisible,ring of stealth,lenses,blindfold'.split(','): s.p('P',co,'r'); s.k('R'); s.k('\x1b')
    for co in 'cursed gauntlets of dexterity,cursed ring mail,cursed kicking boots'.split(','): x=s.p('W',co); s.k('T'+x); s.k('\x1b')
    s.p('P','ring of light',''); s.k('A'); s.k('\x1b'); s.p('r','scroll of destroy armor')
def nadoby(s):
    for co in ['large box','sack','cursed bag of holding','bag of tricks','ice box','chest','3000 rocks','loadstone','boulder','scroll of scare monster','500 arrows']:
        x=s.z(co); s.k('d'+x); s.k('#loot\r'); s.k('o'); s.k('\x1b'); s.k('#tip\r'); s.k('\x1b'); s.k(','); s.k('A'); s.k('\r'); s.k('\r'); s.k('\x1b')
    x=s.z('sack'); s.k('a'+x); s.k('b'); s.k('A'); s.k('\r'); s.k('#tip\r'); s.k(x); s.k('\x1b'); s.k('#loot\r'); s.k('l'); s.k('#force\r')
def drez(s):
    s.k('k'); s.k('l')
    for r in 'searching,slow digestion,levitation,poison resistance,aggravate monster,shock resistance,conflict,sustain ability,gain strength,gain constitution,increase accuracy,increase damage,hunger,adornment,regeneration,searching,stealth,fire resistance,cold resistance,protection from shape changers,free action,see invisible,teleportation,teleport control,polymorph,polymorph control,invisibility'.split(','): s.p('d','ring of '+r); s.p('d','apple')
    for c in 'l': s.k(c); s.p('d','blessed dagger'); s.p('d','cursed dagger'); s.p('d','2 cursed potions of oil')
def pohyb(s):
    for t in ['hole','pit','web','bear trap','boulder','fountain','throne','tree','iron bars','ice','lava','pool','ladder up','staircase down','grave']:
        s.z(t); s.k('j' if t in('boulder','iron bars','tree') else ':'); s.k(','); s.k('<'); s.k('>') if t not in('hole','staircase down') else 0; [s.k(c) for c in 'lhkj']; s.k('\x1b')
    s.z('trapdoor'); s.k('>'); s.k('<'); s.k('#jump\r'); s.k('.'); s.k('.'); s.k('\x1b'); s.k('#levelport\r') ; s.k('\x1b')
def osedlaj(s):
    s.h.k('#wizgenesis\r'); s.k('tame saddled pony\r'); 
    for d in 'hjklyubn': s.k('#ride\r'); s.k(d); s.k('\x1b')
    for t in ['web','bear trap','boulder']: s.z(t); [s.k(c) for c in 'lhkj']
    s.k(','); s.k('#jump\r'); s.k('.'); s.k('.'); s.k('#ride\r')
def boj(s):
    for m in ['peaceful gnome lord','hostile nymph','tame kitten','mimic','lichen']: s.h.k('#wizgenesis\r'); s.k(m+'\r'); [s.k(c) for c in 'hljkyubn']
    for c in ['mirror','stethoscope','leash']: x=s.z(c); [(s.k('a'+x),s.k(d),s.k('\x1b')) for d in 'hljkyubn']
R=[nastroje,oblek,nadoby,drez,pohyb,osedlaj,boj]
def bez(f): s=S('Knight' if f is osedlaj else 'Valkyrie'); f(s); return f.__name__,s.v
if __name__=='__main__':
    with ThreadPoolExecutor(7) as ex:
        for n,v in ex.map(bez,R):
            print('##',n); [print('EN' if len(EN.findall(x))>1 else '  ',x[:230]) for x in v]
