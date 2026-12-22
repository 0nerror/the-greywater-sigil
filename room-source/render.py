"""Render scenes. Usage:
  python render.py ROOM [VIEW ...]      final quality, into out/
  python render.py ROOM [VIEW ...] -p   quick preview, into prev/
  python render.py ROOM [VIEW ...] -v   only the changed states (opened drawers and so on)
  python render.py ROOM [VIEW ...] -j   only the click areas, no pictures
ROOM is a function name in rooms.py without its R_ (study, den, cave ...),
or a whole function name from puz.py (Z_box, Z_clock, Z_sprites ...).
"""
import sys,time,importlib,json
from furn import *
import kit
def run(room,views=None,preview=False,flagsoverride=None):
    global shot
    VV='-v' in sys.argv
    if '-j' in sys.argv: shot=lambda p:None
    reset(); isz=room.startswith('Z_'); mod=importlib.import_module('puz' if isz else 'rooms'); getattr(mod,room if isz else 'R_'+room)()
    if isz: envgloss(1.1)
    elif room not in('bath2','oldbath','guest','title','garden','graves'):
        for o in LIGHTS: o.visible_glossy=True
    setup(samples=14 if preview else 13)
    if preview and room!='Z_sprites': bpy.context.scene.render.resolution_percentage=60
    res={}
    for name,v in VIEWS.items():
        if views and name not in views: continue
        t=time.time(); camset(v); d='out/'+name; ids=[]
        ALL=('base','fire','storm')
        allf=['base','fire']
        if v['sprite'] and not v.get('keepmask'):
            apply(set(v.get('sf',[])),allf); shot(f'{HERE}/{"prev" if preview else "out"}/{name}.png'); print('SP',name,round(time.time()-t,1),flush=True); continue
        if preview:
            apply(set(flagsoverride or [])|set(v.get('sf',[])),allf); shot(f'{HERE}/prev/{name}.png'); print('PV',name,round(time.time()-t,1),flush=True); continue
        info=dict(flags=v['flags'],fx=[])
        apply(set(),allf); VV or shot(f'{HERE}/{d}.png'); info['mask']='m'; m=idmask(ids); o0=kit.OBJ[0]; np.save(f'{HERE}/{d}.m.npy',m)
        for f in v['flags']:
            apply(set(f.split('+')),allf); m1=idmask(ids); np.save(f'{HERE}/{d}~{f}.m.npy',m1); ys,xs=np.where(kit.OBJ[0]!=o0); rr=bpy.context.scene.render
            big=room=='cave' or 'ghost' in f or len(ys)<12
            if not big:
                bx=[max(0,xs.min()*2-46),max(0,ys.min()*2-46),min(640,xs.max()*2+48),min(400,ys.max()*2+48)]; info.setdefault('border',{})[f]=[int(q) for q in bx]
                rr.use_border=True; rr.border_min_x=bx[0]/640; rr.border_max_x=bx[2]/640; rr.border_min_y=1-bx[3]/400; rr.border_max_y=1-bx[1]/400
            shot(f'{HERE}/{d}~{f}.png'); rr.use_border=False
        apply(set(),[]); 
        gs={o.get('group') for o in LIGHTS}
        pct=bpy.context.scene.render; pct.resolution_percentage=50
        if VV: gs=set()
        if gs&{'fire','storm'}: apply(set(),[]); shot(f'{HERE}/{d}@none.png')
        if 'fire' in gs: apply(set(),['fire']); shot(f'{HERE}/{d}@fire.png')
        if 'storm' in gs: apply(set(),['storm']); shot(f'{HERE}/{d}@storm.png')
        pct.resolution_percentage=100; apply(set(),allf)
        for e in FX:
            if not e['pts']: info['fx'].append({k:x for k,x in e.items()}); continue
            pr=[project(p) for p in e['pts']]
            if any(q[2]<=0 for q in pr): continue
            c=sum((p for p in e['pts']),Vector())/len(e['pts'])
            ok=visible(c) if e['kind'] in('flame','smoke','smoke2') else True
            if ok and any(-60<q[0]<700 and -60<q[1]<460 for q in pr): info['fx'].append({**{k:x for k,x in e.items() if k!='pts'},'pts':pr})
        info['ids']=ids; json.dump(info,open(f'{HERE}/{d}.json','w')); print('OK',name,len(v['flags']),round(time.time()-t,1),flush=True)
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('-')]; pv='-p' in sys.argv; fl=[x[2:] for x in sys.argv if x.startswith('-f')]
    run(a[0],a[1:] or None,pv,fl)
