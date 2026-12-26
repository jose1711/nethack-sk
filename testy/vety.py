"""python3 testy/vety.py výstup [semienko] [skupina…] - do každej preloženej hlášky dosadí skutočné mená príšer, vecí,
miest a súm a vykreslí ju enginom hry (striedavo hrdina/hrdinka); výstup: skupina|anglický vzor|rod hrdinu|slovenská veta"""
import sys,glob,random,json; sys.path[:0]=[sys.path[0]+'/..']; from hraj import *; from dump import ent
from concurrent.futures import ThreadPoolExecutor
out=sys.argv[1]; random.seed(int((sys.argv[2:]+['1'])[0])); chce=sys.argv[3:]
W={}
for f in sorted(glob.glob(B+'/sk/hlasky_*.txt')):
    n=f.split('hlasky_')[1][:-4]
    if n in('pomoc','uvod','volby') and n not in chce or chce and n not in chce: continue
    for l in open(f):
        if '=>' in l and l[0]!='#': W[l.split('=>')[0]]=n
E={d['msgid']:d for d in ent(B+'/src/dat/lang_it.po') if d['ctx'] is None}
MON=['jackal','kitten','soldier ant','human zombie','giant beetle','hill orc','water nymph','owlbear','newt','gelatinous cube','goblin','little dog','killer bee','dwarf','homunculus','sewer rat','lichen','yellow light','Medusa']
SG=['long sword','cloak of protection','dagger','potion of healing','small shield','corpse','scroll of light','apple','leather armor','egg','wand of sleep','ring of hunger','tin of spinach','skeleton key','chest','elven dagger','bow','robe','helmet']
PL=['3 daggers','2 blessed potions of water','4 arrows','2 scrolls of fire','3 apples','2 eggs']
q=lambda s:json.dumps(s,ensure_ascii=False)
def T(c,w,n=1): return f'nh.i18n_term({q(c)},{q(w)},{n})'
def val(a,k,pl,n):
    a=a.strip()
    m=re.match(r'(?:upstart\()?s_suffix\((.*)',a)
    if m or 'possessive' in a: return '('+val(m[1] if m else 'mon_nam(',k,pl,n)+')..\"\'s\"'
    if re.match(r"Shknam|shkname|shk\b",a): return "M('shopkeeper','Monnam',{shk='Izchak'})"
    if re.search(r'gname|Gname|Moloch|god',a): return q(random.choice(['Odin','Loki','Týr']))
    if a.startswith('Hello('): return q('Zdravím,')
    if 'plname' in a: return q('Jozef')
    if re.match(r'(noit_|x_)?mh(is|im|e)\b',a): return q('jeho')
    if re.search(r'monnam|Monnam|mon_nam|Monst_name|monst|mname|magr_name|^monnm|lmonbuf|victim',a):
        f='Monnam' if re.match(r'(upstart|noit_|Some_)?\(?(noit_)?M|Mon|Some',a) else 'a_monnam' if 'a_monnam' in a else 'mon_nam'
        return f'M({q(random.choice(MON))},{q(f)})'
    if 'species' in a: return T('monster',random.choice(MON[:-1]),2 if pl else 1)
    m=re.search(r'body_part\((\w+)\)',a)
    if m or re.match(r'hands|eyes|fingers|hand$',a):
        w=(m[1].lower() if m else {'eyes':'eye','fingers':'finger'}.get(re.match('[a-z]+',a)[0],'hand')).replace('hair','hair').replace('light_headed','light headed')
        return T('body',w,2 if 'plural' in a or not m and a!='hand' else 1)
    if 'mbodypart' in a: return T('body','foot',2 if 'plural' in a else 1)
    if 'hliquid' in a: return T('liquid',re.search(r'"(\w+)"',a)[1] if '"' in a else 'water')
    if 'color' in a: return T('color',random.choice(['golden','black','light blue','red']))
    if 'currency' in a: return T('currency','zorkmid',n)
    if 'coinword' in a: return T('currency','gold piece',n)
    if 'ceiling' in a: return T('terrain','ceiling')
    if re.search(r'surface|^surf|terrain',a): return T('terrain','floor')
    if re.search(r'trap|pitname',a) and 'pitname' not in a: return T('trap',random.choice(['bear trap','pit','web','land mine','dart trap']))
    if 'pitname' in a: return T('trap','pit')
    if 'flash' in a or a.startswith('The(str)'): return T('zap',random.choice(['bolt of fire','magic missile','sleep ray','fireball']))
    if 'shtypename' in a: return T('shop',random.choice(['general store','jewelers','delicatessen']))
    if 'foodword' in a: return T('food',random.choice(['food','meat','paper']))
    if 'waterbody' in a: return T('terrain','moat')
    if 'occupation' in a: return T('occupation',re.search(r'"occupation", "([^"]+)"',a)[1] if '"occupation", "' in a else 'digging')
    if 'garment' in a: return T('garment',random.choice(['cloak','helmet','shirt']))
    if 'fruit' in a: return q('slime mold')
    return f'O({q(random.choice(PL if pl else SG))},{q("doname" if "doname" in a.lower() or "an(" in a.lower() else "xname")})'
