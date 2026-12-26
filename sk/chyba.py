"""python3 chyba.py [-c] súbor.c… - očíslované nepreložené vety zo súborov (poradie zdrojáku); -c len počty.
Číslovanie sa uloží do $NHTMP/chyba.json, `python3 chyba.py -z preklad.txt hlasky_X.txt` z riadkov `číslo=>preklad` spraví hlášky."""
import re,sys,os,json
J=os.environ.get('NHTMP','/tmp')+'/chyba.json'; D='../src/dat/'
def po(fn):
    for b in open(fn,encoding='utf8').read().split('\n\n'):
        def g(k):
            m=re.search(r'^%s ((?:".*"\n?)+)'%k,b,re.M)
            return ''.join(re.findall(r'"(.*)"$',m[0],re.M)) if m else None
        i=g('msgid')
        if i and not b.startswith('#~'): yield g('msgctxt'),i,g('msgstr') or g(r'msgstr\[0\]'),re.findall(r'(\w+\.[ch]):(\d+)',' '.join(re.findall(r'^#: (.*)$',b,re.M)))
if sys.argv[1]=='-z':
    N=json.load(open(J)); out=[]; seen=set()
    for l in open(sys.argv[2],encoding='utf8'):
        m=re.match(r'(\d+)=>(.*)',l.rstrip('\n'))
        if m: out.append(N[m[1]]+'=>'+m[2]); seen.add(m[1])
        elif l.startswith('#'): out.append(l.rstrip('\n'))
    open(sys.argv[3],'a',encoding='utf8').write('\n'.join(out)+'\n'); print(len(seen),'viet'); sys.exit()
sk={(a,b) for a,b,c,_ in po(D+'lang_sk.po') if c}; A=[a for a in sys.argv[1:] if a!='-c']; R=[]; 
for c,i,s,refs in po(D+'lang_it.po'):
    if c in(None,'rolefmt') and (c,i) not in sk:
        r=[(A.index(f),int(n)) for f,n in refs if f in A]
        if r: R.append((min(r),i))
R.sort()
if '-c' in sys.argv:
    for k,f in enumerate(A):
        x=[i for r,i in R if r[0]==k]; print(f,len(x),sum(len(i.split()) for i in x))
else:
    N={}; last=None
    for n,(r,i) in enumerate(R,1):
        if r[0]!=last: print('##',A[r[0]]); last=r[0]
        N[n]=i; print(f'{n} {i}')
    json.dump(N,open(J,'w'),ensure_ascii=False)
