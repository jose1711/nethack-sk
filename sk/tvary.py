"""Slovenské skloňovanie: podstatne_mena.txt -> tvary. Poradie pádov N G D A L I."""
import re
K='NGDALI'
SOFT='cčdďžšjľňťř'
def vow(c): return c in 'aáäeéiíoóôuúyý'
def cluster(st,lem=''):  # -ami: vkladná samohláska, m alebo sť
    return st.endswith(('m','sť','šť')) or st!=lem
def soften(st,e):  # ď+e -> de, ň+e -> ne ...
    if e and e[0] in 'eií' or e[:2] in('ia','ie','iu'):
        return st[:-1]+{'ď':'d','ť':'t','ň':'n','ľ':'l'}.get(st[-1],st[-1])+e
    return st+e
class Noun: pass
def make(line):
    p=line.split(); lem,code=p[0],p[1]; o={}; stem=None
    for x in p[2:]:
        if '=' in x: k,v=x.split('=',1); o[k]=v
        else: stem=x
    n=Noun(); n.lemma=lem; n.code=code
    if code=='adj': n.adj=True; return n
    n.adj=False
    j=soften
    if code in('ch','cho','che','z','zs'):
        st=stem or lem; mi='ami' if cluster(st,lem) else 'mi'
        S=[lem,j(st,'a'),j(st,'ovi'),j(st,'a'),j(st,'ovi'),j(st,'om')]
        if code=='cho': pn=st+'ovia'
        elif code=='che': pn=j(st,'ia')
        elif code=='z': pn=st+'y'
        elif code=='zs': pn=j(st,'e')
        else: pn=st[:-1]+'ci' if st.endswith('k') and not o.get('pn') else j(st,'i')
        an=code[0]=='c'
        P=[pn,st+'ov',st+'om',st+'ov' if an else pn,st+'och',st+mi]
        n.sg,n.pl='m','m' if an else 'i'
    elif code=='hr':
        st=stem or lem[:-1]
        S=[lem,st+'u',st+'ovi',st+'u',st+'ovi',st+'om']
        P=[st+'ovia',st+'ov',st+'om',st+'ov',st+'och',st+'ami']; n.sg=n.pl='m'
    elif code in('d','du','s','su'):
        st=stem or lem; mi='ami' if cluster(st,lem) else 'mi'
        g=j(st,'u' if code[-1]=='u' else 'a')
        if code[0]=='d': loc=st+('u' if st[-1] in 'kgh' else 'e'); pn=st+'y'
        else: loc=j(st,'i'); pn=j(st,'e')
        S=[lem,g,st+'u',lem,loc,st+'om']; P=[pn,st+'ov',st+'om',pn,st+'och',st+mi]; n.sg=n.pl='i'
    elif code=='ž':
        st=stem or lem[:-1]; S=[lem,st+'y',j(st,'e'),st+'u',j(st,'e'),st+'ou']
        lg='á' if not longlast(st) else 'a'
        P=[st+'y',None,st+lg+'m',st+'y',st+lg+'ch',st+'ami']; n.sg=n.pl='f'
    elif code=='u':
        st=stem or lem[:-1]; S=[lem,j(st,'e'),j(st,'i'),st+'u',j(st,'i'),st+'ou']
        ia='ia' if not longlast(st) and st[-1]!='j' else 'a' # zmijam
        P=[j(st,'e'),None,j(st,ia+'m'),j(st,'e'),j(st,ia+'ch'),st+'ami']; n.sg=n.pl='f'
    elif code=='k':
        st=stem or lem; mk=st[:-1]+lem[-1] if lem[-1] in 'ťďňľ' else st # časť: častiam, ale časťou
        S=[lem,j(st,'i'),j(st,'i'),lem,j(st,'i'),mk+'ou']
        P=[j(st,'i'),j(st,'í'),j(st,'iam'),j(st,'i'),j(st,'iach'),mk+'ami']; n.sg=n.pl='f'
    elif code=='m':
        st=stem or lem[:-1]; S=[lem,st+'a',st+'u',lem,st+('u' if st[-1] in'kgh' else 'e'),st+'om']
        A='á' if not longlast(st) else 'a'
        P=[st+A,None,st+A+'m',st+A,st+A+'ch',st+'ami']; n.sg=n.pl='n'
    elif code=='sr':
        st=stem or lem[:-1]; S=[lem,st+'a',st+'u',lem,j(st,'i'),st+'om']
        P=[j(st,'ia'),None,j(st,'iam'),j(st,'ia'),j(st,'iach'),st+'ami']; n.sg=n.pl='n'
    elif code=='v':
        st=lem[:-2]; S=[lem,st+'ia',st+'iu',lem,st+'í',st+'ím']
        P=[st+'ia',st+'í',st+'iam',st+'ia',st+'iach',st+'iami']; n.sg=n.pl='n'
    elif code=='di':
        st=stem; h={'ď':'d','ť':'t','ň':'n','ľ':'l'}.get(st[-1],st[-1]); b=st[:-1]+h
        S=[lem,lem+'ťa',lem+'ťu',lem,lem+'ti',lem+'ťom']
        P=[lem+'tá',b+('at' if st[-1] in 'čšžcj' else 'iat'),lem+'tám',lem+'tá',lem+'tách',lem+'tami']; n.sg=n.pl='n'
    elif code=='x':
        S=[lem]+[None]*5; P=[None]*6
        c=o.get('c'); n.sg=c[0]; n.pl=c[0]
        if len(c)>1: n.sg=None; n.pl=c[0]
    else: raise SystemExit('?'+line)
    n1=o.get('n1')
    if n1: S[0]=n1
    for k,v in o.items():
        if k=='g': P[1]=v; P[3]=v if (P[3] is None or code in('ch','cho','che','hr')) and P[3] is not None and n.pl=='m' else P[3]
        elif k=='pn':
            P[0]=v
            if n.pl!='m': P[3]=v if 'pa' not in o else o['pa']
        elif k=='pc': n.pl=v
        elif len(k)==2 and k[0] in 'sg' : pass
        if len(k)==2 and k[1]=='s': S[K.index(k[0].upper())]=v
        if len(k)==2 and k[0]=='p' and k[1]!='c': P[K.index(k[1].upper())]=v
    if not any(P): P=list(S)       # len jednotné číslo
    n.S,n.P=S,P
    if n.sg is None: n.S=None      # pomnožné
    for f in (S if n.S else [])+P:
        if not f: raise SystemExit(f'chýba tvar: {lem} {S} {P}')
    return n
