"""python3 testy/zhoda.py výstup_vety… - skontroluje rod podmetu a rod hrdinu v príčastiach a zvyšky angličtiny/značiek"""
import sys,re
R={'m':'Šakal|Mravčí vojak|Obrovský chrobák|Horský ork|Sovomedveď|Mlok|Goblin|Malý pes|Trpaslík|Homunkulus|Stokový potkan|Lišajník|Dlhý meč|Plášť ochrany|Elixír liečenia|Malý štít|Zvitok svetla|Prútik spánku|Prsteň hladu|Univerzálny kľúč|Luk|Izchak|Odin|Loki|Týr|Ohnivý lúč|Uspávací lúč',
'f':'Ľudská zombie|Vodná nymfa|Želatínová kocka|Zabijácka včela|Medúza|Elfská dýka|Dýka|Mŕtvola|Konzerva špenátu|Truhlica|Prilba|Čarovná strela|Ohnivá guľa','n':'Mačiatko|Žlté svetlo|Jablko|Kožené brnenie|Vajce|Rúcho'}
rod={n:r for r,s in R.items() for n in s.split('|')}; K={'m':r'(?<![aoi])l','f':'la','n':'lo'}
P=r'\b([a-zá-ž]*[^\W\d_](?:%s))\b'; N=re.compile('^('+'|'.join(sorted(rod,key=len,reverse=True))+r')\b(.*)')
NIE={'žiaľ','bol','mal'}; n=0; zle={}
for f in sys.argv[1:]:
    for l in open(f):
        g,k,h,t=l.rstrip('\n').split('|',3); n+=1; e=[]
        if (m:=N.match(t)) and not re.search(r'\bsi\b(?! (zo|vzal|dal|všim|zobral|zdriem|vzdych|prišiel|pripev|zrej))|\bs[ia] ťa|teba',m[2]):
            v=re.search(r'\b(?:sa |ťa |ti |si |zrazu |na chvíľu |znova |už |zrejme |od teba |nečakane )*([a-zá-ž]{3,}?(?:la|lo|li|l))\b',m[2][:45])
            if v and v[1] not in NIE:
                w=v[1]; c='f' if w.endswith('la') else 'n' if w.endswith('lo') else 'pl' if w.endswith('li') else 'm'
                if c!=rod[m[1]]: e.append(f'podmet:{w}')
        for v in re.finditer(r'\b([A-ZÁ-Ža-zá-ž]{2,}l)(a?) si\b(?! ťa)',t):
            if (v[2]=='a')!=(h=='ž') and not N.match(t): e.append(f'hrdina:{v[0]}')
        if re.search(r'%\{|\{\d|%\d?\$|\bnil\b|§',t): e.append('značka')
        if e: zle.setdefault(k,(t,e,g))
print(n,'viet, podozrivých vzorov',len(zle)); [print(f'{g} | {k} | {t} | {",".join(e)}') for k,(t,e,g) in zle.items()]
