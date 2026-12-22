from kit import *
# ================= textures (PIL) =================
def tex(name,fn,size):
    p=TEX+name+'.png'
    if not os.path.exists(p): im=Image.new('RGB',size); fn(im,ImageDraw.Draw(im)); im.save(p+'.%d.png'%os.getpid()); os.replace(p+'.%d.png'%os.getpid(),p)
    return p
def h2(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in(0,2,4))
def damask(name,bg,fg,hi):
    def f(im,d):
        W,H=im.size; b=Image.new('L',(W*2,H*2),0); q=ImageDraw.Draw(b)
        def leaf(cx,cy,a,l,w):
            pts=[]
            for i in range(21): t=i/20; r=w*math.sin(math.pi*t)**.8; pts.append((cx+math.cos(a)*l*t-math.sin(a)*r,cy+math.sin(a)*l*t+math.cos(a)*r))
            for i in range(20,-1,-1): t=i/20; r=-w*math.sin(math.pi*t)**.8; pts.append((cx+math.cos(a)*l*t-math.sin(a)*r,cy+math.sin(a)*l*t+math.cos(a)*r))
            q.polygon(pts,fill=255)
        def motif(cx,cy):
            for s in(-1,1):
                for a,l,w,dy in((-90+s*18,.42,.05,-.02),(-90+s*52,.34,.05,.03),(-90+s*92,.27,.045,.08),(90-s*38,.26,.045,.1),(-90+s*30,.2,.03,-.22)): leaf(cx,cy+dy*H*2,math.radians(a),l*W*1.2,w*W*1.4)
            leaf(cx,cy+.05*H,math.radians(-90),.62*H,.06*W*1.4); q.ellipse((cx-W*.06,cy+H*.12,cx+W*.06,cy+H*.24),fill=255)
        for x,y in((W*.5,H*.6),(W*1.5,H*.6)): pass
        for ox in(-1,0,1):
            for oy in(-1,0,1): motif(W+ox*2*W,H*.55+oy*2*H); motif(ox*2*W,H*1.55+oy*2*H)
        a=np.asarray(b.resize((W,H),Image.LANCZOS))/255.; B=np.array(h2(bg));F=np.array(h2(fg)); o=B+(F-B)*a[...,None]; im.paste(Image.fromarray(o.astype('uint8')))
    return tex(name,f,(256,320))
def stripes(name,a,b,c):
    def f(im,d):
        W,H=im.size; d.rectangle((0,0,W,H),fill=h2(a)); d.rectangle((W*.5,0,W,H),fill=h2(b))
        for x in(.5,.97): d.rectangle((W*x,0,W*x+5,H),fill=h2(c))
        d.rectangle((W*.23,0,W*.23+3,H),fill=h2(b))
        for k in range(4):
            cx,cy=W*.75,H*(k+.5)/4
            for i in range(6): t=i*math.pi/3; d.ellipse((cx+math.cos(t)*11-8,cy+math.sin(t)*11-8,cx+math.cos(t)*11+8,cy+math.sin(t)*11+8),fill=h2(c))
            d.ellipse((cx-6,cy-6,cx+6,cy+6),fill=h2(a))
    return tex(name,f,(256,256))
def starpaper(name,bg,fg,g2):
    def f(im,d):
        W,H=im.size; d.rectangle((0,0,W,H),fill=h2(bg))
        def st(x,y,r,c): d.polygon([(x+(r if i%2==0 else r*.42)*math.sin(i*math.pi/5),y-(r if i%2==0 else r*.42)*math.cos(i*math.pi/5)) for i in range(10)],fill=h2(c))
        st(64,64,20,fg); st(192,192,20,fg); st(192,40,8,g2); st(60,190,8,g2); d.ellipse((168,100,204,136),fill=h2(g2)); d.ellipse((178,96,212,130),fill=h2(bg)); st(110,130,6,fg)
    return tex(name,f,(256,256))
