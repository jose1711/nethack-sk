"""python3 testy/dvere.py - rúbanie a odomykanie dverí a strom v skutočnej hre, vypíše hlášky"""
import sys; sys.path.insert(0,sys.path[0]+'/..'); from hraj import *
h=Hra('role:Barbarian,race:human,gender:female,align:neutral',cols=110,rows=40,lua=['dvere']); seen=[]
def k(x,w=.2):
    t=h.k(x,w)
    for _ in range(8):
        l=' '.join(q.strip() for q in t.split('\n')[:2] if q.strip()); seen.append(l) if l not in seen else 0
        if '--Viac--' in t: t=h.k('\r',w)
        else: break
    return t
k('\r'); k('#wizloaddes\r'); k('dvere.lua\r',1)
t=h.k(','); t=h.k(','); k('\r'); t=k('i'); print(t); k('\x1b')
inv={m[1]:m[0] for m in re.findall(r'(\w) - (.*)',t)}
pick=lambda s:[l for n,l in inv.items() if s in n][-1]
s,q=pick('seker'),pick('kľúč')
k('a'+q); k('l'); k('y'); k('a'+q); k('l'); k('y'); k('w'+s)
for i in range(6): k('a'+s); k('l')
for i in range(3): k('a'+s); k('h')
k('h'); 
for i in range(6): k('a'+s); k('h')
print('\n'.join(seen))
