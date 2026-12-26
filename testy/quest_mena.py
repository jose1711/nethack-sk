#!/usr/bin/env python3
"""Questy: %l %n %o %i %H %g v origináli = správna osoba, vec, miesto daného povolania v preklade."""
import re,sys,os
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import pojmy as p
c=open(p.R+'/src/src/role.c',encoding='utf-8').read()
mon=dict(re.findall(r'^([^#=\n]+)=(.+)$',open(p.SK+'/prisery.txt',encoding='utf-8').read(),re.M))
nm={re.sub(r'\W+','_',k).upper():v for k,v in mon.items()}
qw={k:v for k,v in re.findall(r'^questword\|(?:[Tt]he )?([^=\n]+)=(.+)$',open(p.SK+'/pojmy.txt',encoding='utf-8').read(),re.M)}
art={}
def vz(s): return [p.vzor(x) for x in s.split('/')]
z=0; ROLE={}
for b in re.split(r'\n    \{ \{ "',c)[1:]:
    kod=re.search(r'"(Arc|Bar|Cav|Hea|Kni|Mon|Pri|Rog|Ran|Sam|Tou|Val|Wiz)",\s*(?:/\*.*?\*/)?\s*"([^"]+)",\s*"([^"]+)"',b)
    if not kod: continue
    pm=re.findall(r'\b(PM_\w+|NON_PM)\b',b); ar=re.search(r'\bART_\w+',b)
    ROLE[kod[1]]=(kod[2],kod[3],pm,ar and ar[0])
O=p.questy.original()
for r,(hb,im,pm,ar) in ROLE.items():
    n=[x[3:] for x in pm if x!='NON_PM']
    # poradie v role.c: povolanie, zviera, vodca, strážca, nepriateľ...
    ld=next((x for x in n if x in {'LORD_CARNARVON','PELIAS','SHAMAN_KARNOV','HIPPOCRATES','KING_ARTHUR','GRAND_MASTER','ARCH_PRIEST','ORION','MASTER_OF_THIEVES','LORD_SATO','TWOFLOWER','NORN','NEFERET_THE_GREEN'}),None)
    i=n.index(ld); gd,ne=n[i+1],n[i+2]
    a=next((v for k,v in qw.items() if re.sub(r'\W+','_',k).upper()==(ar or '')[4:].replace('THE_','',1)),None)
    g=lambda k:next((v for q,v in qw.items() if q==re.sub('^[Tt]he ','',k)),k)
    M={'l':nm[ld],'g':nm[gd],'n':nm[ne],'o':a,'i':g(im),'H':g(hb)}
    print(r,M)
    pr=p.questy.preklad(r)
    for j,(k,t) in enumerate(O[r],1):
        s=re.sub(r'\s+',' ',re.sub(r'%?\{[^}]*?:([^}]*)\}',r'\1',pr.get(j,''))).lower()
        for ch,meno in M.items():
            if meno and re.search('%'+ch,t) and '%'+ch not in pr.get(j,'') and not any(all(x.search(s) for x in v) for v in vz(meno)):
                z+=1; print(f'   {r}#{j} %{ch}={meno}: '+t.replace('\n',' ')[:110]+' => '+s[:170])
        # rod: minulý čas hneď za menom vodcu alebo nepriateľa
        for ch in 'ln':
            zena=ch=='l' and r in('Val','Wiz') or ch=='n' and r=='Cav'
            m0=re.split('/',M[ch])[0].lower(); 
            for m in re.finditer(r'(?<!\w)'+re.escape(m0)+r'((?: \S+){1,3})',s):
                if re.search(r'\w\w[aeiyáíou]l(?=[ ,.!]|$)' if zena else r'\w\w[aeiyáíou]?la(?=[ ,.!]|$)',m[1]): z+=1; print(f'   ROD {r}#{j}: {m[0]}')
print(z,'na pozretie')