def longlast(st):
    m=re.findall(r'ia|ie|iu|[aáäeéiíoóôuúyýŕĺ]|(?<=[^aáäeéiíoóôuúyý])[rl](?=[^aáäeéiíoóôuúyý])',st)
    return bool(m) and m[-1] in('ia','ie','iu','á','é','í','ó','ô','ú','ý','ŕ','ĺ')
def load(path):
    d={}
    for l in open(path,encoding='utf-8'):
        l=l.split('#')[0].strip() if not l.startswith('#') else ''
        if l: n=make(l); assert n.lemma not in d,l; d[n.lemma]=n
    return d
# koncovky prídavných mien: trieda -> {nom. koncovka: G D A L I}
END={
 'ms':'ý=ého,ému,ého,om,ým y=eho,emu,eho,om,ym í=ieho,iemu,ieho,om,ím úci=úceho,úcemu,úceho,úcom,úcim iaci=iaceho,iacemu,iaceho,iacom,iacim oj=ojho,ojmu,ojho,ojom,ojím tento=tohto,tomuto,tohto,tomto,týmto',
 'is':'ov=ovho,ovmu,ov,ovom,ovým in=inho,inmu,in,inom,iným ý=ého,ému,ý,om,ým y=eho,emu,y,om,ym í=ieho,iemu,í,om,ím úci=úceho,úcemu,úci,úcom,úcim iaci=iaceho,iacemu,iaci,iacom,iacim oj=ojho,ojmu,oj,ojom,ojím tento=tohto,tomuto,tento,tomto,týmto',
 'fs':'á=ej,ej,ú,ej,ou a=ej,ej,u,ej,ou ia=ej,ej,iu,ej,ou úca=úcej,úcej,úcu,úcej,úcou oja=ojej,ojej,oju,ojej,ojou táto=tejto,tejto,túto,tejto,touto',
 'ns':'ovo=ovho,ovmu,ovo,ovom,ovým ino=inho,inmu,ino,inom,iným é=ého,ému,é,om,ým e=eho,emu,e,om,ym ie=ieho,iemu,ie,om,ím úce=úceho,úcemu,úce,úcom,úcim iace=iaceho,iacemu,iace,iacom,iacim oje=ojho,ojmu,oje,ojom,ojím toto=tohto,tomuto,toto,tomto,týmto',
 'mp':'í=ých,ým,ých,ých,ými i=ych,ym,ych,ych,ymi úci=úcich,úcim,úcich,úcich,úcimi oji=ojich,ojim,ojich,ojich,ojimi títo=týchto,týmto,týchto,týchto,týmito',
 'ip':'é=ých,ým,é,ých,ými e=ych,ym,e,ych,ymi ie=ích,ím,ie,ích,ími úce=úcich,úcim,úce,úcich,úcimi iace=iacich,iacim,iace,iacich,iacimi oje=ojich,ojim,oje,ojich,ojimi tieto=týchto,týmto,tieto,týchto,týmito',
 'many':'ých=ých,ým,ých,ých,ými ych=ych,ym,ych,ych,ymi ích=ích,ím,ích,ích,ími úcich=úcich,úcim,úcich,úcich,úcimi iacich=iacich,iacim,iacich,iacich,iacimi ojich=ojich,ojim,ojich,ojich,ojimi'}
END['fp']=END['np']=END['ip']
def ending(cls,w,k):
    best=None
    for it in END[cls].split():
        e,f=it.split('=')
        if w.endswith(e) and (best is None or len(e)>len(best[0])): best=(e,f.split(','))
    return w if not best or k==0 else w[:-len(best[0])]+best[1][k-1]
def adjpl(w,sg,pl):
    """nominatív množného čísla prídavného mena zhodného so sg"""
    m={'ý':('í','é'),'y':('i','e'),'í':('í','ie'),'á':('í','é'),'a':('i','e'),'ia':('í','ie'),'é':('í','é'),'e':('i','e'),'ie':('í','ie'),'úci':('úci','úce'),'úca':('úci','úce'),'úce':('úci','úce'),'iaci':('iaci','iace')}
    for e in sorted(m,key=len,reverse=True):
        if w.endswith(e): return w[:-len(e)]+m[e][0 if pl=='m' else 1]
    return w
