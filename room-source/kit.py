import bpy, math, random, os, json, contextlib, numpy as np
from mathutils import Vector, Matrix, noise as mnoise
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); TEX=HERE+'/tex/'
for _d in('tex','out','prev'): os.makedirs(HERE+'/'+_d,exist_ok=True)
RNG=random.Random(7)
CTX={'hid':None,'tags':[]}
FX=[]; VIEWS={}; LIGHTS=[]; MATS={}
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    FX.clear(); VIEWS.clear(); LIGHTS.clear(); MATS.clear(); RNG.seed(7)
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True
    w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.06,1); w.node_tree.nodes['Background'].inputs[1].default_value=.3
def world(c,s=1):
    b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=s
@contextlib.contextmanager
def hot(h):
    o=CTX['hid']; CTX['hid']=h; yield; CTX['hid']=o
@contextlib.contextmanager
def only(f):
    CTX['tags'].append('+'+f); yield; CTX['tags'].pop()
@contextlib.contextmanager
def unless(f):
    CTX['tags'].append('-'+f); yield; CTX['tags'].pop()
XF=[Matrix.Identity(4)]
@contextlib.contextmanager
def at(x=0,y=0,z=0,rz=0,rx=0,ry=0,s=1):
    m=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Scale(s,4)
    XF.append(XF[-1]@m); yield; XF.pop()
def view(name,cam,look,lens=24,flags=(),ortho=None,res=(640,400),sprite=False): VIEWS[name]=dict(cam=XF[-1]@Vector(cam),look=XF[-1]@Vector(look),lens=lens,flags=list(flags),ortho=ortho,res=res,sprite=sprite)
def fx(kind,*pts,**k): FX.append(dict(kind=kind,pts=[XF[-1]@Vector(p) for p in pts],tags=list(CTX['tags']),**k))
def link(o,mat=None,loc=(0,0,0),rot=(0,0,0)):
    bpy.context.collection.objects.link(o)
    e=Matrix.Translation(loc)@Matrix.Rotation(math.radians(rot[2]),4,'Z')@Matrix.Rotation(math.radians(rot[1]),4,'Y')@Matrix.Rotation(math.radians(rot[0]),4,'X')
    o.matrix_world=XF[-1]@e
    if CTX['hid']: o['hid']=CTX['hid']
    if CTX['tags']: o['tags']=','.join(CTX['tags'])
    if mat is not None and hasattr(o.data,'materials'): o.data.materials.append(mat)
    return o
def mesh(verts,faces,smooth=False,uv=None):
    me=bpy.data.meshes.new('m'); me.from_pydata(verts,[],faces); me.update()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if uv:
        l=me.uv_layers.new()
        for p in me.polygons:
            for li in p.loop_indices: l.data[li].uv=uv[me.loops[li].vertex_index]
    return me
# ---------- materials ----------
def C(h):
    h=h.lstrip('#'); f=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in (0,2,4))
