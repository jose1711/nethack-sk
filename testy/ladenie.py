"""python3 testy/ladenie.py volby|prikazy [voľba…] - vypíše ponuky volieb (m O a podponuky) a obrazovky ladiacich príkazov na prečítanie"""
import sys,os; A=sys.argv[1:]; sys.argv=sys.argv[:1]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ovladanie.py')).read().split('def okolie')[0])
def show(n,t): print('#####',n); print('\n'.join(re.sub(r' {12,}',' '*12,l)[:150] for l in t.split('\n') if l.strip(' xqlkmj')),flush=True)
h=Cur(cols=140,rows=60); h.esc()
def zavri():
    for _ in range(4): h.k('\x1b',.15)
def volba(n):
    t=h.k('mO',.8)
    for _ in range(6):
        m=re.search(r'([A-Za-z])\) '+re.escape(n)+r' +\[',t)
        if m: show(n,h.k(m[1]+'\r',.6)); return True
        t=h.k('>',.3)
    print('NENAJDENÉ',n)
for n in ['align_message','autounlock','disclose','menu_headings','menu_objsyms','menustyle','msg_window','number_pad','paranoid_confirmation','perminv_mode','petattr','whatis_coord','windowborders','sortdiscoveries','sortvanquished','autopickup exceptions','menu colors','message types','whatis_filter','pickup_burden','runmode','sortloot','versinfo','status highlight rules','status condition fields'] if A[:1]!=['prikazy'] else []:
    if A[1:] and n not in A[1:]: continue
    if volba(n):
        if n=='disclose': show(n+' 2',h.k('a\r',.5))
        if n in('autopickup exceptions','menu colors','message types'):
            v={'autopickup exceptions':'<*foo','menu colors':'kliatby','message types':'You hear'}[n]
            show(n+' a',h.k('a',.5)); h.k(v,.3); show(n+' a 2',h.k('\r',.5)); h.k('a',.3); show(n+' a 3',h.k('\r',.5))
            for p in 'lr': zavri(); volba(n); show(n+' '+p,h.k(p,.5))
    zavri()
if A[:1]==['volby']: sys.exit()
show('O',h.k('O',.8)); zavri()
for c,d in (('timeout',''),('wizintrinsic','bcf\r'),('timeout',''),('wizmondiff',''),('wizshownhuuid',''),('lightsources',''),('wizborn',''),('wizwhere',''),('vision',''),('wizthrowranges',''),('wizcustom',''),('stats',''),('wmode',''),('wizsmell','\x1b,')):
    t=h.k('#'+c+'\r',.8); show(c,t)
    if d: show(c+' 2',h.k(d,.8))
    zavri()
show('terrain f',h.k('#terrain\r',.6)+h.k('f\r',.6)); zavri()
volba('bind keys'); show('bind 2',h.k('b',.4)); show('bind 3',h.k('q',.4)); zavri()
show('^I',h.k('\x09',.5)); zavri()
show('^V ?',h.k('\x16',.5)+h.k('?\r',.6))
