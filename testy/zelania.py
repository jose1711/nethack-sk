#!/usr/bin/env python3
"""Želania, genocída a premena zadané po slovensky v skutočnej hre (ladiaci režim).
python3 testy/zelania.py [vsetko]   vzorka (~20 s); "vsetko" = každý predmet a artefakt (~1 min, 8 hier naraz);
náhodné opisy (nápisy na zvitkoch, „krištáľový prútik“) sa vynechávajú, veci ako „pár čižiem“ môžu vyjsť zakaždým iné"""
import sys,os; TU=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[TU,TU+'/sk']
from hraj import *
from concurrent.futures import ProcessPoolExecutor
V=[ # čo hráč napíše -> čo sa musí objaviť v odpovedi hry
('požehnaný zvitok očarovania zbroje','požehnaný zvitok očarovania zbroje'),
('2 pozehnane zvitky ocarovania zbroje','2 požehnané zvitky očarovania zbroje'),
('5 prekliatych zvitkov genocídy','5 prekliatych zvitkov genocídy'),
('dva zvitky genocidy','2 '),
('požehnané nehrdzavejúce +3 sivé dračie brnenie','sivé dračie brnenie'),
('pozehnane +2 cizmy rychlosti','čižiem rýchlosti'),
('pár čižiem rýchlosti','čižiem rýchlosti'),
('kozene rukavice','kožených rukavíc'),
('požehnanú striebornú šabľu','strieborn'),
('strieborné šípy','2 '),
('mŕtvola kokatrice','mŕtvola kokatrice'),
('3 mrtvoly jasterice','3 mŕtvoly jašterice'),
('sochu zlatého golema','socha zlatého golema'),
('vajce kokatrice','vajce'),
('figurka cierneho draka','figúrka čierneho draka'),
('konzerva s mäsom z vznášajúceho sa oka','konzerva'),
('konzerva špenátu','konzerva'),
('7 elixírov svätenej vody','sväten'),
('svätená voda','svätenej vody'),
('nesvatena voda','neposvätenej vody'),
('prútik smrti (0:3)','prútik smrti (0:3)'),
('prekliata kniha kúzla spánku','kniha kúzla spánku'),
('kniha kuziel spanku','kniha kúzla spánku'),
('Temnozub','Temnozub'),
('Excalibur','Excalibur'),
('dlhý meč menom Žaneta','Žaneta'),
('pozehnana carovna fixka','fixka'),
('blessed magic marker','fixka'),
('2 cursed scrolls of genocide','2 prekliate zvitky genocídy'),
('namastený plášť ochrany','plášť'),
('zapálená olejová lampa','lampa'),
('tisic zlatiek','1000'),
('prsteň ovládania teleportácie','prsteň ovládania teleportácie'),
('úplne hrdzavá helma','úplne zhrdzaven'),
('urucký štít','urucký štít'),
('hovadina','Nič, čo by zodpovedalo'),
]
def hra(): 
    h=Hra('role:Val,race:human,gender:female,align:lawful,windowtype:tty,!autopickup,pickup_types:$',cols=150,rows=50); h.k('\r'); h.k('\r'); return h
def zelaj(h,z):
    """odpoveď hry na želanie; vec potom zostane v batohu alebo na zemi"""
    t=h.k('\x17',.2)
    if 'želáš' not in t: h.k('\x1b'); h.k('\x1b'); t=h.k('\x17',.3)
    t=h.k(z+'\r',.3); v=[t.split('\n')[0]]
    for _ in range(6):
        if '--Viac--' in t: t=h.k('\r',.2); v.append(t.split('\n')[0])
        elif 'želáš' in t: h.k('nič\r',.2); break
        else: break
    return ' '.join(v)