def rugtex(name,a,b,c,e):
    def f(im,d):
        W,H=im.size; A,B,K,E=map(h2,(a,b,c,e)); d.rectangle((0,0,W,H),fill=B)
        for i,(m,col) in enumerate(((10,K),(16,A),(52,K),(58,B),(70,K),(74,A))): d.rectangle((m,m,W-m,H-m),fill=col)
        def fl(x,y,r,c1,c2):
            for k in range(8): t=k*math.pi/4; d.ellipse((x+math.cos(t)*r*.62-r*.36,y+math.sin(t)*r*.62-r*.36,x+math.cos(t)*r*.62+r*.36,y+math.sin(t)*r*.62+r*.36),fill=c1)
            d.ellipse((x-r*.34,y-r*.34,x+r*.34,y+r*.34),fill=c2)
        n=int((W-60)/46)
        for i in range(n+1):
            x=34+i*(W-68)/n
            for y in(34,H-34): fl(x,y,14,K if i%2 else E,B)
        n=int((H-60)/46)
        for i in range(1,n):
            y=34+i*(H-68)/n
            for x in(34,W-34): fl(x,y,14,K if i%2 else E,B)
        for i in range(11):
            for j in range(7):
                x=96+i*(W-192)/10;y=96+j*(H-192)/6
                if (i+j)%2==0: fl(x,y,17,K if (i//1+j)%4==0 else E,B)
                else: d.polygon([(x,y-15),(x+11,y),(x,y+15),(x-11,y)],outline=K,fill=B); d.ellipse((x-4,y-4,x+4,y+4),fill=K)
        nz=np.random.default_rng(3).normal(0,9,(H,W,1)); ar=np.clip(np.asarray(im).astype(float)+nz,0,255); im.paste(Image.fromarray(ar.astype('uint8')))
    return tex(name,f,(768,512))
def noise2(w,h,sc,seed,oct=5):
    r=np.random.default_rng(seed); out=np.zeros((h,w)); amp=1;tot=0
    for o in range(oct):
        n=max(2,int(sc*2**o)); m=max(2,int(n*h/w)+1); g=r.random((m+1,n+1)); out+=amp*np.asarray(Image.fromarray((g*255).astype('uint8')).resize((w,h),Image.BICUBIC))/255.; tot+=amp; amp*=.55
    return out/tot
def seascape(name,seed=1,eye=False,ship=True,size=(512,400)):
    def f(im,d):
        W,H=im.size; n=noise2(W,H,3,seed,6); y=np.linspace(0,1,H)[:,None]; hz=.55
        sky=np.stack([(.16+.42*np.clip(n-.35,0,1)+.1*y),(.2+.42*np.clip(n-.35,0,1)+.12*y),(.25+.36*np.clip(n-.35,0,1)+.08*y)],-1)
        x=np.arange(W)[None]; wv=np.sin((y-hz)*160/(.35+(y-hz)*3+1e-3)+n*9+x*.02)*.5+.5; sea=np.stack([.03+.12*wv*n,.12+.24*wv*n,.14+.22*wv*n],-1)
        a=np.where((y>hz)[...,None],sea,sky); gl=np.exp(-((x-W*.68)/(12+60*np.clip(y-hz,0,1)))**2)*(y>hz)*wv; a+=gl[...,None]*np.array([.6,.55,.4]); md=np.hypot(x-W*.68,(y-.24)*H); a+=np.clip(1-(md-22)/3,0,1)[...,None]*np.array([.75,.7,.55]); a+=np.exp(-md/50)[...,None]*.18
        im.paste(Image.fromarray((np.clip(a,0,1)*255).astype('uint8')))
        if ship:
            X,Y=W*.32,H*.6; d.polygon([(X-60,Y-8),(X+62,Y-10),(X+46,Y+14),(X-46,Y+14)],fill=(26,16,10))
            for mx,mh in((-28,110),(8,130),(38,90)): d.line((X+mx,Y,X+mx,Y-mh),fill=(20,12,8),width=3); d.polygon([(X+mx+2,Y-mh+8),(X+mx+28,Y-mh*.35),(X+mx+2,Y-mh*.3)],fill=(150,136,104)); d.polygon([(X+mx-2,Y-mh*.9),(X+mx-22,Y-mh*.25),(X+mx-2,Y-mh*.25)],fill=(118,106,84))
        if eye:
            X,Y=W*.5,H*.8; d.ellipse((X-90,Y-26,X+90,Y+26),fill=(120,120,50)); d.ellipse((X-28,Y-26,X+28,Y+26),fill=(190,160,50)); d.ellipse((X-7,Y-25,X+7,Y+25),fill=(5,5,5))
        im.paste(im.filter(ImageFilter.ModeFilter(5)))
    return tex(name,f,size)
def portrait(name,kind,seed=1):
    def f(im,d):
        W,H=im.size; n=noise2(W,H,3,seed,5); y=np.linspace(0,1,H)[:,None]; x=np.linspace(-1,1,W)[None]; v=np.clip(1.15-np.hypot(x,(y-.4)*1.6),0.1,1)
        bg={'man':(.24,.17,.1),'woman':(.14,.2,.2),'girl':(.16,.18,.26)}[kind]; a=np.stack([c*(.5+n)*v*1.3 for c in bg],-1); im.paste(Image.fromarray((np.clip(a,0,1)*255).astype('uint8')))
        cx=W/2; S=W/400; E=lambda x,y,rx,ry,c:d.ellipse((cx+(x-rx)*S,(y-ry)*S,cx+(x+rx)*S,(y+ry)*S),fill=c); PG=lambda p,c:d.polygon([(cx+x*S,y*S) for x,y in p],fill=c)
        if kind=='man':
            PG([(-170,500),(-150,370),(-60,318),(60,318),(150,370),(170,500)],(22,20,24)); PG([(-34,318),(34,318),(0,430)],(196,186,166)); PG([(-60,318),(-30,312),(-4,420),(-40,470)],(34,31,36)); PG([(60,318),(30,312),(4,420),(40,470)],(28,26,30)); PG([(-22,326),(22,326),(0,346)],(60,14,16))
            E(0,214,74,98,(168,126,96)); E(22,220,50,88,(142,102,78)); E(-10,206,56,78,(182,140,108)); E(0,132,78,40,(120,116,110)); E(0,166,60,34,(182,140,108)); E(-68,190,16,40,(110,106,100)); E(68,190,16,40,(92,88,84)); E(0,300,58,52,(128,124,118)); E(-14,296,38,44,(150,146,138)); E(0,262,34,8,(136,130,122)); E(0,272,20,4,(96,40,36))
        elif kind=='woman':
            E(0,190,92,120,(38,24,16)); PG([(-150,500),(-130,390),(-50,330),(50,330),(130,390),(150,500)],(70,84,88)); PG([(-28,270),(28,270),(40,340),(0,372),(-40,340)],(190,150,124)); E(0,214,60,82,(196,158,130)); E(16,220,40,72,(172,132,108)); E(0,120,78,46,(44,28,18)); E(-56,170,24,66,(44,28,18)); E(56,170,24,66,(34,20,14)); E(0,268,15,5,(140,56,50)); E(0,350,9,11,(196,160,70))
        else:
            E(0,210,100,120,(96,62,30)); PG([(-120,500),(-100,380),(-40,330),(40,330),(100,380),(120,500)],(196,192,180)); PG([(-24,280),(24,280),(28,336),(-28,336)],(206,164,136)); E(0,220,66,78,(214,174,146)); E(16,226,44,66,(196,152,126)); E(0,140,82,42,(108,70,34)); E(-74,230,22,80,(100,64,30)); E(74,230,22,80,(84,52,26)); E(0,272,12,5,(160,70,64)); E(-60,150,16,12,(60,90,130)); E(-84,146,14,12,(60,90,130))
        for s in(-1,1): E(s*26,206,12,6,(222,212,192)); E(s*26,206,6,6,(30,40,40)); E(s*26,194,16,3,(70,50,40)); E(s*26,216,12,3,(130,94,74))
        PG([(-4,206),(6,206),(11,244),(-10,246)],(200,156,124)); E(0,246,10,4,(130,90,70))
        im.paste(im.filter(ImageFilter.GaussianBlur(1.4)).filter(ImageFilter.ModeFilter(5)))
    return tex(name,f,(400,500))
FT='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
def paper(name,lines,size=(400,520),bg='#d9c89c',ink='#2a1c14',fs=22,draw=None,font=None):
    def f(im,d):
        W,H=im.size; n=noise2(W,H,3,len(name)*7,6); b=np.array(h2(bg)); a=b*(.78+.36*n[...,None]); im.paste(Image.fromarray(np.clip(a,0,255).astype('uint8'))); y=fs*1.4
        for l in lines:
            s=fs; 
            if l.startswith('#'): l=l[1:]; s=int(fs*1.5)
            ft=ImageFont.truetype(font or FONTS['fell'],s); w=d.textlength(l,font=ft); d.text(((W-w)/2,y),l,font=ft,fill=h2(ink)); y+=s*1.35
        if draw: draw(im,d)
    return tex(name,f,size)
FONTS={'fell':HERE+'/fonts/fell.ttf','sc':HERE+'/fonts/sc.ttf'}
WALL={}
def wallpaper(kind,name,*c,rep=.55):
    p={'damask':damask,'stripes':stripes,'stars':starpaper}[kind](name,*c); return p,rep
# ================= architecture =================
def wallquad(w,h,mat_or_wp,x,y,z,rz):
    """wall facing -y in local, origin centre-bottom"""
    if isinstance(mat_or_wp,tuple):
        p,rep=mat_or_wp; o=link(bpy.data.objects.new('wall',mesh([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)],uv=[(0,0),(w/rep,0),(w/rep,h/rep/1.25),(0,h/rep/1.25)])),imgmat(p,.75,bump=.15),(x,y,z),(0,0,rz))
    else: o=link(bpy.data.objects.new('wall',mesh([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)])),mat_or_wp,(x,y,z),(0,0,rz))
    return o
