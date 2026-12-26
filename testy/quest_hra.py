#!/usr/bin/env python3
"""Quest v skutočnej hre, 80x24: vstup, vodca, lokalita, cieľ.  python3 testy/quest_hra.py Rola pohlavie presvedčenie tty|curses vodca"""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from hraj import *
role,g,al,wt,vodca=sys.argv[1:6]
h=Hra(f'role:{role},race:human,gender:{g},align:{al},windowtype:{wt}',cols=80,rows=24); h.k('\r'); h.k('\r')
def strany(n=8):
    v=[]
    for _ in range(n):
        t=h.text()
        if not v or v[-1]!=t: v.append(t)
        if not re.search(r'--Viac--|--More--|\(koniec\)|\(end\)|>>|\(\d z \d\)',t): break
        h.k('\r')
    return v
def chod(kam):
    h.k('#wizlevelport\r',.4); t=h.k('?\r',.4)
    for _ in range(5):
        m=re.search(r'(\w) -\s+\w+-'+kam,t)
        if m: h.k(m[1],.4); t=h.k('\r',.5) if wt=='curses' or re.search(kam+r': \d',h.text()) else h.text(); return
        t=h.k('>')
    print('úroveň',kam,'nenájdená\n',t)
def vypis(n,v): print('#####',n); print('\n-----\n'.join(re.sub(r'\n{3,}','\n',x) if not re.search('[~]{3}',x) else x.split('\n')[0] for x in v))
h.k('#levelchange\r'); h.k('14\r'); strany(20)
chod('strt'); vypis('vstup',strany())
h.k('#wizmap\r'); strany(); h.k('#terrain\r'); h.k('\x1b'); h.k('\x14'); strany()
for x in (vodca,'.'): h.k(x,.1)  # napr. "_j": oltár a o jedno nižšie
strany()
for _ in range(3):
    h.k('20s',.4); v=strany(); vypis('vodca',v)
    if any('upraviť?' in x for x in v): h.k('y',.4); vypis('úloha',strany()); break
chod('loca'); vypis('lokalita',strany()); chod('goal'); vypis('cieľ',strany())
