"""python3 testy/pomoc.py [výstup] [položky] - otvorí v skutočnej hre (tty 80x24) každú položku ponuky '?' a prejde všetky strany"""
import sys; sys.path.insert(0,sys.path[0]+'/..'); from hraj import *
from concurrent.futures import ThreadPoolExecutor
EN=re.compile(r"\b(the|you|your|with|when|will|which|this|from|have|are|option|show)\b",re.I)
def polozka(z):
    h=Hra(cols=80,rows=24); t=h.k('n',.3)
    for _ in range(12):
        if re.search(r'^\s*(Úr:|Dlvl)',t,re.M) and '--Viac--' not in t: break
        t=h.k('\r',.3)
    t=h.k('?',.4)
    if z=='ponuka': return z,[t,h.k('>',.3)]
    if '(1 z' in t and not re.search(rf'^\s*{z} - ',t,re.M): t=h.k('>',.3)
    s=[h.k(z,.5)]
    while len(s)<60 and re.search(r'--Viac--|\(\d+ z \d+\)',s[-1]):
        n=h.k(' ',.15)
        if n==s[-1]: break
        s.append(n)
    return z,s
if __name__=='__main__':
    P=sys.argv[2:] or ['ponuka']+list('abcdefghijklmnopq')
    with ThreadPoolExecutor(6) as e: R=list(e.map(polozka,P))
    with open(sys.argv[1] if len(sys.argv)>1 else '/dev/stdout','w') as f:
        for z,s in R:
            for i,t in enumerate(s): f.write(f'##### {z} {i+1}/{len(s)}\n{t}\n')
    for z,s in R:
        en=[l for t in s for l in t.split('\n') if len(EN.findall(l))>1]
        print(z,'strán:',len(s),'| prvý riadok:',next((l.strip() for l in s[0].split('\n') if l.strip()),'')[:60],'| anglických riadkov:',len(en),en[:2])
