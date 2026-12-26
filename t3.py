"""python3 t3.py [jazyk:]skript... - spustí testy/*.lua v hre a vypíše okno s výsledkom"""
import sys; from hraj import *
for a in sys.argv[1:]:
    lang,f=a.split(':') if ':' in a else ('sk',a)
    h=Hra('role:Valkyrie,race:human,gender:female,align:neutral',cols=100,rows=60,lua=[f],lang=lang)
    h.k('\r'); h.k('#wizloadlua\r'); t=h.k(f+'.lua\r',1)
    for i in range(8):
        L=t.split('\n'); e=[(l.find(m),n,l[l.find(m):]) for n,l in enumerate(L) for m in ('(end)','(koniec)','(1 of','(2 of','(3 of','(4 of','(5 of','(1 z','(2 z','(3 z','(4 z','(5 z','(1/','(2/','(3/','(4/','(5/') if m in l]
        if not e:
            if not i: sys.exit(f'{f}: okno s výsledkom sa nenašlo:\n'+t)
            break
        c,n,m=e[-1]; print('\n'.join(l[c:] for l in L[:n] if l[c:].strip()))
        if 'end' in m or 'koniec' in m: break
        o,t=t,h.k('>')
        if t==o: break
