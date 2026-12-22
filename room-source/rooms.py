from furn import *
MOON='#8fb0e8'
def fill(W,D,H,e=1,warm='#ffe2c0',cool='#b4c4ec'):
    light('AREA',(0,D*.45,H-.2),75*e,warm,2.6); light('AREA',(0,.25,2.1),34*e,cool,2.2,look=(0,D,.9))
def puzzlebox(closed=True):
    m=MAHO('x'); box(0,0,0,.34,.22,.17,m,.01)
    for z in(.012,.15): box(0,0,z,.346,.226,.008,BRASS(),.002)
    for a in(-1,1):
        for b in(-1,1): box(a*.163,b*.103,0,.022,.022,.172,BRASS(),.004)
    lathe([(0,0),(.034,0),(.034,.006),(.028,.01),(0,.01)],BRASS(),0,-.11,.085,28,(90,0,0)); sym3d('eye',.02,.004,P('#1a1006'),(0,-.123,.085),(90,0,0)); sym3d('star',.05,.004,BRASS(),(0,0,.172))
def R_study():
    W,D,H=5.4,4.8,2.95; EXPO[0]=.5
    room(W,D,H,wallpaper('damask','dam_plum','#4a2238','#7a4258','#a06a70'),planks(),MAHO(),1.0,gaps={'back':[(-1.0,1.0)],'left':[(-1.0,1.0)]})
    rug(0,2.3,3.4,2.3,rugtex('rug_red','#6e1a1e','#1c2036','#c09a50','#b8a888'))
    with at(-.2,D,0), hot('window'): window(1.3,1.75,.78,'#6a1a20')
    with at(-W/2,2.55,0,90): 
        with hot('fire'): fireplace(1.75,1.28)
        with hot('photo'):
            with at(-.45,-.3,1.52,8,-8): frame(.2,.15,portrait('por_man2','man',5),P('#a9812f',.35,1),.02,.02)
        with hot('clutter'):
            candle(.62,-.3,1.35); candle(-.78,-.3,1.35,.1); vase(.3,-.3,1.35,'#2a4a5a',.8)
        with hot('seascape'):
            with at(0,-.01,2.12): frame(.95,.66,seascape('sea1',1))
    with at(-W/2+.95,3.72,0,-20,0,0,1.12), hot('poker'):
        lathe([(0,0),(.1,0),(.1,.015),(.015,.03),(.015,.62),(.09,.63),(.09,.645),(0,.65)],IRON())
        for i,a in enumerate((.6,2.6)): tube([(.07*math.cos(a),.07*math.sin(a),.05),(.07*math.cos(a),.07*math.sin(a),.74)],.008,IRON()); sph(.07*math.cos(a),.07*math.sin(a),.76,.018,BRASS(),n=12)
        with unless('poker'): tube([(.07*math.cos(4.6),.07*math.sin(4.6),.04),(.07*math.cos(4.6),.07*math.sin(4.6),.8)],.009,IRON()); sph(.07*math.cos(4.6),.07*math.sin(4.6),.82,.02,BRASS(),n=12); tube([(.07*math.cos(4.6),.07*math.sin(4.6),.05),(.03,-.12,.05),(.02,-.12,.1)],.008,IRON())
    with at(.55,2.7,0,-7):
        with hot('desk'): desk(1.8,.9)
        z=.785
        with hot('lamp'): lampoil(.7,.2,z)
        with hot('papers'):
            sheet(-.55,.05,z+.004,.24,.32,imgmat(paper('notes1',['#Tides','Oct 11 -- 1.02','Oct 12 -- 1.50','Oct 13 -- 2.41','it is counting','it is counting','down']),.9),14); sheet(-.38,.18,z+.007,.24,.32,imgmat(paper('notes2',['#The Star','five points','five pieces','one house'],draw=lambda im,d:d.line([(200+120*math.sin(i*4*math.pi/5),380-120*math.cos(i*4*math.pi/5)) for i in range(6)],fill=(50,20,16),width=5)),.9),-9)
            bottle(-.75,.3,z,'#101828',.45); box(.42,.3,z,.05,.05,.05,P('#0c0c10',.1,0,.1,6,0,.6),.01); tube([(.42,.3,z+.03),(.47,.33,z+.15),(.55,.35,z+.27)],.006,P('#d8d4c8',.8),taper=(.4,2.4))
        with hot('journal'), unless('journal'), at(-.2,-.16,z,9): box(0,0,0,.22,.3,.035,P('#5a1a18',.6,0,.3,12,.2),.008); box(.006,0,.005,.215,.29,.026,PAPER(),.002); box(0,-.08,.034,.225,.03,.004,P('#2a1408',.6),.001); sym3d('star',.05,.003,BRASS(),(0,.04,.038))
        with hot('pbox'): 
            with at(.22,-.02,z,-14): puzzlebox()
        with at(.05,.95,0,186), hot('chair'): armchair('#5a2018')
    with at(W/2,2.4,0,-90):
        with hot('shelf'):
            for x in(-.78,.78): 
                with at(x,0,0): bookshelf(1.5,2.4,.34,6,skip=lambda i,x_,b,xx=x:(xx<0 and i==3 and .1<x_+b and x_<.24))
        with hot('liber'), unless('liber'), at(-.78+.165,-.22,1.268): box(0,0,0,.075,.24,.3,P('#0f3a30',.35,0,.4,14,.4,.5),.01); box(0,-.122,.05,.077,.004,.008,BRASS(),0); box(0,-.122,.24,.077,.004,.008,BRASS(),0); sym3d('eye',.028,.006,P('#7be0a8',.3,0,0,1,0,0,2.2),(0,-.124,.155),(90,0,0))
    with at(W/2-.55,4.25,0,-40), hot('globe'):
        for k in range(3): a=k*2.094; tube([(.22*math.cos(a),.22*math.sin(a),0),(.1*math.cos(a),.1*math.sin(a),.3),(.24*math.cos(a),.24*math.sin(a),.62)],.02,MAHO())
        torus(0,0,.62,.27,.02,BRASS()); sph(0,0,.66,.23,imgmat(tex('globe',lambda im,d:im.paste(Image.fromarray((np.where((noise2(512,256,4,9,6)>.52)[...,None],np.array([150,120,70]),np.array([40,72,84]))*(.7+.5*noise2(512,256,20,3,3)[...,None])).clip(0,255).astype('uint8'))),(512,256)),.4,uv=False,scale=1.6))
    with at(-W/2+.5,4.25,0,40), hot('skullst'): 
        lathe([(0,0),(.2,0),(.2,.05),(.12,.1),(.11,.95),(.17,1.0),(.17,1.05),(0,1.05)],P('#6a665e',.5,0,.4,6,.1)); vase(0,0,1.05,'#5a2a1a',1.1,True)
    fill(W,D,H)
    view('study',(-.15,.16,1.62),(.05,3.2,1.02),21,['poker','journal','liber'])
    with at(.55,2.7,0,-7): view('study_desk',(.02,-.72,1.42),(.04,.12,.78),30,['journal'])
    with at(W/2,2.4,0,-90): view('study_shelf',(-.45,-1.25,1.5),(-.5,0,1.35),34,['liber'])
def fanlight(r=.78):
    col=['#2c56b8','#b8262c','#1f8a56','#c8962a']; sy=['moon','star','wave','eye']
    for k in range(4):
        a0=math.pi-k*math.pi/4; pts=[(0,0)]+[(r*math.cos(a0-t*math.pi/40),r*math.sin(a0-t*math.pi/40)) for t in range(11)]
        poly(pts,.012,P(col[k],.2,0,.12,5,0,.5,.55),(0,-.02,0),(90,0,0),.001); a=a0-math.pi/8; sym3d(sy[k],r*.19,.012,emit(['#cfe2ff','#ffd8d0','#c8ffdc','#fff0b8'][k],1.6),(r*.62*math.cos(a),-.034,r*.62*math.sin(a)),(90,0,0))
    ld=P('#17120e',.5,.5)
    for k in range(5): a=math.pi*k/4; tube([(0,-.03,0),(r*math.cos(a),-.03,r*math.sin(a))],.014,ld)
    tube([(.2*r*math.cos(t),-.03,.2*r*math.sin(t)) for t in [math.pi*i/16 for i in range(17)]],.014,ld)
    ring=[((r+.0)*math.cos(t),(r+.0)*math.sin(t)) for t in [math.pi*i/30 for i in range(31)]]+[((r+.13)*math.cos(t),(r+.13)*math.sin(t)) for t in [math.pi*(30-i)/30 for i in range(31)]]
    poly(ring,.1,MAHO('x'),(0,-.05,0),(90,0,0),.012); box(0,-.05,-.09,2*r+.3,.1,.09,MAHO('x'),.012)
def chandelier(x,y,z,lit=True,e=9):
    with at(x,y,z):
        lathe([(0,0),(.05,.02),(.08,.1),(.04,.2),(.06,.3),(.02,.42),(0,.43)],BRASS()); tube([(0,0,.4),(0,0,2.5)],.008,BRASS())
        for k in range(8):
            a=k*math.pi/4; c,s=math.cos(a),math.sin(a); tube([(.05*c,.05*s,.12),(.25*c,.25*s,-.06),(.48*c,.48*s,-.02),(.52*c,.52*s,.1)],.011,BRASS()); candle(.52*c,.52*s,.08,.12,lit=lit,e=e)
def coatstand():
    m=MAHO(); lathe([(0,0),(.05,0),(.03,.1),(.022,.8),(.03,1.0),(.02,1.7),(.035,1.78),(0,1.82)],m)
    for k in range(4): a=k*math.pi/2+.4; c,s=math.cos(a),math.sin(a); tube([(0,0,.3),(.14*c,.14*s,.1),(.25*c,.25*s,.01)],.016,m); tube([(0,0,1.55),(.13*c,.13*s,1.58),(.17*c,.17*s,1.7)],.013,m)
    c=P('#3c4238',.9,0,.25,8,.2); lathe([(0,.0),(.24,0),(.22,.3),(.19,.7),(.15,.92),(.05,1.0),(0,1.0)],c,.1,-.1,.62,26,(0,4,0),True,.9,.55); lathe([(0,0),(.17,0),(.17,.012),(.095,.02),(.09,.12),(.05,.14),(0,.13)],P('#1e1a18',.8),-.05,.02,1.76)
def painting_wall(x,z,w,h,img,hid,**k):
    with at(x,-.01,z), hot(hid): frame(w,h,img,**k)
def R_foyer():
    W,D,H=7.4,9.2,5.6; EXPO[0]=.55; wp=wallpaper('damask','dam_green','#26463a','#4f7358','#7a9468')
    room(W,D,H,wp,check('#d8d0bc','#1c1a1e',.62),MAHO(),1.1)
    rug(-.7,3.6,2.0,5.4,rugtex('rug_red','#6e1a1e','#1c2036','#c09a50','#b8a888'))
    with at(-W/2,4.3,0,90), hot('d_study'): door(plate='STUDY')
    with at(-W/2,7.0,0,90), hot('d_den'): door(plate='DEN')
    with at(-2.75,D,0), hot('d_dining'): door(plate='DINING')
    with at(-W/2,2.9,0,90): sconce(0,1.9)
    with at(-W/2,5.65,0,90): sconce(0,1.9); painting_wall(0,2.75,.6,.75,portrait('por_man','man',2),'josiah')
    with at(W/2,4.6,0,-90): sconce(0,1.9)
    with at(W/2,1.5,0,-90): sconce(0,1.9)
    with at(1.55,3.7,0), hot('stairs'): stairs(16,1.9)
    box(0,D-.75,2.8,W,1.5,.18,MAHO('x'),.01)
    for i in range(18): lathe([(0,0),(.018,0),(.012,.1),(.024,.4),(.01,.6),(.018,.86),(0,.86)],MAHO(),-W/2+.2+i*.23,D-1.45,2.98,10)
    tube([(-W/2,D-1.45,3.86),(.5,D-1.45,3.86)],.034,MAHO('x'))
    with at(-1.15,D-.02,0):
        with hot('clock'):
            with unless('pz_clock'): clock()
            with only('pz_clock'): clock(openp=True)
    with at(-1.85,D,0): sconce(0,1.85)
    with at(-.35,D,0): sconce(0,1.85)
    with hot('chand'): chandelier(-.7,3.4,3.35,e=14)
    # front wall
    with at(-.0,0,0,180):
        with hot('d_garden'):
            for s in(-1,1):
                with at(s*.49,0,0): door(w=.94,knob=-s)
        with hot('fan'), at(0,-.03,2.45): fanlight(.86)
        for s in(-1,1): 
            with at(s*2.35,0,0), hot('fwin'): window(.9,1.9,.75,'#24503c',moon=10)
        with at(1.38,-.4,0), hot('coat'): coatstand()
        with at(-1.38,-.3,0), hot('ustand'): lathe([(0,0),(.13,0),(.15,.05),(.14,.5),(.16,.53),(.13,.53),(.12,.06),(0,.06)],BRASS()); tube([(.03,0,.1),(-.05,.02,.95),(-.1,.03,1.0),(-.14,.03,.93)],.012,DARK()); tube([(-.03,.03,.1),(.07,.0,.9)],.03,P('#16161c',.9),taper=(.4,1.2))
    fill(W,D,3.4,1.5); light('AREA',(-.5,5,5.2),130,'#ffe2c0',3)
    view('foyer',(-.95,.3,1.65),(.05,6,1.55),19,['pz_clock'])
    view('foyer2',(-.1,5.6,1.7),(0,0,1.75),23,[])
    view('foyer_fan',(0,2.35,2.1),(0,0,2.72),30,[])
def fishtrophy():
    m=P('#4f7a76',.3,0,.4,14,.35,.6); poly([(-.42,0),(-.3,.17),(.3,.17),(.42,0),(.3,-.17),(-.3,-.17)],.04,MAHO('x'),(0,-.02,0),(90,0,0),.012)
    lathe([(0,-.3),(.03,-.29),(.075,-.2),(.095,-.08),(.085,.08),(.04,.22),(.022,.27),(0,.28)],m,0,-.1,0,24,(0,90,0),True,1,.62)
    for s in(1,-1): poly([(.25,0),(.4,s*.14),(.35,0)],.008,m,(0,-.1,0),(90,0,0),.002)
    poly([(-.12,.08),(-.02,.17),(.1,.15),(.12,.07)],.008,m,(0,-.1,0),(90,0,0),.002); poly([(-.05,-.07),(.0,-.15),(.08,-.13),(.06,-.07)],.008,m,(0,-.1,0),(90,0,0),.002)
    for i in range(3): sph(-.2+i*.055,-.148-.006*i,.025,.02,P('#e8dca0',.1,0,.05,5,0,1)); sph(-.2+i*.055,-.165-.006*i,.025,.009,P('#080808',.1))
    for i in range(6): tube([(-.292+i*.003,-.1-.03+i*.012,-.012),(-.3,-.1-.03+i*.012,.012)],.003,P('#e8e0c8',.4))
def tidechart(): 
    def dr(im,d):
        f=ImageFont.truetype(FONTS['fell'],25); rows=[('OCT','HIGH','LOW'),('11','6.48','0.40'),('12','7.41','1.32'),('13','8.38','2.29'),('14','9.44','3.35'),('15','10.52','4.44'),('16','11.57','5.51')]
        for i,r in enumerate(rows):
            for x,t in zip((70,190,320),r): d.text((x-d.textlength(t,font=f)/2,128+i*40),t,font=f,fill=(36,24,16))
            d.line((26,122+i*40,374,122+i*40),fill=(120,100,70),width=2)
        for x in range(26,374): d.ellipse((x-1,450+24*math.sin(x/28)-1,x+2,450+24*math.sin(x/28)+2),fill=(30,60,90))
    return paper('tide',['#GREYWATER HARBOUR','Tide Table, October 1924'],(400,520),fs=23,draw=dr)
def R_den():
    W,D,H=6.2,4.9,2.95; EXPO[0]=.55
    room(W,D,H,wallpaper('stripes','str_red','#6a2420','#54201c','#a8864a',rep=.5),planks('#5e3418'),DARK(),1.0,gaps={'left':[(-1,1)]})
    rug(-.1,2.2,3.6,2.4,rugtex('rug_green','#1f4434','#38201a','#c8a860','#8a3a2c'))
    with at(-W/2,2.7,0,90):
        with hot('fire'): fireplace(1.75,1.28)
        with hot('fish'), at(0,-.02,2.05,0,0,0,1.35): fishtrophy()
        with hot('clutter'): candle(-.7,-.3,1.35); jar(.55,-.3,1.35,'#5a6a5a',1,'#a88a7a'); candle(.75,-.3,1.35,.1)
    with at(-.35,D,0):
        with hot('piano'): 
            piano(); 
            candle(-.58,-.52,.99,.12,e=5,holder=False); candle(.58,-.52,.99,.12,e=5,holder=False)
            with at(-.15,-.95,0,12): pstool()
        with hot('niche'):
            with at(0,-.012,1.95):
                box(0,-.02,-.36,1.06,.05,.05,MAHO('x'),.012); box(0,-.02,.36,1.06,.05,.05,MAHO('x'),.012)
                for s in(-1,1): box(s*.52,-.02,-.36,.05,.05,.76,MAHO('x'),.012)
                with unless('pz_piano'): box(0,-.01,-.32,1.0,.02,.68,MAHO('x'),0); sym3d('wave',.2,.016,BRASS(),(0,-.025,.02),(90,0,0))
                with only('pz_piano'): 
                    box(0,-.003,-.32,1.0,.006,.68,P('#0c0705',.9),0); box(0,-.02,-.31,1.0,.05,.012,P('#5a1418',.9),0)
                    with unless('niche'): signpiece(3,(0,-.06,-.12),.2)
    with at(1.75,D,0), hot('chart'): 
        with at(0,-.01,1.75): frame(.5,.65,tidechart(),MAHO('x'),.045,.03,.7)
    with at(1.75,D-.25,0), hot('sidet'): table(.7,.42,.72,leg=.03); lampoil(.0,.02,.725); vase(-.24,0,.725,'#5a2a1a',.6)
    with at(W/2,3.1,0,-90):
        with hot('cabinet'): cabinet3d()
    with at(W/2,1.25,0,-90), hot('d_foyer2'): door()
    with at(-1.55,1.55,0,128), hot('armchair'): armchair()
    with at(1.5,2.1,0,-55), hot('armchair'): armchair('#5a2018')
    fill(W,D,H)
    view('den',(-.1,.18,1.62),(.05,4.2,1.12),19,['pz_piano','niche+pz_piano','pz_lock','lk_took+pz_lock'])
    with at(1.75,D,0): view('den_chart',(0,-.98,1.76),(0,0,1.76),36)
    with at(W/2,3.1,0,-90): view('den_cab',(0,-1.35,1.45),(0,0,1.22),28,['pz_lock','lk_took+pz_lock'])