class G:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.n=s.m.node_tree.nodes; s.l=s.m.node_tree.links; s.b=s.n['Principled BSDF']
    def N(s,t,**k):
        n=s.n.new(t)
        for a,v in k.items():
            if a.startswith('i_'): 
                key=a[2:]; key=int(key) if key.isdigit() else key.replace('_',' ')
                n.inputs[key].default_value=v
            else: setattr(n,a,v)
        return n
    def L(s,a,ao,b,bi): s.l.new(a.outputs[ao],b.inputs[bi])
    def coords(s,scale=(1,1,1),kind='Object',rot=(0,0,0)):
        t=s.N('ShaderNodeTexCoord'); m=s.N('ShaderNodeMapping'); m.inputs['Scale'].default_value=scale; m.inputs['Rotation'].default_value=rot; s.L(t,kind,m,'Vector'); return m
    def ramp(s,stops):
        r=s.N('ShaderNodeValToRGB'); e=r.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for i,(p,c) in enumerate(stops): e[i].position=p; e[i].color=(*c,1)
        return r
    def bump(s,node,out,strength,dist=.02):
        b=s.N('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist; s.L(node,out,b,'Height'); s.L(b,'Normal',s.b,'Normal')
def P(col,rough=.5,metal=0,var=.18,vs=6,bump=0,coat=0,emis=0,trans=0,sheen=0):
    k=('P',col,rough,metal,var,vs,bump,coat,emis,trans,sheen)
    if k in MATS: return MATS[k]
    g=G('P'); c=C(col); g.b.inputs['Roughness'].default_value=rough; g.b.inputs['Metallic'].default_value=metal
    co=g.coords(); no=g.N('ShaderNodeTexNoise',i_Scale=vs,i_Detail=6); g.L(co,0,no,'Vector')
    r=g.ramp([(.3,tuple(v*(1-var) for v in c)),(.7,tuple(min(1,v*(1+var)) for v in c))]); g.L(no,0,r,0); g.L(r,0,g.b,'Base Color')
    if bump: g.bump(no,0,bump)
    g.b.inputs['Coat Weight'].default_value=coat; g.b.inputs['Transmission Weight'].default_value=trans; g.b.inputs['Sheen Weight'].default_value=sheen
    if emis: g.b.inputs['Emission Color'].default_value=(*c,1); g.b.inputs['Emission Strength'].default_value=emis
    MATS[k]=g.m; return g.m
def wood(col='#5a2f18',axis='z',rough=.38,scale=1,contrast=.55):
    k=('wood',col,axis,rough,scale,contrast)
    if k in MATS: return MATS[k]
    g=G('wood'); c=C(col); sc={'x':(1.1,14,14),'y':(14,1.1,14),'z':(14,14,1.1)}[axis]
    co=g.coords(tuple(v*scale for v in sc)); n1=g.N('ShaderNodeTexNoise',i_Scale=1.6,i_Detail=9,i_Roughness=.65,i_Distortion=1.2); g.L(co,0,n1,'Vector')
    r=g.ramp([(.28,tuple(v*(1-contrast) for v in c)),(.5,c),(.72,tuple(min(1,v*(1+contrast*.8)) for v in c))]); g.L(n1,0,r,0); g.L(r,0,g.b,'Base Color')
    g.b.inputs['Roughness'].default_value=rough; g.b.inputs['Coat Weight'].default_value=.25; g.b.inputs['Coat Roughness'].default_value=.25; g.bump(n1,0,.12)
    MATS[k]=g.m; return g.m
def planks(col='#6b3d1e',w=.16,length=2.2,rough=.4,mortar=.012,dark='#120804'):
    k=('planks',col,w,length)
    if k in MATS: return MATS[k]
    g=G('planks'); c=C(col); co=g.coords(rot=(0,0,math.pi/2)); b=g.N('ShaderNodeTexBrick'); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=length; b.inputs['Row Height'].default_value=w; b.inputs['Mortar Size'].default_value=.005; b.offset=.37; b.inputs['Bias'].default_value=0
    b.inputs['Color1'].default_value=(*[v*.62 for v in c],1); b.inputs['Color2'].default_value=(*[min(1,v*1.35) for v in c],1); b.inputs['Mortar'].default_value=(*C(dark),1); g.L(co,0,b,'Vector')
    c2=g.coords((14,1,1)); n=g.N('ShaderNodeTexNoise',i_Scale=2.2,i_Detail=9,i_Distortion=1.5); g.L(c2,0,n,'Vector'); r=g.ramp([(.3,(.45,.45,.45)),(.7,(1.25,1.2,1.1))]); g.L(n,0,r,0)
    mx=g.N('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=1; g.l.new(b.outputs['Color'],mx.inputs[6]); g.l.new(r.outputs[0],mx.inputs[7]); g.l.new(mx.outputs[2],g.b.inputs['Base Color'])
    g.b.inputs['Roughness'].default_value=rough; g.b.inputs['Coat Weight'].default_value=.2; bp=g.N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.01; bp.invert=True; g.L(b,'Fac',bp,'Height'); g.L(bp,'Normal',g.b,'Normal')
    MATS[k]=g.m; return g.m
def brick(c1,c2,mortar,w=.2,h=.1,m=.008,rough=.8,offset=.5,rot=(0,0,0),bump=.8,var=.35,coat=0):
    k=('brick',c1,c2,mortar,w,h,m,offset,rot,rough)
    if k in MATS: return MATS[k]
    g=G('brick'); co=g.coords(rot=rot); b=g.N('ShaderNodeTexBrick'); 
    for a,v in (('Scale',1),('Brick Width',w),('Row Height',h),('Mortar Size',m),('Bias',0)): b.inputs[a].default_value=v
    b.offset=offset; b.inputs['Color1'].default_value=(*C(c1),1); b.inputs['Color2'].default_value=(*C(c2),1); b.inputs['Mortar'].default_value=(*C(mortar),1); g.L(co,0,b,'Vector')
    n=g.N('ShaderNodeTexNoise',i_Scale=9,i_Detail=8); g.L(co,0,n,'Vector'); r=g.ramp([(.3,(1-var,)*3),(.7,(1+var*.4,)*3)]); g.L(n,0,r,0)
    mx=g.N('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=1; g.l.new(b.outputs['Color'],mx.inputs[6]); g.l.new(r.outputs[0],mx.inputs[7]); g.l.new(mx.outputs[2],g.b.inputs['Base Color'])
    g.b.inputs['Roughness'].default_value=rough; g.b.inputs['Coat Weight'].default_value=coat
    bp=g.N('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.012; bp.invert=True; g.L(b,'Fac',bp,'Height'); g.L(bp,'Normal',g.b,'Normal')
    MATS[k]=g.m; return g.m
def check(c1,c2,s=.5,rough=.18):
    k=('check',c1,c2,s)
    if k in MATS: return MATS[k]
    g=G('check'); co=g.coords((1/s,1/s,1)); 
    b=g.N('ShaderNodeTexChecker',i_Scale=1); b.inputs['Color1'].default_value=(*C(c1),1); b.inputs['Color2'].default_value=(*C(c2),1); g.L(co,0,b,'Vector')
    n=g.N('ShaderNodeTexNoise',i_Scale=2.5,i_Detail=10,i_Distortion=2.5); g.L(co,0,n,'Vector'); r=g.ramp([(.35,(.55,)*3),(.6,(1.1,)*3)]); g.L(n,0,r,0)
    mx=g.N('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=1; g.l.new(b.outputs['Color'],mx.inputs[6]); g.l.new(r.outputs[0],mx.inputs[7]); g.l.new(mx.outputs[2],g.b.inputs['Base Color'])
    g.b.inputs['Roughness'].default_value=rough; MATS[k]=g.m; return g.m
def imgmat(path,rough=.8,uv=True,scale=1,emis=0,metal=0,alpha=False,bump=0):
    k=('img',path,rough,uv,scale,emis,metal)
    if k in MATS: return MATS[k]
    g=G('img'); im=bpy.data.images.load(path,check_existing=True); t=g.N('ShaderNodeTexImage',image=im)
    if uv: co=g.coords((scale,)*3,'UV')
    else: co=g.coords((scale,)*3,'Object',rot=(math.pi/2,0,0)); t.projection='BOX'; t.projection_blend=.0; co=g.coords((scale,)*3,'Object')
    g.L(co,0,t,'Vector'); g.L(t,0,g.b,'Base Color'); g.b.inputs['Roughness'].default_value=rough; g.b.inputs['Metallic'].default_value=metal
    if emis: g.L(t,0,g.b,'Emission Color'); g.b.inputs['Emission Strength'].default_value=emis
    if alpha: g.L(t,1,g.b,'Alpha')
    if bump: g.bump(t,0,bump)
    MATS[k]=g.m; return g.m
def emit(col,s):
    k=('emit',col,s)
    if k in MATS: return MATS[k]
    m=bpy.data.materials.new('emit'); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); e=n.new('ShaderNodeEmission'); o=n.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value=(*C(col),1); e.inputs[1].default_value=s; m.node_tree.links.new(e.outputs[0],o.inputs[0]); MATS[k]=m; return m
def glass(col='#dfeff0',rough=.05,alpha=.25):
    k=('glass',col,rough,alpha)
    if k in MATS: return MATS[k]
    g=G('glass'); g.b.inputs['Base Color'].default_value=(*C(col),1); g.b.inputs['Roughness'].default_value=rough; g.b.inputs['Alpha'].default_value=alpha; g.b.inputs['Specular IOR Level'].default_value=.8; MATS[k]=g.m; return g.m
BRASS=lambda:P('#b98a3a',.28,1,.15,20); IRON=lambda:P('#2b2a2d',.45,.9,.3,14,.1); SILVER=lambda:P('#b8b8bc',.25,1,.1,20); MAHO=lambda a='z':wood('#54260f',a); OAK=lambda a='z':wood('#7b4a22',a); DARK=lambda a='z':wood('#2f170b',a)
PORC=lambda:P('#e6e2d6',.15,0,.05,4,0,.5); PAPER=lambda:P('#d8c79c',.9,0,.12,10); STONE=lambda:P('#77726c',.9,0,.3,7,.5); WAX=lambda:P('#ece2c4',.5,0,.05,6)
# ---------- primitives ----------
def box(x,y,z,w,d,h,m,bev=.008,rot=(0,0,0),seg=2):
    """centre x,y; base z"""
    v=[(sx*w/2,sy*d/2,sz*h/2) for sz in(-1,1) for sy in(-1,1) for sx in(-1,1)]
    o=link(bpy.data.objects.new('box',mesh(v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)])),m,(x,y,z+h/2),rot)
    if bev and min(w,d,h)>bev*2.5:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='NONE'
        o.data.polygons.foreach_set('use_smooth',[True]*6); o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def lathe(prof,m,x=0,y=0,z=0,n=32,rot=(0,0,0),smooth=True,sx=1,sy=1):
    v=[];f=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for r,h in prof: v.append((r*math.cos(a)*sx,r*math.sin(a)*sy,h))
    for i in range(n):
        j=(i+1)%n
        for t in range(k-1): f.append((i*k+t,j*k+t,j*k+t+1,i*k+t+1))
    me=mesh(v,f,smooth); o=link(bpy.data.objects.new('lathe',me),m,(x,y,z),rot)
    if smooth: 
        e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(40)
    return o
def cyl(x,y,z,r,h,m,n=28,rot=(0,0,0),r2=None): r2=r if r2 is None else r2; b=min(.006,h*.2,r*.3); return lathe([(0,0),(r-b,0),(r,b),(r2,h-b),(max(0,r2-b),h),(0,h)],m,x,y,z,n,rot)
def sph(x,y,z,r,m,sx=1,sy=1,sz=1,n=24,rot=(0,0,0)): return lathe([(r*math.sin(math.pi*i/14),-r*sz*math.cos(math.pi*i/14)) for i in range(15)],m,x,y,z,n,rot,True,sx,sy)
def tube(pts,r,m,n=10,cyc=False,taper=None):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=3; cu.use_fill_caps=True
    s=cu.splines.new('NURBS'if len(pts)>2 else'POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=1 if not taper else taper[0]+(taper[1]-taper[0])*i/(len(pts)-1)
    s.use_cyclic_u=cyc
    if len(pts)>2: s.use_endpoint_u=True; s.order_u=3; s.resolution_u=8
    return link(bpy.data.objects.new('tube',cu),m)
def poly(pts,h,m,loc=(0,0,0),rot=(0,0,0),bev=.004,holes=()):
    cu=bpy.data.curves.new('p','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=h/2; cu.bevel_depth=bev; cu.bevel_resolution=1
    for q in [pts,*holes]:
        s=cu.splines.new('POLY'); s.points.add(len(q)-1); s.use_cyclic_u=True
        for i,p in enumerate(q): s.points[i].co=(p[0],p[1],0,1)
    return link(bpy.data.objects.new('poly',cu),m,loc,rot)
def quad(a,b,c,d,m): return link(bpy.data.objects.new('q',mesh([a,b,c,d],[(0,1,2,3)],uv=[(0,0),(1,0),(1,1),(0,1)])),m)
def pic(x,y,z,w,h,m,rot=(0,0,0)): 
    """vertical picture facing -y, centred x, base z"""
    o=link(bpy.data.objects.new('pic',mesh([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)],uv=[(0,0),(1,0),(1,1),(0,1)])),m,(x,y,z),rot); return o
def sheet(x,y,z,w,h,m,rz=0): return link(bpy.data.objects.new('sheet',mesh([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],uv=[(0,0),(1,0),(1,1),(0,1)])),m,(x,y,z),(0,0,rz))
def text(s,size,m,loc,rot=(90,0,0),ext=.003,align='CENTER',font=None):
    cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.size=size; cu.extrude=ext; cu.align_x=align; cu.align_y='CENTER'
    if font: cu.font=bpy.data.fonts.load(font,check_existing=True)
    return link(bpy.data.objects.new('t',cu),m,loc,rot)
def torus(x,y,z,R,r,m,rot=(0,0,0),n=40):
    v=[];f=[];k=12
    for i in range(n):
        a=2*math.pi*i/n
        for j in range(k): b=2*math.pi*j/k; v.append(((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),r*math.sin(b)))
    for i in range(n):
        for j in range(k): f.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    return link(bpy.data.objects.new('torus',mesh(v,f,True)),m,(x,y,z),rot)
def cloth(x,y,z,w,h,m,folds=7,amp=.05,pinch=None,rot=(0,0,0),sag=0):
    """curtain: hangs down from z+h, facing -y; pinch=(height frac, width frac, side)"""
    nx,nz=folds*10,24; v=[];f=[]
    for j in range(nz+1):
        t=j/nz
        for i in range(nx+1):
            u=i/nx; k=1; off=0
            if pinch:
                pz,pw,sd=pinch; d=abs(t-pz); k=pw+(1-pw)*min(1,(d/.55)**.8 if t<pz else (d/(1-pz))**.7); off=(1-k)*w/2*sd
            v.append(((u-.5)*w*k+off,amp*math.sin(u*folds*2*math.pi+math.sin(t*3)*.4)*(.6+.4*(1-t))+amp*.3*math.sin(u*folds*5+2),t*h))
    for j in range(nz):
        for i in range(nx): a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1))
    o=link(bpy.data.objects.new('cloth',mesh(v,f,True)),m,(x,y,z),rot); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.006; return o
def rock(x,y,z,r,m,sx=1,sy=1,sz=1,seed=0,amt=.35,sub=4,freq=1.1,smooth=True):
    import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
    for v in bm.verts:
        n=mnoise.fractal(v.co*freq+Vector((seed*7.3,seed*3.1,0)),1,2,5); v.co*=1+n*amt; v.co=Vector((v.co.x*sx*r,v.co.y*sy*r,v.co.z*sz*r))
    me=bpy.data.meshes.new('r'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons)); return link(bpy.data.objects.new('rock',me),m,(x,y,z))
