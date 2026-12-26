import subprocess,tvary
d=tvary.load('podstatne_mena.txt'); al={}
for n in d.values():
    if n.adj: continue
    for f in (n.S or [])+n.P: al.setdefault(f,n.lemma)
r=subprocess.run(['hunspell','-d','sk_SK','-l'],input='\n'.join(al),capture_output=True,text=True).stdout.split()
bad={}
for w in r: bad.setdefault(al.get(w,'?'),[]).append(w)
print(len(d),'mien,',len(al),'tvarov, neznámych',len(r))
for k,v in bad.items():print(k,':',' '.join(v))
