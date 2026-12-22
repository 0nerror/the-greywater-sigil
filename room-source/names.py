"""List every camera view into views.json. Run after adding, removing or re-aiming a view."""
import json,importlib
from furn import *
import rooms,puz
D={}
import re
for m,pre in((rooms,'R_'),(puz,'Z_')):
    for n in dir(m):
        if n.startswith(pre) and callable(getattr(m,n)) and n!='Z_sprites' and (pre!='R_' or m is rooms):
            if n in D: continue
            reset(); getattr(m,n)()
            for k,v in VIEWS.items(): D[k]=dict(lens=v['lens'],ortho=v['ortho'],flags=v['flags'],room=n)
json.dump(D,open('views.json','w')); print(len(D),sum(len(v['flags']) for v in D.values()))