L=[];sex=0
for k,g in W.items():
    conv=re.findall(r'%([-+#0 ]*\d*l*[a-zA-Z])',k.replace('%%','')); 
    if len(conv)>3 or any(c[-1] in 'cx' for c in conv): continue
    cs=[c for c in E.get(k,{'c':[]})['c'] if '%1$' in c]; an=re.split(r', (?=%\d\$)',cs[0]) if cs else []
    an=[re.sub(r'^%\d\$\w+ = ','',x) for x in an]; an+=['mon_nam(' if g=='boj' else 'xname(']*(len(conv)-len(an))
    pl=bool(re.search(r'There are %s|%s (suddenly vibrate |are|have|turn|glow|vibrate|feel|look|gleam|hit|miss|explode|smoulder|rust|rot|corrode|crack|get|begin|tingle|dilute|fade|slip)\b',k)); n=random.choice([1,3,27,240])
    args=[val(a,k,pl,n) if c[-1]=='s' else str(n) for a,c in zip(an,conv)]
    sex^=1; key=k.replace('\\"','"').replace('\\n','\n')
    L.append((g,k+'|'+'mž'[sex],f'R({len(L)},{sex},{q(key)}'+''.join(','+a for a in args)+')'))
PRE='''local t={}
local function M(n,k,o) o=o or {}; o.only=k; local r=nh.monnames(n,o); return type(r)=="table" and r[k] or r end
local function O(n,k) local o=obj.new(n); return k=="doname" and o:doname(true) or o:xname(true) end
local function R(i,s,f,...) nh.i18n_female(s==1); local ok,x=pcall(nh.i18n_format,f,...); local y="@"..i.."@"..tostring(x):gsub("\\n"," ").."@"; while #y>60 do local p=y:sub(1,60):match("^.*() ") or 60; t[#t+1]=y:sub(1,p-1).."¬"; y=y:sub(p+1) end; t[#t+1]=y.."¬" end
'''
PRE=PRE.replace('local function R(i,s,f,...)','local function R(i,s,f,...)')
def davka(j):
    # argumenty sa počítajú lenivo, aby chyba jedného neukončila skript
    part=L[j:j+40]; fn=f'v{j}_{os.getpid()}'; p=f'{B}/testy/{fn}.lua'
    open(p,'w').write(PRE+'\n'.join('do local ok,e=pcall(function() '+x[2]+' end); if not ok then t[#t+1]="@'+str(j+i)+'@CHYBA "..tostring(e):sub(1,150).."@" end end' for i,x in enumerate(part))+'\nt[#t+1]="@999999@.@¬"; t[#t+1]="- ¬"\nnh.text(table.concat(t,"\\n"))\n')
    try:
        h=Hra('role:Valkyrie,race:human,gender:female,align:neutral',cols=250,rows=90,lua=[fn]); h.k('\r',.2); h.k('#wizloadlua\r',.2); t=h.k(fn+'.lua\r',1.2); txt=''
        for _ in range(12):
            o=t; txt+='\n'.join(t.split('\n')); 
            if '(koniec)' in t or '(end)' in t: break
            t=h.k('>',.25)
            if t==o: break
        h.p.close(True); return txt
    finally: os.remove(p)
with ThreadPoolExecutor(6) as ex: R=''.join(ex.map(davka,range(0,len(L),40)))
R=' '.join(re.split(r' {3,}',l.split('¬')[0])[-1].strip() for l in R.split('\n') if '¬' in l); got={int(a):b.strip() for a,b in re.findall(r'@(\d+)@(.*?)@',R)}
with open(out,'w') as f:
    for i,(g,k,_) in enumerate(L): f.write(f'{g}|{k}|{got.get(i,"CHÝBA")}\n')
print(len(L),'viet, chýba',sum(i not in got for i in range(len(L))),', chyba',sum('CHYBA' in v for v in got.values()))
