"""python3 testy/upstream.py base|sk test... - pustí upstream testy, vypíše výsledok každého"""
import sys; sys.path.insert(0,sys.path[0]+'/..'); from hraj import *
v,*T=sys.argv[1:]
for t in T:
    h=Hra('role:Valkyrie,race:human,gender:female,align:neutral',cols=200,rows=50,nh=f'{B}/testbuild/{v}/hra/nh',lang='sk' if 0 else '""')
    h.k('\r',.3); h.k('\r',.2); h.k('#wizloadlua\r',.3); t0=time.time(); x=h.k(t+'.lua\r',1.5); out=[]
    while time.time()-t0<25:
        out+= [l.strip(' x│') for l in x.split('\n')[:14] if re.search(r'lua|got|rror|wanted',l)]
        if any('got' in o or 'rror' in o for o in out): break
        if '--More--' in x or '>>' in x: x=h.k('\r',.3)
        elif time.time()-t0>6: break
        else: x=h.k('',.5)
    print(v,t,'|',' '.join(dict.fromkeys(out))[:330] or 'bez hlásenia'); h.p.close(True)