def molding(w,z,depth,h,m,steps=3):
    for i in range(steps): box(0,-depth*(steps-i)/steps/2,z+h*i/steps,w,depth*(steps-i)/steps,h/steps,m,.004)
def wainscot(w,h,m,gaps=()):
    box(0,-.012,0,w,.024,h,m,0); box(0,-.03,0,w,.05,.16,m,.008); box(0,-.035,h-.03,w,.07,.05,m,.012); box(0,-.02,h-.07,w,.04,.04,m,.008)
    n=max(1,round(w/.62)); pw=w/n
    for i in range(n):
        x=-w/2+pw*(i+.5); a,b=pw-.14,h-.36
        if any(g0<x+a/2 and g1>x-a/2 for g0,g1 in gaps): continue
        for dx,dz,ww,hh in((0,.22,a,.025),(0,.22+b,a,.025),(-a/2,.22,.025,b+.025),(a/2,.22,.025,b+.025)): box(x+dx,-.032,dz,ww,.02,hh,m,.007)
        box(x,-.03,.29,a-.14,.018,b-.115,m,.009)
def room(w,d,h,wp,floor,wains=None,wh=1.0,ceil='#8a8172',crown=None,front=True,gaps={}):
    link(bpy.data.objects.new('floor',mesh([(-w/2,0,0),(w/2,0,0),(w/2,d,0),(-w/2,d,0)],[(0,1,2,3)])),floor)
    link(bpy.data.objects.new('ceil',mesh([(-w/2,0,h),(-w/2,d,h),(w/2,d,h),(w/2,0,h)],[(0,1,2,3)])),P(ceil,.9))
    cr=crown or MAHO('x')
    for nm,x,y,rz,ww in(('back',0,d,0,w),('left',-w/2,d/2,90,d),('right',w/2,d/2,-90,d),('front',0,0,180,w)):
        if nm=='front' and not front: continue
        with at(x,y,0,rz):
            wallquad(ww,h,wp,0,0,0,0)
            if wains: wainscot(ww,wh,wains,gaps.get(nm,()))
            else: box(0,-.02,0,ww,.04,.16,cr,.01)
            molding(ww,h-.16,.12,.16,cr,3)
def door(m=None,w=.95,h=2.15,open_=0,knob=1,plate=None,frame=None,glassy=False):
    """facing -y, origin at floor centre on the wall"""
    m=m or MAHO(); f=frame or m
    for s in(-1,1): box(s*(w/2+.07),-.03,0,.14,.1,h+.02,f,.015); box(s*(w/2+.07),-.05,0,.16,.12,.2,f,.012)
    box(0,-.03,h,w+.34,.12,.15,f,.018); box(0,-.05,h+.14,w+.42,.17,.05,f,.014)
    if open_: box(0,.0,0,w,.01,h,P('#020202',1),0)
    with at(-w/2*knob,-.02,0,-open_*knob), at(w/2*knob,0,0):
        t=.05; box(0,0,.01,w-.01,t,h-.015,m,.004)
        ps=[(-.21,.16,.34,.62),(.21,.16,.34,.62),(-.21,.92,.34,.98),(.21,.92,.34,.98)]
        for px,pz,pw,ph in ps:
            px*=w/.95;pw*=w/.95
            if glassy and pz>.5: box(px,-t/2-.002,pz,pw,.01,ph,P('#0b1620',.05,0,.1),0); continue
            for dx,dz,a,b in((0,0,pw,.03),(0,ph,pw,.03),(-pw/2,0,.03,ph+.03),(pw/2,0,.03,ph+.03)): box(px+dx,-t/2-.004,pz+dz,a,.03,b,m,.008)
            box(px,-t/2,pz+.07,pw-.13,.022,ph-.11,m,.012)
        kx=knob*(w/2-.08); box(kx,-t/2-.002,.94,.05,.012,.2,BRASS(),.006); lathe([(0,0),(.014,0),(.014,.035),(.03,.045),(.034,.06),(.026,.075),(0,.08)],BRASS(),kx,-t/2,1.06,20,(90,0,0)); cyl(kx,-t/2-.006,.98,.008,.006,P('#050505'),12,(90,0,0))
        if plate: box(0,-t/2-.006,1.62,.34,.012,.1,BRASS(),.004); text(plate,.06,P('#1a1006'),(0,-t/2-.016,1.67))
