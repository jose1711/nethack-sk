"""python3 testy/uvod.py [klávesy...] - nová hra bez volieb, vypíše každú obrazovku úvodu"""
import sys,tempfile; sys.path.insert(0,sys.path[0]+'/..'); from hraj import *
def start(opts='',cols=100,rows=40):
    h=Hra.__new__(Hra); H=h.H=tempfile.mkdtemp(prefix='nhsk-',dir=os.environ.get('NHTMP')); atexit.register(shutil.rmtree,H,True)
    shutil.copytree(B+'/hra/nh',H,dirs_exist_ok=True); rc=H+'/rc'; open(rc,'w').write('OPTIONS=language:sk'+opts+'\n')
    env=dict(os.environ,TERM='xterm-256color',LANG='sk_SK.UTF-8',NETHACKOPTIONS='@'+rc)
    h.scr=pyte.Screen(cols,rows); h.st=pyte.ByteStream(h.scr)
    h.p=pexpect.spawn(B+'/hra/nh/nethack',['-d',H],env=env,dimensions=(rows,cols),timeout=5); h.wait(.5); return h
if __name__=='__main__':
    h=start(); show=lambda k:print(f'##### {k!r}\n'+'\n'.join(l for l in h.text().split('\n') if l.strip()))
    show('štart')
    for k in sys.argv[1:]:
        k=k.encode().decode('unicode_escape'); h.k(k,.3); show(k)
