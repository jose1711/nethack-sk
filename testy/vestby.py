#!/usr/bin/env python3
"""Veštby, nápisy a náhrobky z dátových súborov: náhodné ťahy sa porovnajú so sk/subory,
potom koláčik šťastia, nápis, náhrobok a Orákulum v skutočnej hre.  python3 testy/vestby.py [-v]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hraj import *
from concurrent.futures import ThreadPoolExecutor
V='-v' in sys.argv; S=B+'/sk/subory/'; O='role:Valkyrie,race:human,gender:female,align:neutral'
def riadky(f): return [l for l in open(S+f,encoding='utf-8').read().split('\n') if l and (l[0]!='#' or 'rumors' in f)]
def ocakavane(d): return {'rumor1':[l for l in riadky('rumors.tru')],'rumor-1':[l for l in riadky('rumors.fal') if not l.startswith('[cookie]')],'engrave':riadky('engrave.txt'),'epitaph':riadky('epitaph.txt')}[d]
def tahaj(d):
    n={'rumor1':'"rumor",1','rumor-1':'"rumor",-1'}.get(d,f'"{d}"'); fn=f'vestby_{d.replace("-","m")}'; p=f'{B}/testy/{fn}.lua'
    q=lambda x:'"'+x.replace('\\','\\\\').replace('"','\\"')+'"'
    open(p,'w').write('local S={\n'+',\n'.join('['+q(l)+']=true' for l in ocakavane(d))+'}\nlocal ok,zle,V=0,{},{}\nfor i=1,3000 do local t=nh.randtext('+n+'); if S[t] then if not V[t] then V[t]=1; ok=ok+1 end else zle[#zle+1]=t end end\nnh.text("VYSLEDOK "..ok.." roznych, zlych "..#zle.."\\n"..(zle[1] or "").."\\n"..(zle[2] or ""))\n')
    try:
        h=Hra(O,cols=140,rows=50,lua=[fn]); h.k('\r'); h.k('#wizloadlua\r'); t=h.k(fn+'.lua\r',2.5)
        m=re.search(r'VYSLEDOK (\d+) roznych, zlych (\d+)(.*\n.*\n.*)',t); return d,len(set(ocakavane(d))),m and (int(m[1]),int(m[2])),(m[3] if m and m[2]!='0' else t if not m else '')
    finally: os.remove(p)
def hra():
    h=Hra(O+',!tips',cols=120,rows=45); out=[]; h.k('\r')
    def zelaj(x): 
        h.k('\x17'); h.k(x+'\r',.4)
        for _ in range(3):
            if 'Viac' in h.text(): h.k('\r')
        return re.findall(r'(?m)^(\w) - ',h.text())
    p=zelaj('3 fortune cookies')
    for _ in range(3):
        h.k('e'); t=h.k(p[0] if p else 'g',.4)
        for _ in range(5):
            out.append(t); 
            if '--Viac--' not in t: break
            t=h.k('\r')
    return '\n'.join(dict.fromkeys(l.strip() for t in out for l in t.split('\n')[:4] if l.strip()))
def orakulum():
    "všetky rady: každý riadok musí byť z oracles.txt a žiadny nesmie chýbať"
    fn='vestby_oracle'; p=f'{B}/testy/{fn}.lua'; q=lambda x:'"'+x.replace('\\','\\\\').replace('"','\\"')+'"'
    R=list(dict.fromkeys(l for l in open(S+'oracles.txt',encoding='utf-8').read().split('\n') if l and l[:5]!='-----'))
    open(p,'w').write('local S={\n'+',\n'.join(f'[{q(l)}]=1' for l in R)+'}\nlocal V,R,n,k,z={},{},0,0,""\nfor i=1,600 do local t=nh.randtext("oracle",false); if not V[t] then V[t]=1; n=n+1; for l in t:gmatch("[^\\n]+") do if S[l] then if not R[l] then R[l]=1; k=k+1 end else z=l end end end end\nnh.text("VYSLEDOK "..n.." "..k.."\\n"..z:sub(1,60))\n')
    try:
        h=Hra(O,cols=140,rows=60,lua=[fn]); h.k('\r'); h.k('#wizloadlua\r'); t=h.k(fn+'.lua\r',2)
        m=re.search(r'VYSLEDOK (\d+) (\d+)',t); return m and int(m[1]),len(R)-int(m[2]) if m else t
    finally: os.remove(p)
def miesta():
    "nápis na zemi a náhrobok na skutočnej úrovni"
    p=f'{B}/testy/vestby_mapa.lua'
    open(p,'w').write("""des.level_init({ style = "solidfill", fg = " " });
