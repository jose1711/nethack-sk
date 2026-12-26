import re,sys
# dump.py po ctx|file:NAME  -> kompaktný výpis msgid (+argumenty) = it
def ent(p):
    out=[]
    for b in open(p,encoding='utf-8').read().split('\n\n'):
        d={'ctx':None,'c':[],'src':''};k=None
        for l in b.split('\n'):
            if l.startswith('#. '): d['c'].append(l[3:])
            elif l.startswith('#: '): d['src']+=l[3:]
            elif l.startswith('#'): pass
            else:
                m=re.match(r'(msgctxt|msgid_plural|msgid|msgstr(?:\[\d\])?) "(.*)"$',l)
                if m: k={'msgctxt':'ctx'}.get(m[1],m[1]); d[k]=m[2]
                elif l.startswith('"') and k: d[k]+=l[1:-1]
        if 'msgid' in d: out.append(d)
    return out
if __name__=='__main__':
    for d in ent('dat/lang_it.po'):
        w=sys.argv[1]
        if (d['ctx']==w) or (w.startswith('file:') and d['ctx'] is None and d['src'].startswith('src/'+w[5:]+':')):
            c='; '.join(x for x in d['c'] if '%' in x)
            it=d.get('msgstr') or '/'.join(v for k,v in d.items() if k.startswith('msgstr['))
            print(d['msgid']+(' ||'+d['msgid_plural'] if 'msgid_plural' in d and len(sys.argv)>3 else ''),*( [ '  <'+c+'>'] if c and len(sys.argv)>2 else []),*(['  = '+it] if 'it' in sys.argv else []))
