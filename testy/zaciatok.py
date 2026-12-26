"""python3 testy/zaciatok.py <rola> <pohlavie> <jedlo|elixiry|zvitky|prutiky|pasce|miesta|obchod> - jedlo, elixíry, zvitky, prútiky, pasce, oltár, fontána, obchod v skutočnej hre"""
import sys; sys.path.insert(0,sys.path[0]+'/..'); from hraj import *
rola,poh,sk=(sys.argv[1:]+['Valkyrie','female','jedlo'][len(sys.argv)-1:])[:3]
h=Hra(f'role:{rola},race:human,gender:{poh},align:neutral',cols=150,rows=45,lua=['zaciatok']); seen=[]
def k(x,w=.12):
    t=h.k(x,w)
    for _ in range(14):
        l=' '.join(q.strip(' x') for q in t.split('\n')[:3] if re.search('[a-zá-ž]{3}',q)); seen.append(l) if l and l not in seen else 0
        if '--Viac--' in t or '(koniec)' in t or re.search(r'\(\d+ z \d+\)',t): t=h.k('\r',w)
        elif '[yn' in t.split('\n')[0]: t=h.k('n' if 'omrieť' in t else 'y',w)
        else: break
    return t
def zelaj(co):
    h.k('\x17',.12); t=k(co+'\r')
    m=re.findall(r'(?:^|\s)([a-zA-Z]) - ',' '.join(t.split('\n')[:3])); return m[-1] if m else None
k('\r'); k('#wizloaddes\r'); k('zaciatok.lua\r',.6)
def pouzi(prik,veci,po=''):
    for v in veci:
        p=zelaj(v)
        if p: k(prik+p); [k(c) for c in po]
        else: seen.append('?? '+v)
        k('\x1b')
if sk=='jedlo': pouzi('e',['apple','cursed tripe ration','lichen corpse','cram ration','candy bar','fortune cookie','newt corpse','cursed tin of newt','tin of spinach','egg','clove of garlic','sprig of wolfsbane','floating eye corpse','lizard corpse','kobold corpse'])
if sk=='elixiry': pouzi('q',['potion of '+x for x in 'confusion,extra healing,booze,sickness,see invisible,fruit juice,speed,gain energy,sleeping,blindness,healing,hallucination,restore ability,acid,oil,levitation,gain level,invisibility,monster detection,enlightenment,polymorph'.split(',')])
if sk=='zvitky': pouzi('r',['scroll of '+x for x in 'enchant armor,enchant weapon,remove curse,scare monster,light,food detection,gold detection,confuse monster,destroy armor,fire,earth,identify,magic mapping,amnesia,create monster,punishment,blank paper,mail,stinking cloud,charging'.split(',')]+['cursed scroll of genocide','T-shirt'])
if sk=='prutiky': pouzi('z',['wand of '+x for x in 'digging,striking,sleep,fire,cold,lightning,magic missile,light,create monster,enlightenment,secret door detection,probing,opening,locking,undead turning,nothing,death'.split(',')],'l'); [k('\x07')for _ in ()]; pouzi('z',['wand of '+x for x in 'fire,cold,sleep,magic missile'.split(',')],'.')
if sk=='pasce':
    for v in 'arrow trap,dart trap,falling rock trap,squeaky board,bear trap,land mine,sleeping gas trap,rust trap,fire trap,pit,spiked pit,web,magic trap,anti-magic field,polymorph trap,rolling boulder trap'.split(','):
        zelaj(v); k('\x1b'); k('#sit\r'); [k(c) for c in 'lhlhlh']; k('^l')
    k('#untrap\r'); k('l')
if sk=='miesta':
    k('k')
    for _ in range(12): k('q')
    for _ in range(5): k('#dip\r'); k('a')
    k('l')
    for _ in range(8): k('q')
    k('#kick\r'); k('h'); k('l')
    for v in ['newt corpse','3 blessed potions of water','cursed dagger','human corpse','Amulet of Yendor']:
        p=zelaj(v); k('d'+p) if p else 0; k('#offer\r'); k('\x1b')
    k('#pray\r'); k('#pray\r'); k('#turn\r')
if sk=='obchod':
    zelaj('5000 gold pieces'); p=zelaj('diamond'); k('9l',.4)
    for c in 'llll': k(c,.2)
    for c in 'ljlkhj': k(','); k(','); k('\r'); k(c)
    k('Ix'); k('p'); k('d'+(p or 'a')); k('#chat\r'); k('l'); k(','); k(','); k('\r'); [k('h') for _ in range(9)]; k('e'); k('\x1b')
print('##',sk); print('\n'.join(seen))
