#!/usr/bin/env python3
"""Porovná všetky preložené texty so slovníkom pojmov.

Slovník sa skladá z predmetov, príšer, bohov, hodností, pojmov (pojmy.txt) a z ručného
sk/slovnik.txt (anglicky=slovensky | iný dovolený preklad).  Ak je pojem v origináli
a v preklade niet žiadneho dovoleného tvaru, veta sa vypíše.

testy/pojmy.py            súhrn: pojem, počet odchýlok / výskytov
testy/pojmy.py -v POJEM…  vety k pojmu
testy/pojmy.py -a [MAX]   všetky odchýlky pojmov, ktoré ich majú najviac MAX"""
import re,sys,os,glob,collections
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SK=R+'/sk'; DAT=R+'/src/dat'
sys.path[:0]=[SK]
import tvary,questy,encyklopedia as enc
N=tvary.load(SK+'/podstatne_mena.txt')
def riadky(p): return [l.rstrip('\n') for l in open(p,encoding='utf-8') if l.strip() and l[0]!='#']
def kmen(w):
    """regex všetkých tvarov slova (malé písmená)"""
    n=N.get(w) or N.get(w[:1].lower()+w[1:]) or N.get(w[:1].upper()+w[1:])
    if n and not n.adj:
        return '(?:'+'|'.join(sorted({re.escape(x.lower()) for x in (n.S or [])+n.P if x},key=len,reverse=True))+')'
    w=w.lower()
    if len(w)<=3: return re.escape(w)
    z=re.sub(r'(iaci|iaca|iace|úci|úca|úce|[aáäeéiíoóuúyý]+)$','',w)
    return re.escape(z)+r'\w{0,4}'
def vzor(sl):
    sl=re.sub(r'^\{[^}]*\}|\[u.*?\]|<.*?>','',sl).strip()
    ws=[w for w in re.findall(r"[\w'-]+",sl) if w.lower() not in('z','zo','v','vo','na','s','so','proti','pre','do','a')]
    return [re.compile(r'(?<!\w)'+kmen(w)+r'(?!\w)') for w in ws]
T={}  # anglicky -> [(zdroj, [vzory])]
def term(en,sk,zd):
    if not sk or len(en)<3: return
    for s in re.split(r'[/|]',sk):
        if s.strip(): T.setdefault(en,[zd,[],sk])[1].append(vzor(s))
for f in ('predmety','prisery','bohovia','hodnosti'):
    for l in riadky(f'{SK}/{f}.txt'):
        if '=' in l:
            e,s=l.split('=',1)
            if f=='hodnosti': continue
            for x in e.split('/'): term(x.split('|')[-1],s,f)
for l in riadky(SK+'/pojmy.txt'):
    c,_,r=l.partition('|')
    if c in('questword','dungeon','role','race','spell','trap','feature','artifact') and '=' in r:
        e,s=r.split('=',1)
        if c in('role','race') and not e[0].isupper() and c=='role': continue
        term(re.sub('^[Tt]he ','',e),s,c)
if os.path.exists(SK+'/slovnik.txt'):
    for l in riadky(SK+'/slovnik.txt'):
        e,s=l.split('=',1); T.pop(e.strip(),None); 
        if s.strip()!='-': term(e.strip(),s,'slovnik')
# dvojice
P=[]
for f in sorted(glob.glob(SK+'/hlasky_*.txt'))+[SK+'/smrti.txt',SK+'/tutorial.txt',SK+'/uvod_legacy.txt']:
    for l in riadky(f):
        if '=>' in l: e,s=l.split('=>',1); P.append((os.path.basename(f)[:-4],e,s))
for l in riadky(SK+'/prikazy.txt'):
    if '=' in l: P.append(('prikazy',*l.split('=',1)))
for n,L in questy.original().items():
    pr=questy.preklad(n)
    for i,(k,t) in enumerate(L,1):
        if i in pr: P.append((f'quest {n}#{i}',t,pr[i]))
for f in ('rumors.tru','rumors.fal','engrave.txt','epitaph.txt'):
    a,b=riadky(f'{DAT}/{f}'),riadky(f'{DAT}/{f}.sk')
    if len(a)==len(b): P+=[(f'{f}:{i}',x,y) for i,(x,y) in enumerate(zip(a,b),1)]
    else: P.append((f,'\n'.join(a),'\n'.join(b)))
a,b=(open(f'{DAT}/oracles.txt{x}',encoding='utf-8').read().split('-----\n') for x in('','.sk'))
if len(a)==len(b): P+=[(f'oracle#{i}',x,y) for i,(x,y) in enumerate(zip(a,b))]
E={enc.prvy(k):t for k,t in enc.nacitaj(enc.BASE)}
for k,(sl,t) in enc.preklady(SK+'/encyklopedia.txt').items():
    if k in E: P.append((f'enc {k}',' '.join(E[k]),' '.join(t)))
def hladaj():
    vel=lambda e:any(w[:1].isupper() for w in e.split())
    a=sorted(T,key=len,reverse=True)
    rx=re.compile(r"(?<![\w-])(?:"+'|'.join(re.escape(e).replace(r'\ ',r'\s+') for e in a)+r")(?:e?s)?(?![\w-])")
    H=collections.defaultdict(lambda:[0,[]])
    for zd,e,s in P:
        sl=re.sub(r'\s+',' ',re.sub(r'%?\{[^}]*?:([^}]*)\}',r'\1',s)).lower(); vid=set()
        for m in rx.finditer(e):
            x=re.sub(r'\s+',' ',m[0]); t=x if x in T else x[:-1] if x[:-1] in T else x[:-2]
            if t in vid or t not in T: continue
            vid.add(t); H[t][0]+=1
            if not any(all(r.search(sl) for r in v) for v in T[t][1]): H[t][1].append((zd,e,s,m.start()))
    return H
if __name__=='__main__':
    H=hladaj(); A=sys.argv[1:]
    def veta(t,x,n=150):
        zd,e,s,p=x; e1=e[max(0,p-60):p+n-60].replace('\n',' '); 
        k=int(p/max(1,len(e))*len(s)); s1=s if len(s)<n+40 else '…'+s[max(0,k-110):k+130]
        return f'   {zd}: {e1} => '+s1.replace('\n',' ')
    if A and A[0]=='-v':
        for t in A[1:]:
            print(t,'=',T[t][2]); [print(veta(t,x)) for x in H[t][1]]
    elif A and A[0]=='-a':
        mx=int(A[1]) if len(A)>1 else 999
        for t in sorted(H,key=lambda t:(T[t][0],t)):
            if 0<len(H[t][1])<=mx: print(f'{t} = {T[t][2]}  {len(H[t][1])}/{H[t][0]}'); [print(veta(t,x)) for x in H[t][1]]
    else:
        print(len(P),'dvojíc,',len(T),'pojmov')
        for z in sorted({v[0] for v in T.values()}):
            print('##',z,'; '.join(f'{t}={T[t][2]} {len(H[t][1])}/{H[t][0]}' for t in sorted(H) if T[t][0]==z and H[t][1]))
