"""Spustí hru v pseudotermináli a vracia obrazovku (na testy)."""
import pexpect,pyte,time,os,shutil,tempfile,atexit,re
B=os.path.dirname(os.path.abspath(__file__)); H=B+'/hra/nh'
class Hra:
    def __init__(s,opts='',wiz=True,cols=160,rows=50,name='Tester',lua=(),lang='sk',nh=os.environ.get('NHINST',B+'/hra/nh')):
        # vlastná kópia hracieho adresára, aby testy mohli bežať naraz
        H=s.H=tempfile.mkdtemp(prefix='nhsk-',dir=os.environ.get('NHTMP'))
        atexit.register(shutil.rmtree,H,True)
        shutil.copytree(nh,H,dirs_exist_ok=True,ignore=shutil.ignore_patterns('save','*.0','*lock*'))
        os.makedirs(H+'/save',exist_ok=True)
        sc=open(H+'/sysconf').read(); open(H+'/sysconf','w').write(re.sub(r'(?m)^WIZARDS=.*','WIZARDS=*',sc))
        for f in lua: shutil.copy(f'{B}/testy/{f}.lua',H)
        rc=H+'/nethackrc' # sysconf číta hra z pevnej cesty, preto sa slovenské predvoľby rušia tu
        open(rc,'w').write(f'OPTIONS=language:{lang},windowtype:tty,!splash_screen,!tutorial,!legacy,!autopickup,pettype:cat,name:{name},symset:DECgraphics,!cmdassist,suppress_alert:5.0.0,number_pad:0,!force_invmenu,!query_menu,!mouse_support,!hilite_pet,{opts}\n')
        env=dict(os.environ,TERM='xterm-256color',LANG='sk_SK.UTF-8',NETHACKOPTIONS='@'+rc)
        s.scr=pyte.Screen(cols,rows); s.st=pyte.ByteStream(s.scr)
        s.p=pexpect.spawn(nh+'/nethack',(['-D'] if wiz else [])+['-d',H],env=env,dimensions=(rows,cols),timeout=5)
        s.wait()
    def wait(s,t=.25):
        end=time.time()+t
        while time.time()<end:
            try: s.st.feed(s.p.read_nonblocking(65536,timeout=.08)); end=time.time()+.12
            except pexpect.TIMEOUT: pass
            except pexpect.EOF: break
    def k(s,x,t=.25): s.p.send(x); s.wait(t); return s.text()
    def text(s): return '\n'.join(l.rstrip() for l in s.scr.display).strip('\n')