def signpiece(k,loc,s=.12,rot=(90,0,0),m=None):
    """one fifth of the Elder star: a point with its slice of the centre"""
    m=m or P('#8d968a',.6,0,.3,16,.25); a=math.pi*2/5; p=[(0,0),(.4*math.sin(a/2),.4*math.cos(a/2)),(0,1.0),(-.4*math.sin(a/2),.4*math.cos(a/2))]
    r=-k*a; q=[(x*math.cos(-r)-y*math.sin(-r),x*math.sin(-r)+y*math.cos(-r)) for x,y in p]; q=[(x*s,y*s) for x,y in q]
    poly(q,s*.2,m,loc,rot,s*.03); g=[(x*.55,y*.55+(0)) for x,y in q]; 
    mid=(q[2][0]*.42,q[2][1]*.42); d=Vector(loc)+Matrix.Rotation(math.radians(rot[0]),3,'X')@Vector((mid[0],mid[1],s*.13)); sym3d('eye',s*.14,s*.03,P('#7be0a8',.3,0,0,1,0,0,2.5),tuple(d),rot)
def cabinet3d():
    m=MAHO(); mx=MAHO('x'); w,h,d=1.15,2.15,.48; box(0,-d/2,0,w,d,.85,m,.01); box(0,-d/2-.02,0,w+.06,d+.05,.1,mx,.012); box(0,-d/2-.02,.83,w+.08,d+.07,.045,mx,.014)
    for s in(-1,1): box(s*(w/2-.02),-d/2+.04,.87,.04,d-.08,h-.87,m,.004)
    box(0,-.01,.87,w,.02,h-.87,P('#241008',.6),0); box(0,-d/2+.02,h,w+.1,d,.08,mx,.018); box(0,-d/2+.04,h-.03,w,d-.08,.03,mx)
    for z in(1.27,1.68): box(0,-d/2+.05,z,w-.08,d-.12,.022,mx,.003)
    for z in(.9,1.295,1.705):
        for i in range(8):
            x=-w/2+.12+i*.13
            if z==.9 and 2<i<6: continue
            if RNG.random()<.86: bottle(x,-.2+RNG.uniform(-.04,.05),z,RNG.choice(['#1e3a1e','#4a2a10','#5a3a10','#2a1a10','#1a2a3a']),RNG.uniform(.85,1.05))
    with hot('lk_items'), only('pz_lock'), unless('lk_took'): 
        gear(-.05,-.24,.99,.095,16,.02,(78,0,10)); bottle(.2,-.24,.895,'#8a5210',1.0)
    for s in(-1,1):
        with unless('pz_lock'), at(s*(w/2-.0),-d+.06,0): cabdoor(s,w,h)
        with only('pz_lock'), at(s*(w/2-.0),-d+.06,0,s*112): cabdoor(s,w,h)
        for dx in(0,): box(s*w/4,-d-.012,.16,w/2-.06,.02,.6,m,.01); box(s*w/4,-d-.02,.24,w/2-.2,.02,.44,m,.012); sph(s*.06,-d-.04,.48,.016,BRASS(),n=12)
    with hot('lock'), unless('pz_lock'):
        box(0,-d-.0,1.33,.3,.07,.12,BRASS(),.008)
        for i,c in enumerate('AAAA'): cyl(-.105+i*.07-.025,-d-.03,1.39,.042,.05,P('#d8d0b4',.4,.2),24,(0,90,0)); text(c,.05,P('#140c06'),(-.105+i*.07,-d-.074,1.39))
    with hot('plaque'): box(0,-d-.03,2.03,.62,.012,.13,BRASS(),.003)
def cabdoor(s,w,h):
    m=MAHO(); x=-s*w/4; hh=h-.95
    for dx,dz,a,b in((0,.9,w/2-.01,.06),(0,h-.1,w/2-.01,.06),(-(w/4-.035),.96,.06,hh-.11),((w/4-.035),.96,.06,hh-.11)): box(x+dx,0,dz,a,.035,b,m,.006)
    o=box(x,0,.95,w/2-.1,.004,hh-.04,glass('#cfe0dc',.04,.05),0); o['thru']=1
def gear(x,y,z,r,n,t,rot=(0,0,0),m=None,hub=True):
    m=m or P('#a07a34',.32,1,.3,18); p=[]
    for i in range(n):
        for a,q in((-.27,.92),(-.17,1.09),(.17,1.09),(.27,.92)): an=(i+a)/n*2*math.pi; p.append((r*q*math.cos(an),r*q*math.sin(an)))
    ho=[]; k=5 if r>.05 else 0
    for i in range(k):
        a0=2*math.pi*i/k+.14; a1=2*math.pi*(i+1)/k-.14; ho.append([(r*.74*math.cos(a0+(a1-a0)*j/8),r*.74*math.sin(a0+(a1-a0)*j/8)) for j in range(9)]+[(r*.34*math.cos(a1-(a1-a0)*j/5),r*.34*math.sin(a1-(a1-a0)*j/5)) for j in range(6)])
    poly(p,t,m,(x,y,z),rot,t*.12,ho+[[(r*.12*math.cos(j*math.pi/8),r*.12*math.sin(j*math.pi/8)) for j in range(16)]])
def R_dining():
    W,D,H=6.6,5.6,3.05; EXPO[0]=.55
    room(W,D,H,wallpaper('damask','dam_blue','#22365a','#46608a','#8a9cb8'),planks('#7a4a26'),MAHO(),1.0)
    rug(0,2.7,4.4,2.9,rugtex('rug_blue','#22304e','#4a1c1c','#c8a860','#8a94a8'))
    for x in(-2.0,2.0):
        with at(x,D,0), hot('dwin'): window(1.0,1.8,.75,'#2a4a74')
    with at(0,D,0): painting_wall(0,1.95,.95,1.2,portrait('por_man','man',2),'josiah')
    with at(0,D-.02,0), hot('josiah'): box(0,-.03,1.12,.5,.02,.07,BRASS(),.004); text('JOSIAH MARSH  1802-1871',.032,P('#140c06'),(0,-.045,1.155))
    with at(0,2.75,0):
        with hot('table'):
            table(2.7,1.15,.76,cloth_='#cfc8b4',leg=.07)
            for x in(-.95,.95):
                for s in(-1,1):
                    with at(x,s*.38,.77): lathe([(0,0),(.07,0),(.12,.014),(.125,.018),(.07,.006),(0,.006)],PORC()); cyl(-.17,0,0,.004,.18,SILVER(),8,(90,0,0)); cyl(.17,0,0,.004,.18,SILVER(),8,(90,0,0)); lathe([(0,0),(.03,0),(.004,.01),(.004,.08),(.035,.12),(.036,.17),(.034,.17),(.03,.12),(0,.09)],glass('#e8f4f4',.03,.3),-.02,.0,.0) if False else None
        with hot('chairs'):
            for x in(-.95,.95):
                for s in(-1,1):
                    with at(x,s*.88,0,0 if s>0 else 180): chair()
            with at(-1.75,0,0,90): chair()
        with hot('candles'): candletray(True)
    with at(W/2,2.9,0,-90):
        with hot('side'):
            m=MAHO(); mx=MAHO('x'); box(0,-.27,.12,1.8,.5,.8,m,.01); box(0,-.28,.92,1.9,.58,.05,mx,.014); box(0,-.02,.97,1.7,.04,.5,mx,.012)
            for a in(-1,1): lathe([(0,0),(.03,0),(.045,.12),(0,.12)],m,a*.8,-.46,0); lathe([(0,0),(.03,0),(.045,.12),(0,.12)],m,a*.8,-.08,0)
            for i in(-1,0,1):
                if i: box(i*.58,-.53,.18,.5,.03,.42,m,.01); box(i*.58,-.545,.25,.34,.03,.28,m,.012); 
                else: box(0,-.53,.18,.5,.03,.42,m,.01); sym3d('star',.13,.012,BRASS(),(0,-.55,.39),(90,0,0))
                if i: box(i*.58,-.53,.66,.5,.03,.2,mx,.01); torus(i*.58,-.56,.75,.03,.006,BRASS(),(90,0,0),20)
            with unless('pz_candles'): box(0,-.53,.66,.5,.03,.2,mx,.01)
            with only('pz_candles'): 
                box(0,-.522,.67,.48,.004,.18,P('#080403',1),0); box(0,-.78,.66,.5,.03,.2,mx,.01); box(0,-.66,.67,.44,.24,.012,mx); 
                for s in(-1,1): box(s*.23,-.66,.67,.014,.24,.12,mx)
            lampoil(-.7,-.25,.97); lampoil(.7,-.25,.97); lathe([(0,0),(.06,0),(.07,.01),(.03,.04),(.1,.1),(.12,.2),(.09,.27),(.05,.29),(0,.33)],SILVER(),0,-.25,.97)
        with hot('bedkey'), only('pz_candles'), unless('bedkey'), at(0,-.665,.684,14,0,0,2.0): key3d('iron'); box(-.085,.012,.004,.05,.03,.002,P('#e8dcb8',.9),0,(0,0,24)); box(0,0,-.001,.21,.1,.002,P('#7a1c20',.95,0,.2,20),0)
    with at(-W/2,2.9,0,90), hot('d_kitchen'): door(plate='KITCHEN')
    with at(-W/2,4.3,0,90): sconce(0,1.8)
    with at(-W/2,1.5,0,90): sconce(0,1.8)
    with hot('chand'): chandelier(0,2.75,2.25,lit=False)
    fill(W,D,H,1.15)
    view('dining',(0,.18,1.72),(0,4.4,1.05),18,['pz_candles','bedkey+pz_candles'])
    with at(W/2,2.9,0,-90): view('dining_side',(0,-1.45,1.92),(0,-.5,.66),27,['pz_candles','bedkey+pz_candles'])
def candletray(lit=False):
    box(0,0,.772,.72,.72,.03,BRASS(),.01); box(0,0,.79,.66,.66,.016,P('#5a3e14',.5,.9),0)
    for i in range(5):
        for j in range(5): candle(-.26+i*.13,-.26+j*.13,.79,.13+.02*((i*3+j*5)%3),.014,lit=lit and (i*2+j)%5==0,e=3.4,holder=False); lathe([(0,0),(.03,0),(.03,.012),(.018,.02),(0,.02)],BRASS(),-.26+i*.13,-.26+j*.13,.8,16)
def key3d(kind,s=1):
    m={'iron':P('#8a8a96',.35,.9,.2,16),'silver':SILVER(),'brass':BRASS(),'copper':P('#c0683a',.28,1,.2,20),'green':P('#3f6a5a',.6,.6,.4,16,.3)}[kind]
    with at(0,0,.012,0,0,0,s):
        torus(-.05,0,0,.026,.006,m); 
        if kind=='brass': sym3d('moon',.02,.006,m,(-.05,0,0))
        if kind=='copper': sym3d('wave',.02,.006,m,(-.05,0,0))
        if kind=='silver': sym3d('star',.02,.006,m,(-.05,0,0))
        cyl(-.024,0,0,.006,.12,m,14,(0,90,0)); torus(-.018,0,0,.008,.004,m,(0,90,0),16); box(.072,-.02,-.004,.01,.034,.008,m,.001); box(.09,-.016,-.004,.008,.026,.008,m,.001); box(.056,-.014,-.004,.008,.022,.008,m,.001)
def tin(x,y,z,r,h,c,label=None): cyl(x,y,z,r,h,P(c,.35,.8,.3,14)); 
def pot(x,y,z,r,c='#8a4a24'): lathe([(0,0),(r*.85,0),(r,.03),(r,r*1.1),(r*1.05,r*1.12),(r*.97,r*1.12),(r*.94,.04),(0,.03)],P(c,.3,.9,.3,10),x,y,z,28)
def dumbwaiter(op):
    m=OAK(); mx=OAK('x')
    for dx,dz,a,b in((0,.86,.92,.08),(0,1.72,.92,.08)): box(dx,-.03,dz,a,.09,b,mx,.01)
    for s in(-1,1): box(s*.42,-.03,.94,.08,.09,.78,m,.01)
    box(0,-.026,.94,.76,.004,.78,P('#0a0705',1),0); tube([(-.2,-.045,.94),(-.2,-.045,1.72)],.009,P('#a8916a',.9)); tube([(.2,-.045,.94),(.2,-.045,1.72)],.009,P('#a8916a',.9))
    with unless('pz_jugs'): box(0,-.02,1.62,.74,.03,.1,mx,.006)
    with only('pz_jugs'): 
        box(0,-.05,1.0,.72,.1,.03,mx,.004); box(0,-.05,1.6,.72,.1,.03,mx,.004)
        for s in(-1,1): box(s*.35,-.05,1.0,.02,.1,.62,m,.003)
        with hot('gearS'), unless('gearS'): gear(0,-.075,1.12,.075,8,.02,(80,0,8))
def R_kitchen():
    W,D,H=6.4,5.2,2.95; EXPO[0]=.45
    room(W,D,H,P('#c9c2a6',.85,0,.12,4,.1),check('#cfc6ae','#46302a',.45,.35),brick('#c8d0c4','#b8c4b8','#6a6a60',.16,.08,.005,.2,.5,(math.pi/2,0,0),.5,.12,.4) and None,1.0,crown=OAK('x'))
    tl=brick('#d4d6c8','#c2c8ba','#77776a',.16,.08,.005,.18,.5,(math.pi/2,0,0),.5,.12,.5)
    for x,y,rz,w in((0,D,0,W),(-W/2,D/2,90,D),(W/2,D/2,-90,D)):
        with at(x,y,0,rz): box(0,-.01,0,w,.02,1.45,tl,0); box(0,-.02,1.45,w,.04,.05,P('#2a5046',.25,0,.1,6,0,.5),.01)
    with at(-1.75,D-.05,0), hot('stove'):
        i=IRON(); box(0,-.36,.12,1.35,.68,.72,i,.015); box(0,-.36,.84,1.45,.76,.05,i,.012); box(0,-.06,.89,1.4,.1,.55,i,.01); box(0,-.16,1.42,1.45,.3,.04,i,.01); cyl(.4,-.1,1.4,.09,1.6,i)
        for a in(-1,1):
            for b in(-1,1): tube([(a*.6,-.36+b*.28,.15),(a*.66,-.36+b*.32,.0)],.03,i)
        for x,z,w,h in((-.32,.42,.5,.34),(.34,.5,.5,.26),(-.32,.18,.5,.18),(.34,.18,.5,.26)): box(x,-.71,z,w,.03,h,i,.01); tube([(x-.1,-.73,z+h-.06),(x,-.76,z+h-.06),(x+.1,-.73,z+h-.06)],.01,SILVER())
        for k in range(5): box(-.32-.12+k*.06,-.728,.23,.025,.01,.06,emit('#ff6a20',4),0)
        light('AREA',(-.32,-.9,.3),8,'#ff8a40',.3,'fire',look=(-.32,-2,.1))
        for x,y in((-.4,-.25),(.3,-.25),(-.4,-.55),(.3,-.55)): cyl(x,y,.89,.13,.008,P('#151416',.5,.8))
        pot(.3,-.5,.9,.15,'#5a5a60'); lathe([(0,0),(.13,0),(.14,.04),(.12,.12),(.05,.17),(0,.18)],P('#a85a30',.25,1,.2,10),-.4,-.25,.9); tube([(-.27,-.25,.96),(-.2,-.25,1.0),(-.17,-.25,1.06)],.014,P('#a85a30',.25,1,.2,10)); tube([(-.5,-.25,1.04),(-.4,-.25,1.17),(-.3,-.25,1.04)],.008,IRON())
    with at(.35,D,0), hot('jugs'):
        m=OAK('x'); box(0,-.33,.08,1.7,.6,.72,OAK(),.01); box(0,-.34,.8,1.8,.68,.06,P('#6e6a64',.55,0,.2,9,.1),.012); box(-.1,-.34,.858,.8,.46,.004,P('#24221f',.4),0); 
        for x in(-.56,0,.56): box(x,-.64,.14,.5,.02,.58,OAK(),.01); sph(x+.18,-.67,.45,.016,BRASS(),n=12)
        i=IRON(); lathe([(0,0),(.09,0),(.09,.03),(.05,.05),(.05,.36),(.07,.38),(.07,.42),(0,.44)],i,-.35,-.14,.86); tube([(-.35,-.16,1.12),(-.35,-.3,1.15),(-.35,-.36,1.06)],.026,i); tube([(-.35,-.12,1.3),(-.35,-.02,1.42),(-.5,-.1,1.52),(-.72,-.2,1.42)],.013,i)
        for x,h,t in((.35,.27,'VII'),(.65,.2,'IV')): enamel(x,-.3,.86,h,t)
    with at(.78,D,0), hot('recipe'): sheet_v(0,-.03,1.62,.22,.29,paper('recipe',["#Abigail's",'#Chowder','cod, salt pork,','potatoes, cream,','five pints of water','and not a drop over,','or he will not','come up to supper']),-3)
    with at(1.85,D,0), hot('dumb'): dumbwaiter(0)
    with at(1.85,D-.1,0), hot('bucket'):
        tube([(.62,0,2.9),(.62,0,1.62)],.01,P('#a8916a',.9)); lathe([(0,0),(.1,0),(.125,.22),(.115,.22),(.09,.02),(0,.02)],IRON(),.62,0,1.3); tube([(.5,0,1.5),(.62,0,1.64),(.74,0,1.5)],.006,IRON())
    with at(-W/2,3.6,0,90), hot('d_cellar'):
        with unless('cellar_open'): door(wood('#3a2c20'),plate='CELLAR'); 
        with only('cellar_open'): door(wood('#3a2c20'),open_=78)
        with unless('cellar_open'): box(.36,-.07,1.2,.36,.03,.05,IRON(),.004); box(.3,-.1,1.05,.13,.05,.12,IRON(),.012); torus(.3,-.1,1.17,.045,.012,IRON(),(90,0,0),20)
    with at(W/2,3.7,0,-90), hot('d_garden'): door(P('#3e5a4c',.6,0,.2,10,.1),glassy=True)
    with at(0,2.4,0), hot('ktable'):
        table(2.0,.95,.78,OAK('x'),.06); 
        for i,(x,c) in enumerate(((-.7,'#9a7a4a'),(-.45,'#8a3a2a'),(-.2,'#7a8a4a'))): lathe([(0,0),(.09,0),(.14,.07),(.13,.07),(.08,.012),(0,.012)],PORC(),x,.12,.785) if i==0 else rock(x,.1,.83,.05,P(c,.7),seed=i,amt=.15,sub=3)
        box(.35,-.05,.785,.46,.3,.025,OAK('x'),.006); lathe([(0,0),(.07,.0),(.09,.05),(.07,.1),(0,.115)],P('#a8703a',.8,0,.2,12,.2),.3,-.03,.81,24,(0,0,0),True,1.7,1); box(.55,-.1,.812,.24,.03,.004,SILVER(),.001); lampoil(.75,.15,.785)
    with hot('pots'):
        tube([(-1.1,2.4,2.3),(1.1,2.4,2.3)],.014,IRON())
        for x in(-1.0,1.0): tube([(x,2.4,2.3),(x,2.4,2.95)],.007,IRON())
        for i,x in enumerate((-.85,-.5,-.15,.2,.55,.9)):
            tube([(x,2.4,2.31),(x,2.4,2.2)],.005,IRON()); r=[.13,.1,.15,.09,.12,.1][i]; lathe([(0,0),(r,0),(r,r*.7),(r*.95,r*.7),(r*.93,.01),(0,.01)],P('#a85a30' if i%2 else '#3a3a3e',.28,1,.2,10),x,2.4,2.2-r*1.15,28,(90,0,20)); 
    with at(-.45,D,0), hot('shelf'):
        for z in(1.65,2.0):
            box(-.02,-.13,z,.8,.24,.03,OAK('x'),.006)
            for k in range(6): jar(-.35+k*.13,-.13,z+.03,RNG.choice(['#7a8a4a','#8a6a3a','#6a7a7a','#7a4a3a']),.95,'#b09078')
    fill(W,D,H,1.1); light('AREA',(2,D-1.2,2.6),14,'#ffe2c0',1)
    view('kitchen',(0,.16,1.7),(0,4.4,1.1),18,['pz_jugs','gearS+pz_jugs','cellar_open'])
    with at(1.85,D,0): view('kitchen_dumb',(0,-1.5,1.4),(.1,0,1.34),30,['pz_jugs','gearS+pz_jugs'])
    with at(.78,D,0): view('kitchen_recipe',(0,-.52,1.765),(0,0,1.765),30)