def window(w=1.2,h=1.7,z=.75,curt=None,sky=None,m=None,moonlit=True,depth=.12,rain=True,storm=60,moon=14,split=.82):
    m=m or MAHO(); f=m; sky=sky or tex_night()
    pic(0,-.004,z,w,h,imgmat(sky,1,emis=1.5))
    for s in(-1,1): box(s*(w/2+.05),-.03,z-.06,.1,.12,h+.12,f,.012)
    box(0,-.03,z+h,w+.26,.14,.12,f,.014); box(0,-.07,z-.1,w+.34,.24,.06,f,.014); box(0,-.03,z-.2,w+.2,.08,.1,f,.01)
    for x in(-w/6,w/6): box(x,-.02,z,.026,.03,h,f,.006)
    for k in(1,2,3): box(0,-.02,z+h*k/4-.013,w,.045 if k==2 else .03,.05 if k==2 else .026,f,.006)
    if rain: fx('rain',(-w/2,0,z+h),(w/2,0,z+h),(w/2,0,z),(-w/2,0,z))
    if moon: light('AREA',(0,-.1,z+h/2),moon*2.2,'#9ab8ee',h*.8,look=(0,-2,z+h/2-.7),sx=w*.8)
    if storm: light('AREA',(0,-.1,z+h/2),storm*6,'#cfe0ff',h*.8,'storm',look=(0,-2,z+h/2-.6),sx=w*.8)
    if curt:
        c=P(curt,.85,0,.25,5,0,0,0,0,.4); rz=z+h+.28
        for s in(-1,1): cloth(s*(w/2+.12),-.16,.03,w*.62,rz-.05,c,6,.045,(.42,.42,s)); tube([(s*(w/2-.02),-.23,rz*.42),(s*(w/2+.16),-.27,rz*.42-.03),(s*(w/2+.36),-.14,rz*.42)],.018,BRASS())
        cyl(-w/2-.55,-.16,rz,.022,w+1.1,BRASS(),16,(0,90,0))
        for s in(-1,1): sph(s*(w/2+.58),-.16,rz,.05,BRASS())
        cloth(0,-.2,rz-.3,w+.95,.32,c,14,.03)
def tex_night():
    def f(im,d):
        W,H=im.size; n=noise2(W,H,2.5,11,6); y=np.linspace(0,1,H)[:,None]; x=np.arange(W)[None]; a=np.stack([.03+.10*n+.02*y,.05+.13*n+.05*y,.11+.2*n+.08*y],-1); md=np.hypot(x-W*.64,(y-.24)*H); a+=np.clip(1-(md-20)/2,0,1)[...,None]*np.array([.85,.85,.75])*(.7+.3*n[...,None]); a+=np.exp(-md/40)[...,None]*np.array([.12,.15,.2])
        im.paste(Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))); r=np.random.default_rng(4)
        for i in range(16):
            X=r.random()*W;hh=H*(.12+.2*r.random())
            for k in range(7): t=k/7; d.polygon([(X-hh*.28*(1-t),H-hh*t),(X+hh*.28*(1-t),H-hh*t),(X,H-hh*(t+.3))],fill=(5,8,11))
    return tex('night',f,(384,512))
def fireplace(w=1.7,h=1.25,m=None,lit=True,hearth=True):
    m=m or MAHO('x'); br=brick('#6a3a2a','#4a2820','#1c1614',.22,.075,.007,.9,rot=(math.pi/2,0,0)); d=.36; ow,oh=w*.52,h*.62
    for s in(-1,1): box(s*(ow/2+(w-ow)/4),-d/2,0,(w-ow)/2,d,h,br,.004)
    box(0,-d/2,oh,ow,d,h-oh,br,.004); box(0,-.02,0,ow,.02,oh,P('#0c0908',1),0)
    for s in(-1,1): box(s*(w/2-.09),-d-.03,0,.2,.08,h,m,.012); box(s*(w/2-.09),-d-.045,0,.24,.1,.16,m,.012); box(s*(w/2-.09),-d-.045,h-.2,.24,.1,.08,m,.012)
    box(0,-d-.03,h-.12,w+.02,.08,.12,m,.01); box(0,-d/2-.05,h,w+.3,d+.2,.07,m,.018); box(0,-d/2-.03,h-.04,w+.16,d+.12,.05,m,.012)
    if hearth: box(0,-d-.3,0,w+.2,.62,.05,P('#4a4644',.6,0,.3,8,.2),.012)
    for x in(-.25,.25): 
        lathe([(0,0),(.03,0),(.015,.04),(.022,.12),(.012,.2),(.03,.26),(.02,.3),(0,.31)],IRON(),x,-d+.02,.05); tube([(x,-d+.02,.1),(x,-.08,.1)],.012,IRON())
    lg=P('#3a2214',.95,0,.5,9,.6)
    for x,y,z,r,rz in((0,-.12,.15,.055,3),(0,-.24,.15,.05,-4),(.02,-.18,.24,.05,8)): cyl(x-.3,y,z,r,.6,lg,14,(0,90,rz))
    if lit:
        for i in range(26): sph(RNG.uniform(-.28,.28),RNG.uniform(-.28,-.06),.06+RNG.random()*.03,.02+RNG.random()*.02,emit('#ff4a10',5),n=8)
        fx('fire',(-ow*.36,-.2,.13),(ow*.36,-.2,.13),(ow*.36,-.2,oh*.92),(-ow*.36,-.2,oh*.92)); light('AREA',(0,-.26,.3),60,'#ffa05c',.3,'fire',look=(0,-2.5,.35),sx=ow*.7); light('POINT',(0,-d-.45,.55),20,'#ffa868',.2,'fire')
def candle(x,y,z,h=.14,r=.013,lit=True,e=5,holder=True,g='fire'):
    if holder: lathe([(0,0),(.055,0),(.06,.008),(.05,.016),(.012,.022),(.012,.04),(.022,.05),(.018,.06),(0,.06)],BRASS(),x,y,z); z+=.05
    lathe([(0,0),(r,0),(r,h-.005),(r*.8,h),(0,h-.004)],WAX(),x,y,z,16); cyl(x,y,z+h-.004,.0018,.014,P('#0a0a0a',1),6)
    if lit: fx('flame',(x,y,z+h+.012)); sph(x,y,z+h+.022,.007,emit('#ffcf70',18),sz=2.2,n=10); light('POINT',(x,y,z+h+.05),e,'#ffc484',.03,g)
def bookshelf(w=1.4,h=2.3,d=.34,shelves=6,m=None,skip=None):
    m=m or MAHO(); mx=MAHO('x'); t=.04
    for s in(-1,1): box(s*(w/2-t/2),-d/2,0,t,d,h,m)
    box(0,-.01,0,w,.02,h,m,0); box(0,-d/2,0,w,d,.1,mx); box(0,-d/2-.02,h,w+.1,d+.08,.06,mx,.014); box(0,-d/2-.01,h-.08,w+.04,d+.04,.09,mx,.01)
    cols=['#5b1a18','#1d3350','#26422a','#6b4a1c','#3d2140','#2a2624','#7a6438','#1c4343','#702c1c','#443018']; sh=(h-.2)/shelves
    for i in range(shelves):
        z=.1+i*sh; box(0,-d/2,z-.02,w-t*2,d-.02,.026,mx,.004); x=-w/2+t+.01
        while x<w/2-t-.05:
            bw=RNG.uniform(.022,.058); bh=min(sh-.05,RNG.uniform(.55,.92)*sh); bd=RNG.uniform(.17,.24)
            if skip and skip(i,x,bw): x+=bw; continue
            if RNG.random()<.05: x+=RNG.uniform(.05,.14); continue
            c=RNG.choice(cols); cm=P(c,.55,0,.25,16); lean=RNG.choice([0]*9+[8]); 
            box(x+bw/2+(lean*.004),-d+bd/2+.05,z+.006,bw-.002,bd,bh,cm,.004,(0,lean,0)); 
            if RNG.random()<.65:
                for q in(.16,.82): box(x+bw/2+(lean*.004)+(q-.5)*bh*math.sin(math.radians(lean)),-d+.049,z+.006+bh*q,bw,.003,.007,BRASS(),0,(0,lean,0))
            x+=bw+(0 if not lean else .05)