def terrain(x0,x1,y0,y1,fn,m,n=120,smooth=True):
    v=[];f=[]
    for j in range(n+1):
        for i in range(n+1): x=x0+(x1-x0)*i/n;y=y0+(y1-y0)*j/n; v.append((x,y,fn(x,y)))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; f.append((a,a+1,a+n+2,a+n+1))
    return link(bpy.data.objects.new('ter',mesh(v,f,smooth)),m)
def light(kind,loc,e,col='#ffb060',size=.1,group='base',look=None,spot=60,sx=None):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=C(col)
    if kind=='AREA':
        l.size=size
        if sx: l.shape='RECTANGLE'; l.size=sx; l.size_y=size
    else: l.shadow_soft_size=size
    if kind=='SPOT': l.spot_size=math.radians(spot); l.spot_blend=.6
    o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); p=XF[-1]@Vector(loc); o.location=p
    if look: o.rotation_euler=((XF[-1]@Vector(look))-p).to_track_quat('-Z','Y').to_euler()
    o['group']=group
    if CTX['tags']: o['tags']=','.join(CTX['tags'])
    LIGHTS.append(o); o.visible_camera=False; o.visible_glossy=(kind!='AREA'); return o
def envgloss(k=1.0):
    t=bpy.context.scene.world.node_tree; n=t.nodes; b=n['Background']; out=[x for x in n if x.type=='OUTPUT_WORLD'][0]
    tc=n.new('ShaderNodeTexCoord'); ns=n.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.7; r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.38; r.color_ramp.elements[0].color=(.10,.08,.07,1); r.color_ramp.elements[1].position=.62; r.color_ramp.elements[1].color=(1.0,.88,.72,1)
    t.links.new(tc.outputs['Generated'],ns.inputs['Vector']); t.links.new(ns.outputs[0],r.inputs[0]); g=n.new('ShaderNodeBackground'); g.inputs[1].default_value=k; t.links.new(r.outputs[0],g.inputs[0]); lp=n.new('ShaderNodeLightPath'); m=n.new('ShaderNodeMixShader'); t.links.new(lp.outputs['Is Glossy Ray'],m.inputs[0]); t.links.new(b.outputs[0],m.inputs[1]); t.links.new(g.outputs[0],m.inputs[2]); t.links.new(m.outputs[0],out.inputs[0])
    for o in LIGHTS: o.visible_glossy=True
