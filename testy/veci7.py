"""python3 veci7.py [female|male] - halucinácie, pomenované zvieratá a duchovia, cudzí hrdinovia v skutočnej hre"""
import sys; sys.path.insert(0,'..')
from hraj import Hra
g=(sys.argv+['female'])[1]
def cis(t): return ' '.join(' '.join(l for l in t.split('\n')[:3] if l.strip()).split())
h=Hra(f'role:Valkyrie,race:human,gender:{g},align:neutral,!tips,showexp',name='Zuza',cols=130,rows=30)
def r(x,t=.2):
    o=h.k(x,t); v=[cis(o)]
    while '--Viac--' in o or '(end)' in o or '(koniec)' in o or 'Zomrieť?' in o: o=h.k('n' if 'Zomrieť?' in o else '\r',.15); v.append(cis(o))
    return ' / '.join(v)
def nova():
    global h
    h=Hra(f'role:Valkyrie,race:human,gender:{g},align:neutral,!tips,showexp',name='Zuza',cols=130,rows=30); r('\r')
def zel(x): r('\x17'); return r(x+'\r')
def tvor(x): r('\x07'); return r(x+'\r')
r('\r')
print('## pomenovanie'); 
for x in ['tame pony','ghost','peaceful valkyrie','samurai','wizard']: tvor(x)
for d in 'hljkyubn': print(r(';'+d+'.' ))
print('## cudzí hrdinovia')
for i in range(12): print(r('F'+'hljkyubn'[i%8]))
print('## halucinácie'); nova(); zel('blessed greased +5 gray dragon scale mail'); r('W'); r('e',.6); zel('3 blessed potions of hallucination'); r('q'); print(r('f')); 
for x in ['goblin','soldier','tame dog','gnome lord','tame kitten','nymph']: tvor(x)
for i in range(30): print(r('F'+'hljkyubn'[i%8]))
print('## pomenované zviera'); h=Hra(f'role:Valkyrie,race:human,gender:{g},align:neutral,!tips,catname:Murko',name='Zuza',cols=130,rows=30); r('\r')
for i in range(4):
    for d in 'hljkyubn':
        o=r(';'+d+'.')
        if 'Murko' in o:
            print(o); r('m'+d); print(r('F'+d)); print(r('y'))
    r('s')
