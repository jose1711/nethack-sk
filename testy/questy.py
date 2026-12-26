#!/usr/bin/env python3
"""Texty questov tak, ako ich hra zobrazí: každé povolanie, obe pohlavia.  python3 testy/questy.py [povolanie…] [-v]
Výstup sa uloží do $NHTMP/questy_<povolanie>_<m|f>.txt"""
import sys,os; B0=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[B0,B0+'/sk']
from hraj import *; import questy
from concurrent.futures import ThreadPoolExecutor
ROLE=dict(Arc='Archeologist human lawful neutral',Bar='Barbarian human neutral chaotic',Cav='Caveman human lawful neutral',Hea='Healer human neutral neutral',Kni='Knight human lawful lawful',Mon='Monk human chaotic lawful',Pri='Priest human lawful neutral',Ran='Ranger elf chaotic chaotic',Rog='Rogue human chaotic chaotic',Sam='Samurai human lawful lawful',Tou='Tourist human neutral neutral',Val='Valkyrie human lawful neutral',Wiz='Wizard human neutral chaotic')
O=questy.original(); T=os.environ.get('NHTMP','/tmp')
def polozky(r):
    p={}; out=[]
    s=open(B0+'/src/dat/quest.lua').read(); s=s[s.index('questtext = {'):]
    for i,(k,t) in enumerate(O[r],1):
        p.setdefault(k,[]).append((i,t))
    for k,L in p.items():
        b=re.search(r'\n   '+r+r' = \{.*?\n      '+k+r' = \{(.*?)\n      \}',s,re.S)[1]
        if re.search(r'\btext = ',b):
            if 'synopsis' in b: out.append((k,-1))
            out.append((k,0))
        else: out+=[(k,n) for n in range(1,len(L)+1)]
    return out
def beh(a):
    r,g=a; w,rasa,am,af=ROLE[r].split()
    if r=='Val' and g=='m': return a,None,[]
    P=[(r,k,n) for k,n in polozky(r)]+[('common',k,n) for k,n in polozky('common') if k!='TEST_PATTERN']
    fn=f'questy_{r}_{g}'; f=f'{B0}/testy/{fn}.lua'
    open(f,'w').write('local o={}\nlocal function q(s,k,n) o[#o+1]="@"..s.." "..k.." "..n; for l in ((nh.questtext(s,k,n) or "NIC").."\\n"):gmatch("(.-)\\n") do\nlocal l=l\nwhile #l>60 do local i=60; while i>1 and l:sub(i,i)~=" " do i=i-1 end\no[#o+1]="|"..l:sub(1,i).."~|"; l="~"..l:sub(i+1) end\no[#o+1]="|"..l.."|" end end\n'+'\n'.join(f'q("{s}","{k}",{n})' for s,k,n in P)+'\no[#o+1]="@KONIEC"\nnh.text(table.concat(o,"\\n"))\n')
    try:
        h=Hra(f'role:{w},race:{rasa},gender:{"female" if g=="f" else "male"},align:{af if g=="f" else am}',cols=250,rows=240,lua=[fn]); h.k('\r'); h.k('#wizloadlua\r'); t=h.k(fn+'.lua\r',2); S=[t]
        for _ in range(12):
            if '@KONIEC' in t: break
            t=h.k('>',.5); S.append(t)
    finally: os.remove(f)
    L=[]
    for t in S:
        for l in t.split('\n'):
            m=re.match(r'.*?(@\w+ \w+ -?\d+|@KONIEC|\|[^|]*\|)',l)
            if m: L.append(m[1])
    B={}; kde='' # posledná strana môže opakovať riadky predošlej
    for l in L:
        if l[0]=='@':
            nove=l not in B; kde=l; B.setdefault(l,[])
        elif nove: B[kde].append(l)
    L=re.sub(r'~\|\n\|~','','\n'.join(x for k,v in B.items() for x in [k,*v])).split('\n')
    open(f'{T}/questy_{r}_{g}.txt','w').write('\n'.join(L)+'\n')
    zle=[]; kde=''; n=0
    for l in L:
        if l[0]=='@': kde=l; n+=l!='@KONIEC'; continue
        x=l[1:-1]
        if re.search(r'[%{}]|NIC$|\b(the|you|your|have|will)\b',x): zle.append(f'{kde}: {x}')
        if len(x)>79 and not x.startswith(('[','"')): zle.append(f'{kde}: {len(x)} znakov: {x}')
    if n!=len(P): zle.append(f'položiek {n} z {len(P)}')
    return a,n,zle
if __name__=='__main__':
    R=[x for x in sys.argv[1:] if x[0]!='-'] or list(ROLE); chyb=0
    with ThreadPoolExecutor(4) as e:
        for a,n,z in e.map(beh,[(r,g) for r in R for g in 'mf']):
            if n is None: continue
            print(*a,'položiek',n,'zlých',len(z)); chyb+=len(z)
            for x in z[:6]: print('   ',x)
    sys.exit(bool(chyb))