# ---------- symbols ----------
def symbol(k,s):
    """polygon outlines (outer, holes) of the eight house symbols, size s (half-extent)"""
    cr=lambda r,cx=0,cy=0,n=36,sx=1,sy=1:[(cx+r*sx*math.cos(2*math.pi*i/n),cy+r*sy*math.sin(2*math.pi*i/n)) for i in range(n)]
    al=lambda w,h,n=20:[(-w+2*w*i/n,h*(1-(2*i/n-1)**2)) for i in range(n+1)]+[(w-2*w*i/n,-h*(1-(2*i/n-1)**2)) for i in range(1,n)]
    if k=='eye': out=[(al(.98,.6),[al(.8,.43)]),(cr(.34),[[(.1*math.cos(a),.26*math.sin(a)) for a in [2*math.pi*i/16 for i in range(16)]]])]
    elif k=='moon':
        a=[(.88*math.cos(t),.88*math.sin(t)) for t in [math.radians(40+280*i/30) for i in range(31)]]
        b=[(.3+.68*math.cos(t),.0+.68*math.sin(t)) for t in [math.radians(304-248*i/24) for i in range(25)]]; out=[(a+b,[])]
    elif k=='star': out=[([((.98 if i%2==0 else .4)*math.sin(i*math.pi/5),(.98 if i%2==0 else .4)*math.cos(i*math.pi/5)) for i in range(10)],[])]
    elif k=='wave':
        out=[]
        for o in (.36,-.1,-.56): out.append(([(-.95+1.9*i/40,o+.2*math.sin(i/40*4*math.pi)+.13) for i in range(41)]+[(.95-1.9*i/40,o+.2*math.sin((40-i)/40*4*math.pi)-.1) for i in range(41)],[]))
    elif k=='fish':
        up=[(-.95+1.4*i/20,.46*math.sin(math.pi*(i/20)**.75)) for i in range(21)]; dn=[(-.95+1.4*(20-i)/20,-.46*math.sin(math.pi*((20-i)/20)**.75)) for i in range(1,20)]
        out=[(up+[(.95,.45),(.78,0),(.95,-.45)]+dn,[cr(.09,-.55,.12,12)])]
    elif k=='key': out=[(cr(.42,-.5),[cr(.22,-.5)]),([(-.1,-.1),(.95,-.1),(.95,-.5),(.78,-.5),(.78,-.3),(.64,-.3),(.64,-.5),(.47,-.5),(.47,-.1),(.95,.1),(-.1,.1)][:9]+[(.47,.1),(-.1,.1)],[])]; out[1]=([(-.12,-.1),(.45,-.1),(.45,-.48),(.6,-.48),(.6,-.1),(.76,-.1),(.76,-.48),(.92,-.48),(.92,.1),(-.12,.1)],[])
    elif k=='skull':
        o=[(.72*math.cos(t),.2+.68*math.sin(t)) for t in [math.radians(-35+250*i/30) for i in range(31)]]
        o=o+[(-.4,-.5),(-.4,-.92),(.4,-.92),(.4,-.5)]
        out=[(o,[cr(.2,-.3,.12,16),cr(.2,.3,.12,16),[(0,-.12),(-.1,-.34),(.1,-.34)],[(-.2,-.62),(-.2,-.9),(-.13,-.9),(-.13,-.62)],[(.13,-.62),(.13,-.9),(.2,-.9),(.2,-.62)],[(-.035,-.62),(-.035,-.9),(.035,-.9),(.035,-.62)]])]
    elif k=='sun':
        out=[(cr(.46),[cr(.3)]),(cr(.16),[])]
        for i in range(8): a=i*math.pi/4; out.append(([(.56*math.cos(a-.2),.56*math.sin(a-.2)),(.98*math.cos(a),.98*math.sin(a)),(.56*math.cos(a+.2),.56*math.sin(a+.2))],[]))
    return [([(x*s,y*s) for x,y in p],[[(x*s,y*s) for x,y in h] for h in hs]) for p,hs in out]