def sheet_v(x,y,z,w,h,img,rz=0): return pic(x,y,z,w,h,imgmat(img,.9),(0,rz,0))
def enamel(x,y,z,h,t):
    m=P('#c8d4d8',.18,0,.08,8,0,.6); r=.075; lathe([(0,0),(r,0),(r*1.05,.02),(r*1.05,h*.7),(r*.75,h*.85),(r*.8,h),(r*.74,h),(r*.7,h*.86),(0,h*.8)],m,x,y,z,28); torus(x,y,z+h,r*.78,.005,P('#1c3a7a',.2),(0,0,0),28); tube([(x+r,y,z+h*.72),(x+r*1.9,y,z+h*.62),(x+r*1.8,y,z+h*.25),(x+r,y,z+h*.18)],.009,P('#1c3a7a',.2)); text(t,.06,P('#1c3a7a',.3),(x-.01,y-r*1.06,z+h*.42),ext=.002)
# ============ outdoors ============
def skyimg(name='sky',moon=(.6,.3),mr=30,seed=5):
    def f(im,d):
        W,H=im.size; n=noise2(W,H,4,seed,6); n2=noise2(W,H,9,seed+3,5); y=np.linspace(0,1,H)[:,None]; x=np.arange(W)[None]; md=np.hypot(x-W*moon[0],(y-moon[1])*H)
        cl=np.clip((n*.75+n2*.35-.42)*3,0,1); base=np.stack([.012+.05*y,.022+.085*y,.06+.15*y],-1); r=np.random.default_rng(1); st=(r.random((H,W))>.9985)*r.random((H,W)); base=base+st[...,None]*(1-cl[...,None])
        base+=np.clip(1-(md-mr)/2,0,1)[...,None]*np.array([.95,.94,.84])*(.75+.35*n2[...,None])*(1-.55*cl[...,None]); g=np.exp(-md/(mr*5)); c=np.stack([.07+.4*g,.09+.42*g,.14+.42*g],-1); a=base*(1-cl[...,None]*.85)+c*cl[...,None]; a+=g[...,None]*np.array([.05,.07,.1]); im.paste(Image.fromarray((np.clip(a,0,1)**.95*255).astype('uint8')))
    return tex(name,f,(1600,800))
def sky(img,dist=300,w=760,h=360,z=-40): 
    o=pic(0,dist,z,w,h,imgmat(img,1,emis=1.0)); o.visible_diffuse=False; return o
def sea(y0,y1,w=500):
    g=G('sea'); co=g.coords((.55,1.5,1)); n=g.N('ShaderNodeTexNoise',i_Scale=.6,i_Detail=9,i_Roughness=.62); g.L(co,0,n,'Vector'); g.b.inputs['Base Color'].default_value=(*C('#0b2228'),1); g.b.inputs['Roughness'].default_value=.12; g.bump(n,0,.9,.9)
    return link(bpy.data.objects.new('sea',mesh([(-w,y0,0),(w,y0,0),(w,y1,0),(-w,y1,0)],[(0,1,2,3)])),g.m)
def grass(x0,x1,y0,y1,fn,n=26000,h=.16,avoid=None,c='#2c4422'):
    r=random.Random(5); v=[];f=[]
    for i in range(n):
        x=r.uniform(x0,x1); y=y0+(y1-y0)*r.random()**1.7
        if avoid and avoid(x,y): continue
        z=fn(x,y); a=r.random()*6.28; k=h*r.uniform(.5,1.4); w=.007*(1+y*.12); dx,dy=math.cos(a)*w,math.sin(a)*w; lx,ly=r.uniform(-.4,.7)*k,r.uniform(-.4,.4)*k; b=len(v); v+=[(x-dx,y-dy,z-.02),(x+dx,y+dy,z-.02),(x+lx,y+ly,z+k)]; f.append((b,b+1,b+2))
    return link(bpy.data.objects.new('grass',mesh(v,f)),P(c,.9,0,.45,1.3))
def lighthouse(x,y,z,s=1):
    m=P('#c8c4b8',.7); r=P('#8a2420',.7)
    for k in range(5): lathe([(0,0),(1.0-.09*k,0),(.91-.09*k,1.6),(0,1.6)],m if k%2==0 else r,x,y,z+k*1.6*s,20) if s==1 else lathe([(0,0),((1.0-.09*k)*s,0),((.91-.09*k)*s,1.6*s),(0,1.6*s)],m if k%2==0 else r,x,y,z+k*1.6*s,20)
    cyl(x,y,z+8*s,.8*s,.12*s,IRON()); cyl(x,y,z+8.1*s,.42*s,.8*s,emit('#ffe9a8',14)); lathe([(0,0),(.6*s,0),(.1*s,.5*s),(0,.6*s)],IRON(),x,y,z+8.9*s,16); fx('beam',(x,y,z+8.5*s))
def folds(o,st=.03,sc=.35):
    if o.type=='CURVE':
        bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); n=bpy.data.objects.new('m',me); bpy.context.collection.objects.link(n); n.matrix_world=o.matrix_world.copy()
        for k in('hid','tags'):
            if o.get(k): n[k]=o[k]
        bpy.data.objects.remove(o); o=n; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    t=bpy.data.textures.new('f','CLOUDS'); t.noise_scale=sc; m=o.modifiers.new('sub','SUBSURF'); m.levels=m.render_levels=2; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=st; d.texture_coords='LOCAL'; return o
def cape(prof,m,nf=9,amp=.09,sy=.78,arm=0):
    """folded cloak: prof=[(r,z)] top to bottom"""
    n=120; v=[];f=[]; P0=[]
    for i in range(len(prof)-1):
        for k in range(6): t=k/6; P0.append((prof[i][0]+(prof[i+1][0]-prof[i][0])*t,prof[i][1]+(prof[i+1][1]-prof[i][1])*t))
    P0.append(prof[-1]); z0,z1=prof[0][1],prof[-1][1]
    for r_,z in P0:
        q=(z0-z)/(z0-z1)
        for i in range(n):
            a=2*math.pi*i/n; w=1+amp*q**.8*math.sin(nf*a+math.sin(z*5)*.7)+amp*.45*q*math.sin(nf*2.3*a+2+z*3); v.append((r_*w*math.cos(a),r_*w*sy*math.sin(a),z+.012*q*math.sin(a*7)))
    for j in range(len(P0)-1):
        for i in range(n): f.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    return link(bpy.data.objects.new('cape',mesh(v,f,True)),m)
def silas(rz=0):
    y=P('#5e4a1a',.38,0,.35,5,.3,.35); sk=P('#8a5e44',.75,0,.22,16,.5); w=P('#a8a498',1,0,.25,30,.3); dk=P('#0c0b0a',.6)
    with at(0,0,0,rz):
        for s in(-1,1): lathe([(0,0),(.085,0),(.08,.1),(.07,.5),(0,.5)],dk,s*.12,0,0,16); sph(s*.12,-.08,.05,.08,dk,sy=1.7,sz=.65)
        cape([(.075,1.52),(.1,1.5),(.18,1.45),(.235,1.38),(.25,1.2),(.27,.9),(.31,.6),(.37,.28)],y)
        cape([(.085,1.56),(.13,1.51),(.235,1.42),(.29,1.27),(.315,1.1)],y,7,.07,.8)
        cape([(.12,1.6),(.105,1.55),(.12,1.5)],y,5,.03,1)
        for z in(1.18,1.3,1.42): sph(.01,-.262+(z-1.18)*.25,z,.012,IRON(),n=10)
        sph(0,-.02,1.69,.108,sk,.88,1,1.25); rock(.0,-.132,1.678,.027,sk,.85,1.1,1.6,2,.12,3)
        for s in(-1,1): rock(s*.055,-.095,1.652,.036,sk,1,.7,.8,s+4,.2,3); rock(s*.04,-.112,1.708,.022,P('#2a1a12',.9),1.2,.5,.6,3,.1,3); sph(s*.04,-.121,1.7055,.0085,P('#b8b4a0',.15),1.2,.7,.6,12); sph(s*.041,-.1275,1.705,.0045,dk,n=8); rock(s*.042,-.12,1.732,.026,w,1.3,.55,.42,s+9,.5,3)
        rr=random.Random(2)
        for i in range(340):
            a=rr.uniform(-1.5,1.5); k=rr.random(); r0=.088+.012*k; x,yy=r0*math.sin(a),-.02-r0*math.cos(a)*1.02; z=1.652-.045*math.cos(a)*k+.03*abs(math.sin(a)); L=rr.uniform(.14,.3)*(.45+.55*math.cos(a)); tube([(x,yy,z),(x*1.35,yy-.022,z-L*.4),(x*.9+rr.uniform(-.02,.02),yy-.03+rr.uniform(-.015,.015),z-L)],.0062,w,taper=(1,.15))
        lathe([(0,.0),(.19,-.05),(.2,-.045),(.118,.03),(.112,.09),(.085,.14),(.03,.165),(0,.168)],P('#4e3e16',.4,0,.35,5,.3,.3),0,.03,1.768,36,(-10,0,0),True,1,1.28)
        tube([(.03,-.14,1.638),(.05,-.21,1.622),(.06,-.25,1.61)],.007,DARK()); lathe([(0,0),(.018,0),(.022,.045),(.016,.045),(.014,.03),(0,.03)],DARK(),.062,-.262,1.6,14); sph(.062,-.262,1.637,.013,emit('#ff6a20',10),n=8); fx('smoke',(.062,-.262,1.66))
        tube([(-.2,-.1,1.15),(-.27,-.26,1.08),(-.29,-.36,1.1)],.05,y); sph(-.29,-.385,1.1,.042,sk,1,1.1,.9); tube([(-.29,-.385,1.09),(-.29,-.385,1.02)],.004,IRON())
        with at(-.29,-.385,.75): lantern3d(True,1.15); tube([(-.06,0,.27),(0,0,.36),(.06,0,.27)],.004,IRON())
def lantern3d(lit,s=1):
    i=IRON(); lathe([(0,0),(.07*s,0),(.075*s,.012*s),(.07*s,.04*s),(.05*s,.05*s),(0,.05*s)],i); g=lathe([(.045*s,.05*s),(.055*s,.09*s),(.05*s,.15*s),(.04*s,.17*s)],glass('#fff0d0',.05,.2)); g['thru']=1; g.visible_shadow=False; lathe([(0,0),(.05*s,0),(.055*s,.012*s),(.03*s,.05*s),(.02*s,.07*s),(0,.075*s)],i,0,0,.17*s)
    for k in range(4): a=k*math.pi/2+.78; tube([(.062*s*math.cos(a),.062*s*math.sin(a),.03*s),(.066*s*math.cos(a),.066*s*math.sin(a),.1*s),(.05*s*math.cos(a),.05*s*math.sin(a),.18*s)],.003*s,i)
    if lit: sph(0,0,.085*s,.012*s,emit('#ffd070',24),sz=1.9,n=10); fx('glow',(0,0,.1*s)); light('POINT',(0,-.0,.12*s),12,'#ffc070',.03,'fire')
def gz(x,y): return .12*math.sin(x*.7+1)*math.cos(y*.5)+.05*mnoise.noise(Vector((x*.9,y*.9,0)))-(max(0,y-9.5)**2)*.35
def pathx(y): return .5*math.sin(y*.55)+.1*y
def R_garden():
    EXPO[0]=1.0; world((.07,.11,.2),1.5)
    sky(skyimg('sky',(.4,.665),26)); 
    with at(0,0,-16): sea(12,299)
    path=lambda x,y:abs(x-pathx(y))<.55+.08*mnoise.noise(Vector((x*3,y*3,1)))
    terrain(-14,14,-2,14,gz,P('#1c2a16',.95,0,.45,2.5,.6),130); grass(-11,11,1.0,12.2,gz,46000,.15,lambda x,y:path(x,y) or (2.6<x<5.8 and 4.2<y<7.4) or (x+2.9)**2+(y-5.0)**2<1.3)
    for i in range(24): y=1.3+i*.42; x=pathx(y)+RNG.uniform(-.16,.16); o=rock(x,y,gz(x,y)+.0,RNG.uniform(.2,.3),STONE(),1.2,.9,.22,i,.2,3)
    with at(-2.9,5.0,gz(-2.9,5.0)-.05), hot('well'): well3d(True)
    with at(4.2,6.0,gz(4.2,6)-.05,-28), hot('shed'): shed3d()
    with at(1.55,7.6,gz(1.55,7.6),12), hot('silas'): silas()
    with hot('wall'):
        for i in range(60):
            x=-11+i*.42; 
            if abs(x-pathx(9.6))<.75: continue
            for k in range(3): rock(x+(k%2)*.2,9.6,gz(x,9.6)+.12+k*.2,.21,STONE(),1.25,.8,.62,i*3+k,.18,2)
    with hot('gate'):
        for s in(-1,1): 
            gx=pathx(9.6)+s*.75; box(gx,9.6,gz(gx,9.6)-.1,.32,.32,1.4,STONE(),.03); sph(gx,9.6,gz(gx,9.6)+1.42,.17,STONE())
        gx=pathx(9.6)
        with at(gx-.6,9.6,gz(gx,9.6)+.05,42): irongate(1.2)
    tree(-6.2,8.0,gz(-6.2,8),5.6,P('#241c18',.95,0,.3,9,.5),4,5,(.05,0)); tree(8.4,9.2,-.2,5.0,P('#241c18',.95,0,.3,9,.5),9,5,(-.03,0))
    with at(0,0,-16), hot('sea'): 
        rock(66,190,-6,30,P('#0c0d10',1),2.2,1,.8,3,.3,4); lighthouse(60,186,13,2.1)
    light('SUN',(0,0,10),3.4,'#b4caf4',.05,look=(3,9,0)); light('SUN',(0,0,10),4,'#a8c0f0',.03,look=(3,-10,0)); light('AREA',(-3,-1,5),330,'#ffd0a0',2.5,look=(0,6,0)); light('AREA',(0,-2,8),900,'#d8e4ff',8,'storm',look=(0,6,0))
    fx('rainall')
    view('garden',(-.35,-1.1,1.72),(.25,7,1.05),20,['lantern'])
    with at(4.2,6.0,gz(4.2,6)-.05,-28): view('garden_shed',(-.05,-2.1,1.5),(.05,.6,1.1),28,['lantern'])
    with at(-2.9,5.0,gz(-2.9,5.0)-.05): view('garden_well',(.25,-1.25,1.85),(0,.1,.62),24,['crank'])
    with at(1.55,7.6,gz(1.55,7.6),12): view('garden_silas',(-.2,-1.5,1.52),(.1,0,1.46),33)
def irongate(w=1.2,h=1.25):
    i=IRON()
    for z in(.12,h-.2): box(w/2,0,z,w,.03,.03,i,.004)
    for k in range(9): x=.04+k*(w-.08)/8; cyl(x,0,0,.011,h+(.1 if k%2==0 else 0),i,10); lathe([(0,0),(.024,.02),(0,.1)],i,x,0,h+(.1 if k%2==0 else 0)-.01,8)
