#!/usr/bin/env python3
"""Opačný smer k pojmy.py: slovenský pojem je v preklade, ale originál nemá nijaký jeho
anglický náprotivok (zamenená alebo pridaná vec).   testy/krizom.py [enc] """
import re,sys,os,collections
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import pojmy as p
R={}   # slovenský názov -> anglické názvy
for e,(zd,vz,sk) in p.T.items():
    for s in re.split(r'[/|]',sk):
        s=re.sub(r'^\{[^}]*\}|\[u.*?\]|<.*?>','',s).strip().lower()
        if len(s)>2: R.setdefault(s,[set(),p.vzor(s)])[0].add(e.lower())
def kr(e): return {w for w in re.findall(r'[a-z]{3,}',e)}
V=collections.defaultdict(list)
for zd,e,s in p.P:
    if zd.startswith('enc')!=('enc' in sys.argv): continue
    if len(e)>1500 and 'enc' not in sys.argv: continue
    sl=re.sub(r'\s+',' ',re.sub(r'%?\{[^}]*?:([^}]*)\}',r'\1',s)).lower()
    el=re.sub(r'\s+',' ',e.lower())
    for t,(en,v) in R.items():
        if not v or not v[0].search(sl): continue
        # celý názov ako súvislý sled slov
        rx=re.compile(r'(?<!\w)'+r'\W+(?:\w{1,2}\W+)?'.join(x.pattern.replace(r'(?<!\w)','').replace(r'(?!\w)','') for x in v)+r'(?!\w)')
        m=rx.search(sl)
        if m and not any(all(w[:4] in el for w in kr(x)) for x in en): V[t].append((zd,m[0],e,s))
for t in sorted(V,key=lambda t:len(V[t])):
    if len(V[t])>(6 if 'enc' not in sys.argv else 4): print(f'{t}: {len(V[t])}× (časté)'); continue
    print(f'{t} <{", ".join(sorted(R[t][0]))[:50]}>')
    for zd,m,e,s in V[t]:
        i=max(0,re.sub(r'\s+',' ',s).lower().find(m)-45); print(f'   {zd.replace("hlasky_","")}: {re.sub(chr(10)," ",e)[:75]} => …{re.sub(r"\s+"," ",s)[i:i+110]}')