des.level_flags("mazelevel", "noflip");
des.map([[
|-------|
|.......|
|.......|
|.......|
|-------|
]]);
des.teleport_region({ region = {1,2,1,2} });
des.region(selection.area(1,1,7,3),"lit");
des.grave({ x=2, y=2 });
des.grave({ x=3, y=2 });
des.grave({ x=4, y=2 });
des.stair("up",7,1);
""")
    try:
        h=Hra(O+',!tips,pettype:none',cols=120,rows=40,lua=['vestby_mapa']); h.k('\r'); h.k('#wizloaddes\r'); h.k('vestby_mapa.lua\r',1); o=[]
        while '--Viac--' in h.text(): h.k('\r')
        if V: print('MAPA'); print(h.text())
        for _ in range(3):
            for c in 'l:':
                t=h.k(c,.4)
                while True:
                    o+=[l.strip() for l in t.split('\n')[:9] if l.strip()]
                    if '--Viac--' not in t: break
                    t=h.k('\r',.3)
        return '\n'.join(dict.fromkeys(l for l in o if not re.match('^[lmx|]',l)))
    finally: os.remove(p)
def ceny():
    "poplatok za použitie nezaplateného tovaru, vkladanie do vreca a otázky Orákula"
    h=Hra(O+',number_pad:0,pettype:none,!autopickup',cols=110,rows=40,lua=['vestby_obchod']); h.k('\r'); T=[]
    def dalej():
        for _ in range(5):
            T.append(h.text())
            if 'iac--' in T[-1]: h.k('\r')
    def daj(x): h.k('\x17'); h.k(x+'\r',.4); T.append(h.text()); t=T[-1]; dalej(); return re.findall(r'(?m)^\s*(\w) - ',t)
    v=daj('blessed sack'); daj('5000 gold pieces'); h.k(','); h.k('\r'); h.k('a'); h.k(v[0],.4); T.append(h.k('s',.4)); h.k('\x1b\x1b\x1b')
    h.k('\x07'); h.k('Oracle\r',.4); h.k('y',.4); dalej(); b=h.scr.display; Y,X=h.scr.cursor.y,h.scr.cursor.x
    D={'y':(-1,-1),'k':(-1,0),'u':(-1,1),'h':(0,-1),'l':(0,1),'b':(1,-1),'j':(1,0),'n':(1,1)}; k=[c for c,(y,x) in D.items() if b[Y+y][X+x]=='@']
    if k: h.k('#chat\r'); T.append(h.k(k[0],.4)); T.append(h.k('n',.4)); h.k('n'); dalej()
    h.k('#wizloaddes\r'); h.k('vestby_obchod.lua\r',1); dalej(); t=h.k(','); c=re.findall(r'(\w) - drahý fotoapar',t); h.k(c[0] if c else ''); h.k('\r',.4); dalej()
    h.k('i'); c=re.findall(r'(\w) - [^\n]*fotoapar',h.text()); h.k('\x1b'); h.k('a'); h.k((c or ['z'])[0],.3); h.k('h',.4); dalej()
    t='\n'.join(T); return [x for x in ('Čo chceš vložiť do ','Uspokojíš sa s malou radou?','Želáš si teda veľkú?','Poplatok za používanie') if x not in t]
if __name__=='__main__':
    zle=0
    with ThreadPoolExecutor(5) as e:
        g=e.submit(hra); o=e.submit(orakulum); m=e.submit(miesta); c2=e.submit(ceny)
        for d,n,v,x in e.map(tahaj,['rumor1','rumor-1','engrave','epitaph']):
            z=not v or v[1] or v[0]<n*.7; zle+=bool(z); print('ZLE' if z else 'ok ',d,'riadkov',n,'vytiahnutých, zlých',v,x)
        t=g.result(); print('koláčiky:'); print(t); zle+='veštb' not in t.lower() and 'papiera' not in t.lower()
    n,c=o.result(); zle+=n!=20 or bool(c); print('Orákulum: rád',n,'chýbajúcich riadkov',c)
    t=m.result(); print('náhrobky:'); print(t); zle+=not any(r[:30] in t for r in riadky('epitaph.txt'))
    x=c2.result(); zle+=bool(x); print('obchod a Orákulum, chýba:',x)
    sys.exit(bool(zle))