def well3d(b=False):
    br=brick('#6a665e','#56524c','#22201c',.26,.12,.012,.9,.5); 
    lathe([(.52,0),(.72,0),(.72,.7),(.52,.7)],br,n=40); lathe([(.48,.7),(.78,.7),(.8,.74),(.78,.8),(.48,.8),(.48,.7)],STONE(),n=40); cyl(0,0,.18,.53,.02,P('#04080a',.03,0,0,3,0,1))
    for s in(-1,1): box(s*.66,0,.78,.1,.1,1.25,OAK(),.01)
    cyl(-.75,0,1.62,.06,1.5,OAK('x'),18,(0,90,0)); tube([(.74,0,1.62),(.84,0,1.62),(.84,0,1.44),(.94,0,1.44)],.014,IRON())
    for s in(-1,1):
        with at(0,0,2.0): 
            with at(0,0,.42,0,s*36): 
                for k in range(5): box(0,s*(-.09-k*.17) if False else s*-.0-s*(.09+k*.17),-.02+.012*(k%2),1.75,.18,.025,wood('#3a2c20','x'),.004)
    tube([(0,-.0,1.6),(0,-.0,1.02)],.012,P('#a8916a',.9))
    for k in range(6): torus(-.12+k*.045,0,1.62,.066,.012,P('#a8916a',.9),(0,90,0),20)
    lathe([(0,0),(.11,0),(.14,.25),(.128,.25),(.1,.02),(0,.02)],OAK(),0,0,.76); torus(0,0,.82,.12,.007,IRON()); torus(0,0,.95,.136,.007,IRON()); tube([(-.13,0,1.0),(0,0,1.13),(.13,0,1.0)],.006,IRON())
    with hot('crank'), unless('crank'): 
        with at(0,-.02,.87): crank3d()
def crank3d(): tube([(-.09,0,.08),(.0,0,.1),(.05,0,.2)],.011,BRASS()); cyl(.05,0,.2,.016,.08,MAHO(),14,(0,40,0)); box(-.1,0,.06,.03,.03,.04,BRASS(),.003)
def shed3d():
    w=wood('#4a3a2c'); W,D,H=2.3,1.8,2.1
    for k in range(13): x=-W/2+k*W/12; 
    for (cx,cy,rz,L,gap) in((0,D/2,0,W,None),(-W/2,0,90,D,None),(W/2,0,-90,D,None),(0,-D/2,0,W,(-.48,.48))):
        n=int(L/.16)
        for k in range(n):
            x=-L/2+(k+.5)*L/n
            if gap and gap[0]<x<gap[1]: 
                with at(cx,cy,0,rz): box(x,0,1.9,L/n-.008,.03,.25,w,.004); continue
            with at(cx,cy,0,rz): box(x,RNG.uniform(-.006,.006),0,L/n-.008,.03,H+RNG.uniform(-.03,.03)+.15,w,.004)
    for s in(-1,1):
        with at(0,0,H+.62,0,s*32):
            for k in range(7): box(0,-s*(.08+k*.19),.0,W+.3,.21,.03,wood('#33281e','x'),.005,(s*-4,0,0))
    with at(-.48,-D/2-.02,0,-118): 
        for k in range(6): box(.08+k*.16,0,.02,.15,.03,1.86,w,.004)
        for z in(.3,1.5): box(.48,-.03,z,.94,.03,.1,w,.004)
    box(0,D/2-.2,.75,2.0,.38,.05,w,.006); 
    for x,s_ in((-.7,.8),(.75,.9),(.5,.7)): jar(x,D/2-.2,.8,'#5a5a4a',s_)
    pot(-.3,D/2-.2,.8,.1,'#7a4a30')
    for x in(-.5,-.2): tube([(x,D/2-.06,1.9),(x+.02,D/2-.06,1.2)],.018,w); box(x,D/2-.06,1.12,.16,.03,.12,IRON(),.004)
    with at(.62,D/2-.3,0): tube([(0,0,0),(.05,.18,1.9)],.02,w)
    fx('none',(0,0,0))
    with hot('lantern'), unless('lantern'), at(.18,-.1,1.22): tube([(0,0,.27),(0,0,1.0)],.004,IRON()); tube([(-.05,0,.2),(0,0,.28),(.05,0,.2)],.004,IRON()); lantern3d(False,1.05)
    light('POINT',(0,-.5,1.75),14,'#ffd8a0',.2)
def headstone(txt,w=.62,h=.95,t=.13,kind='round',m=None):
    m=m or P('#8a8880',.95,0,.28,9,.4)
    p=[(-w/2,0),(w/2,0),(w/2,h-w/2)]+[(w/2*math.cos(a),h-w/2+w/2*math.sin(a)) for a in [math.pi*i/20 for i in range(1,20)]]+[(-w/2,h-w/2)]
    poly(p,t,m,(0,0,0),(90,0,0),.012); box(0,0,-.05,w+.2,t+.2,.13,m,.02)
    for i,(s,sz) in enumerate(txt): text(s,sz,P('#1e1c18',1),(0,-t/2-.013,h*.74-i*h*.135),ext=.002,font=FONTS['sc'])
def R_graves():
    EXPO[0]=1.0; world((.07,.11,.2),1.5); sky(skyimg('sky2',(.6,.66),30,9)); fnz=lambda x,y:gz(x+4,y*.8)-.1-(max(0,y-7.2)**2)*.6
    with at(0,0,-18), hot('sea'): sea(8,299)
    terrain(-12,12,-2,11,fnz,P('#1c2a16',.95,0,.45,2.5,.6),120); av=lambda x,y:any(abs(x-a)<.42 and abs(y-b+.6)<.7 for a,b in((-1.5,4.3),(0,4.1),(1.35,4.3)))
    grass(-9,9,.8,8.4,fnz,42000,.16,av)
    for hid,x,y,t in(('g_josiah',-1.5,4.3,[('JOSIAH MARSH',.082),('born 9 June 1802',.056),('died 2 Jan 1871',.056),('All things in',.052),('their order',.052)]),('g_abigail',0,4.1,[('ABIGAIL MARSH',.078),('born 3 March 1815',.056),('lost 14 Oct 1844',.056),('Taken by the sea',.052)]),('g_ruth',1.35,4.3,[('RUTH MARSH',.074),('born 1 May 1836',.052),('lost 14 Oct 1844',.052),('She sings still',.05)])):
        with at(x,y,fnz(x,y),RNG.uniform(-4,4),0,RNG.uniform(-2,2)), hot(hid):
            k=1.08 if hid!='g_ruth' else .88
            headstone(t,.86*k,1.15*k,.14); 
            if hid=='g_ruth':
                for i in range(7): a=RNG.uniform(-.2,.2); tube([(a,-.25,.04),(a+.1,-.36,.06)],.004,P('#3a5a2a')); rock(a+.12,-.38+RNG.uniform(-.03,.03),.08,.03,P(RNG.choice(['#d8d0e0','#c8a8d8','#e0d890']),.8),seed=i,sub=2)
    for i,(x,y) in enumerate(((-3.3,5.8),(3.2,5.6),(4.3,4.6),(-4.4,4.4),(2.3,6.6))):
        with at(x,y,fnz(x,y)-.12,RNG.uniform(-16,16),RNG.uniform(-10,4),RNG.uniform(-9,9)), hot('g_old'): headstone([],.5,.72,.11)
    with hot('fence'):
        for k in range(-7,8):
            with at(k*1.25-.6,7.0,fnz(k*1.25,7.0)-.05): irongate(1.25,.95)
    with hot('tree'): tree(-4.0,6.4,fnz(-4,6.4),5.4,P('#2a211c',.95,0,.3,9,.5),12,6,(.09,0))
    with at(0,0,-18): rock(-95,200,-6,30,P('#0c0d10',1),2.2,1,.8,3,.3,4)
    with only('circle'), at(26,72,-17.9), hot('sea'): lathe([(0,0),(9,0)],emit('#3aa88a',.7)); 
    light('SUN',(0,0,10),2.6,'#b4caf4',.05,look=(2,9,0)); light('SUN',(0,0,10),4,'#a8c0f0',.03,look=(-3,-10,0)); light('AREA',(1,-1,3.6),170,'#ffe0c0',1.4,look=(0,4,.4)); light('AREA',(0,-2,8),900,'#d8e4ff',8,'storm',look=(0,6,0)); fx('rainall')
    view('graves',(0,-.6,1.7),(0,5,1.0),22)
    for h,x,y,k in(('josiah',-1.5,4.3,1),('abigail',0,4.1,1),('ruth',1.35,4.3,.85)): view('graves_'+h,(x*.86,y-1.55,.95*k+fnz(x,y)),(x,y,.62*k+fnz(x,y)),36)
# ============ second floor ============
def hallwin(): pass
def R_hall2():
    W,D,H=4.2,9.6,2.9; EXPO[0]=.6
    room(W,D,H,wallpaper('damask','dam_gold','#6a5a34','#8a7848','#b8a468'),planks('#5e3820'),MAHO(),1.0)
    rug(0,4.6,1.5,8.2,rugtex('rug_run','#5a1a22','#1c2036','#b89048','#a89878'),0)
    for hid,x,y,rz,t in(('d_master',-W/2,3.1,90,'E. MARSH'),('d_guest',-W/2,6.0,90,'GUEST'),('d_bath2',W/2,3.1,-90,'BATH'),('d_game',W/2,6.0,-90,'GAMES')):
        with at(x,y,0,rz), hot(hid): door(plate=t)
    with at(0,D,0), hot('d_attic'):
        with unless('attic_open'): door(plate='ATTIC')
        with only('attic_open'): 
            door(open_=82)
            box(0,-.004,0,.94,.006,2.13,P('#0a0806',1),0)
            for k in range(6): box(0,-.012,k*.2,.9,.004,.03,P('#5a3a22',.6),0)
    for y in(4.55,7.4):
        with at(-W/2,y,0,90): sconce(0,1.85)
        with at(W/2,y,0,-90): sconce(0,1.85)
    with at(-W/2,1.6,0,90): sconce(0,1.85)
    with at(W/2,1.6,0,-90): sconce(0,1.85)
    with at(-1.35,D,0): painting_wall(0,1.75,.62,.8,portrait('por_woman','woman',3),'abigail')
    with at(1.35,D,0): painting_wall(0,1.75,.62,.8,portrait('por_girl','girl',4),'ruthp')
    with at(1.6,D-.35,0), hot('hallvase'): table(.5,.4,.75,leg=.025); vase(0,0,.76,'#23406a',.8,True)
    with at(-1.55,D-.4,0,25), hot('hallchair'): chair()
    fill(W,D,H,1.0); light('AREA',(0,7.5,2.7),50,'#ffe2c0',1.5)
    view('hall2',(0,.2,1.65),(0,8,1.35),17,['attic_open'])
def safe3d(op=0):
    i=P('#3a4048',.4,.8,.25,8,.1); 
    if op: box(0,.0,-.26,.52,.01,.52,P('#0c0c0e',.8),0)
    for dx,dz,a,b in((0,-.31,.68,.06),(0,.25,.68,.06),(-.31,-.25,.06,.5),(.31,-.25,.06,.5)): box(dx,-.03,dz,a,.08,b,i,.008)
    with at(-.28,-.04,0,-op), at(.28,0,0):
        box(0,0,-.25,.55,.06,.5,i,.01); box(0,-.035,-.2,.44,.012,.4,i,.006); 
        for a in(-1,1):
            for b in(-1,1): cyl(a*.24,-.03,b*.21,.012,.012,BRASS(),12,(90,0,0))
        box(0,-.045,.03,.34,.02,.11,BRASS(),.004)
        for k in range(4): cyl(-.115+k*.077-.025,-.05,.085,.04,.05,P('#d8d0b4',.4,.2),24,(0,90,0)); text('0',.05,P('#140c06'),(-.115+k*.077,-.0925,.085))
        cyl(0,-.04,-.1,.05,.04,BRASS(),24,(90,0,0)); box(0,-.085,-.115,.2,.02,.03,BRASS(),.008); text('MARSH & SON',.026,BRASS(),(0,-.042,.18))
def R_master():
    W,D,H=6.0,5.4,2.9; EXPO[0]=.6
    room(W,D,H,wallpaper('stripes','str_blue','#2c4258','#24364a','#8a9aa8',rep=.5),planks('#6b4224'),MAHO(),1.0)
    rug(.1,2.3,3.8,2.5,rugtex('rug_blue','#22304e','#4a1c1c','#c8a860','#8a94a8'))
    with at(-.35,D,0), hot('bed'): bed(1.75,2.15,'#2a3f6e')
    with at(.98,D-.3,0):
        with hot('stand'): nightstand()
        with hot('note'): sheet(-.06,-.06,.642,.17,.22,imgmat(paper('safenote',['#The safe','Josiah\'s numbers','open it still.','How young they were','when the sea','had them. Her first,','then the little one.'],fs=30),.9),12); torus(-.13,.12,.65,.026,.003,BRASS(),n=20); torus(-.07,.12,.65,.026,.003,BRASS(),n=20)
        lampoil(.12,.08,.635)
    with at(-1.7,D-.3,0), hot('stand'): nightstand(); candle(0,0,.635,.12)
    with at(2.15,D,1.62):
        with hot('safepic'):
            with unless('paint_open'), at(0,-.09,0): frame(.62,.5,seascape('sea2',7,False),t=.075)
            with only('paint_open'), at(-.4,-.08,0,-108), at(.4,0,0): frame(.62,.5,seascape('sea2',7,False),t=.075)
        with hot('safe'), only('paint_open'):
            with unless('pz_safe'), at(0,0,0,0,0,0,.82): safe3d()
            with only('pz_safe'), at(0,0,0,0,0,0,.82): 
                safe3d(105)
        with hot('safeitems'), only('pz_safe'), only('paint_open'), unless('safe_took'):
            with at(.02,-.05,-.2,20): key3d('brass',1.3)
            box(.03,-.02,-.2,.2,.004,.15,PAPER(),0,(-8,0,4))
    with at(-W/2,3.3,0,90), hot('wardrobe'): wardrobe(1.35,2.15)
    with at(W/2,2.7,0,-90), hot('mwin'): window(1.1,1.7,.78,'#2a3f6e')
    with at(1.75,1.7,0,-150), hot('armchair'): armchair('#2a4a5a')
    fill(W,D,H,1.1)
    view('master',(-.1,.16,1.66),(.05,4.6,1.05),18,['paint_open','pz_safe+paint_open','safe_took+pz_safe+paint_open'])
    with at(2.15,D,1.62): view('master_safe',(-.05,-1.15,.02),(0,0,0),34,['paint_open','pz_safe+paint_open','safe_took+pz_safe+paint_open'])
    with at(.98,D-.3,0): view('master_note',(-.05,-.38,1.02),(-.055,-.055,.65),34)
def vanity():
    m=MAHO(); mx=MAHO('x'); box(0,-.25,.7,1.25,.5,.045,mx,.012); box(0,-.25,.55,1.15,.44,.15,mx,.008)
    for a in(-1,1):
        for b in(-.07,-.43): turned(a*.53,b,0,.56,.028,m)
    for x in(-.36,0,.36): box(x,-.475,.57,.33,.02,.11,mx,.008); sph(x,-.495,.625,.014,BRASS(),n=12)
    for a in(-1,1): lathe([(0,0),(.022,0),(.014,.1),(.02,.45),(.012,.6),(.02,.66),(0,.68)],m,a*.4,-.06,.745,14)
    p=[(.34*math.cos(t),.46*math.sin(t)) for t in [2*math.pi*i/40 for i in range(40)]]; q=[(.28*math.cos(t),.4*math.sin(t)) for t in [2*math.pi*i/40 for i in range(40)]]
    poly(p,.04,mx,(0,-.06,1.27),(90,0,0),.012,[q]); poly(q,.004,P('#9aa8ac',.03,1,.02,3),(0,-.055,1.27),(90,0,0),0)
def jewelbox(op=0):
    m=wood('#4a1c12','x'); box(0,0,0,.3,.24,.11,m,.008); 
    for a in(-1,1):
        for b in(-1,1): box(a*.142,b*.112,0,.024,.024,.115,BRASS(),.004)
    if not op:
        box(0,0,.112,.3,.24,.03,m,.01)
        for R,mm in((.1,BRASS()),(.073,SILVER()),(.046,BRASS())): lathe([(0,0),(R,0),(R,.007),(R-.003,.01),(0,.01)],mm,0,0,.14+(.1-R)*.05,48)
        lathe([(0,0),(.02,0),(.017,.012),(0,.016)],P('#8a1420',.05,0,.2,9,0,1),0,0,.151)
    else:
        with at(0,.12,.115,0,100): box(0,-.12,0,.3,.24,.03,m,.01)
        box(0,0,.108,.27,.21,.004,P('#4a0e1c',.95,0,.2,12),0)
def rocker():
    m=DARK()
    for s in(-1,1): 
        tube([(s*.24,-.42,.1),(s*.24,-.2,.03),(s*.24,.1,.02),(s*.24,.42,.12)],.018,m); tube([(s*.22,-.2,.03),(s*.22,-.2,.62)],.018,m); tube([(s*.22,.2,.03),(s*.21,.25,.5),(s*.2,.36,1.15)],.019,m); tube([(s*.23,-.24,.62),(s*.23,.22,.66)],.022,m)
    box(0,0,.4,.48,.46,.035,m,.012)
    for z in(.68,.86,1.05): box(0,.29+(z-.68)*.17,z,.4,.025,.09,m,.01,(-10,0,0))
    c=P('#7a6a72',.95,0,.3,9,.3); cloth(0,.27,.62,.42,.5,c,6,.02,None,(-12,0,0))