def turned(x,y,z,h,r,m): lathe([(0,0),(r*.7,0),(r*.8,h*.05),(r*.5,h*.1),(r*.75,h*.2),(r*1.05,h*.42),(r*.8,h*.62),(r*.5,h*.7),(r*.95,h*.76),(r*.6,h*.8),(r,h*.84),(r,h),(0,h)],m,x,y,z,20)
def desk(w=1.7,d=.85,h=.78,m=None):
    m=m or MAHO('x'); v=MAHO(); box(0,0,h-.045,w,d,.045,m,.014); box(0,0,h-.002,w-.16,d-.16,.006,P('#1d3a2a',.55,0,.2,12),0); box(0,0,h-.09,w-.06,d-.06,.05,m,.006)
    for s in(-1,1):
        x=s*(w/2-.27); box(x,0,.06,.46,d-.08,h-.15,v,.008); box(x,0,0,.5,d-.04,.07,v,.01)
        for k in range(3): z=.12+k*.2; box(x,-(d-.08)/2-.008,z,.4,.02,.18,m,.008); torus(x,-(d-.08)/2-.03,z+.085,.026,.005,BRASS(),(90,0,0),20); sph(x,-(d-.08)/2-.022,z+.115,.009,BRASS(),n=12)
    box(0,-(d-.08)/2-.004,h-.16,w-1.02,.02,.09,m,.006); box(0,d/2-.08,.1,w-.9,.03,h-.2,v,.004)
def table(w,d,h=.75,m=None,leg=.05,cloth_=None):
    m=m or MAHO('x'); box(0,0,h-.035,w,d,.035,m,.012); box(0,0,h-.12,w-.16,d-.16,.09,m,.006)
    for a in(-1,1):
        for b in(-1,1): turned(a*(w/2-.11),b*(d/2-.11),0,h-.05,leg,MAHO())
    if cloth_: 
        c=P(cloth_,.9,0,.06,5,.05); box(0,0,h+.001,w*.98,d+.03,.008,c,.003)
        for s in(-1,1): 
            with at(0,s*(d/2+.02),h-.24,0 if s<0 else 180): cloth(0,0,0,w*.98,.25,c,16,.012)
def chair(m=None,seat='#6a1c1c'):
    m=m or MAHO(); s=P(seat,.8,0,.2,8,.1,0,0,0,.4)
    for x in(-.2,.2): turned(x,-.2,0,.44,.022,m); tube([(x,.2,0),(x,.2,.46),(x*.95,.25,.8),(x*.9,.3,1.06)],.02,m)
    box(0,0,.42,.47,.46,.05,m,.012); box(0,-.01,.455,.42,.4,.05,s,.022,seg=3)
    for z,w in((1.0,.44),(.66,.4)): box(0,.29 if z>.9 else .235,z,w,.03,.07,m,.012,(-8,0,0))
    for x in(-.1,0,.1): tube([(x,.24,.7),(x*1.1,.29,1.02)],.011,m)
def armchair(c='#1f4a34'):
    l=P(c,.42,0,.3,7,.25,.2); wd=MAHO(); box(0,0,.16,.78,.74,.2,l,.06,seg=4); box(0,-.04,.34,.56,.62,.15,l,.06,seg=4); box(0,.31,.3,.74,.2,.82,l,.08,(-7,0,0),4)
    for s in(-1,1): box(s*.36,-.03,.2,.19,.74,.42,l,.07,seg=4); cyl(s*.36,-.42,.6,.1,.7,l,20,(-90,0,0)); box(s*.33,.24,.72,.14,.22,.38,l,.06,(-7,0,s*-12),4)
    for x in(-.2,-.07,.07,.2):
        for z in(.68,.84,1.0): sph(x+(.065 if z==.84 else 0),.185+(z-.6)*.12,z,.012,BRASS(),n=10)
    for a in(-1,1):
        for b in(-1,1): lathe([(0,0),(.02,0),(.035,.1),(.03,.17),(0,.17)],wd,a*.32,b*.3,0,14)
def sofa(c='#5a2a3a',w=1.9): 
    l=P(c,.85,0,.25,7,.2,0,0,0,.4); box(0,0,.16,w,.8,.22,l,.06,seg=4)
    for i in(-1,0,1): box(i*(w-.4)/3,-.04,.36,(w-.42)/3,.64,.16,l,.06,seg=4)
    box(0,.32,.3,w,.2,.7,l,.09,(-7,0,0),4)
    for s in(-1,1): box(s*(w/2-.08),-.03,.2,.2,.8,.45,l,.08,seg=4)
def frame(w,h,img,m=None,t=.07,depth=.045,rough=.45):
    """facing -y, centred at origin"""
    m=m or P('#8a6424',.4,.85,.3,18,.25); pic(0,-depth*.6,-h/2,w,h,imgmat(img,rough))
    for z,s in((h/2,1),(-h/2,-1)): box(0,-depth/2,z+s*t/2-t/2,w+t*2,depth,t,m,.014); box(0,-depth*.75,z+s*t*.12-t*.12,w+t*.3,depth*.9,t*.24,m,.006)
    for s in(-1,1): box(s*(w/2+t/2),-depth/2,-h/2-t/2,t,depth,h+t,m,.014); box(s*(w/2+t*.12),-depth*.75,-h/2,t*.24,depth*.9,h,m,.006)
def rug(x,y,w,d,img,rz=0): 
    with at(x,y,.008,rz): sheet(0,0,.006,w,d,imgmat(img,.95)); box(0,0,-.006,w,d,.01,P('#2a1a14',1),0)
