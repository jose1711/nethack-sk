"""python3 testy/review.py - overí opravy z code review v skutočnej hre (sk, it, angličtina)"""
import sys; sys.path.insert(0,sys.path[0]+'/..'); from hraj import *
from concurrent.futures import ThreadPoolExecutor
def G(lang='sk',wiz=True,**kw):
    h=Hra('role:Valkyrie,race:human,gender:female,align:neutral,!tips,disclose:-i -a -v -g -c -o',wiz=wiz,cols=130,rows=45,lang=lang,**kw); h.k('\r',.3); return h
def zelaj(h,co):
    h.k('\x17'); t=h.k(co+'\r'); m=re.findall(r'(?:^|\s)([a-zA-Z]) - ',t.split('\n')[0]); h.k('\r'); return m[-1] if m else '?'
def pick(t,*w): return [l.strip() for l in t.split('\n') if any(x in l for x in w)]
def klaves():
    h=G(); t=h.k('&'); t=h.k('\r') if '--Viac--' in t else t; t=h.k('m',.4); return '1 & m',pick(t,'predpona'),h.p.isalive()
def genoc():
    r=[]
    for w in(False,True):
        h=G(wiz=w); t=h.k('#?\r',.5)
        for _ in range(25):
            if (p:=pick(t,'genocided')): r.append(p); break
            o=t; t=h.k('>',.15)
            if o==t: break
    return '3 #genocided bežne/wizard',r
def topanky():
    r=[]
    for lang in('sk','it',''):
        h=G(lang or '""'); p=zelaj(h,'levitation boots'); h.k('#name\r'); t=h.k('o'); t=h.k(p); h.k('malá\r'); t=h.k('i',.4); a=pick(t,'malá'); t=h.k(p,.4); r.append((lang,a,pick(t,'malá','type','tipo','menovať','ame ')))
    return '2+5 pomenované topánky',r
def sipy():
    r=[]
    for lang in('sk','it',''):
        h=G(lang or '""'); p=zelaj(h,'7 arrows'); h.k('i',.3); t=h.k(p,.4); r.append((lang,pick(t,'ame ','menovať')))
    return '5 kôpka šípov',r
def duch():
    r=[]
    for lang in('sk','""'):
        h=G(lang,lua=['duch']); h.k('#wizloadlua\r'); r.append(pick(h.k('duch.lua\r',.6),'ghost:','newt:','zombie:'))
    return '4 duch',r
def zelanie():
    r=[]
    for lang in('sk','it','""'):
        h=G(lang); h.k('\x17'); r.append(pick(h.k('help\r',.5),'nrecogn','neznámy'))
        [h.k('\r') for _ in range(3)]
        for _ in range(3):
            t=h.k('qqzzx\r',.3)
            while '--Viac--' in t or '--More--' in t: t=h.k('\r')
            r[-1]+=pick(h.k('help\r',.4),'nrecogn','neznámy'); [h.k('\r') for _ in range(2)]
    return '5 želanie',r
def zabite():
    h=G(); h.k('#levelchange\r'); h.k('14\r',.3)
    for _ in range(6): h.k('\r')
    for _ in range(3):
        h.k('\x07'); h.k('9 newts\r',.3); h.k('\r')
        for i in range(48):
            t=h.k('F'+'hjklyubn'[i%8],.03)
            while '--Viac--' in t: t=h.k('\r',.05)
    t=h.k('#vanquished\r',.4); t2=h.k('a',.4) if 'mlok' not in t else ''
    return '6 zabité príšery',pick(t+'\n'+t2,'mlok')
def horia():
    h=G(); p=zelaj(h,'19 uncursed scrolls of light'); h.k('d'+p); h.k('\x17'); h.k('fire trap\r',.3); r=[]
    for c in 'hllhjkkjhl':
        t=h.k(c)
        for _ in range(6):
            r+=re.findall(r'Hor\S+ \d+ [^.]*\.',t)
            if '[yn' in t: t=h.k('n' if 'mrieť' in t else 'y')
            elif '--Viac--' in t: t=h.k('\r')
            else: break
    return '6 horiace zvitky',list(dict.fromkeys(r))
def unik():
    r=[]
    for lang in('sk','""'):
        h=G(lang)
        for w in('5 diamonds','1 ruby','3 emeralds'): zelaj(h,w)
        for c in('\x06','\r','_','\r','<','.'): h.k(c)
        t=h.k('<',.4)
        for _ in range(12):
            r+=pick(t,'worth'); t=h.k('y' if '[yn' in t else '\r',.2)
    return '6 únik s drahokamami',list(dict.fromkeys(r))
R=[klaves,genoc,topanky,sipy,duch,zelanie,zabite,horia,unik]
with ThreadPoolExecutor(9) as ex:
    for f in [ex.submit(x) for x in R]:
        n,*v=f.result(); print('##',n); [print('  ',y) for x in v for y in (x if isinstance(x,list) else [x])]