def R_guest():
    W,D,H=5.6,5.2,2.9; EXPO[0]=.6
    room(W,D,H,wallpaper('damask','dam_rose','#5a3a48','#7a5464','#a88490'),planks('#6b4224'),MAHO(),1.0)
    rug(.2,2.2,3.4,2.3,rugtex('rug_rose','#54283c','#2a2036','#c0a070','#a89098'))
    with at(-1.35,D,0), hot('bed'): bed(1.5,2.0,'#6a3a52',canopy=True)
    with at(1.15,D,0): 
        with hot('vanity'): vanity(); candle(-.5,-.15,.745,.12); candle(.5,-.15,.745,.14); bottle(.36,-.2,.745,'#5a3a6a',.42); box(.27,-.32,.745,.13,.05,.012,SILVER(),.004)
        with hot('jbox'), at(-.02,-.27,.745,0): 
            with unless('pz_rings'): jewelbox()
            with only('pz_rings'): 
                jewelbox(1)
                with unless('piece_r'), hot('jpiece'): signpiece(2,(0,0,.135),.1,(0,0,0))
    with at(W/2,3.0,0,-90), hot('wardrobe2'):
        with unless('ward_open'): wardrobe(1.3,2.1)
        with only('ward_open'):
            wardrobe(1.3,2.1,open_=100)
            for i,(x,c) in enumerate(((-.35,'#5a666a'),(-.1,'#3a2a34'),(.15,'#6a5a4a'),(.38,'#2e3a34'))): cloth(x,-.28,.22,.24,1.5,P(c,.95,0,.3,8,.2),4,.05,(.8,.55,0),(0,0,70))
            cyl(-.6,-.28,1.86,.014,1.2,BRASS(),12,(0,90,0))
    with hot('diary'), only('ward_open'), unless('diary'), at(W/2-.62,3.02,.13,-80): box(0,0,0,.17,.23,.03,P('#3a4a5a',.7,0,.3,14,.2),.006); box(0,-.04,.031,.172,.02,.002,P('#a88a4a',.4),0)
    with at(-W/2,3.0,0,90), hot('gwin'): window(1.0,1.7,.78,'#6a3a52')
    with at(-.05,D-.75,0,-28), hot('rocker'): rocker()
    fill(W,D,H,1.1)
    view('guest',(-.25,.16,1.66),(.05,4.4,1.05),18,['pz_rings','piece_r+pz_rings','ward_open','diary+ward_open'])
    with at(1.15,D,0): view('guest_vanity',(-.02,-1.05,1.28),(-.02,-.2,.88),32,['pz_rings','piece_r+pz_rings'])
def tilewall(c1,c2,m='#5a6460'): return brick(c1,c2,m,.152,.152,.004,.16,0,(math.pi/2,0,0),.5,.12,.5)
def bathroom(W,D,H,wp,t1,t2,fl,rail):
    room(W,D,H,wp,fl,None,crown=OAK('x')); tl=tilewall(t1,t2)
    for x,y,rz,w in((0,D,0,W),(-W/2,D/2,90,D),(W/2,D/2,-90,D)):
        with at(x,y,0,rz): box(0,-.012,0,w,.024,1.3,tl,0); box(0,-.022,1.3,w,.044,.05,P(rail,.2,0,.1,6,0,.5),.012); box(0,-.02,1.16,w,.036,.03,P(rail,.2,0,.1,6,0,.5),.006)
def omirror(w,h,crack=False,fog=None):
    m=MAHO('x'); box(0,-.012,0,w,.004,h,P('#a8b4b4',.03 if not fog else .5,1 if not fog else .3,.03,3),0)
    for dx,dz,a,b in((0,-.06,w+.12,.06),(0,h,w+.12,.06),(-w/2-.03,0,.06,h),(w/2+.03,0,.06,h)): box(dx,-.02,dz,a,.05,b,m,.012)
def R_bath2():
    W,D,H=4.8,4.2,2.8; EXPO[0]=.5
    bathroom(W,D,H,wallpaper('damask','dam_sage','#6a7a68','#80907a','#a8b498'),'#d4d8cc','#c4ccc0',check('#d8d8cc','#2c3a36',.3,.2),'#23483e')
    with at(.35,D-.62,0), hot('tub'):
        with unless('pz_pipes'): tubbath(water='#050708')
        with only('pz_pipes'): 
            tubbath(rust=False)
            lathe([(0,0),(.1,.004),(.17,.03)],P('#0c0e0e',.3,0,.5,9,.2),0,0,.215,30,(0,0,0),True,2.1,1)
            with hot('locket'), unless('locket'), at(-.1,-.1,.24): locket3d()
    with at(-1.55,D,0):
        with hot('basin'): basin()
        with hot('mirror'), at(0,0,1.42): omirror(.6,.8)
    with at(-W/2,2.6,0,90), hot('toilet'): toilet()
    with at(W/2,2.7,0,-90):
        with hot('tile'):
            with unless('tile_off'):
                for i in range(3):
                    for j in range(3): box(-.152+i*.152,-.03,.5+j*.152,.148,.014,.148,P('#8fae9c',.2,0,.1,5,0,.5),.004,(0,0,2.4 if i==1 and j==1 else 0))
            with only('tile_off'):
                box(0,-.026,.5,.47,.004,.456,P('#0a0a0a',1),0); cu=P('#a85a30',.3,1,.3,10)
                for k,z in enumerate((.58,.72,.86)): tube([(-.22,-.035,z),(.22,-.035,z)],.016,cu)
                for x in(-.1,.1): tube([(x,-.035,.52),(x,-.035,.93)],.016,cu); torus(x,-.055,.72,.03,.007,P('#8a2420',.4),(90,0,0),16)
                with at(.35,-.12,0,0,-14,8): box(0,0,.0,.148,.014,.148,P('#8fae9c',.2,0,.1,5,0,.5),.004)
        with hot('towel'): cyl(-.95,-.08,1.45,.012,.6,BRASS(),12,(0,90,0)); cloth(-.65,-.09,.85,.4,.6,P('#c8c4b4',.95,0,.12,12,.3),3,.02)
    with at(.35,D,0), hot('bwin'): window(.8,.75,1.62,None,moon=16)
    with at(-.75,D-.3,0), hot('stool'): lathe([(0,0),(.17,0),(.17,.03),(0,.03)],OAK('x'),0,0,.45); [tube([(.1*math.cos(a),.1*math.sin(a),.45),(.17*math.cos(a),.17*math.sin(a),0)],.014,OAK()) for a in(0.5,2.6,4.7)]; candle(0,0,.48,.12,e=8)
    fill(W,D,H,1.1)
    view('bath2',(-.05,.14,1.6),(.1,3.6,.98),17,['pz_pipes','locket+pz_pipes','tile_off'])
    with at(.35,D-.62,0): view('bath2_tub',(-.15,-1.05,1.75),(-.05,.02,.45),24,['pz_pipes','locket+pz_pipes'])
def locket3d():
    m=BRASS(); lathe([(0,0),(.028,0),(.034,.006),(.028,.012),(0,.014)],m,0,0,0,30,(0,0,0),True,.85,1.1); torus(0,.045,.006,.008,.002,m,n=14)
    for i in range(26): a=i*.24; torus(.03+.05*math.sin(a)+a*.012,.06+.035*math.cos(a*1.3),.004,.005,.0014,m,(i*70%180,0,i*40),10)
def dartboard():
    def f(im,d):
        W,H=im.size; d.ellipse((0,0,W,H),fill=(18,14,12))
        for r,c1,c2 in((.42,(150,30,28),(24,90,56)),(.39,(206,190,150),(20,18,18)),(.27,(150,30,28),(24,90,56)),(.245,(206,190,150),(20,18,18))):
            for k in range(20): d.pieslice((W/2-r*W,H/2-r*W,W/2+r*W,H/2+r*W),k*18-9,k*18+9,fill=c1 if k%2 else c2)
        d.ellipse((W/2-22,H/2-22,W/2+22,H/2+22),fill=(24,90,56)); d.ellipse((W/2-11,H/2-11,W/2+11,H/2+11),fill=(160,30,28))
    return tex('dart',f,(512,512))
def chessman(x,y,z,k,c,s=1):
    m=P(c,.25,0,.12,14,0,.6); base=[(0,0),(.4,0),(.42,.06),(.36,.12),(.38,.18),(.24,.28),(.17,.5)]
    top={'q':[(.15,1.05),(.25,1.12),(.17,1.18),(.3,1.45),(.24,1.42),(.1,1.46),(.08,1.54),(0,1.58)],'k':[(.16,1.15),(.27,1.22),(.18,1.28),(.27,1.55),(.15,1.62),(0,1.64)],'p':[(.13,.62),(.22,.66),(.12,.7),(.2,.86),(.12,1.0),(0,1.03)],'r':[(.19,.8),(.28,.86),(.28,1.1),(.18,1.1),(.18,1.0),(0,1.0)],'b':[(.13,.9),(.22,.95),(.13,1.0),(.19,1.15),(.1,1.32),(.04,1.36),(0,1.42)]}[k]
    lathe([(r*.024*s,h*.044*s) for r,h in base+top],m,x,y,z,22)
def R_game():
    W,D,H=6.6,5.8,2.95; EXPO[0]=.85
    room(W,D,H,wallpaper('stripes','str_green','#1f3a2e','#1a3026','#a88a4a',rep=.5),planks('#5e3820'),DARK(),1.0)
    with at(-.55,2.9,0):
        with hot('billiard'):
            m=MAHO('x'); g=P('#1f6a44',.95,0,.12,30,.05); box(0,0,.55,2.5,1.4,.2,m,.012); box(0,0,.75,2.3,1.2,.03,g,.002)
            for s in(-1,1): box(0,s*.66,.74,2.56,.14,.09,m,.02); box(0,s*.575,.76,2.26,.05,.055,g,.015); box(s*1.21,0,.741,.14,1.18,.087,m,.02); box(s*1.125,0,.76,.05,1.1,.055,g,.015)
            for x in(-1.13,0,1.13):
                for s in(-1,1): cyl(x,s*.58,.77,.055,.065,P('#060403',1),20); torus(x,s*.6,.832,.06,.008,BRASS(),n=20)
            for x in(-1.05,1.05):
                for s in(-1,1): turned(x,s*.52,0,.56,.09,MAHO())
            r=random.Random(5)
            for i,c in enumerate(('#c8a02a','#1c3a8a','#a01c1c','#4a1c5a','#c05a1c','#1c5a34','#5a1418','#0c0c0c','#e8e0c8')): sph(r.uniform(-.9,.9),r.uniform(-.42,.42),.812,.03,P(c,.06,0,.03,5,0,1),n=20)
            tube([(-.5,-.75,.85),(.75,.12,.84)],.011,OAK('x'),taper=(1.3,.6))
        with hot('wkey'), unless('wkey'), at(1.07,-.545,.835,-35,0,0,1.15): key3d('copper')
        with at(0,0,1.95): 
            tube([(-.75,0,.0),(-.75,0,1.0)],.008,BRASS()); tube([(.75,0,0),(.75,0,1.0)],.008,BRASS()); cyl(-.95,0,.02,.012,1.9,BRASS(),12,(0,90,0))
            for x in(-.6,.6): lathe([(.05,.0),(.25,-.17),(.255,-.18),(.24,-.18),(.04,-.02)],P('#1f5a3a',.2,0,.1,6,0,.6),x,0,.0,30); sph(x,0,-.1,.035,emit('#ffdf9a',14)); light('POINT',(x,0,-.16),26,'#ffcc90',.06,'fire')
    with at(1.0,D,0), hot('darts'):
        with at(0,-.03,1.75): cyl(0,.02,0,.27,.04,DARK(),40,(90,0,0)); pic(0,-.026,-.23,.46,.46,imgmat(dartboard(),.9))
        for i in range(3): tube([(-.004+i*.008,-.05,1.752-i*.006),(-.02+i*.03,-.2,1.77-i*.012)],.005,BRASS()); 
    with at(-1.15,D,0), hot('cues'): 
        box(0,-.03,.75,.62,.05,.1,MAHO('x'),.01); box(0,-.03,1.8,.62,.05,.1,MAHO('x'),.01)
        for k in range(5): tube([(-.24+k*.12,-.07,.8),(-.24+k*.12,-.07,2.2 if k!=3 else 1.5)],.012,OAK(),taper=(1.4,.6))
    with at(.0,D,0): painting_wall(-.05,1.9,.8,.55,seascape('sea3',12,True,False),'eyepaint')
    with at(2.25,D-1.35,0):
        with hot('chess'):
            table(.72,.72,.72,leg=.035); box(0,0,.722,.56,.56,.02,MAHO('x'),.004); sheet(0,0,.7435,.5,.5,imgmat(tex('chess',lambda im,d:[d.rectangle((i*64,j*64,i*64+64,j*64+64),fill=(206,184,138) if (i+j)%2==0 else (74,40,22)) for i in range(8) for j in range(8)],(512,512)),.25))
            for (c,rw) in QFIX: chessman(-.21875+c*.0625,.21875-rw*.0625,.744,'q','#e8dcc0',1.2)
            with unless('pz_queens'):
                for k in range(5): chessman(-.33,-.2+k*.09,.722,'q','#e8dcc0',1.2)
            with only('pz_queens'): 
                box(0,-.42,.6,.4,.2,.02,MAHO('x'),.004); box(0,-.52,.6,.42,.02,.08,MAHO('x'),.006)
                with unless('piece_q'), hot('qpiece'): signpiece(4,(0,-.43,.632),.09,(0,0,0))
        with at(-.02,-.72,0,180), hot('chairs'): chair(seat='#1f4a34') if False else None
        with at(.62,.05,0,-90), hot('chairs'): chair(seat='#1f4a34')
        with at(-.62,.05,0,90), hot('chairs'): chair(seat='#1f4a34')
    with at(-W/2,3.4,0,90), hot('gmwin'): window(1.1,1.7,.78,'#1f4a34')
    fill(W,D,H,1.05)
    view('game',(.35,.16,1.72),(.15,4.8,1.0),18,['wkey','pz_queens','piece_q+pz_queens'])
    with at(2.25,D-1.35,0): view('game_chess',(0,-1.0,1.45),(0,-.1,.72),28,['pz_queens','piece_q+pz_queens'])
    with at(-.55,2.9,0): view('game_pocket',(.62,-1.35,1.55),(1.0,-.45,.78),32,['wkey'])
QFIX=[(5,1),(1,4),(2,6)]
# ============ third floor ============
def attic(w,d,h,wp,floor,wall=1.5,ridge=True):
    """sloped ceiling room"""
    link(bpy.data.objects.new('floor',mesh([(-w/2,0,0),(w/2,0,0),(w/2,d,0),(-w/2,d,0)],[(0,1,2,3)])),floor); t=w*.2
    p,rep=wp; m=imgmat(p,.85,bump=.15); pl=P('#8a7e6a',.95,0,.3,3,.3)
    for s in(-1,1):
        with at(s*w/2,d/2,0,-90*s): wallquad(d,wall,wp,0,0,0,0); box(0,-.02,0,d,.04,.18,OAK('x'),.01); box(0,-.03,wall-.05,d,.06,.08,OAK('x'),.01)
        quad(*([(s*w/2,0,wall),(s*w/2,d,wall),(s*t,d,h),(s*t,0,h)]),pl)
        for k in range(int(d/1.1)+1):
            y=.35+k*1.1
            if y<d: tube([(s*(w/2),y,wall),(s*t,y,h)],.05,OAK('y'))
    quad((-t,0,h),(t,0,h),(t,d,h),(-t,d,h),pl)
    link(bpy.data.objects.new('g',mesh([(-w/2,d,0),(w/2,d,0),(w/2,d,wall),(t,d,h),(-t,d,h),(-w/2,d,wall)],[(0,1,2,3,4,5)],uv=[(-w/2/rep,0),(w/2/rep,0),(w/2/rep,wall/rep/1.25),(t/rep,h/rep/1.25),(-t/rep,h/rep/1.25),(-w/2/rep,wall/rep/1.25)])),m)
    link(bpy.data.objects.new('g',mesh([(-w/2,0,0),(w/2,0,0),(w/2,0,wall),(t,0,h),(-t,0,h),(-w/2,0,wall)],[(0,1,2,3,4,5)])),P('#4a4034',.9)); box(0,d-.02,0,w,.04,.18,OAK('x'),.01)
def lanternlight(e=70,x=.35,y=.5,z=1.2): light('POINT',(x,y,z),e,'#ffcf94',.12,'fire')
def cobweb(x,y,z,s=.6,rz=0,rx=0):
    m=P('#b8b8b4',1); 
    with at(x,y,z,rz,rx):
        for a in(0,.4,.8,1.2,1.57): tube([(0,0,0),(s*math.cos(a),0,-s*math.sin(a))],.0012,m)
        for r in(.25,.45,.65,.85): tube([(s*r*math.cos(a),0,-s*r*math.sin(a)*(1-.06*(i%2))) for i,a in enumerate([k*1.57/8 for k in range(9)])],.0009,m)
