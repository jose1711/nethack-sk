#!/usr/bin/env python3
"""Encyklopédia v hre: každé preložené heslo sa vyhľadá (/ ?) slovenským slovom aj bez diakritiky a text sa
porovná so sk/encyklopedia.txt.  Potom vzorka nepreložených hesiel a otázka „Viac informácií“ pri ukázaní na mapu.
python3 testy/encyklopedia.py [tty|curses]   (~1 min, 12 hier naraz)"""
import sys,os; TU=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[TU,TU+'/sk']
from hraj import *
from concurrent.futures import ProcessPoolExecutor
import encyklopedia as E
WT=(sys.argv[1:] or ['tty'])[0]
def cisty(t): return ' '.join(re.sub(r'[│┌┐└┘─|]',' ',t).split())
def hra():
    h=Hra(f'role:Val,race:human,gender:female,align:neutral,windowtype:{WT}',cols=100,rows=60); h.k('\r'); h.k('\r'); return h
def hladaj(h,slovo):
    h.k('/',.15); h.k('?',.15); v=[]
    if '„' in slovo: raise ValueError
    h.k(slovo,.15); t=h.k('\r',.3); v.append(t)
    for _ in range(4):
        if not re.search(r'--Viac--|\(koniec\)|>>|\(\d+ z \d+\)|\(\d+/\d+\)',t): break
        t=h.k('\r',.2); v.append(t)
    h.k('\x1b',.1); return cisty(' '.join(v))
def davka(zoz):
    h=hra(); zle=[]
    for slovo,text in zoz:
        t=hladaj(h,slovo)
        for l in text:
            if cisty(l) and cisty(l) not in t: zle.append((slovo,l,t[:300])); break
    return zle
def mapa(kam):
    """ukázanie na mapu klávesom kam; Viac informácií musí byť po slovensky"""
    h=hra(); h.k('/'); t=h.k('/',.4)
    for _ in range(2): t=h.k('\r',.4)  # výzva a jednorazový tip
    h.k(kam,.4); t=h.k('.',.4)
    if '--Viac--' in t.split('\n')[0]: t=h.k('\r',.4)
    m=re.search(r'(Viac informácií|More info).*',t)
    return kam+' '+(m[0].strip()+' -> '+cisty(h.k('y',.4))[:120] if m else 'BEZ OTÁZKY: '+cisty(t)[:200])
if __name__=='__main__':
    P=E.preklady(TU+'/sk/encyklopedia.txt'); H=E.nacitaj(TU+'/src/dat/data.base.sk','utf-8'); z=[]
    M={E.prvy([k for k in kl if k in P] or kl):(kl,t) for kl,t in H}
    for n,(k,(sk,_)) in enumerate(P.items()):
        kl,t=M[k]
        cudz=[x for x in kl if x[0]!='~' and not set(x)&set('*?') and E.bez(x)!=x]  # slovenské s diakritikou
        s=(cudz or [x for x in sk if '*' not in x] or [k.replace('*','')])[0]
        z.append((E.bez(s) if n%2 else s,t))
    # nepreložené heslo: slovenský kľúč, anglický text
    for s in ('chameleón','stonožka','krokodíl','Šakal','zrkadlo','mjollnir','excalibur','mednafen'):
        i=E.Hladac(H)(s)
        z.append((s,H[i][1] if i is not None else ['O takých veciach nič nevieš.']))
    with ProcessPoolExecutor(12) as ex:
        m=ex.map(mapa,['m','<','_','d','o']) ; zle=sum(ex.map(davka,[z[i::12] for i in range(12)]),[])
        for x in zle: print('ZLE',*x,sep='\n   ')
        print(*m,sep='\n'); print(len(z),'hesiel,',len(zle),'zlých')
