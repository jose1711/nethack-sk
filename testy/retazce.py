"""python3 retazce.py [súbor.c…] - vety v C, ktoré nemá ani jeden katalóg (nepriame formáty, skladané texty)"""
import re,sys,glob,os; os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); sys.path.insert(0,'.')
import dump
K={e['msgid'] for e in dump.ent('src/dat/lang_sk.po')}|{e.get('msgid_plural','') for e in dump.ent('src/dat/lang_sk.po')}
PRE=['','You ','Your ','You feel ','You see ','You hear ',"You can't ",'You cannot ','There ','The ','You have ','You are ','You sense ','You barely hear ','You dream that you hear ','It ',' ']
F=sys.argv[1:] or [os.path.basename(f) for f in sorted(glob.glob('src/src/*.c'))]
SKIP='nhlua sp_lev alloc cfgfiles mdlib sfstruct sfbase version report nhlobj drawing glyphs date hacklib i18n i18n_mon i18n_obj symbols utf8map strutil dlb mail nhlsel rnd'.split()
for f in F:
    if f[:-2] in SKIP and not sys.argv[1:]: continue
    s=open('src/src/'+f).read(); s=re.sub(r'/\*.*?\*/',lambda m:re.sub(r'[^\n]',' ',m[0]),s,flags=re.S)
    s=re.sub(r'(?m)^#if 0.*?^#(?:else|endif)',lambda m:re.sub(r'[^\n]',' ',m[0]),s,flags=re.S)
    s=re.sub(r'\bi18n_names\(\)',' ',s)
    for m in re.finditer(r'((?:"(?:[^"\\\n]|\\.)*"\s*)+)',s):
        t=''.join(re.findall(r'"((?:[^"\\\n]|\\.)*)"',m[1]))
        pre=s[max(0,m.start()-70):m.start()]
        if any(x+t in K for x in PRE) or any(x+t+'\\"' in K for x in ('\\"',)) or '%s'+t in K or '%s '+t in K or len(re.findall(r"[A-Za-z']{2,}",t))<2 and not re.search(r'%s [a-z]{3,}[.!]',t): continue
        if re.search(r'(impossible|panic|debugpline\d?|config_error_add|nhl_error|livelog_printf|raw_printf?|paniclog|program_state|Sf[io]_\w+|complain\w*|trace\w*|staticfn|record_\w+|custompline|luaL_\w+|error|config_erradd|losehp|killer\.name|formatkiller|dump_\w+)\s*\([^;]*$',pre) or 'killer' in pre[-40:]: continue
        print(f'{f}:{s.count(chr(10),0,m.start())+1}|{t[:150]}')