def bed(w=1.7,l=2.1,c='#26406a',canopy=False,m=None):
    m=m or MAHO(); mx=MAHO('x'); q=P(c,.85,0,.2,5,.12,0,0,0,.5); wh=P('#cfc8b8',.9,0,.08,5,.08)
    # head at y=0 (wall), foot toward -y
    box(0,-.05,0,w+.1,.08,1.35,m,.02); poly([(-w/2-.05,0),(w/2+.05,0),(w/2+.05,.08)]+[(math.cos(t)*(w/2+.05),.08+math.sin(t)*.3) for t in [math.pi*i/20 for i in range(1,20)]]+[(-w/2-.05,.08)],.07,mx,(0,-.05,1.34),(90,0,0),.012)
    for x in(-.5,0,.5): box(x*w*.6,-.1,.7,w*.24,.02,.5,mx,.012)
    box(0,-l,0,w+.1,.07,.75,m,.02); box(0,-l,.74,w+.16,.11,.05,mx,.014)
    for s in(-1,1):
        box(s*(w/2+.01),-l/2,.22,.05,l,.22,m,.01)
        for y in(-.05,-l): lathe([(0,0),(.05,0),(.05,.3),(.035,.36),(.05,.5),(.035,.8),(.05,.86),(.05,.98),(.025,1.02),(.05,1.09),(.03,1.15),(0,1.16)] if not canopy else [(0,0),(.05,0),(.05,.3),(.03,.36),(.045,.8),(.03,1.2),(.04,1.7),(.03,2.2),(.045,2.28),(0,2.28)],m,s*(w/2+.03),y,0,16)
    box(0,-l/2,.36,w-.04,l-.12,.26,wh,.05,seg=3); box(0,-l*.6,.42,w+.02,l*.75,.25,q,.06,seg=4); box(0,-l*.27,.645,w+.0,.22,.04,wh,.018)
    for s in(-1,1): cu=box(s*w*.24,-.34,.62,w*.42,.42,.16,wh,.075,(14,0,s*3),4)
    if canopy:
        box(0,-l/2-.02,2.26,w+.2,l+.14,.08,mx,.02)
        for s in(-1,1): 
            for y in(-.12,-l+.02): cloth(s*(w/2+.02),y,.1,.5,2.16,q,5,.04,(.45,.35,-s*0),(0,0,90))
        cloth(0,-l-.08,2.02,w+.2,.28,q,16,.02)
def nightstand(m=None):
    m=m or MAHO('x'); box(0,0,.1,.44,.38,.5,MAHO(),.008); box(0,0,.6,.5,.44,.035,m,.012)
    for z in(.14,.37): box(0,-.195,z,.38,.02,.19,m,.01); sph(0,-.22,z+.1,.016,BRASS(),n=14)
    for a in(-1,1):
        for b in(-1,1): lathe([(0,0),(.018,0),(.03,.1),(0,.1)],m,a*.18,b*.15,0,12)
def wardrobe(w=1.2,h=2.1,d=.55,m=None,open_=0):
    m=m or MAHO(); mx=MAHO('x'); box(0,-d/2,.08,w,d,h-.08,m,.01) if not open_ else None
    if open_:
        for s in(-1,1): box(s*(w/2-.015),-d/2,.08,.03,d,h-.08,m,.006)
        box(0,-.015,.08,w,.03,h-.08,P('#120a06'),0); box(0,-d/2,.08,w,d,.04,mx); box(0,-d/2,h-.04,w,d,.04,mx)
    box(0,-d/2-.02,0,w+.08,d+.06,.1,mx,.014); box(0,-d/2-.03,h,w+.14,d+.1,.07,mx,.018); poly([(-w/2,0),(w/2,0)]+[(w/2*math.cos(t),.16*math.sin(t)) for t in [math.pi*i/16 for i in range(1,16)]],.05,mx,(0,-d-.02,h+.07),(90,0,0),.01)
    for s in(-1,1):
        with at(s*w/2,-d-.012,0,s*open_), at(-s*w/4,0,0):
            box(0,0,.14,w/2-.015,.03,h-.2,m,.006)
            for z,hh in((.24,.5),(.86,h-1.12)):
                for dx,dz,a,b in((0,0,w/2-.16,.025),(0,hh,w/2-.16,.025),(-(w/4-.08),0,.025,hh+.025),((w/4-.08),0,.025,hh+.025)): box(dx,-.018,z+dz,a,.022,b,mx,.008)
                box(0,-.012,z+.06,w/2-.28,.02,hh-.1,m,.01)
            lathe([(0,0),(.01,0),(.01,.02),(.018,.03),(.012,.04),(0,.042)],BRASS(),-s*(w/4-.045),-.016,1.02,14,(90,0,0))
def clock(m=None,openp=False):
    m=m or MAHO(); mx=MAHO('x'); box(0,-.17,0,.6,.34,.5,m,.014); box(0,-.17,.0,.68,.4,.1,mx,.014); box(0,-.16,.5,.44,.26,1.05,m,.01); box(0,-.17,.48,.62,.36,.05,mx,.014); box(0,-.17,1.5,.6,.36,.05,mx,.014); box(0,-.17,1.55,.56,.32,.56,m,.012); box(0,-.17,2.1,.66,.4,.05,mx,.014)
    for s in(-1,1): poly([(0,0),(.27,0),(.27,.05),(.2,.12),(.12,.2),(.05,.22),(.02,.16),(0,.1)] if s>0 else [(0,0),(0,.1),(-.02,.16),(-.05,.22),(-.12,.2),(-.2,.12),(-.27,.05),(-.27,0)],.06,mx,(s*.04,-.33,2.15),(90,0,0),.008); lathe([(0,0),(.03,0),(.02,.03),(.035,.07),(.02,.11),(.008,.17),(0,.18)],BRASS(),s*.29,-.31,2.15,14)
    lathe([(0,0),(.03,0),(.02,.04),(.04,.09),(.02,.14),(.008,.22),(0,.23)],BRASS(),0,-.31,2.2,14)
    for s in(-1,1): lathe([(0,0),(.022,0),(.014,.04),(.018,.25),(.014,.46),(.022,.5),(0,.5)],BRASS(),s*.26,-.34,1.58,14)
    cyl(0,-.33,1.83,.215,.012,BRASS(),48,(90,0,0)); cyl(0,-.343,1.83,.195,.006,P('#e2d8b8',.5),48,(90,0,0))
    for k in range(12): a=k*math.pi/6; box(math.sin(a)*.165,-.351,1.83+math.cos(a)*.165-.016,.012 if k%3 else .018,.004,.032,P('#120c08'),0,(0,math.degrees(a),0))
    if not openp:
        for dx,dz,a,b in((0,.56,.34,.03),(0,1.44,.34,.03),(-.17,.56,.03,.91),(.17,.56,.03,.91)): box(dx,-.296,dz,a,.03,b,mx,.008)
    else: 
        with at(-.185,-.3,0,-105): 
            for dx,dz,a,b in((.17,.56,.34,.03),(.17,1.44,.34,.03),(0,.56,.03,.91),(.34,.56,.03,.91)): box(dx,0,dz,a,.03,b,mx,.008)
    box(0,-.291,.58,.32,.004,.87,P('#0a0604',.8),0); tube([(0,-.31,1.42),(0,-.31,.8)],.006,BRASS()); lathe([(0,0),(.075,.002),(.08,.008),(.05,.018),(0,.022)],BRASS(),0,-.3,.8,32,(90,0,0))
    for s in(-1,1): cyl(s*.09,-.31,1.0,.022,.22,BRASS(),16); tube([(s*.09,-.31,1.22),(s*.09,-.31,1.43)],.003,BRASS())
