#!/usr/bin/env python3
"""To isté vlastné meno napísané dvojako: líši sa len dĺžňom, mäkčeňom alebo zdvojenou hláskou
(Cháron/Chárón, Valhala/Valhalla). Skloňovanie nevadí, porovnáva sa kmeň. Bežné slová vyradí hunspell."""
import sys,re,os,glob,collections,unicodedata,subprocess
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bez=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
kost=lambda s:re.sub(r'(.)\1',r'\1',bez(s).lower())
kmen=lambda w:re.sub(r'(ov[aeouý]?|ovi|ovo|ovho|ovej|ovým|ovu|ovia|och|om|ou|mi|[aeiouyáéíóúý]+)$','',w)
W=collections.defaultdict(collections.Counter)
for f in sorted(glob.glob(R+'/sk/*.txt')+glob.glob(R+'/sk/subory/*')+glob.glob(R+'/sk/questy/*.txt')):
    n=os.path.basename(f)
    if n in('jednotne.txt','slovnik.txt','podstatne_mena.txt','history'): continue
    for l in open(f,encoding='utf-8'):
        if l[0] in '#=' : continue
        if '=>' in l: l=l.split('=>',1)[1]
        elif '=' in l and f.endswith('.txt') and '/questy/' not in f and 'encyk' not in f: l=l.split('=',1)[1]
        if l[0]=='[' and 'encyk' in f: continue   # citované dielo a autor
        for w in re.findall(r'(?<![\w{])[A-ZÁ-Ž][a-zà-ž]{3,}',l): W[w][n]+=1
zname=set(W)-set(subprocess.run(['hunspell','-d','sk_SK','-i','UTF-8','-l'],input='\n'.join(w.lower() for w in W),capture_output=True,text=True).stdout.title().split())
G=collections.defaultdict(lambda:collections.defaultdict(list))
for w in W:
    if w in zname: continue
    k=kmen(w)
    if len(k)>=3: G[kost(k)][k.lower()].append(w)
z=0
for k,v in sorted(G.items()):
    if len(v)>1: z+=1; print(' | '.join(', '.join(f'{w} ({", ".join(W[w])})' for w in x) for x in v.values()))
print(len(W)-len(zname),'mien, dvojako',z)