def sym3d(k,s,h,m,loc=(0,0,0),rot=(0,0,0),bev=None):
    for p,hs in symbol(k,s): poly(p,h,m,loc,rot,bev if bev is not None else s*.03,hs)
# ---------- rendering ----------
def vis(tags,flags):
    for t in tags:
        if t[0]=='+' and t[1:] not in flags: return False
        if t[0]=='-' and t[1:] in flags: return False
    return True
def setup(w=640,h=400,samples=48):
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; r.use_persistent_data=True
    c=s.cycles; c.samples=samples; c.use_denoising=True; c.denoising_prefilter='FAST'; c.use_light_tree=True; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.transparent_max_bounces=12; c.sample_clamp_indirect=3; c.caustics_reflective=False; c.caustics_refractive=False; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    s.view_settings.exposure=EXPO[0]
    r.image_settings.file_format='PNG'
EXPO=[0.0]; OBJ=[None]
def camset(v):
    s=bpy.context.scene
    if not s.camera: 
        cd=bpy.data.cameras.new('c'); s.camera=bpy.data.objects.new('c',cd); s.collection.objects.link(s.camera)
    c=s.camera; c.data.type='ORTHO' if v['ortho'] else 'PERSP'; c.data.ortho_scale=v['ortho'] or 1; s.render.resolution_x,s.render.resolution_y=v['res']; s.render.film_transparent=bool(v['sprite']); s.render.image_settings.color_mode='RGBA' if v['sprite'] else 'RGB'; c.data.lens=v['lens']; c.data.clip_start=.01; c.data.clip_end=2000; c.location=v['cam']; c.rotation_euler=(v['look']-v['cam']).to_track_quat('-Z','Y').to_euler(); bpy.context.view_layer.update()