def R_hall3():
    W,D,H=3.6,8.2,2.7; EXPO[0]=.75; attic(W,D,H,wallpaper('damask','dam_grey','#4e5450','#646a62','#828a7e'),planks('#54402e',.2),2.15)
    with at(-W/2,2.9,0,90), hot('d_nursery'): door(P('#b8b4a0',.6,0,.2,9,.1),h=1.98,plate='RUTH')
    with at(W/2,2.9,0,-90), hot('d_oldbath'): door(OAK(),h=1.98)
    with at(0,D,0):
        with hot('roundwin'), at(0,-.02,1.95): pic(0,-.0,-.32,.64,.64,imgmat(tex_night(),1,emis=1.2)); poly([(.6*math.cos(t),.6*math.sin(t)) for t in [2*math.pi*i/30 for i in range(30)]],.1,OAK('x'),(0,-.05,0),(90,0,0),.01,[[(.3*math.cos(t),.3*math.sin(t)) for t in [2*math.pi*i/30 for i in range(30)]]]); box(0,-.05,-.3,.03,.03,.6,OAK(),.004); box(-.0,-.05,-.015,.6,.03,.03,OAK('x'),.004)
    with at(-.55,D-1.7,0), hot('d_obs'):
        for s in(-1,1): tube([(s*.27,0,0),(s*.27,1.0,2.75)],.035,OAK())
        for k in range(9): z=.25+k*.29; tube([(-.27,z/2.75,z),(.27,z/2.75,z)],.022,OAK('x'))
        box(0,1.05,2.62,.9,.9,.06,P('#0a1420',1,0,0,3,0,0,.4),0); text('TO THE STARS',.075,BRASS(),(.0,.62,2.25),(60,0,0)) if False else None
    with hot('trunk'):
        with at(1.2,D-1.1,0,-14): box(0,0,0,.95,.55,.5,wood('#4a3422','x'),.02); box(0,0,.5,.97,.57,.12,wood('#4a3422','x'),.05); [box(x,0,-.0,.06,.59,.64,IRON(),.006) for x in(-.35,.35)]; box(0,-.29,.4,.12,.03,.14,BRASS(),.006)
        with at(1.3,D-2.4,0,8): box(0,0,0,.6,.5,.45,P('#8a7450',.95,0,.2,6,.2),.01); box(.05,.02,.45,.45,.4,.3,P('#7a6848',.95,0,.2,6,.2),.01)
    with hot('radiator'), at(-1.35,4.6,0): cloth(0,0,0,.7,1.3,P('#a8a498',.95,0,.12,5,.2),5,.1)
    cobweb(-1.75,D-.1,2.1,.7); cobweb(1.7,3.9,2.1,.6,180)
    lanternlight(120,.4,.6,1.3); light('AREA',(0,D*.55,2.6),46,'#ffe2c0',1.6); light('AREA',(0,.2,2.2),20,'#b4c4ec',1.6,look=(0,D,.8)); light('AREA',(0,D-.2,1.95),30,'#9ab8ee',.6,look=(0,0,.4))
    with only('ghost'), at(.15,5.2,0): ruth3d(True)
    view('hall3',(.1,.2,1.6),(0,6.6,1.3),18,['ghost'])
def ruth3d(glow=False):
    b=.13 if glow else .3; d=P('#cfe6ee',.9,0,.1,5,.2,0,b); sk=P('#dcecf0',.7,0,.05,9,0,0,b*1.1); hr=P('#5a7078',.9,0,.4,20,.4,0,b*.3); dk=P('#020406',.9)
    folds(lathe([(0,.05),(.3,.05),(.27,.2),(.2,.5),(.135,.78),(.13,.9),(.1,.98),(.05,1.0),(0,1.0)],d,0,0,0,40,(0,0,0),True,1,.8),.05,.16)
    for s in(-1,1): 
        folds(tube([(s*.09,0,.93),(s*.17,-.02,.78),(s*.17,-.08,.6)],.045,d),.02,.1); tube([(s*.17,-.08,.6),(s*.15,-.12,.5)],.022,sk); sph(s*.147,-.127,.485,.026,sk,sz=1.3)
    cyl(0,0,.97,.035,.09,sk); sph(0,-.01,1.13,.093,sk,.92,1,1.18)
    folds(sph(0,.022,1.155,.108,hr,1,.98,1.12),.02,.08)
    for i in range(46):
        a=-1.75+3.5*i/45+math.pi/2; x,y=.1*math.cos(a),.025+.1*math.sin(a); tube([(x*.8,y*.9,1.22),(x*1.12,y*1.1,1.08),(x*1.25+RNG.uniform(-.02,.02),y*1.2,.9),(x*1.3+RNG.uniform(-.03,.03),y*1.15,.74+RNG.uniform(-.06,.05))],.013,hr,taper=(1,.3))
    for s in(-1,1): sph(s*.034,-.092,1.142,.017,dk,1.1,.7,1.25)
    sph(0,-.1,1.085,.011,dk,1.5,.6,.7); rock(0,-.104,1.115,.010,sk,.8,1,1.3,1,.1,2)
def musicbox(crank=False,op=True):
    m=MAHO('x'); box(0,0,0,.3,.2,.1,m,.006); box(0,-.101,.02,.2,.006,.06,BRASS(),.002)
    if op: 
        with at(0,.1,.1,0,105): box(0,-.1,0,.3,.2,.025,m,.006)
        box(0,0,.098,.27,.17,.004,P('#5a1420',.95),0); cyl(-.09,.03,.125,.026,.18,BRASS(),24,(0,90,0)); 
        for i in range(8): box(-.07+i*.02,-.045,.112,.016,.06,.004,SILVER(),.001)
    if crank: 
        with at(.17,0,.05): tube([(-.02,0,0),(.03,0,0),(.03,0,.07),(.07,0,.07)],.006,BRASS()); sph(.075,0,.07,.013,MAHO(),n=12)
def dollroom(w,h,d,wp,fl):
    p,rep=wp; box(0,0,-.01,w,d,.014,wood(fl,'x'),0); quad((-w/2,d/2-.001,0),(w/2,d/2-.001,0),(w/2,d/2-.001,h),(-w/2,d/2-.001,h),imgmat(p,.8))
DOLLROOMS=[('observatory',-1,2),('nursery',1,2),('bedroom',-1,1),('library',1,1),('kitchen',-1,0),('parlour',1,0)]
DW,DH,DD=.52,.36,.36
def dollhouse3d(op=False):
    w=DW*2+.09; ext=P('#8a3a30',.6,0,.18,9,.1); tr=P('#e0d8c0',.55,0,.1,9,.05); rf=brick('#4a4a54','#3a3a44','#1c1c22',.06,.04,.002,.8,.5)
    box(0,0,0,w+.12,DD+.14,.14,OAK('x'),.01); 
    with only('pz_doll'): box(0,-.3,.02,.42,.26,.1,OAK('x'),.006) ; box(0,-.3,.105,.38,.22,.02,P('#0a0705',1),0)
    with unless('pz_doll'): box(0,-DD/2-.072,.025,.44,.012,.09,OAK('x'),.004); sph(0,-DD/2-.09,.07,.012,BRASS(),n=12)
    z0=.155
    for x in(-w/2+.012,0,w/2-.012): box(x,0,z0-.015,.024,DD,DH*3+.03,ext if x else tr,.002)
    for k in range(4): box(0,0,z0+k*DH-.02,w,DD,.02,tr,.002)
    box(0,DD/2+.006,z0,w,.012,DH*3,ext,0)
    wps={'observatory':wallpaper('stars','dstar','#1c2648','#c8b060','#8a94c0'),'nursery':wallpaper('stars','dstar2','#a8b8c8','#e0c0c0','#e8e0c0'),'bedroom':wallpaper('stripes','str_blue','#2c4258','#24364a','#8a9aa8'),'library':wallpaper('damask','dam_plum','#4a2238','#7a4258','#a06a70'),'kitchen':wallpaper('stripes','dkit','#c8c4a8','#b8b494','#7a9a88'),'parlour':wallpaper('stripes','str_red','#6a2420','#54201c','#a8864a')}
    for n,sx,k in DOLLROOMS:
        with at(sx*(DW/2+.012),0,z0+k*DH):
            with hot('dr_'+n): dollroom(DW,DH-.02,DD-.02,wps[n],'#8a5a34')
            with hot('dr_'+n), at(0,DD/2-.03,0,0,0,0,1):
                if n=='observatory': tube([(-.16,-.06,.0),(-.14,-.07,.12)],.004,BRASS()); cyl(-.2,-.07,.09,.016,.16,BRASS(),16,(0,58,0)); box(.17,-.02,0,.1,.06,.1,MAHO(),.003); sph(.17,-.02,.125,.024,P('#40607a'),n=14)
                if n=='nursery': box(-.18,-.05,.03,.12,.09,.05,tr,.003); [box(-.235+j*.018,-.095,.03,.004,.004,.09,tr,0) for j in range(7)]; box(.18,-.03,0,.1,.07,.06,P('#a02c28'),.004)
                if n=='bedroom': box(-.12,-.09,0,.16,.22,.06,P('#2a3f6e',.9),.012); box(-.12,.0,0,.17,.015,.15,MAHO(),.004); box(-.12,-.02,.055,.13,.05,.025,P('#e0dccc'),.01); box(.18,-.02,0,.09,.06,.2,MAHO(),.004)
                if n=='library': 
                    box(-.13,-.01,0,.2,.04,.27,MAHO(),.003); [box(-.21+j*.0165,-.036,.03+r_*.078,.013,.02,RNG.uniform(.045,.062),P(RNG.choice(['#7a2420','#24507a','#2a6a40','#a07a2a'])),0) for j in range(10) for r_ in range(3)]; box(.15,-.05,0,.12,.07,.07,MAHO('x'),.004)
                if n=='kitchen': box(-.17,-.03,0,.13,.07,.11,IRON(),.004); cyl(-.14,-.02,.1,.011,.23,IRON(),12); box(.15,-.04,0,.15,.08,.09,OAK('x'),.004); cyl(.13,-.05,.09,.02,.025,P('#a85a30',.3,1),14)
                if n=='parlour': box(-.14,-.02,0,.19,.05,.16,MAHO(),.004); box(-.14,-.046,0,.1,.006,.09,P('#0c0806'),0); [sph(-.17+j*.02,-.052,.018,.012,emit('#ff7a20',4),n=8) for j in range(4)]; box(.17,-.04,0,.11,.09,.06,P('#1f4a34'),.012); box(.17,-.0,0,.11,.025,.14,P('#1f4a34'),.01)
    top=z0+3*DH
    for s in(-1,1):
        with at(0,0,top+.0): quad((s*(w/2+.06),-DD/2-.04,0),(s*(w/2+.06),DD/2+.04,0),(0,DD/2+.04,.36),(0,-DD/2-.04,.36),rf); tube([(s*(w/2+.06),-DD/2-.04,0),(0,-DD/2-.04,.36)],.012,tr)
    poly([(-w/2-.04,0),(w/2+.04,0),(0,.33)],.01,ext,(0,-DD/2-.0,top),(90,0,0),0); sym3d('star',.07,.01,BRASS(),(0,-DD/2-.012,top+.13),(90,0,0)); box(.32,.06,top+.05,.09,.09,.36,brick('#6a3a2a','#4a2820','#1c1614',.05,.025,.002),.002)
    fx('none',(0,0,0))
def horse3d():
    c=P('#c8b89a',.5,0,.2,9,.05,.2); r=P('#8a2420',.5); wd=MAHO()
    for s in(-1,1): tube([(s*.13,-.02+.0,.12)]+[(s*.13,-.42+k*.084,.035+((k-5)/5)**2*.11) for k in range(11)],.02,r); 
    folds(sph(0,0,.5,.13,c,.95,1.9,1.05),.01,.2)
    tube([(0,-.2,.55),(0,-.3,.7),(0,-.36,.82)],.075,c,taper=(1.2,.75)); lathe([(0,-.09),(.04,-.08),(.055,0),(.062,.08),(.03,.13),(0,.14)],c,0,-.42,.82,16,(65,0,0))
    for s in(-1,1): 
        for y,yy in((-.17,-.3),(.17,.32)): tube([(s*.07,y,.46),(s*.11,(y+yy)/2,.27),(s*.13,yy,.08)],.028,c,taper=(1.2,.7))
        poly([(0,0),(.02,.06),(-.02,.06)],.008,c,(s*.04,-.36,.88),(90,0,0)); sph(s*.052,-.42,.85,.01,P('#080808',.1),n=10)
    for k in range(9): tube([(0,-.18-k*.02,.64+k*.03),(.03*(-1)**k,-.12-k*.02,.6+k*.03)],.02,P('#2a1c14',.95),taper=(1,.4))
    tube([(0,.24,.56),(0,.34,.5),(0,.36,.32)],.03,P('#2a1c14',.95),taper=(1,.3)); box(0,.0,.6,.2,.22,.04,r,.018)
    for y in(-.3,.32): cyl(-.15,y,.1,.013,.3,wd,12,(0,90,0))
def R_nursery():
    W,D,H=6.2,5.4,2.9; EXPO[0]=.7; attic(W,D,H,wallpaper('stars','nstar','#3c5270','#d8c890','#9ab0c8'),planks('#7a5636',.18),1.55)
    rug(-.2,2.3,2.8,1.9,rugtex('rug_nur','#8a4a4a','#2c4258','#d8c8a0','#a8b8c0'))
    with at(.95,D-.42,.42,-8):
        box(0,0,-.42,1.5,.75,.42,OAK('x'),.012)
        with hot('doll'): dollhouse3d()
        with hot('gearD'), only('pz_doll'), unless('gearD'): gear(0,-.31,.145,.07,12,.018,(16,0,10),SILVER())
    with at(-1.0,D-.3,0):
        with hot('shelfn'): box(0,0,.0,1.25,.5,.75,P('#d8d0bc',.6,0,.12,8,.05),.012); box(0,0,.75,1.35,.56,.035,P('#d8d0bc',.6,0,.12,8,.05),.01); [box(x,-.255,.08,.52,.02,.56,P('#c8c0ac',.6,0,.12,8,.05),.01) for x in(-.3,.3)]
        with hot('mbox'), at(-.12,-.02,.787):
            with unless('crank_in'): musicbox(False)
            with only('crank_in'): musicbox(True)
        with hot('dolls'): 
            with at(.38,0,.787,12,0,0,.32): ruthdoll()
            bear(-.48,.02,.787)
    with at(-W/2+.62,2.6,0,82), hot('crib'):
        w=P('#d8d0bc',.6,0,.12,8,.05)
        for y in(-.32,.32):
            box(0,y,.95,1.3,.04,.05,w,.01); box(0,y,.3,1.3,.04,.05,w,.01)
            for k in range(13): cyl(-.6+k*.1,y,.33,.011,.63,w,10)
        for x in(-.65,.65):
            box(x,0,.3,.04,.66,.85,w,.012)
            for y in(-.32,.32): cyl(x,y,0,.026,1.2,w,14); sph(x,y,1.22,.035,w)
        box(0,0,.4,1.22,.58,.12,P('#c8ccd0',.95,0,.1,6,.1),.04); box(.1,0,.48,.95,.6,.07,P('#7a94a8',.95,0,.1,6,.2),.03)
    with at(W/2-.8,2.9,0,-62), hot('tchest'):
        r=P('#8a2c26',.5,0,.2,8,.1); box(0,0,0,.95,.55,.45,r,.014); [box(x,0,0,.05,.57,.46,BRASS(),.004) for x in(-.42,.42)]
        with unless('pz_slide'): 
            box(0,0,.45,.97,.57,.1,r,.02); sheet(0,0,.554,.44,.44,imgmat(seascape('sea2',7,False),.5)); 
            for k in(1,2): box(-.22+k*.147,0,.553,.006,.44,.004,P('#1a0c08'),0); box(0,-.22+k*.147,.553,.44,.006,.004,P('#1a0c08'),0)
        with only('pz_slide'):
            box(0,0,.44,.86,.46,.012,P('#0a0504',1),0)
            with at(0,.28,.46,0,98): box(0,-.28,0,.97,.57,.1,r,.02)
            bear(-.25,.05,.42); box(.2,.08,.4,.2,.14,.1,P('#3a5a7a'),.01)
            with unless('piece_s'), hot('spiece'): signpiece(1,(.0,-.12,.47),.11,(20,0,0))
    with at(.0,2.75,0,152), hot('horse'): horse3d()
    with only('ghost'), at(-1.95,4.35,0,25), hot('ruth'): ruth3d(True); light('POINT',(0,-.4,1.0),10,'#a0d8e8',.2)
    lanternlight(130,.5,.5,1.4); light('AREA',(0,2.6,2.75),64,'#ffe2c0',1.8); light('AREA',(0,.3,2.2),26,'#b4c4ec',2,look=(0,D,.8))
    view('nursery',(.05,.15,1.6),(.05,4.4,.85),17,['ghost','crank_in','pz_doll','gearD+pz_doll','pz_slide','piece_s+pz_slide'])
    with at(.95,D-.42,.42,-8): view('nursery_doll',(0,-1.78,.98),(0,0,.545),28,['pz_doll','gearD+pz_doll'])
    with at(W/2-.8,2.9,0,-62): view('nursery_chest',(.05,-1.15,1.35),(0,.0,.42),30,['pz_slide','piece_s+pz_slide'])
def bear(x,y,z):
    c=P('#8a6238',.98,0,.25,30,.6)
    with at(x,y,z): 
        sph(0,0,.08,.065,c,1,.85,1.15); sph(0,-.01,.19,.052,c); sph(0,-.052,.182,.022,c)
        for s in(-1,1): sph(s*.04,0,.235,.02,c); sph(s*.075,-.03,.1,.026,c,sz=1.6); sph(s*.045,-.07,.03,.03,c,sy=1.6); sph(s*.018,-.055,.2,.006,P('#050505',.1),n=8)
def ruthdoll():
    d=P('#9a3a44',.8,0,.2,12,.2); sk=P('#ecdcc8',.15,0,.03,9,0,.7); lathe([(0,0),(.26,0),(.2,.3),(.1,.5),(.1,.62),(0,.64)],d); sph(0,0,.78,.13,sk,.95,.95,1.1); sph(0,.03,.82,.14,P('#6a4422',.8,0,.3,20,.4),1,.95,1.05)
    for s in(-1,1): tube([(s*.1,0,.58),(s*.2,-.05,.42),(s*.2,-.1,.32)],.03,sk); sph(s*.045,-.118,.8,.016,P('#0a0a10',.05),n=10)
    tube([(.02,-.125,.87),(.05,-.12,.8),(.03,-.128,.72)],.0025,P('#050505'))
