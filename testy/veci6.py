"""python3 veci6.py [female|male] - prehľad postavy (Ctrl+X), správanie, úspechy, zoznam porazených a príčiny smrti v skutočnej hre"""
import sys; sys.argv=sys.argv[:1]+(sys.argv[1:] or ['female'])
from veci import *; import re
from concurrent.futures import ThreadPoolExecutor
def okno(s,k):
    """odošle príkaz a prečíta všetky strany okna"""
    t=s.h.k(k,.3)
    for _ in range(12):
        for q in t.split('\n'):
            q=re.sub(r'^.{0,}?\s{6,}|[x~`#]{5,}','',q) if re.search(r'[x`~]{4,}',q) else q
            q=q.strip()
            if re.search('[a-zá-ž]{2}',q) and q not in s.v: s.v.append(q)
        if re.search(r'--Viac--|\(koniec\)|\(\d+ z \d+\)|\[yn',t): t=s.h.k('y' if '[yn' in t.split('\n')[0] else '\r',.2)
        else: break
def prehlad(s): okno(s,'\x18'); okno(s,'#conduct\r'); okno(s,'#chronicle\r'); okno(s,'#vanquished\r'); okno(s,'#genocided\r')
def zaklad(s): prehlad(s)
def stavy(s):
    for co in 'potion of confusion,potion of hallucination,potion of blindness,potion of levitation,potion of sleeping'.split(',')[:4]: x=s.z(co); s.k('q'+x)
    prehlad(s)
def vybava(s):
    for co in 'ring of increase damage,ring of increase accuracy'.split(','): x=s.z('+3 '+co); s.k('P'+x+('l' if 'dam' in co else 'r'))
    for co in 'speed boots,cloak of magic resistance,amulet of life saving,gauntlets of power'.split(','): x=s.z('blessed '+co); s.k(('P' if 'amu' in co else 'W')+x)
    prehlad(s)
def jazda(s):
    x=s.z('saddle'); s.h.k('#wizgenesis\r'); s.k('tame saddled pony\r'); 
    for d in 'hjklyubn':
        t=s.k('#ride\r'); t=s.k(d)
        if 'nasad' in t or 'vysko' in t: break
    prehlad(s)
def premena(s):
    x=s.z('ring of polymorph control'); s.k('P'+x+'l'); s.h.k('#polyself\r',.2); s.k('vampire leader\r'); prehlad(s); s.h.k('#polyself\r',.2); s.k('newt\r'); prehlad(s)
def hodnosti(s):
    s.h.k('#levelchange\r',.2); s.k('14\r'); x=s.z('2 blessed scrolls of genocide'); s.k('r'+x); s.k('newt\r'); prehlad(s)
R=[zaklad,stavy,vybava,jazda,premena,hodnosti]
def bez(f):
    s=S('Valkyrie'); f(s); return f.__name__,s.v
if __name__=='__main__':
    with ThreadPoolExecutor(6) as ex:
        for n,v in ex.map(bez,R):
            print('##',n)
            for l in v: print(l[:200])
