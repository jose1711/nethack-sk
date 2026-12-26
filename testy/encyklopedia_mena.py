#!/usr/bin/env python3
"""Nájde slovenské meno v encyklopédii to isté heslo ako anglické?"""
import sys,re,os
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import pojmy as p
e=p.enc; H=e.nacitaj(e.BASE); HS=e.nacitaj(p.DAT+'/data.base.sk','utf-8'); a,b=e.Hladac(H),e.Hladac(HS)
P=[]
for f in('predmety','prisery','bohovia'):
    for l in p.riadky(f'{p.SK}/{f}.txt'):
        if '=' in l: x,y=l.split('=',1); P.append((f,x.split('/')[0],y))
for l in p.riadky(p.SK+'/pojmy.txt'):
    c,_,r=l.partition('|')
    if c in('questword','dungeon','race') and '=' in r: x,y=r.split('=',1); P.append((c,re.sub('^[Tt]he ','',x),y))
for l in p.riadky(p.SK+'/slova.txt'):
    c,_,r=l.partition(':')
    if c in('trap','feature','terrain','artifact') and '=' in r: x,y=r.split('=',1); P.append((c,re.sub('^[Tt]he ','',x),re.sub(r'^[a-z]\+? ','',y) if c=='artifact' else y))
n=z=0
for f,x,y in P:
    i=a(x.lower())
    for s in re.split(r'[/|]',y):
        s=re.sub(r'^\{[^}]*\}','',s).strip().lower()
        if not s: continue
        n+=1; j=b(s)
        if i!=j: z+=1; print('  ',f,x,'=',s,':',e.prvy(H[i][0]) if i is not None else None,'<>',e.prvy(HS[j][0]) if j is not None else None)
print(n,'mien, nezhoda',z)