def piano(m=None):
    m=m or P('#14100f',.18,0,.2,4,0,.9); w=1.5; box(0,-.2,.0,w,.36,1.22,m,.012); box(0,-.21,1.22,w+.06,.42,.035,m,.014); box(0,-.5,.62,w,.32,.12,m,.014); box(0,-.4,.0,w-.1,.05,.62,m,.008)
    for s in(-1,1): box(s*(w/2-.03),-.5,.6,.06,.34,.27,m,.02); lathe([(0,0),(.05,0),(.035,.04),(.05,.15),(.035,.4),(.05,.55),(.05,.62),(0,.62)],m,s*(w/2-.06),-.6,0,18)
    ww=(w-.14)/36
    for i in range(36): box(-w/2+.07+ww*(i+.5),-.54,.742,ww-.002,.2,.016,P('#e8e0c8',.25,0,.06),.002)
    for i in range(35):
        if i%7 not in(2,6): box(-w/2+.07+ww*(i+1),-.5,.755,ww*.55,.12,.02,P('#0a0a0a',.25),.003)
    box(0,-.39,.76,w-.12,.02,.1,P('#5a1418',.9),0)
    box(0,-.405,.9,.62,.02,.24,m,.006); box(0,-.43,.89,.66,.06,.015,m,.004)
    for s in(-1,1):
        for zz in(.94,1.1): box(s*(w/2-.3),-.39,zz,.26,.01,.012,BRASS(),0)
        tube([(s*(w/2-.17),-.39,1.0),(s*(w/2-.17),-.5,.98),(s*(w/2-.17),-.52,1.03)],.007,BRASS()); 
def pstool():
    m=MAHO(); lathe([(0,0),(.17,0),(.185,.02),(.185,.05),(.16,.08),(0,.085)],P('#5a1418',.8,0,.2,8,.1,0,0,0,.4),0,0,.46); lathe([(0,0),(.035,0),(.03,.2),(.05,.3),(.12,.32),(0,.32)],m,0,0,.15)
    for k in range(3): a=k*2.094+.5; tube([(0,0,.22),(.12*math.cos(a),.12*math.sin(a),.16),(.2*math.cos(a),.2*math.sin(a),.01)],.018,m)
def lampoil(x,y,z,col='#7a2a20',lit=True,e=16):
    lathe([(0,0),(.075,0),(.08,.015),(.03,.035),(.025,.06),(.075,.1),(.08,.14),(.05,.18),(.03,.19),(0,.19)],BRASS(),x,y,z,28); 
    o=lathe([(.03,.19),(.055,.23),(.06,.28),(.035,.36),(.03,.46)],glass('#fff4dc',.05,.18),x,y,z,28); o['thru']=1; o.visible_shadow=False
    if lit: sph(x,y,z+.255,.016,emit('#ffc860',26),sz=1.8,n=12); fx('glow',(x,y,z+.27)); light('POINT',(x,y,z+.3),e,'#ffcc90',.05,'fire')
def vase(x,y,z,c='#23406a',s=1,fl=False): 
    lathe([(0,0),(.05*s,0),(.06*s,.02*s),(.1*s,.12*s),(.09*s,.2*s),(.045*s,.27*s),(.05*s,.31*s),(.06*s,.32*s),(.045*s,.31*s),(.04*s,.27*s)],P(c,.12,0,.35,12,0,.6),x,y,z,28)
    if fl:
        for i in range(9): a=RNG.random()*6.3; r=RNG.uniform(.03,.12)*s; h=RNG.uniform(.42,.6)*s; tube([(x,y,z+.28*s),(x+r*.4*math.cos(a),y+r*.4*math.sin(a),z+h*.8),(x+r*math.cos(a),y+r*math.sin(a),z+h)],.003*s,P('#3a4424')); rock(x+r*math.cos(a),y+r*math.sin(a),z+h,.03*s,P(RNG.choice(['#7a5a50','#8a7a60','#6a3a40']),.9),seed=i,sub=2,amt=.5)
def bottle(x,y,z,c='#1e3a1e',s=1): lathe([(0,0),(.036*s,0),(.038*s,.01),(.038*s,.15*s),(.014*s,.21*s),(.013*s,.27*s),(.016*s,.275*s),(.016*s,.29*s),(0,.29*s)],P(c,.08,0,.1,6,0,.7),x,y,z,20); lathe([(.0385*s,.05*s),(.0385*s,.12*s)],PAPER(),x,y,z,20)
def jar(x,y,z,c='#7a8a4a',s=1,inside=None):
    lathe([(0,0),(.05*s,0),(.052*s,.15*s),(.04*s,.17*s),(0,.17*s)],P(c,.05,0,.2,9,0,.8),x,y,z,22); lathe([(0,0),(.046*s,0),(.046*s,.02*s),(0,.022*s)],IRON(),x,y,z+.17*s,20)
    if inside: rock(x,y-.03*s,z+.07*s,.03*s,P(inside,.4),seed=int(x*50),sub=3)
