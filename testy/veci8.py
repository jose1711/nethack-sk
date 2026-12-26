"""python3 veci8.py [female|male] - hlášky mimo katalógu: varovania pri jedle, konzervy, tričká, halucinácie, odrazy, pasca na zjedenie"""
import sys; sys.path.insert(0,'..')
from hraj import Hra
g=(sys.argv+['female'])[1]
def cis(t): return ' '.join(' '.join(l for l in t.split('\n')[:4] if l.strip() and 'qq' not in l).split())
def nova(n='Zuza',role='Valkyrie'):
    global h; h=Hra(f'role:{role},race:human,gender:{g},align:neutral,!tips,showexp',name=n,cols=130,rows=30); r('\r')
def r(x,t=.2):
    o=h.k(x,t); v=[cis(o)]; n=0
    while n<12 and any(q in o for q in('--Viac--','(koniec)','(end)','Zomrieť?')): n+=1; o=h.k('n' if 'Zomrieť?' in o else '\r',.15); v.append(cis(o))
    return ' / '.join(v)
def zel(x):
    o=h.k('\x17'); o=h.k(x+'\r',.2); s=o
    while '--Viac--' in o: o=h.k('\r',.15); s+=o
    import re; m=re.findall(r'(?m)^\s*(\w) - ',s); return m[-1] if m else '?'
def tvor(x): r('\x07'); return r(x+'\r')
def pouzi(c,a):
    o=h.k(c)
    while 'Je tu' in o or 'Sú tu' in o: o=h.k('n')
    return r(a)
from concurrent.futures import ThreadPoolExecutor
class T:
    def __init__(t): t.h=Hra(f'role:Valkyrie,race:human,gender:{g},align:neutral,!tips,showexp',name='Zuza',cols=130,rows=30); t.r('\r')
    r=lambda t,x,c=.25:R(t.h,x,c)
    def zel(t,x):
        s=o=(t.h.k('\x17'),t.h.k(x+'\r',.3))[1]
        while '--Viac--' in o: o=t.h.k('\r',.2); s+=o
        m=__import__('re').findall(r'(?m)^\s*(\w) - ',s); return m[-1] if m else '?'
def R(h_,x,c):
    global h
    o=h_.k(x,c); v=[cis(o)]; n=0
    while n<12 and any(q in o for q in('--Viac--','(koniec)','(end)','Zomrieť?')): n+=1; o=h_.k('n' if 'Zomrieť?' in o else '\r',.2); v.append(cis(o))
    return ' / '.join(v)
def jedlo(x):
    t=T(); a=t.zel('blessed scroll of food detection'); L=t.r('r'+a); t.r('\x1b',.7); b=t.zel(x); return f'{x} ({L}) => '+t.r('e'+b)+' | '+t.r('y')
def konz(x):
    t=T(); a=t.zel(x); return f'{x} => '+t.r('e'+a,.6)+' | '+t.r('n')
def cit(x):
    t=T(); a=t.zel(x); return f'{x} => '+t.r('r'+a)
with ThreadPoolExecutor(4) as P:
    for n,f,L in (('jedlo',jedlo,['cursed apple','cursed newt corpse','cockatrice corpse','glob of green slime','killer bee corpse','acid blob corpse']),('konzervy',konz,['blessed tin of newt meat']*3),('tričká',cit,['T-shirt','alchemy smock','Hawaiian shirt','candy bar','credit card','magic marker','T-shirt','T-shirt','alchemy smock'])):
        print('##',n); [print(o) for o in P.map(f,L)]
nova(); print('## halucinácie')
a=zel('blessed potion of hallucination'); print(r('q'+a)); [tvor('dog') for _ in range(3)]
for i in range(12): print(r('F'+'hljkyubn'[i%8]))
a=zel('wand of cold'); print(r('z'+a+'.'))
print('## neviditeľnosť'); nova(); a=zel('blessed potion of invisibility'); print(r('q'+a)); print(r('n'))
print('## odrazy'); a=zel('blessed +3 shield of reflection'); r('T'); print(r('W'+a,.4)); a=zel('wand of sleep'); [print(r('z'+a+d)) for d in 'hj']
tvor('silver dragon'); [print(r('z'+a+d)) for d in 'hljk']
print('## opravy'); nova(); a=zel('cursed potion of water'); a=zel('potion of polymorph'); 