def apply(flags,groups):
    for o in bpy.data.objects:
        t=o.get('tags'); h=bool(t) and not vis(t.split(','),flags)
        if o.type=='LIGHT': h=h or o.get('group','base') not in groups
        o.hide_render=h; o.hide_viewport=h
def shot(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
def idmask(ids,w=320,h=200):
    s=bpy.context.scene; cam=s.camera; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); fr=cam.data.view_frame(scene=s); M=cam.matrix_world; o=M.translation.copy()
    orth=cam.data.type=='ORTHO'; fwd=(M.to_3x3()@Vector((0,0,-1))).normalized()
    tr,br,bl,tl=[M@p for p in fr]; out=np.zeros((h,w),np.uint8); OBJ[0]=oo=np.zeros((h,w),np.int64)
    for j in range(h):
        a=tl.lerp(bl,(j+.5)/h); b=tr.lerp(br,(j+.5)/h)
        for i in range(w):
            q=a.lerp(b,(i+.5)/w)
            if orth: d=fwd; p=q-fwd*((q-o).dot(fwd))
            else: d=(q-o).normalized(); p=o
            for _ in range(4):
                ok,loc,nn,idx,ob,mm=s.ray_cast(dg,p,d)
                if not ok: break
                ob=bpy.data.objects.get(ob.name)
                if ob.get('thru'): p=loc+d*.002; continue
                hd=ob.get('hid'); oo[j,i]=hash(ob.name)&0x7fffffffffff
                if hd:
                    if hd not in ids: ids.append(hd)
                    out[j,i]=ids.index(hd)+1
                break
    return out
def project(p):
    from bpy_extras.object_utils import world_to_camera_view as w; q=w(bpy.context.scene,bpy.context.scene.camera,p); rr=bpy.context.scene.render; return [round(q.x*rr.resolution_x,1),round((1-q.y)*rr.resolution_y,1),round(q.z,2)]
def visible(p):
    s=bpy.context.scene; o=s.camera.matrix_world.translation; d=p-o; dg=bpy.context.evaluated_depsgraph_get(); L=d.length; q=o.copy(); u=d.normalized()
    for _ in range(4):
        ok,loc,n,i,ob,m=s.ray_cast(dg,q,u,distance=max(0,(p-q).length-.06))
        if not ok: return True
        if bpy.data.objects.get(ob.name).get('thru'): q=loc+u*.002; continue
        return False
    return True
