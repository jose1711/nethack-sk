"""python3 testy/luce.py - lúče, strely pascí a zničené veci: rod a pád názvu v skutočnej hre"""
import sys; sys.argv=['x','Wizard','male','nic']; exec(open(sys.path[0]+'/zaciatok.py').read().split("if sk=='jedlo'")[0])
k('\x07'); k('goblin\r')
for v in ('fire','cold','sleep','lightning','magic missile','striking','striking','digging'):
    k('\x07'); k('hill giant\r'); p=zelaj('wand of '+v)
    for s in 'lhkj':
        k('z'+(p or 'a')); k(s)
for v in ('dart trap','arrow trap'):
    for _ in range(4): zelaj(v); k('\x1b'); k('#sit\r')
print('\n'.join(seen))
