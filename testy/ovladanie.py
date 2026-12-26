#!/usr/bin/env python3
"""Ovládanie: ponuka príkazov (Enter), šípky a Enter v ponukách, myš, cestovanie, okná curses.
python3 testy/ovladanie.py [-v]   (-v vypisuje obrazovky)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from hraj import *
V='-v' in sys.argv; zle=[]
class Cur(Hra):
    def __init__(s,opts='',wiz=True,cols=120,rows=36,lua=(),term='xterm-256color'):
        H=s.H=tempfile.mkdtemp(prefix='nhsk-',dir=os.environ.get('NHTMP')); atexit.register(shutil.rmtree,H,True)
        nh=B+'/hra/nh'
        shutil.copytree(nh,H,dirs_exist_ok=True,ignore=shutil.ignore_patterns('save','*.0','*lock*'))
        os.makedirs(H+'/save',exist_ok=True)
        for f in lua: shutil.copy(f'{B}/testy/{f}.lua',H)
        rc=H+'/nethackrc' # predvoľby sú v sysconf, tu len to, čo potrebuje test
        open(rc,'w').write('OPTIONS=language:sk,!splash_screen,!tutorial,!legacy,pettype:none,name:Tester,suppress_alert:5.0.0,role:Valkyrie,race:human,gender:female,align:neutral\n'+(f'OPTIONS={opts}\n' if opts else ''))
        env=dict(os.environ,TERM=term,LANG='sk_SK.UTF-8',NETHACKOPTIONS='@'+rc)
        s.scr=pyte.Screen(cols,rows); s.st=pyte.ByteStream(s.scr)
        s.p=pexpect.spawn(nh+'/nethack',(['-D'] if wiz else [])+['-d',H],env=env,dimensions=(rows,cols),timeout=5)
        s.wait(.6)
    def k(s,x,t=.45): return super().k(x,t)
    def esc(s): return s.k('\x1b',.6)
    def click(s,x,y,b=0):
        s.p.send(f'\x1b[<{b};{x+1};{y+1}M\x1b[<{b};{x+1};{y+1}m'); s.wait(.5); return s.text()
    def kde(s,z):
        "poloha textu na obrazovke; '@' len v mape"
        for _ in range(12): # pri zaťaženom počítači počká na prekreslenie
            for y,l in enumerate(s.scr.display):
                if z in l and (z!='@' or y>8): return l.find(z),y
            s.wait(.25)
def ok(meno,t,*maju,nie=()):
    c=[m for m in maju if not re.search(m,t)]+['!'+m for m in nie if re.search(m,t)]
    print(('ZLE ' if c else 'ok  ')+meno,c or '')
    if c: zle.append(meno)
    if V or c: print('\n'.join(re.sub(r' {20,}',' '*20,l) for l in t.split('\n') if l.strip(' xqlkmj')))
HORE,DOLE,VPRAVO,VLAVO='\x1bOA','\x1bOB','\x1bOC','\x1bOD'
def nova(pokoj=False):
    h=Cur(lua=['ovladanie'])
    if pokoj: # bez príšer: pri nepriateľovi sa cestovanie hneď preruší
        t=open(h.H+'/ovladanie.lua').read(); open(h.H+'/ovladanie.lua','w').write(re.sub(r'(?m)^des.monster.*','',t))
    h.k('#wizloaddes\r',.5); h.k('ovladanie.lua\r',1); return h
def okolie():
    h=Cur(); ok('úvodná rada',h.text(),'Enter otvorí ponuku')
    h=nova()
    ok('ponuka okolia',h.k('\r'),r'Otvoriť dvere \(východ\)',r'gnóm\w* \(západ\)','truhlic','potkan',r'ascu? .*\(juhozápad\)','schodom dole',r'P\) Použiť',r'H\) Hra',nie=['Pohnúť','Modliť'])
    h.esc()
    ok('skupina',h.k('\r')+h.k('P'),'Zjesť niečo +e','Vypiť niečo +q'); ok('ESC sa vráti',h.esc(),'Čo chceš urobiť'); h.esc()
    h.k('\r'); h.k('P'); ok('výber jedla',h.k('a'),'Jedlo|jedla'); h.esc()
def sipky():
    h=nova() # šípka hore = posledná položka (Hra), Enter ju otvorí
    h.k('\r'); ok('šípka hore + Enter',h.k(HORE)+h.k('\r'),'Uložiť hru a skončiť'); h.k(DOLE); ok('šípka dole + Enter',h.k(DOLE)+h.k('\r',.6),'Voľby'); h.esc(); h.esc()
    h.k('D',.5); ok('výber viacerých',h.text(),'položiť'); h.k(DOLE+DOLE+DOLE); ok('medzera označí',h.k(' '),r'<\w>')
def dvere():
    h=nova(); t=h.k('\r'); l=re.search(r'(\w)\) Otvoriť dvere',t)[1]
    ok('otvoriť dvere',h.k(l,.6),'[Dd]vere')
    h.k('\r'); i,y=h.kde('Okolie'); ok('klik na skupinu',h.click(i+1,y),'Hľadať skryté'); ok('hľadať',h.k('a',1),nie=['Neznám','Čo chceš'])
def cesty():
    h=nova(True); h.esc(); c=h.kde('>'); h.k('\r'); i,y=h.kde('schodom dole'); h.click(i+1,y); h.wait(1); ok('cestovanie ku schodom',f'{c} -> {h.kde("@")}',re.escape(f'-> {c}'))
    h=nova(); h.k('\r'); h.k('C'); ok('zoznam miest',h.k('a',.6),'ako cieľ cesty','schod')
def mapa():
    h=nova(True); a=h.kde('@'); h.k('\r'); h.k('C'); h.k('b',.6)
    for _ in range(4):
        if 'Tip' in h.text(): h.k('\r')
    h.k(DOLE+DOLE,.5); h.k('\r',1); b=h.kde('@'); ok('miesto na mape: Enter',f'{a} -> {b}',rf"-> \({a[0]}, {a[1]+2}\)")
    # bez numerickej klávesnice je Enter „bež na juh“, preto tam rada nesmie byť
    h=Cur('number_pad:0'); ok('bez number_pad',h.text()+h.k('#cmdmenu\r'),'Čo chceš urobiť',nie=['Enter otvorí'])
def mys():
    h=nova(); x,y=h.kde('@'); ok('klik na seba',h.click(x,y),'Čo chceš urobiť'); h.esc(); ok('klik pravým',h.click(x-1,y,2),'gnóm')
    h.click(x,y+1); ok('klik vedľa = krok',f'{h.kde("@")}',rf'\({x}, {y+1}\)')
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as e:
        for f in [e.submit(f) for f in (okolie,sipky,dvere,cesty,mapa,mys)]: f.result()
    print('\nZLE: '+', '.join(zle) if zle else '\nvšetko v poriadku'); sys.exit(bool(zle))