def sconce(x,z,lit=True,e=14):
    with at(x,0,z): 
        lathe([(0,0),(.05,0),(.055,.01),(.03,.02),(0,.022)],BRASS(),0,0,0,24,(90,0,0)); tube([(0,-.01,0),(0,-.1,-.04),(0,-.15,.0),(0,-.15,.04)],.009,BRASS()); lathe([(0,0),(.045,.012),(.05,.02),(.015,.02),(0,.02)],BRASS(),0,-.15,.03); candle(0,-.15,.045,.13,lit=lit,e=e,holder=False)
def tubbath(c='#e8e4d8',water=None,rust=False):
    m=P(c,.12,0,.05 if not rust else .3,3,0,.6); L=1.6
    def sh(prof,mm,o=0): lathe(prof,mm,0,0,.16,48,(0,0,0),True,2.1,1)
    lathe([(0,0),(.2,.0),(.29,.07),(.345,.25),(.375,.42),(.4,.435),(.4,.455),(.375,.46),(.36,.44),(.33,.26),(.27,.1),(.18,.045),(0,.04)],m,0,0,.16,56,(0,0,0),True,2.1,1)
    for a in(-1,1):
        for b in(-1,1): tube([(a*.5,b*.2,.2),(a*.58,b*.27,.12),(a*.56,b*.28,.05),(a*.6,b*.32,.02)],.028,BRASS()); sph(a*.6,b*.32,.03,.035,BRASS())
    if water: lathe([(0,0),(.35,0)],P(water,.02,0,.1,3,.06,0),0,0,.55,48,(0,0,0),True,2.1,1)
    for s in(-1,1): tube([(.78,s*.07,0),(.78,s*.07,.72)],.012,BRASS()); lathe([(0,0),(.03,0),(.03,.015),(0,.02)],PORC(),.78,s*.07,.74)
    tube([(.78,-.07,.66),(.78,.07,.66)],.012,BRASS()); tube([(.78,0,.66),(.72,0,.7),(.66,0,.66)],.014,BRASS())
def basin(c='#e8e4d8'):
    m=P(c,.12,0,.05,3,0,.6); lathe([(0,0),(.16,0),(.15,.03),(.08,.08),(.07,.4),(.09,.6),(.12,.66),(0,.66)],m,0,-.22,0); lathe([(0,0),(.12,0),(.24,.1),(.28,.15),(.29,.165),(.28,.175),(.24,.165),(.18,.1),(.05,.05),(0,.05)],m,0,-.25,.64,40,(0,0,0),True,1.1,.85); box(0,-.04,.76,.6,.09,.07,m,.02)
    for s in(-1,1): lathe([(0,0),(.014,0),(.014,.04),(.028,.045),(.028,.055),(0,.06)],BRASS(),s*.14,-.06,.83)
    tube([(0,-.06,.82),(0,-.07,.93),(0,-.16,.94),(0,-.18,.89)],.012,BRASS())
def toilet():
    m=P('#e8e4d8',.12,0,.05,3,0,.6); lathe([(0,0),(.13,0),(.12,.05),(.09,.15),(.12,.27),(.19,.38),(.2,.4),(.17,.4),(.12,.3),(0,.25)],m,0,-.36,0,36,(0,0,0),True,.95,1.15); lathe([(.12,0),(.2,0),(.205,.015),(.19,.025),(.13,.025),(.12,.012)],OAK('x'),0,-.36,.4,36,(0,0,0),True,.95,1.15)
    box(0,-.1,1.75,.5,.2,.3,OAK('x'),.012); tube([(0,-.08,1.75),(0,-.08,.36)],.02,BRASS()); tube([(.2,-.1,1.78),(.2,-.18,1.7),(.2,-.18,1.1)],.004,BRASS()); lathe([(0,0),(.016,.01),(.014,.07),(0,.08)],PORC(),.2,-.18,1.02)
def stairs(n=14,w=1.5,run=.27,rise=.185,m=None,rail=(-1,1),runner='#6a1a1c'):
    """rises toward +y from y=0"""
    m=m or MAHO('x'); r=P(runner,.95,0,.2,12,.1)
    for i in range(n):
        box(0,(i+.5)*run+.0,0,w,run,(i+1)*rise-.03,P('#5a4030',.6),0) if False else None
        box(0,(i+.5)*run-.02,(i+1)*rise-.035,w+.04,run+.05,.035,m,.01); box(0,i*run+.02,i*rise,w,.02,rise-.03,DARK('x'),0)
        box(0,(i+.5)*run-.025,(i+1)*rise-.034,w*.58,run+.056,.037,r,.008); box(0,i*run+.005,i*rise+.002,w*.58,.02,rise,r,0)
    for s in rail:
        x=s*(w/2-.03); H=.86; tube([(x,-.05,rise+H-.02),(x,n*run,n*rise+H+rise)],.034,m)
        for i in range(n):
            for q in(.25,.75): lathe([(0,0),(.018,0),(.012,.1),(.02,.35),(.01,.55),(.016,.7),(.016,H+q*rise),(0,H+q*rise)],MAHO(),x,(i+q)*run,(i+1)*rise,10)
        lathe([(0,0),(.09,0),(.09,.2),(.06,.24),(.075,.5),(.05,.9),(.08,.96),(.08,1.1),(.05,1.13),(.1,1.22),(.07,1.32),(0,1.34)],MAHO(),x,-.05,0,24)
        poly([(-.04,0),(n*run,n*rise),(n*run,n*rise-.4),(.3,0)],.05,MAHO('y'),(s*(w/2+.02),0,0),(90,0,90),.003)
def tree(x,y,z,h,m,seed=1,depth=6,lean=(0,0),r0=None):
    r=random.Random(seed)
    def br(p,d,l,rad,k):
        if k==0 or rad<.004: return
        pts=[p]; q=p.copy(); dd=d.copy()
        for i in range(4): dd=(dd+Vector((r.uniform(-.25,.25)+lean[0],r.uniform(-.25,.25)+lean[1],r.uniform(-.1,.12)))).normalized(); q=q+dd*l/4; pts.append(q.copy())
        tube([tuple(v) for v in pts],rad,m,taper=(1,.62))
        for i in range(r.choice([2,3]) if k>1 else 0): a=(dd+Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.2,.6)))*.8).normalized(); br(pts[r.choice([3,4,4])],a,l*r.uniform(.6,.82),rad*.6,k-1)
    br(Vector((x,y,z)),Vector((0,0,1)),h*.36,r0 or h*.045,depth)
def lathe_figure(coat,hat=None,h=1.72): pass
