"""python3 tabulka.py - tabuľka výsledkov a náhrobok v skutočnej hre (záznamy sa píšu len do dočasnej kópie hracieho adresára)"""
import sys; sys.path.insert(0,'..')
from hraj import Hra
Z='''5.0.1 9000 0 8 12 0 60 1 20261201 20261130 1000 Val Hum Fem Neu Jana,killed by a soldier ant, while sleeping
5.0.1 7000 0 3 3 -2 20 1 20261201 20261130 1000 Wiz Elf Mal Cha Peter,killed by Mr. Asidonhopo; the shopkeeper
5.0.1 6000 1 30 30 0 90 1 20261201 20261130 1000 Kni Hum Mal Law Artur,petrified by touching a cockatrice corpse bare-handed
5.0.1 5000 0 1 9 40 70 0 20261201 20261130 1000 Sam Hum Fem Law Hana,escaped
5.0.1 4000 7 -5 50 50 200 0 20261201 20261130 1000 Pri Hum Fem Neu Eva,ascended
5.0.1 300 2 4 4 0 11 1 20261201 20261130 1000 Tou Hum Mal Neu Dvojkvet,died of starvation, while fainted
5.0.1 200 2 4 4 5 11 1 20261201 20261130 1000 Tou Hum Mal Neu Fero,quit
'''
def m(n,t): print('##',n); print('\n'.join(q for q in t.split('\n') if q.strip()))
h=Hra('role:Valkyrie,race:human,gender:female,align:neutral,!tips,scores:20 top/3 around/own',wiz=False,cols=80,rows=45,name='Zuza')
open(h.H+'/record','w').write(Z)
h.k('\r'); t=h.k('#quit\r')
for i in range(14):
    t=h.k('y' if 'Naozaj' in t else 'n' if '[yn' in t else '\r',.3)
    if not t.strip(): break
m('koniec',t)
h=Hra('role:Valkyrie,race:human,gender:female,align:neutral,!tips',wiz=True,cols=80,rows=45,name='Zuza')
h.k('\r')
h.k('\x17'); h.k('wand of death\r'); h.k('ze'); t=h.k('.')
for i in range(25):
    if '___)' in t or '----------' in t or 'R.I.P' in t or '\\\\/' in t: break
    t=h.k('n' if 'core' in t.lower() else 'y' if 'mrie' in t and '[' in t else 'n' if '[yn' in t else '\r',.2)
    if '-v' in sys.argv: m(i,t)
m('náhrobok',t)