def R_oldbath():
    W,D,H=4.6,4.4,2.8; EXPO[0]=.7; attic(W,D,H,wallpaper('damask','dam_rot','#5c5a44','#6e6a50','#7e7658'),check('#a8a490','#3a3a34',.24,.4),1.6)
    with at(.45,D-.65,0), hot('oldtub'): tubbath('#b8ac94','#3a1408',True); [tube([(-.3+k*.05,-.33,.62),(-.32+k*.06,-.4,.45),(-.3+k*.05+RNG.uniform(-.05,.05),-.38,.2),(-.25+k*.08,-.55,.015)],.006,P('#0c0807',.4)) for k in range(9)]
    with at(-1.35,D,0):
        with hot('oldsink'): basin('#b8ac94')
        with hot('oldmirror'), at(0,0,1.38): 
            omirror(.58,.78)
            with only('fogged'): box(0,-.016,0,.58,.004,.78,imgmat(paperfog(),.6),0) if False else pic(0,-.018,0,.58,.78,imgmat(paperfog(),.6))
    with at(-W/2,2.7,0,90), hot('medcab'):
        m=P('#c8c4b0',.5,0,.2,9,.1)
        box(0,-.08,.95,.62,.16,.6,m,.01)
        with unless('laudanum'), only('med_open'): bottle(-.08,-.12,1.02,'#5a2a10',.8)
        with only('med_open'): box(0,-.165,.99,.54,.004,.52,P('#14100c',1),0); bottle(.12,-.19,1.0,'#2a3a4a',.5); lathe([(0,0),(.02,0),(.012,.08),(.03,.09),(.028,.14),(0,.15)],WAX(),-.2,-.2,1.0)
        with unless('med_open'): box(0,-.17,.97,.58,.02,.56,m,.01); box(0,-.185,1.03,.36,.01,.4,P('#8a9494',.15,.9),.004); box(0,-.19,1.2,.04,.004,.12,P('#a02020'),0); box(0,-.19,1.24,.12,.004,.04,P('#a02020'),0); sph(-.25,-.19,1.22,.012,BRASS(),n=12)
        with only('med_open'):
            with unless('laudanum'), hot('laudanum'): bottle(-.06,-.2,1.0,'#6a3410',1.0)
            with at(.29,-.17,0,110): box(-.29,0,.97,.58,.02,.56,m,.01)
    with at(W/2,2.5,0,-90), hot('oldtoilet'): toilet()
    cobweb(-2.25,D-.1,1.6,.6); 
    lanternlight(110,.4,.5,1.3); light('AREA',(0,2.2,2.65),52,'#ffe2c0',1.4); light('AREA',(0,.3,2.0),20,'#b4c4ec',1.6,look=(0,D,.8))
    view('oldbath',(.0,.14,1.6),(0,3.8,.95),17,['fogged','med_open','laudanum+med_open'])
    with at(-1.35,D,0): view('oldbath_mirror',(0,-1.0,1.72),(0,0,1.68),36,['fogged'])
def paperfog():
    def f(im,d):
        W,H=im.size; n=noise2(W,H,4,3,5); a=(np.array([120,132,132])*(.75+.45*n[...,None])); im.paste(Image.fromarray(np.clip(a,0,255).astype('uint8'))); ft=ImageFont.truetype(FONTS['felli'],60)
        for i,l in enumerate(('roar first','sleep last','- R.')): 
            w=d.textlength(l,font=ft); d.text(((W-w)/2,170+i*92),l,font=ft,fill=(24,34,36)); d.line((W/2-w*.3+i*40,240+i*92,W/2-w*.3+i*40+3,290+i*92),fill=(50,62,64),width=4)
        im.paste(im.filter(ImageFilter.GaussianBlur(1)))
    return tex('fog',f,(400,540))
FONTS['felli']=HERE+'/fonts/felli.ttf'
RSYM=['eye','moon','star','wave','fish','key','skull','sun']
def orrery3d(pos=(4,0,2,6)):
    m=MAHO(); lathe([(0,0),(.3,0),(.3,.04),(.07,.1),(.05,.5),(.09,.7),(.06,.78),(0,.78)],m); lathe([(0,0),(.46,0),(.47,.02),(.44,.035),(0,.035)],BRASS(),0,0,.78,60); lathe([(0,0),(.05,0),(.02,.03),(.015,.2),(0,.2)],BRASS(),0,0,.81); sph(0,0,1.03,.06,P('#e8b040',.2,1,.1,9,0,0,.4))
    for k,n in enumerate(RSYM): a=math.pi/2-k*math.pi/4; sym3d(n,.038,.006,P('#1a1006'),(.39*math.cos(a),.39*math.sin(a),.816),(0,0,-k*45))
    for i,(r,c,rr) in enumerate(((.13,'#d8d8e0',.026),(.19,'#a83a24',.03),(.25,'#e0c890',.034),(.31,'#b89a5a',.036))):
        a=math.pi/2-pos[i]*math.pi/4; z=.9+.035*i; tube([(0,0,z),(r*math.cos(a),r*math.sin(a),z)],.005,BRASS()); sph(r*math.cos(a),r*math.sin(a),z+.04,rr,P(c,.3,.3,.3,30)); 
        if i==3: torus(r*math.cos(a),r*math.sin(a),z+.04,.055,.005,BRASS(),(20,0,0))
def telescope3d(lens=False):
    m=MAHO()
    for k in range(3): a=k*2.094+.5; tube([(.05*math.cos(a),.05*math.sin(a),1.15),(.6*math.cos(a),.6*math.sin(a),0)],.03,m); 
    cyl(0,0,1.1,.07,.16,BRASS()); 
    with at(0,0,1.36,0,34):
        b=BRASS(); lathe([(0,-1.0),(.055,-1.0),(.055,-.75),(.075,-.74),(.075,-.3),(.1,-.28),(.1,.9),(.115,.92),(.115,1.1),(.1,1.1),(.1,.95),(0,.95)],b,0,0,0,32,(-90,0,0)); 
        for y in(-.3,0,.3,.7): torus(0,y,0,.102,.009,DARK(),(90,0,0))
        lathe([(0,0),(.028,0),(.028,.12),(.04,.13),(.04,.16),(0,.15)],P('#141210',.4),0,-1.0,0,20,(90,0,0)); torus(.0,0,-.16,.09,.01,b,(0,90,0))
def ciphertable():
    table(1.35,.7,.76,leg=.04)
def cwheel3d(z=0): 
    lathe([(0,0),(.2,0),(.2,.015),(0,.015)],BRASS(),0,0,z,60); lathe([(0,0),(.145,0),(.145,.012),(0,.012)],SILVER(),0,0,z+.015,60); lathe([(0,0),(.03,0),(.02,.02),(0,.025)],BRASS(),0,0,z+.027)
    for i in range(26): a=math.pi/2-i*2*math.pi/26; text(chr(65+i),.03,P('#140c06'),(.172*math.cos(a),.172*math.sin(a),z+.0155),(0,0,math.degrees(a)-90),.0006); text(chr(65+i),.027,P('#140c06'),(.122*math.cos(a),.122*math.sin(a),z+.0275),(0,0,math.degrees(a)-90),.0006)
def chartimg():
    def f(im,d):
        W,H=im.size; n=noise2(W,H,4,8,6); im.paste(Image.fromarray(np.clip(np.array([24,34,66])*(.7+.6*n[...,None]),0,255).astype('uint8'))); ink=(214,196,140); ft=lambda s,k='fell':ImageFont.truetype(FONTS[k],s)
        d.rectangle((14,14,W-14,H-14),outline=ink,width=3); t="THE FISHERMEN'S SKY"; d.text(((W-d.textlength(t,font=ft(34,'sc')))/2,26),t,font=ft(34,'sc'),fill=ink)
        serp=[(90+i*42,150+math.sin(i*.9)*34+i*9) for i in range(10)]; d.line(serp,fill=ink,width=3); [d.ellipse((x-5,y-5,x+5,y+5),fill=(240,230,190)) for x,y in serp]; d.text((110,90),'the Serpent',font=ft(26,'felli'),fill=ink)
        x,y=serp[-1]; d.line((x+14,y+10,x+70,y+48),fill=ink,width=2); d.polygon([(x+78,y+54),(x+62,y+50),(x+70,y+38)],fill=ink)
        X,Y=590,340; d.arc((X-24,Y-62,X+24,Y-14),180,360,fill=ink,width=3); d.polygon([(X-26,Y-34),(X+26,Y-34),(X+36,Y+34),(X-36,Y+34)],outline=ink,width=3); d.text((X-92,Y+44),'the Drowned Lamp',font=ft(26,'felli'),fill=ink)
        X,Y=150,335; d.line((X,Y-60,X,Y+50),fill=ink,width=3); d.arc((X-34,Y-90,X+34,Y-14),0,180,fill=ink,width=3); [d.line((X+k*34,Y-52,X+k*34,Y-82),fill=ink,width=3) for k in(-1,0,1)]; d.text((X-52,Y+56),'the Trident',font=ft(26,'felli'),fill=ink)
        d.text((40,H-46),'- the number of its stars I leave to him who looks. J.M.',font=ft(22,'felli'),fill=ink)
    return tex('chart',f,(720,480))
def R_observatory():
    W=6.4; EXPO[0]=.75; N=16; R=3.3; st=brick('#6a6864','#5a5854','#2a2826',.42,.2,.01,.85)
    link(bpy.data.objects.new('floor',mesh([(R*math.cos(2*math.pi*i/48),R*math.sin(2*math.pi*i/48),0) for i in range(48)],[tuple(range(48))])),planks('#4a3222',.18))
    for i in range(N):
        a=2*math.pi*(i+.5)/N; wd=2*R*math.tan(math.pi/N)
        with at(R*math.cos(a),R*math.sin(a),0,math.degrees(a)-90): box(0,.05,0,wd+.03,.1,1.75,P('#7a7468',.9,0,.3,4,.25),0); box(0,-.03,0,wd,.08,.2,MAHO('x'),.01); box(0,-.05,1.72,wd+.02,.16,.1,MAHO('x'),.012); box(-wd/2,-.02,0,.09,.1,1.75,MAHO(),.012)
    # dome with a slit
    v=[];f=[]; nu,nv=64,14
    for j in range(nv+1):
        p=j/nv*math.pi/2
        for i in range(nu): a=2*math.pi*i/nu; v.append((R*1.0*math.cos(p)*math.cos(a),R*math.cos(p)*math.sin(a),1.8+R*.8*math.sin(p)))
    for j in range(nv):
        for i in range(nu):
            am=2*math.pi*(i+.5)/nu; x=R*math.cos((j+.5)/nv*math.pi/2)*math.cos(am); y=math.sin(am)
            if abs(x)<.55 and y>0 and j>=1: continue
            f.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
    link(bpy.data.objects.new('dome',mesh(v,f,True)),P('#4a5a5a',.5,.7,.3,3,.15))
    for i in range(12):
        a=2*math.pi*i/12+.26; tube([(R*.985*math.cos(p)*math.cos(a),R*.985*math.cos(p)*math.sin(a),1.8+R*.79*math.sin(p)) for p in [k*math.pi/2/8 for k in range(9)]],.03,IRON())
    for s in(-1,1): tube([(s*.56,math.sqrt(max(0,(R*.985*math.cos(p))**2-.31)),1.8+R*.79*math.sin(p)) for p in [k*1.35/8 for k in range(9)]],.05,BRASS())
    world((.02,.03,.07),1.0); sky(skyimg('sky3',(.2,.2),12,3),60,190,110,-10)
    with at(-.1,.35,0,-38,0,0,1.25), hot('scope'): telescope3d()
    with at(1.75,1.35,0,-38):
        with hot('cwheel'): ciphertable(); 
        with hot('cwheel'), at(.05,-.02,.765): cwheel3d()
        with hot('desko'): lampoil(-.52,.12,.765); sheet(.45,.0,.768,.22,.3,PAPER(),9); 
    with at(-1.75,1.3,0), hot('orrery'):
        with unless('pz_orrery'): orrery3d((1,5,3,0))
        with only('pz_orrery'): orrery3d((4,0,2,6))
    with only('pz_orrery'), unless('lens'), hot('lens'), at(-1.75,1.3,0): cyl(0,-.12,.83,.05,.012,BRASS(),30); cyl(0,-.12,.84,.042,.008,P('#b8d8e8',.02,0,.05,3,0,1),30)
    a=math.radians(90+34)
    with at(-1.62,2.72,0,30), hot('chart'): pic(0,-.05,.72,1.32,.88,imgmat(chartimg(),.85)); [cyl(-.72,-.05,.72+z,.015,1.44,MAHO(),12,(0,90,0)) for z in(0,.88)]
    with at(1.62,2.72,0,-30), hot('card'): pic(0,-.05,.85,.56,.74,imgmat(paper('orcard',['#THE SKY','14 October 1844','','The pale MOON stood','in the house of the Fish.','Red MARS faced her','across the sun.','VENUS, two houses on','from Mars, clockwise.','Ringed SATURN kept to the','skies far from Venus,','midway between','Moon and Mars.'],(480,634),fs=33),.9))
    light('POINT',(.4,-1.9,1.6),260,'#ffdcb0',.2); light('AREA',(0,1.2,3.6),150,'#a8c4f4',1.2,look=(0,.6,0)); light('AREA',(0,-2.6,2.4),90,'#c8d4f0',2,look=(0,2,1))
    view('observatory',(0,-2.6,1.6),(0,1.8,1.45),18,['pz_orrery','lens+pz_orrery'])
    with at(-1.62,2.72,0,30): view('obs_chart',(0,-1.35,1.18),(0,0,1.16),34)
    with at(1.62,2.72,0,-30): view('obs_card',(0,-1.42,1.2),(0,0,1.22),35)
# ============ below ============
def R_cellar():
    W,D,H=6.6,6.4,2.7; EXPO[0]=.75; st=brick('#7a746a','#5e5a52','#26231f',.5,.24,.014,.9,.5,(math.pi/2,0,0),1.0,.5); fl=brick('#5e5a54','#48453f','#1c1a18',.7,.7,.014,.6,.5,(0,0,0),.8,.5)
    room(W,D,H,st,fl,None,ceil='#5a5248',crown=OAK('x'))
    for k in range(6): box(0,.6+k*1.1,H-.26,W,.18,.24,wood('#3a2818','x'),.012)
    for s in(-1,1): 
        with at(s*W/2,D/2,0,-90*s): wallquad(D,H,brick('#7a746a','#5e5a52','#26231f',.5,.24,.014,.9,.5,(math.pi/2,0,0),1.0,.5),0,-.012,0,0)
    with at(1.35,D,0):
        with hot('irondoor'):
            i=P('#4a4644',.5,.8,.4,5,.35); rust=P('#6a3a20',.8,.4,.5,7,.5)
            p=[(-.72,0),(.72,0),(.72,1.45)]+[(.72*math.cos(t),1.45+.72*math.sin(t)) for t in [math.pi*k/20 for k in range(1,20)]]+[(-.72,1.45)]; q=[(-.58,0),(.58,0),(.58,1.42)]+[(.58*math.cos(t),1.42+.58*math.sin(t)) for t in [math.pi*k/20 for k in range(1,20)]]+[(-.58,1.42)]
            poly([(x*1.0,y) for x,y in p],.16,STONE(),(0,-.06,0),(90,0,0),.02,[q])
            with unless('pz_gears'):
                poly(q,.06,i,(0,-.05,0),(90,0,0),.004)
                for z in(.35,.95,1.55): box(0,-.1,z,1.08,.03,.1,rust,.006); [sph(x,-.12,z+.05,.02,IRON(),n=10) for x in(-.45,-.15,.15,.45)]
                sym3d('eye',.16,.03,BRASS(),(0,-.12,1.32),(90,0,0))
            with only('pz_gears'):
                poly(q,.01,P('#010303',1,0,0,3,0,0,0),(0,-.03,0),(90,0,0),0); pic(0,-.045,0,.9,1.6,imgmat(tex('tunnel',lambda im,d:im.paste(Image.fromarray((np.clip(np.stack([.02+.02*(g_:=np.exp(-((np.hypot((np.arange(200)[None]-100)/50.,(np.arange(300)[:,None]-190)/90.)))*1.4)),.05+.45*g_,.05+.36*g_],-1)*(.6+.6*noise2(200,300,6,4,5)[...,None]),0,1)*255).astype('uint8'))),(200,300)),1,emis=.9))
                with at(-.58,-.06,0,-105), at(.58,0,0): box(0,0,0,1.14,.06,1.95,i,.01); [box(0,-.04,z,1.08,.03,.1,rust,.006) for z in(.35,.95,1.55)]
        with hot('mech'), at(-1.12,-.02,1.0):
            box(0,-.03,-.02,.62,.06,.72,P('#3a3634',.5,.8,.35,7,.2),.01); [cyl(a*.27,-.055,.0+b*.68,.014,.015,BRASS(),10,(90,0,0)) for a in(-1,1) for b in(0,1)]
            gear(-.19,-.08,.5,.055,10,.03,(90,0,0)); 
            with unless('pz_gears'): [cyl(x,-.06,z,.012,.07,BRASS(),12,(90,0,0)) for x,z in((-.06,.4),(.05,.5),(.12,.32))]
            with only('pz_gears'): gear(-.07,-.08,.42,.085,16,.03,(90,0,6)); gear(.06,-.08,.48,.045,8,.03,(90,0,0),SILVER()); gear(.13,-.08,.38,.065,12,.03,(90,0,0),SILVER())
            gear(.2,-.08,.22,.075,14,.03,(90,0,0)); tube([(-.19,-.1,.5),(-.19,-.16,.5),(-.27,-.18,.42),(-.27,-.24,.42)],.012,IRON())
    with at(-W/2,3.4,0,90), hot('jars'):
        for z in(.35,.95,1.55): box(0,-.2,z,2.6,.4,.05,OAK('x'),.01)
        for x in(-1.3,0,1.3): box(x,-.2,0,.07,.4,2.0,OAK(),.01)
        for z in(.4,1.0,1.6):
            for k in range(10):
                if RNG.random()<.85: jar(-1.15+k*.255,-.2+RNG.uniform(-.06,.06),z,RNG.choice(['#4a6a4a','#6a7a3a','#3a5a5a','#7a5a2a']),RNG.uniform(1.0,1.5))
    with at(-1.2,D-.75,0), hot('altar'):
        bs=P('#25252b',.35,0,.3,6,.3); box(0,0,0,1.5,.7,.12,bs,.03); box(0,0,.12,1.2,.5,.65,bs,.02); box(0,0,.77,1.6,.8,.14,bs,.03); sym3d('star',.2,.02,P('#3a9a78',.3,0,0,1,0,0,.8),(0,-.262,.45),(90,0,0)); candle(-.62,.1,.91,.16); candle(.62,.1,.91,.12); candle(.5,.22,.91,.2)
    with at(-1.2,D-.75,.915), hot('page'): sheet(0,-.12,.003,.26,.34,imgmat(paper('page',['It is by the water.','','All of it, or none of it.','','If I am standing there,','do not listen','to me.','','- E.'],fs=30),.9),8); rock(-.16,-.0,.03,.05,P('#c8bca8',.5),1.3,1,.7,3,.3,3)
    with at(.0,3.0,.004), hot('sigil'):
        rd=P('#5a1210',.6,0,.5,12); torus(0,0,-.012,1.0,.022,rd); torus(0,0,-.012,.86,.014,rd); pt=[(.86*math.sin(k*4*math.pi/5),.86*math.cos(k*4*math.pi/5),0) for k in range(5)]
        for k in range(5): a,b=Vector(pt[k]),Vector(pt[(k+1)%5]); m_=(a+b)/2; box(m_.x,m_.y,0,(a-b).length,.035,.004,rd,0,(0,0,math.degrees(math.atan2((b-a).y,(b-a).x))))
        for k,n in enumerate(RSYM): a=k*math.pi/4; sym3d(n,.055,.003,rd,(.93*math.sin(a),.93*math.cos(a),.002),(0,0,-k*45),0)
    with at(W/2-.6,3.6,0,-90), hot('barrels'):
        for x,z in((-.8,0),(0,0),(.8,0)): 
            with at(x,0,0): lathe([(0,0),(.26,0),(.33,.3),(.34,.45),(.33,.6),(.26,.9),(0,.9)],OAK(),0,0,0,26); [torus(0,0,h,r_,.012,IRON()) for h,r_ in((.12,.29),(.3,.335),(.6,.335),(.78,.29))]
    lanternlight(210,.4,.5,1.5); light('AREA',(0,2.8,2.5),70,'#ffe2c0',2); light('AREA',(0,.3,2.2),36,'#b4c4ec',2,look=(0,D,.8))
    view('cellar',(0,.16,1.65),(0,5.4,1.15),18,['pz_gears'])
    with at(-1.2,D-.75,.915): view('cellar_page',(0,-.5,.42),(0,-.11,0),34)