def vzorka(zoz):
    """veci sa po dávke identifikujú (^I), aby bolo vidno pravé mená"""
    h=hra(); zle=[]; mam=[]
    for z,o in zoz:
        t=zelaj(h,z); m=re.search(r'(?<![^ ])([a-zA-Z$]) - ',t)
        mam.append((z,o,t,m and m[1]))
    t=h.k('\x09',.5); inv=t
    for _ in range(4):
        t=h.k('>',.2)
        if t in inv: break
        inv+='\n'+t
    h.k('\x1b'); inv=dict(re.findall(r'(?m)(?:^|\s)([a-zA-Z$]) - (.*?)\s*$',inv))
    for z,o,t,p in mam:
        u=t+' / '+inv.get(p,'')
        if o.lower() not in u.lower(): zle.append((z,o,u))
    return zle
def ine(co):
    h=hra(); v=[]
    if co=='premena':
        h.k('#polyself\r',.4); t=h.k('modreho draka\r',.5); v.append(t.split('\n')[0]); ok='drak' in t.lower()
    elif co=='vytvor':
        h.k('\x07',.3); h.k('3 vlkov\r'); h.k('\x07',.3); t=h.k('zlatého golema\r',.4); h.k('\x1b'); v.append(t.split('\n')[0]); ok='nepočul' not in t.lower()
    else:
        zelaj(h,'10 požehnaných zvitkov genocídy' if co=='trieda' else '10 neprekliatych zvitkov genocidy'); t=h.k('r',.3)
        m=re.search(r'\[([^\]]*)\]',t); p=m[1].split(' ')[0][-1] if m else '?'
        t=h.k(p,.4)
        for _ in range(3):
            if 'yhubiť' in t: break
            t=h.k('\r',.3)
        t=h.k({'trieda':'draky','druh':'požieračov mysle'}[co]+'\r',.5); v.append(t.split('\n')[0]); ok='yhuben' in t or 'yhynul' in t or 'yhlad' in t
    return co,ok,v
def typ(u):
    """meno veci bez náhodných vlastností"""
    u=u.split(' / ')[-1] or u
    return re.sub(r'(?i)\b(ne|po)?(prekliat|požehnan)\w+ |[+-]\d+ |\(.*?\)|^\d+ |[.!].*','',u).strip()
def anglicky(zoz):
    """to isté želanie po anglicky musí dať tú istú vec; o = anglicky"""
    h=vzorka([(z,'\0') for z,_ in zoz]); g=vzorka([(o,'\0') for _,o in zoz])
    return [(z,o,a[2]+' <> '+b[2]) for (z,o),a,b in zip(zoz,h,g) if typ(a[2])!=typ(b[2])]
if __name__=='__main__':
    z=V; EN={}
    if sys.argv[1:]==['vsetko']:
        t=open(TU+'/src/dat/lang_sk.po',encoding='utf-8').read(); z=[]
        for c,en,sk in re.findall(r'msgctxt "(object|artifact)"\nmsgid "([^"%]*)"\n(?:msgid_plural .*\n)?msgstr(?:\[0\])? "\{\w\+?\}([^"%|]*)"',t):
            if not en.startswith('scroll labeled') and not re.search(r'\w (wand|potion|ring|amulet|spellbook)$',en): z.append((sk,sk)); EN[sk]=en
    n=8 if len(z)>100 else 4
    with ProcessPoolExecutor(n) as ex:
        a=[ex.submit(vzorka,z[i:i+30]) for i in range(0,len(z),30)] if n==8 else [ex.submit(vzorka,z[i::n]) for i in range(n)]; b=[] if len(z)>100 else [ex.submit(ine,c) for c in('premena','vytvor','trieda','druh')]
        zle=sum((x.result() for x in a),[]); 
        if EN: # opis veci, ktorú postava pozná pravým menom: porovnať s anglickým želaním
            y=[(x[0],EN[x[0]]) for x in zle]; zle=sum(ex.map(anglicky,[y[i:i+15] for i in range(0,len(y),15)]),[])
        for x in zle: print('ZLE',x[0],'| čakané:',x[1],'| hra:',x[2][:200])
        for x in b: print(*x.result())
    print(len(z),'želaní,',len(zle),'zlých')
