#!/usr/bin/env python3
"""Heslá encyklopédie (src/dat/data.base).

encyklopedia.py                zoznam hesiel: prvý kľúč, počet slov, * = preložené
encyklopedia.py kľúč [kľúč…]   vypíše originál hesiel s daným prvým kľúčom

Modul používa aj zostav.py: generuj() zapíše src/dat/data.base.sk – všetky heslá,
nepreložené po anglicky, a ku každému slovenské kľúče (aj bez diakritiky).
"""
import os,re,sys,textwrap,unicodedata
TU=os.path.dirname(os.path.abspath(__file__))
BASE=os.path.join(TU,'..','src','dat','data.base')

def nacitaj(cesta,kod='latin-1'):
    """[(kľúče, riadky textu)] v poradí súboru"""
    hesla=[]; kl=[]; txt=[]
    for l in open(cesta,encoding=kod).read().rstrip('\n').split('\n'):
        if l.startswith('#'): continue
        if l=='' or l[0] in '\t ':
            if kl: txt.append(l[1:] if l[:1]=='\t' else l)
        else:
            if txt: hesla.append((kl,txt)); kl=[]; txt=[]
            kl.append(l)
    if kl: hesla.append((kl,txt))
    return hesla

def prvy(kl):
    """meno hesla: prvý kľúč, ktorý nie je výnimka"""
    return next(k for k in kl if k[0]!='~')

def bez(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
def vzor(k): return re.compile(''.join('.*' if c=='*' else '.' if c=='?' else re.escape(c) for c in k)+r'\Z',re.S)

class Hladac:
    """to isté hľadanie ako checkfile() v pager.c: index prvého hesla, ktoré sedí"""
    def __init__(s,hesla):
        s.h=[[(k[0]=='~',vzor(k.lstrip('~'))) for k in kl] for kl,_ in hesla]
        s.jeden=[re.compile('|'.join(r.pattern for _,r in kl),re.S) for kl in s.h]  # rýchle predtriedenie
    def __call__(s,co):
        for i,kl in enumerate(s.h):
            if not s.jeden[i].match(co): continue
            v=next((ex for ex,r in kl if r.match(co)),None)
            if v is False: return i
    def vsetky(s,co,pred):
        """heslá pred daným indexom, ktorých niektorý vzor sedí"""
        for i in range(pred):
            if s.jeden[i].match(co) and next(ex for ex,r in s.h[i] if r.match(co)) is False: yield i

def preklady(cesta):
    """{prvý kľúč: (slovenské kľúče, riadky)}"""
    D={}; kl=None
    for n,l in enumerate(open(cesta,encoding='utf-8'),1):
        l=l.rstrip('\n')
        if l.startswith('#'): continue
        if l.startswith('= '):
            kl=l[2:]
            if kl in D: raise SystemExit(f'encyklopedia.txt:{n}: {kl} je tu dvakrát')
            D[kl]=([],[])
        elif l.startswith(': ') and not D[kl][1]: D[kl][0].extend(x.strip() for x in l[2:].split(','))
        elif kl: D[kl][1].append(l)
    for _,t in D.values():
        while t and not t[-1]: t.pop()
    return D

def zalom(t,sirka=72):
    out=[]
    for l in t:
        if l.startswith('|'): out.append(l[2:])
        elif re.match(r'\[ .* \]$|\[\]$',l): out+=['\t'+x for x in textwrap.wrap(l,sirka-10,subsequent_indent='  ')]
        else: out+=textwrap.wrap(l,sirka,break_on_hyphens=False) or ['']
    return out

def generuj(nazvy,ciel):
    """nazvy: [(anglicky, slovensky)]; vráti (počet preložených, všetkých, upozornenia)"""
    H=nacitaj(BASE); P=preklady(os.path.join(TU,'encyklopedia.txt')); warn=[]
    idx={prvy(k):i for i,(k,_) in enumerate(H)}; najdi=Hladac(H)
    for k,(_,t) in P.items():
        if k not in idx: warn.append(f'encyklopédia: heslo {k} v data.base nie je')
        for l in zalom(t):
            if len(l.expandtabs(8))>75: warn.append(f'encyklopédia: {k}: pridlhý riadok: {l}')
    kam={}  # slovenský kľúč -> heslo
    for k,(sk,_) in P.items():
        for x in sk:
            if kam.setdefault(x.lower(),idx.get(k))!=idx.get(k): warn.append(f'encyklopédia: kľúč {x} má viac hesiel')
    nic=set() # mená, ktoré nemajú heslo ani v origináli: nesmú náhodou nájsť cudzie
    for en,sk in nazvy:
        i=najdi(en.lower())
        if i is not None: kam.setdefault(sk.lower(),i)
        else: nic.add(sk.lower())
    nic-=set(kam)
    for x,i in list(kam.items()):
        if bez(x) not in nic: kam.setdefault(bez(x),i)
        if ord(x[0])>127: kam.setdefault(x[0].upper()+x[1:],i)  # lcase() v hre zmenší len ASCII
    N=[([],P[prvy(k)][1] and zalom(P[prvy(k)][1]) if prvy(k) in P else t) for k,t in H]
    # slovenské slovo, ktoré náhodou sedí na anglický vzor skoršieho hesla (*mail, ma*...), dostane výnimku
    for x,i in kam.items():
        for j in najdi.vsetky(x.replace('*','').strip(),i): N[j][0].append('~'+x)
        if '*' in x:  # a opačne: vlastný vzor nesmie zjesť presný názov, ktorý patrí inam
            v=vzor(x); N[i][0].extend('~'+y for y,j in kam.items() if j!=i and v.match(y))
    for x in sorted(nic):
        for j in najdi.vsetky(x,len(H)): N[j][0].append('~'+x)
    for i,(k,_) in enumerate(H): N[i][0].extend(k)
    for x,i in kam.items(): N[i][0].append(x)
    novy=Hladac(N)
    for en in {e.lower() for e,_ in nazvy}|{k for kl,_ in H for k in kl if not re.search('[~*?]',k)}:
        if novy(en)!=najdi(en): warn.append(f'encyklopédia: {en} by našlo iné heslo ({novy(en)} namiesto {najdi(en)})')
    for x,i in kam.items():
        if '*' not in x and novy(x)!=i: warn.append(f'encyklopédia: kľúč {x} nájde iné heslo')
    with open(ciel,'w',encoding='utf-8') as f:
        f.write('# Generované zo sk/encyklopedia.txt a data.base skriptom zostav.py.\n')
        for k,t in N: f.write('\n'.join(k)+'\n'+'\n'.join('\t'+l if l else '' for l in t)+'\n')
    return len(P),len(H),warn

if __name__=='__main__':
    H=nacitaj(BASE)
    if len(sys.argv)>1:
        M={prvy(k):t for k,t in H}
        for a in sys.argv[1:]:
            print('==',a); print('\n'.join(t for t in M[a]) if a in M else '!!! nie je')
    else:
        try: hot={l[2:].strip() for l in open(os.path.join(TU,'encyklopedia.txt'),encoding='utf-8') if l.startswith('= ')}
        except FileNotFoundError: hot=set()
        print('\n'.join(f"{'*' if prvy(k) in hot else ' '} {prvy(k)} {sum(len(x.split()) for x in t)}" for k,t in H))
