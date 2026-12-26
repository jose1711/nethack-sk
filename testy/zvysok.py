"""python3 zvysok.py súbor.c… | -s  - hlášky katalógu bez prekladu podľa súboru (-s len počty a percentá)"""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'.')
import dump,collections
it=dump.ent('src/dat/lang_it.po'); sk={(e['ctx'],e['msgid']) for e in dump.ent('src/dat/lang_sk.po') if any(v for k,v in e.items() if k.startswith('msgstr'))}
v=[e for e in it if e['msgid']]; m=[e for e in v if e['ctx'] is None]
h=lambda L:sum((e['ctx'],e['msgid']) in sk for e in L)
print(f'hlášky {h(m)}/{len(m)} = {100*h(m)/len(m):.1f} %, celý katalóg {h(v)}/{len(v)} = {100*h(v)/len(v):.1f} %')
z=[e for e in v if (e['ctx'],e['msgid']) not in sk]
c=collections.Counter((e['ctx'] or '-',(e['src'] or '?').split()[0].split(':')[0]) for e in z)
print('; '.join(f'{a}|{b} {n}' for (a,b),n in c.most_common(45)))
for e in z:
    if any(('/'+a+':') in (e['src'] or '') or e['ctx']==a for a in sys.argv[1:]): print(e['ctx'],'|',e['msgid'][:150])
