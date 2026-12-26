#!/usr/bin/env python3
"""Snímky obrazovky zo skutočnej hry (na docs/snimky/): python3 testy/snimky.py [priečinok]   (~1 min)
Predvolený priečinok je $NHTMP/snimky, aby sa neprepísali vybrané snímky.  Hra beží v pseudotermináli s predvolenými nastaveniami, obrazovku vykreslí Pillow."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hraj import *
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/TTF/DejaVuSansMono%s.ttf'; V=18
FB={'black':'#000000','red':'#cd3131','green':'#23a55a','brown':'#c19c00','blue':'#3b78ff','magenta':'#bc3fbc','cyan':'#11a8cd','white':'#cccccc','default':'#d4d4d4',
 'brightblack':'#7a7a7a','brightred':'#ff6b6b','brightgreen':'#23d18b','brightbrown':'#f5f543','brightyellow':'#f5f543','brightblue':'#6ea8ff','brightmagenta':'#d670d6','brightcyan':'#29b8db','brightwhite':'#ffffff'}
def farba(c,poz=False):
    if poz and c=='default': return '#1e1e1e'
    return FB.get(c) or '#'+c
def png(scr,subor):
    f=ImageFont.truetype(F%'',V); fb=ImageFont.truetype(F%'-Bold',V); w=round(f.getlength('M')); a,d=f.getmetrics(); h=a+d
    im=Image.new('RGB',(scr.columns*w+24,scr.lines*h+24),'#1e1e1e'); g=ImageDraw.Draw(im)
    for y in range(scr.lines):
        for x in range(scr.columns):
            c=scr.buffer[y][x]; fg,bg=c.fg,c.bg
            if c.bold and fg in FB and 'bright'+fg in FB: fg='bright'+fg
            fg,bg=farba(fg),farba(bg,True)
            if c.reverse: fg,bg=bg,fg
            X,Y=12+x*w,12+y*h
            if bg!='#1e1e1e': g.rectangle((X,Y,X+w-1,Y+h-1),fill=bg)
            if c.data.strip(): g.text((X,Y),c.data,font=fb if c.bold else f,fill=fg)
            if c.underscore: g.line((X,Y+h-2,X+w,Y+h-2),fill=fg)
    im.save(subor,optimize=True)
class Obraz(Hra):
    def __init__(s,rola='Valkyrie',pohl='female',cols=82,rows=30,meno='Zuza',volby='',wiz=False,rasa='human',lua=()):
        H=s.H=tempfile.mkdtemp(prefix='nhsk-',dir=os.environ.get('NHTMP')); atexit.register(shutil.rmtree,H,True)
        nh=B+'/hra/nh'; shutil.copytree(nh,H,dirs_exist_ok=True,ignore=shutil.ignore_patterns('save','*.0','*lock*')); os.makedirs(H+'/save',exist_ok=True)
        for f in lua: shutil.copy(f'{B}/testy/{f}.lua',H)
        rc=H+'/nethackrc'; open(rc,'w').write(f'OPTIONS=language:sk,!splash_screen,!tutorial,name:{meno},suppress_alert:5.0.0,role:{rola},race:{rasa},gender:{pohl},color{","+volby if volby else ""}\n')
        env=dict(os.environ,TERM='xterm-256color',NCURSES_NO_UTF8_ACS='1',LANG='sk_SK.UTF-8',NETHACKOPTIONS='@'+rc)
        s.scr=pyte.Screen(cols,rows); s.st=pyte.ByteStream(s.scr)
        s.p=pexpect.spawn(nh+'/nethack',(['-D'] if wiz else [])+['-d',H],env=env,dimensions=(rows,cols),timeout=5); s.wait(1)
def do_hry(h):
    for _ in range(8):
        t=h.text()
        if 'Úr:' in t and '>>' not in t and 'V Knihe' not in t: break
        h.k('\r',.5)
    return h
def zavinace(t): return sum(l.count('@') for l in t.split('\n')[3:-4])
def uloz(h,m): h.wait(.4); png(h.scr,f'{KAM}/{m}.png'); return h.text()
def uvod():
    h=Obraz(volby='align:neutral'); uloz(h,'uvod')
def ponuky():
    # z viacerých začiatkov ten, kde je okolo najviac vecí
    H=[do_hry(Obraz(volby='align:neutral,!legacy')) for _ in range(5)]
    for h in H: h.k('\r',.6); h.n=len(re.findall(r'│ [a-z]\) ',h.text()))
    h=max(H,key=lambda h:h.n); uloz(h,'ponuka')
def veci():
    h=do_hry(Obraz('Samurai',volby='!legacy')); h.k('i',.6); uloz(h,'inventar'); h.k('\x1b'); h.k('\x1b')
    h.k('/',.6); h.k('?',.6); h.k('kokatrica',.4); h.k('\r',.8); uloz(h,'encyklopedia')
def boj(i):
    import random; random.seed(i); r=['Samurai','Valkyrie','Barbarian'][i%3]; naj=(0,None,''); dva=0
    h=do_hry(Obraz(r,pohl='female',volby='number_pad:0,!legacy,!force_invmenu,!query_menu'+('' if r=='Samurai' else ',align:neutral')))
    end=time.time()+50
    while time.time()<end:
        h.p.send(random.choice('HJKLLHJKyubns')); h.wait(.05); t=h.text(); s=t.split('\n')[1]
        if re.search('zasiah|Zabil|uhryz|minul|zahynul',s) and '>>' not in s:
            h.wait(.4); t=h.text(); z=zavinace(t)
            dva+=z>1; mapa=sum(len(l.strip('│ ')) for l in t.split('\n')[3:-4]); hod=mapa+60*len(re.findall('[.!]',s))+150*('Zabila' in s or 'Zasiahla' in s)
            if z==1 and hod>naj[0]: naj=(hod,copy.deepcopy(h.scr),s)
        if '>>' in t: h.k('\r',.05)
        elif '? ' in s: h.k('\x1b',.05)
        if 'Úr:' not in t: h.k('\x1b',.05)
        if not h.p.isalive(): break
    return naj+(dva,)
if __name__=='__main__':
    import copy; from concurrent.futures import ThreadPoolExecutor
    KAM=sys.argv[1] if len(sys.argv)>1 else os.environ.get('NHTMP','/tmp')+'/snimky'; os.makedirs(KAM,exist_ok=True)
    with ThreadPoolExecutor(6) as e:
        A=[e.submit(boj,i) for i in range(6)]
        R=[a.result() for a in A]
        for f in [e.submit(f) for f in (uvod,ponuky,veci)]: f.result()
    for r in R: print(r[0],r[2].strip('│ '),'| ustálená obrazovka s dvoma @:',r[3])
    for n,r in enumerate(sorted(R,key=lambda r:-r[0])[:3]): png(r[1],f'{KAM}/boj{n or ""}.png')
