"""python3 testy/skladane.py súbor… (bez .c) - texty zo zdrojáku, ktoré nie sú v žiadnom katalógu: vety skladané z kúskov, čo ostanú po anglicky"""
import re,sys,os
B=os.path.dirname(os.path.abspath(__file__))+'/../src/'; ids=set()
for fn in('lang_it.po','lang_sk.po'):
    for b in open(B+'dat/'+fn).read().split('\n\n'):
        for m in re.finditer(r'^msgid(?:_plural)? ((?:".*"\n?)+)',b,re.M): ids.add(''.join(re.findall(r'"(.*)"$',m[1],re.M)))
allt='\n'.join(ids)
for f in sys.argv[1:]:
    s=open(B+f'src/{f}.c').read(); s=re.sub(r'/\*.*?\*/',lambda m:'\n'*m[0].count('\n'),s,flags=re.S); s=re.sub(r'"\s*\n\s*"','',s)
    for l in s.split('\n'):
        if re.search(r'impossible|debugpline|livelog|panic|Sprintf\(k|losehp|multi_reason|raw_print',l): continue
        for x in re.findall(r'"((?:[^"\\]|\\.)*)"',l):
            if re.search('[A-Za-z]{2}.*[ %]|[ %].*[A-Za-z]{3}',x) and x not in allt: print(f,x[:90],'|',l.strip()[:70])
