import pickle,re,sys,os,collections
N=os.environ.get('NHTMP','/tmp')+'/morf/'
F,L=pickle.load(open(N+'d.pkl','rb'))
PREP=collections.defaultdict(set)
for w,rs in F.items():
    for b,t in rs:
        if re.match(r'E[uv]\d',t): PREP[w].add(t[2])
for w in ('hore','dolu','dole','von','kraj','miesto','koncom','cestou','okolo','navyše','naviac','mimo','navrch','konča','bokom','blízko'): PREP.pop(w,None)
PREP['s'].add('2'); PREP['so'].add('2')
def rd(w):
    r=F.get(w) or F.get(w.lower()) or ()
    ad=set();no=set();oth=False
    for b,t in r:
        if t[0]=='S' and len(t)>=5: no.add((t[4],t[3],t[2]))
        elif t[0] in 'AGPN' and (m:=re.search(r'([mifno])([sp])(\d)',t)): 
            for g in ('mifn' if m[1]=='o' else m[1]): ad.add((m[3],m[2],g))
            if t[0] in 'PN' : oth|= t[0]=='P'
        else: oth=True
    return ad,no,oth,bool(r)
def check(txt):
    T=re.findall(r"[^\W\d_]+|[^\s\w]|\d+",txt); out=[]
    for i,w in enumerate(T):
        lw=w.lower()
        # predložka
        if lw in PREP:
            c=PREP[lw]; j=i+1; cur=None; seq=[]
            while j<len(T) and T[j].isalpha() and len(seq)<5:
                ad,no,oth,kn=rd(T[j]); 
                if not kn: break
                if oth and not no and not ad: break
                s={x for x in ad|no if x[0] in c}; seq.append(T[j])
                new=s if cur is None else {x for x in cur if x in s}
                if not new:
                    if cur is None and not(oth): out.append(('PRED',w+' '+' '.join(seq)))
                    elif cur is not None and no and not oth and not ad: out.append(('ZHODA',w+' '+' '.join(seq)))
                    break
                cur=new
                if no and not ad: break
                j+=1
        # prídavné meno + podstatné bez predložky
        if i+1<len(T) and T[i+1].isalpha():
            a1,n1,o1,k1=rd(w); a2,n2,o2,k2=rd(T[i+1])
            if a1 and not n1 and not o1 and n2 and not a2 and not o2 and not(a1&n2): out.append(('PRIV',w+' '+T[i+1]))
    return out
if __name__=='__main__':
    C=collections.OrderedDict()
    for l in open(sys.argv[1],encoding='utf-8'):
        t=l.rstrip('\n').split('|')[-1] if len(sys.argv)<3 else l.rstrip('\n')
        for k in check(t): C.setdefault(k,[0,t]); C[k][0]+=1
    for (k,f),(n,t) in sorted(C.items(),key=lambda x:(x[0][0],-x[1][0])): print(k,n,f,'<<',t[:110])
