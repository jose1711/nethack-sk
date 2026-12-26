"""Texty questov: questy/<povolanie>.txt, položky `#číslo` v poradí reťazcov z dat/quest.lua.
python3 questy.py Arc  vypíše očíslovaný originál"""
import re,sys,os
D=os.path.dirname(os.path.abspath(__file__))
def original():
    s=open(D+'/../src/dat/quest.lua',encoding='utf-8').read(); s=s[s.index('questtext = {'):]
    p=re.split(r'\n   (common|[A-Z][a-z]{2}) = \{\n',s); out={}
    for n,b in zip(p[1::2],p[2::2]):
        L=[]; kl=''
        for m in re.finditer(r'^      (\w+) = \{|--[^\n]*|(synopsis|text) = |output = "\w+"|\[\[\n?(.*?)\]\]|"((?:[^"\\]|\\.)*)"',b,re.S|re.M):
            if m[1]: kl=m[1]
            elif m[3] is not None: L.append((kl,m[3]))
            elif m[4] is not None: L.append((kl,re.sub(r'\\(.)',lambda x:'\n' if x[1]=='n' else x[1],m[4])))
        out[n]=L
    return out
def preklad(n):
    f=f'{D}/questy/{n}.txt'
    if not os.path.exists(f): return {}
    p=re.split(r'(?m)^#(\d+)\n',open(f,encoding='utf-8').read())
    return {int(a):b[:-1] for a,b in zip(p[1::2],p[2::2])}
if __name__=='__main__':
    k0=''
    for i,(k,t) in enumerate(original()[sys.argv[1]],1):
        print(f'#{i}'+(f' ={k}' if k!=k0 else '')); k0=k; print(t)
