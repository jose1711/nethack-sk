"""Slovenské slová, ktoré smie hráč napísať pri želaní, genocíde a premene -> anglické.

Do katalógu idú v kontextoch "typed object", "typed monster" a "typed word"; kľúčom je fráza
malými písmenami bez diakritiky, číta ich i18n_typed_object() a i18n_typed_monster() v i18n.c."""
import re
from encyklopedia import bez
from tvary import END,ending,adjpl
ROD={'ý':('ý','á','é'),'y':('y','a','e'),'í':('í','ia','ie'),'úci':('úci','úca','úce'),'iaci':('iaci','iaca','iace')}
def f(s): return ' '.join(bez(s).lower().split())
def pridavne(a):
    """všetky tvary prídavného mena zadaného v mužskom rode; pred ním môžu byť neskloňované slová"""
    *pred,w=a.split(); k=max((x for x in ROD if w.endswith(x)),key=len); z=w[:-len(k)]; v=set()
    for t,e in zip(('ms','fs','ns'),ROD[k]): v|={ending(t,z+e,p) for p in range(6)}
    for t in 'mi': v|={ending(t+'p',adjpl(w,'m',t),p) for p in range(6)}
    return {' '.join(pred+[x]) for x in v}

class Tvary:
    def __init__(s,N,INV): s.N,s.INV=N,INV; s.gp={n.P[1].lower():n for n in N.values() if not n.adj}
    def fraza(s,p):
        """(tvary jednotného čísla, tvary množného čísla) frázy; prvé podstatné meno a prídavné pred ním"""
        w=p.split()
        if w[0]=='pár': # „pár kožených rukavíc“: aj bez slova pár
            i=next(i for i,x in enumerate(w) if x.lower() in s.gp); n=s.gp[w[i].lower()]
            adj=[re.sub('ých$','é',re.sub('ych$','e',re.sub('ích$','ie',a))) for a in w[1:i]]
            return [' '.join([ending('ip',a,k) for a in adj]+[n.P[k]]+w[i+1:]) for k in range(6)],[]
        for i,x in enumerate(w):
            n=s.N.get(x) or s.N.get(x[0].lower()+x[1:])
            if n: break
        else: return [p],[]
        if n.adj: return [' '.join([ending('fs',a,k) for a in w[:i+1]]+w[i+1:]) for k in range(6)],[]
        def tv(cls,adj,F): return [' '.join([a if a in s.INV else ending(cls,a,k) for a in adj]+[F[k]]+w[i+1:]) for k in range(6)]
        g=n.sg or n.pl
        if n.S is None: return tv(n.pl+'p',w[:i],n.P),[]
        pl=[a if a in s.INV else adjpl(a,g,n.pl) for a in w[:i]]
        return tv(g+'s',w[:i],n.S),tv(n.pl+'p',pl,n.P)

def tabulka(cesta,N,INV,objs,prisery,artefakty):
    """[(kontext, slovensky, anglicky)], upozornenia.  Hodnota so * = množné číslo"""
    T=Tvary(N,INV); D={}; warn=[]; pevne={}
    def daj(ctx,sk,en):
        k=(ctx,f(sk)); stare=D.setdefault(k,en)
        if stare.lstrip('*')!=en.lstrip('*') : warn.append((k[1],stare,en))
    def frazy(ctx,p,en):
        a,b=T.fraza(p); mn=en if ctx=='typed monster' else '*'+en
        # keď má viac pádov rovnaký tvar, prednosť má 1. a 4. pád („hviezdice“ = viac hviezdic, nie 2. pád)
        for x in a[0:1]+a[3:4]: daj(ctx,x,en)
        for i in (0,3,1,2,4,5):
            if b: daj(ctx,b[i],mn)
        for x in a: daj(ctx,x,en)
    for n,l in enumerate(open(cesta,encoding='utf-8'),1):
        l=l.rstrip('\n')
        if not l or l[0]=='#': continue
        if l[0]=='&': daj('typed word',l[1:],'named'); continue
        a,en=l.split('=',1)
        if a[0]=='@':
            for x in sorted(pridavne(a[1:])): daj('typed word',x,en)
        elif a[0]=='+': daj('typed word',a[1:],en or '-')
        elif a[0]=='!': daj('typed object',a[1:],en)
        elif a[:2]=='M ': pevne[a[2:]]=en
        else: frazy('typed object',a,en)
    for en,sk in objs.items():
        if '%' in en or '%' in sk: continue
        frazy('typed object',sk,en)
        if sk.startswith('kniha kúzla '): frazy('typed object',sk.replace('kúzla','kúziel',1),en); frazy('typed object',sk.replace('kúzla ','',1),en)
    for en,sk in artefakty.items(): frazy('typed object',sk,en)
    for en,sk in prisery.items():
        for x in sk.split('/'): frazy('typed monster',x,en)
    for sk,en in pevne.items():
        if ('typed monster',f(sk)) not in D: frazy('typed monster',sk,en)
    return [(c,k,v) for (c,k),v in D.items()],warn
