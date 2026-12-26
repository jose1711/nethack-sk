"""python3 testy/boj.py <rola> <pohlavie> <semienko> - krátky skutočný boj, vypíše hlášky"""
import sys,random; sys.path.insert(0,sys.path[0]+'/..'); from hraj import *
rola,poh,sem=sys.argv[1:]; random.seed(int(sem)); seen={}
def grab(t):
    s=' '.join(l.strip(' x') for l in t.split('\n')[:3] if any(c in l for c in '.!?'))
    for m in re.split(r'(?<=[.!?])  ',s):
        m=re.sub(r'\s*--Viac--.*|\s*>>.*','',m).strip()
        if len(m)>6 and m[0].isalpha(): seen[m]=seen.get(m,0)+1
al={"Samurai":"lawful","Priest":"neutral"}.get(rola,"neutral"); h=Hra(f'role:{rola},race:human,align:{al},gender:{poh}',cols=150,rows=40); grab(h.text()); h.k('\r',.1)
end=time.time()+18
mons=['jackal','giant rat','hill orc','kitten','goblin','homunculus','giant beetle','leprechaun','human zombie','soldier ant','water moccasin','nymph','cockatrice','gelatinous cube','green slime','fire ant','vampire','owlbear','dog']; random.shuffle(mons)
for m in mons:
    if time.time()>end: break
    h.k('\x07',.05); grab(h.k(m+'\r',.08))
    for i in range(12):
        t=h.k(('F' if i%2 else '')+random.choice('hjklyubn'),.06); grab(t)
        for _ in range(5):
            if '--Viac--' in t or '>>' in t: t=h.k('\r',.06); grab(t)
            elif '[yn' in t: t=h.k('y' if 'zaúto' in t else 'n',.06); grab(t)
            else: break
print('\n'.join(seen))
