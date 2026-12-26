import sys,os,collections,pickle; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,R+'/sk'); import tvary
N=os.environ.get('NHTMP','/tmp')+'/morf/'
F=collections.defaultdict(set); L=collections.defaultdict(set)
for l in open(N+'sk.tsv',encoding='utf-8'):
    f,b,t=l.rstrip('\n').split('\t'); F[f].add((b,t))
    if t[0]=='S': L[b].add((t,f))
    elif t[0]=='A' and t[1]=='A': L[b].add((t,f))
pickle.dump((dict(F),dict(L)),open(N+'d.pkl','wb'))
nie=[];zle=[];rod=[];ok=0
for l in open(R+'/sk/podstatne_mena.txt',encoding='utf-8'):
    l=l.split('#')[0].strip()
    if not l: continue
    try: n=tvary.make(l)
    except Exception as e: print('??',l,e); continue
    if n.adj: continue
    lem=l.split()[0]; T=[(t,f) for t,f in L.get(lem,L.get(lem.lower(),())) if t[0]=='S']
    if not T: nie.append(lem); continue
    ok+=1
    g={'m':'m','i':'i','f':'f','n':'n'}.get(n.sg)
    gs={t[2] for t,f in T if t[3]=='s'}
    if gs and g not in gs: rod.append((lem,n.sg,sorted(gs)))
    for num,P,gg in (('s',n.S,n.sg),('p',n.P,n.pl)):
        for c,x in zip((1,2,3,4,6,7),P or []):
            if not x: continue
            ok_={f for t,f in T if t[3]==num and t[4]==str(c)}
            if ok_ and x.lower() not in {o.lower() for o in ok_}: zle.append(f'{lem} {num}{c}: {x} | {"/".join(sorted(ok_))}')
print('nájdených',ok,'chýba',len(nie),' '.join(nie)); print('ROD',rod); print('TVARY',len(zle)); print('\n'.join(zle))