def tentacle(x,y,h,r,seed,m,m2,curl=1,lean=0):
    rr=random.Random(seed); pts=[]; q=Vector((x,y,-.5)); a=rr.random()*6; n=26
    for i in range(n+1):
        t=i/n; pts.append((x+lean*t*t*h+.18*h*math.sin(t*3.4+a)*t, y+.12*h*math.cos(t*3+a)*t, -.5+(h+.5)*(t if t<.72 else .72+math.sin((t-.72)*5.5*curl)*.1))); 
        if t>.72: k=(t-.72)/.28; pts[-1]=(pts[-1][0]+curl*.22*h*math.sin(k*4),pts[-1][1],pts[-1][2]+.1*h*math.sin(k*5))
    tube(pts,r,m,taper=(1,.12))
    for i in range(2,n-1):
        t=i/n; p=Vector(pts[i]); d=(Vector(pts[i+1])-p).normalized(); sd=d.cross(Vector((0,1,0))).normalized(); rad=r*(1-.88*t)
        for s in(-1,1): f=(Vector((0,-1,0))*.86+sd*s*.5).normalized(); c=p+f*rad*.93; lathe([(0,.0),(rad*.34,.0),(rad*.4,rad*.12),(rad*.26,rad*.2),(rad*.2,rad*.08),(0,rad*.05)],m2,c.x,c.y,c.z,12,tuple(math.degrees(v) for v in f.to_track_quat('Z','Y').to_euler())) if rad>.02 else None
def elias(m=None):
    c=P('#2a3a3c',.3,0,.4,6,.4,.5); hr=P('#a8b0ac',.6,0,.3,24,.4); sk=P('#7a9088',.4,0,.25,12,.4,.3)
    cape([(.085,1.5),(.14,1.46),(.225,1.38),(.24,1.2),(.225,.95),(.25,.6),(.3,.25),(.36,-.05)],c,8,.08,.72)
    cape([(.11,1.58),(.1,1.52),(.13,1.45)],c,5,.03,1); sph(0,0,1.66,.1,sk,.88,1,1.2)
    for i in range(170):
        a=RNG.uniform(0,2*math.pi); b=RNG.uniform(0,1); x,y=.098*math.cos(a)*math.sin(.2+b*1.3),.104*math.sin(a)*math.sin(.2+b*1.3); z=1.665+.118*math.cos(.2+b*1.3)
        if y>.06 and b>.6: continue
        tube([(x,y,z),(x*1.25,y*1.22,z-.05),(x*1.35+RNG.uniform(-.02,.02),y*1.3,z-RNG.uniform(.1,.17))],.0065,hr,taper=(1,.2))
    for s in(-1,1):
        tube([(s*.2,0,1.4),(s*.28,.0,1.12),(s*.27,-.05,.86)],.06,c); sph(s*.27,-.055,.82,.045,sk)
        for k in range(5): tube([(s*.27+(k-2)*.016,-.06,.8),(s*.27+(k-2)*.03,-.08,.62),(s*.27+(k-2)*.05+.02*math.sin(k*2),-.06,.44+.03*k),(s*.27+(k-2)*.04+.05*math.cos(k*3),-.1,.33+.035*k)],.0105,sk,taper=(1,.3))
def cavewall():
    m=P('#3e4a4c',.55,0,.4,1.6,.9,.2); g=G('cave')
    n=110; v=[];f=[]
    for j in range(n+1):
        for i in range(n+1):
            u=i/n; a=math.pi*(1.12-u*1.24); yy=-3+j/n*17; r_=4.6+1.4*math.sin(yy*.35)+.9*mnoise.fractal(Vector((math.cos(a)*1.6,yy*.35,math.sin(a)*1.6)),1,2,6)*2.2; r_*=1-max(0,(yy-9)/9)**2*.95
            v.append((r_*1.25*math.cos(a),yy,r_*.95*math.sin(a)))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; f.append((a,a+1,a+n+2,a+n+1))
    link(bpy.data.objects.new('cave',mesh(v,f,True)),m)
    for k in range(26):
        x,y=RNG.uniform(-4.4,4.4),RNG.uniform(3.2,11); h=RNG.uniform(.6,1.9); lathe([(.0,-h),(.03,-h*.8),(.07,-h*.5),(.13,-h*.2),(.3,.3),(0,.3)],m,x,y,4.6-abs(x)*.42+.2,12)
    return m
def R_cave():
    EXPO[0]=1.15; world((.004,.012,.018),1.0); m=cavewall()
    sh=lambda x,y:.35+.12*mnoise.fractal(Vector((x*.6,y*.6,2)),1,2,5)-1.5*max(0,min(1,(y-(4.0+.35*math.sin(x*1.3)))/1.2))
    terrain(-7,7,-3,13,sh,P('#4a4e4a',.5,0,.4,2.2,.8,.25),130)
    for i in range(34): x=RNG.uniform(-5,5); y=RNG.uniform(1.0,5.0); r_=RNG.uniform(.06,.3); 
    for i in range(34):
        x=RNG.uniform(-5.2,5.2); y=RNG.uniform(2.2,4.8) if abs(x)>1.9 else RNG.uniform(4.3,4.8); rock(x,y,sh(x,y),RNG.uniform(.07,.36),m,1.2,1,.7,i,.3,3)
    # water
    g=G('w'); co=g.coords((1.2,2.4,1)); n=g.N('ShaderNodeTexNoise',i_Scale=1.6,i_Detail=6); g.L(co,0,n,'Vector'); g.b.inputs['Base Color'].default_value=(*C('#0a3a34'),1); g.b.inputs['Roughness'].default_value=.05; g.b.inputs['Alpha'].default_value=.42; g.bump(n,0,.35,.08); g.b.inputs['Coat Weight'].default_value=1
    with hot('pool'): 
        o=link(bpy.data.objects.new('water',mesh([(-9,3.4,0),(9,3.4,0),(9,14,0),(-9,14,0)],[(0,1,2,3)])),g.m,(0,0,.0)); o.visible_shadow=False
    with unless('sealed'):
        with at(1.1,7.6,-.55,0,24):
            with hot('pool'):
                lid=P('#1a3a34',.3,0,.4,6,.5,.5); sph(0,0,-.35,1.0,P('#d8c050',.15,0,.35,7,0,1,.75),1.75,1,.62,40); 
                tex_e=0; lathe([(0,0),(.52,-.05),(.56,-.07)],P('#c88a1c',.15,0,.6,22,0,1,1.3),0,0,.275,40,(0,0,0),True,1,1); lathe([(0,0),(.16,-.004)],P('#020302',.05,0,0,3,0,1),0,0,.285,30,(0,0,0),True,.5,2.9)
                for s in(-1,1): tube([(2.0*math.cos(t),s*1.06*math.sin(t),-.12+.12*math.sin(t)) for t in [math.pi*k/14 for k in range(15)]],.16,lid)
        light('AREA',(1.1,7.4,.35),200,'#4affb8',2.6,look=(1.1,7.2,4)); light('POINT',(1.1,5.9,.5),70,'#58ffc0',.5)
        with at(-.62,5.0,-.18,0), hot('elias'): elias()
        t1,t2=P('#2e5048',.22,0,.45,5,.4,.7),P('#8a9a80',.3,0,.2,9,.1,.5)
        for x,y,h,r_,s,l in((3.9,8.2,2.3,.23,1,.1),(-2.7,9.0,1.9,.2,2,-.1),(-.2,10.4,2.5,.22,3,.05)): 
            with hot('tent'): tentacle(x,y,h,r_,s,t1,t2,1 if x>0 else -1,l)
        with only('awake'):
            for x,y,h,r_,s,l in((2.6,6.0,2.6,.22,7,-.14),(-2.5,6.2,2.7,.24,8,.12),(.6,9.5,3.4,.3,9,-.05)): tentacle(x,y,h,r_,s,t1,t2,-1 if x>0 else 1,l)
            light('POINT',(1.1,5.6,1.2),140,'#58ffc0',.6)
    with only('sealed'): light('AREA',(0,9.5,3.8),260,'#ffd8a8',2,look=(0,6,0)); light('AREA',(1,7.5,3),110,'#a8c8ff',3)
    with at(2.0,3.0,.34,-8):
        with hot('rstone'):
            st=P('#7a7c78',.7,0,.35,5,.5); lathe([(0,0),(.5,0),(.44,.1),(.32,.28),(.36,.5),(.52,.6),(.55,.66),(.52,.72),(0,.72)],st,0,0,0,40); torus(0,0,.72,.43,.02,st)
            with unless('sealed'): 
                for p_,hs in symbol('star',.36): poly(p_,.006,P('#0a100e',1),(0,0,.725),(0,0,0),0)
            with only('sealed'): 
                for k in range(5): signpiece(k,(0,0,.74),.34,(0,0,0))
                light('POINT',(0,0,1.0),24,'#7affc8',.1)
    lanternlight(230,-.5,.3,1.9); light('AREA',(0,.5,3.6),60,'#b8d0e8',2,look=(0,6,0))
    view('cave',(.35,-.2,2.55),(.6,6.4,.3),19,['awake','sealed'])
    view('cave_elias',(.15,3.35,1.75),(-.55,5.0,1.35),34)
# ============ title ============
def R_title():
    EXPO[0]=1.0; world((.05,.08,.16),1.0); sky(skyimg('skyT',(.34,.47),60,21),400,1250,480,-60)
    with at(0,0,-22): sea(-60,399); lighthouse(-78,150,14,1.5); rock(-84,155,-10,26,P('#14161a',1),1.8,1,.95,3,.3,4)
    fn=lambda x,y:-.012*(x-8)**2*(1 if x>8 else .35)-(max(0,-x-9)**1.7)*.9+.6*mnoise.fractal(Vector((x*.12,y*.12,0)),1,2,5)-max(0,y-24)**1.6*.4
    terrain(-34,46,-24,44,fn,P('#1c2616',.95,0,.45,.8,.7),150); grass(-16,24,-16,14,fn,60000,.34)
    sl=brick('#3a4452','#2c3440','#14181e',.3,.16,.006,.7,.5); 
    wl=P('#5e6a72',.85,0,.2,2.2,.15); tr=P('#a8aca4',.7,0,.12,4)
    with at(8,8,fn(8,8)-.3,-16):
        def win(x,z,w,h,lit,y=0):
            pic(x,y-.03,z,w,h,emit('#ffc468',2.6) if lit else P('#0c1624',.08,0,.1,3,0,1)); 
            for dx,dz,a,b in((0,-.12,w+.3,.12),(0,h,w+.3,.16),(-w/2-.07,0,.13,h),(w/2+.07,0,.13,h),(0,h/2-.03,w,.06),(0,0,.06,h)): box(x+dx,y-.07,z+dz,a,.1,b,tr,.01)
        def clap(x,y,w,h,d): 
            box(x,y+d/2,0,w,d,h,wl,.02); 
            for k in range(int(h/.24)): box(x,y+d/2,k*.24,w+.035,d+.035,.035,wl,.004)
        def gable(x,y,w,d,z,h):
            for s in(-1,1): quad((x+s*(w/2+.45),y-.5,z-.35),(x+s*(w/2+.45),y+d+.5,z-.35),(x,y+d+.5,z+h),(x,y-.5,z+h),sl)
            poly([(-w/2,0),(w/2,0),(0,h-.25)],.1,wl,(x,y+.05,z),(90,0,0),.01); 
            for s in(-1,1): tube([(x+s*(w/2+.45),y-.52,z-.35),(x,y-.52,z+h)],.1,tr)
        clap(0,0,11,7.0,8); clap(-3.4,-1.6,4.4,8.4,6); gable(-3.4,-1.6,4.4,8,8.4,3.4)
        for a in((-5.9,-.5),(5.9,-.5)): pass
        quad((-6,-.5,6.8),(6,-.5,6.8),(6,4,10.6),(-6,4,10.6),sl); quad((-6,8.5,6.8),(6,8.5,6.8),(6,4,10.6),(-6,4,10.6),sl); poly([(-4,0),(4,0),(0,3.6)],.1,wl,(5.5,4,7),(90,0,90),.01)
        for x in(1.0,3.6): 
            clap_=box(x,.9,7.2,1.5,2.2,1.7,wl,.01); gable(x,-.25,1.5,2.6,8.9,1.1); win(x,7.5,.75,1.1,x==1.0,-.22)
        for x,z,l in((-3.4,1.1,False),(-3.4,4.6,False),(-4.6,1.1,True),(-2.2,1.1,True),(-4.6,4.6,False),(-2.2,4.6,False)): win(x,z,.95,2.0,l,-1.6)
        win(-3.4,8.9,.8,1.3,True,-1.6)
        for x,z,l in((4.3,1.1,True),(2.6,1.1,False),(4.3,4.5,False),(2.6,4.5,True),(.4,4.5,False)): win(x,z,.95,2.0,l)
        # porch & door
        box(.4,-1.0,0,3.4,2.0,.4,STONE(),.03); box(.4,-1.0,3.5,3.8,2.4,.25,tr,.04); [lathe([(0,0),(.16,0),(.12,.2),(.1,2.7),(.17,2.9),(.17,3.1),(0,3.1)],tr,.4+s*1.6,-1.95,.4) for s in(-1,1)]
        with at(.4,-.03,.4): box(0,-.04,0,1.7,.1,2.3,MAHO(),.02); 
        with at(.4,-.1,2.72,0,0,0,.75): fanlight(.95)
        light('POINT',(.4,-1.2,3.0),50,'#ffc070',.2)
        # tower
        cyl(5.6,.4,0,1.9,10.2,wl,40); [torus(5.6,.4,z,1.93,.1,tr) for z in(3.6,7.0,10.1)]; lathe([(2.1,0),(2.05,.5),(1.7,1.3),(1.1,1.9),(.4,2.2),(0,2.3)],P('#4a6a62',.45,.6,.35,2,.2),5.6,.4,10.2,44); poly([(-.22,0),(.22,0),(.3,2.2),(-.3,2.2)],.05,P('#0a1420'),(5.3,-1.45,10.5),(130,0,0)) if False else None
        for a,z,l in((-100,1.4,True),(-60,4.7,False),(-112,8.0,True),(-70,8.0,True)):
            with at(5.6+1.9*math.cos(math.radians(a)),.4+1.9*math.sin(math.radians(a)),0,a+90): win(0,z,.7,1.6,l)
        for x,y in((-1.2,4.2),(3.4,5.2)): box(x,y,8,1.0,.8,4.6,brick('#6a3a2c','#54281e','#1c1412',.3,.1,.01,.9,.5,(math.pi/2,0,0)),.01); fx('smoke2',(x,y,12.7))
        for x,y in((-3.4,-3.2),(.4,-3.2),(4,-2.6)): light('POINT',(x,y,1.6),60,'#ffb860',.3)
    for i in range(16): y=-12+i*1.15; x=2.5+3*math.sin(i*.28); rock(x,y,fn(x,y)+.05,.55,STONE(),1.4,.9,.2,i,.2,3)
    tree(-6.5,3,fn(-6.5,3)-.2,9.5,P('#1a1512',.95,0,.3,5,.5),12,7,(.07,0)); tree(20,-1,fn(20,-1)-.2,8,P('#1a1512',.95,0,.3,5,.5),4,6,(-.05,0))
    for k in range(18):
        x=-14+k*1.6; y=-6.5
        if 0<x<4: continue
        with at(x,y,fn(x,y)-.1): irongate(1.6,1.5)
    light('SUN',(0,0,10),2.6,'#b4caf4',.05,look=(6,9,0)); light('SUN',(0,0,10),3.6,'#a8c0f0',.03,look=(2,-10,1)); light('AREA',(0,-20,16),4500,'#d8e4ff',10,'storm',look=(6,8,4)); fx('rainall')
    view('title',(-2.5,-19,2.6),(1.8,8,7.2),25)
