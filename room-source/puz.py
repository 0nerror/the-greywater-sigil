from rooms import *
IV=lambda:P('#efe6cc',.3,0,.05,9,0,.5)
SC={'eye':'#b07a00','moon':'#2f62b8','star':'#b8201c','wave':'#0f7a4a','fish':'#0a7a86','key':'#4a3a78','skull':'#1c1a1a','sun':'#d05a00'}
def rig(e=1,exp=.3):
    EXPO[0]=exp; world((.55,.56,.62),.32); light('AREA',(-.7,-.75,1.3),26*e,'#ffe6c8',.7,look=(0,0,0)); light('AREA',(.9,.5,1.2),9*e,'#b8ccf4',.9,look=(0,0,0))
def felt(c='#2a1a12',w=3): sheet(0,0,-.001,w,w,wood(c,'x'))
def top(name,scale,flags=(),tilt=0,res=(640,400),c=(0,0,0)):
    a=math.radians(tilt); d=3; view(name,(c[0],c[1]-d*math.sin(a)-1e-4,c[2]+d*math.cos(a)),c,24,flags,ortho=scale,res=res)
def medal(k,r=.026,h=.008): lathe([(0,0),(r,0),(r,h*.7),(r*.94,h),(r*.86,h),(r*.84,h*.8),(0,h*.8)],BRASS(),n=48); cyl(0,0,h*.5,r*.85,h*.35,IV(),48); sym3d(k,r*.62,h*.25,P(SC[k],.35,0,.08,9,0,.5),(0,0,h*.93),(0,0,0),.0002)
# ---- boards ----
def Z_box():
    EXPO[0]=.55; felt('#3a1c14'); sheet(0,0,.0005,.9,.6,P('#4a1016',.95,0,.2,20,.1))
    m=wood('#5e2c14','x',.3,1.6); w,d,h=.34,.22,.19
    with hot('body'):
        # hollow body
        box(0,-d/2+.006,0,w,.012,.045,m,.003); box(0,-d/2+.006,.137,w,.012,h-.137,m,.003)
        for s in(-1,1): box(s*(w/2-.0225),-d/2+.006,.045,.045,.012,.092,m,.003)
        box(0,.0,0,w-.002,d-.03,.02,m,0); box(0,d/2-.006,0,w,.012,h,m,.003)
        for s in(-1,1): box(s*(w/2-.006),0,0,.012,d-.002,h,wood('#5e2c14','y',.3,1.6),.003)
        box(0,-d/2+.022,.03,w-.02,.012,.13,P('#1a0d08',.6),0)
        for a in(-1,1):
            for b in(-1,1): 
                for z in(0,h-.03): box(a*(w/2-.012),b*(d/2-.012),z,.03,.03,.03,BRASS(),.004)
        for z in(.033,.147): box(0,-d/2-.001,z,w-.06,.004,.004,BRASS(),0)
    for i in range(4): 
        x=-.0885+i*.059
        with hot('dial%d'%i), only('cover'): lathe([(.031,0),(.027,.0),(.027,.006),(.031,.008)],BRASS(),x,-d/2+.014,.091,40,(90,0,0)); cyl(x,-d/2+.016,.091,.027,.004,P('#0c0806'),30,(90,0,0)); 
        fx('dial',(x,-d/2+.006,.091))
    with hot('cover'):
        def cov(dx):
            box(dx,-d/2+.004,.047,.246,.008,.088,wood('#7a3a18','x',.3,1.6),.002); [box(dx-.1+k*.05,-d/2-.001,.055,.003,.003,.072,BRASS(),0) for k in range(5) if k!=2]; lathe([(0,0),(.022,0),(.022,.004),(.018,.007),(0,.007)],BRASS(),dx,-d/2,.091,36,(90,0,0)); sym3d('eye',.0135,.003,P('#140a04'),(dx,-d/2-.0085,.091),(90,0,0))
        with unless('cover'): cov(0)
    # sides
    for s,rz in((-1,-90),(1,90)):
        with at(s*w/2,0,0,rz):
            if s<0:
                with hot('pin'):
                    lathe([(0,0),(.02,0),(.02,.004),(.008,.006),(0,.006)],BRASS(),0,0,.1,30,(90,0,0))
                    with unless('pin'): cyl(0,-.004,.1,.007,.006,BRASS(),20,(90,0,0)); torus(0,-.014,.1-.016,.016,.003,BRASS(),(90,0,0),26)
                    with only('pin'): cyl(0,-.0065,.1,.0065,.001,P('#020101'),20,(90,0,0))
                with only('pin'), hot('pin'), at(.02,-.12,.008,28): cyl(-.05,0,0,.0055,.12,BRASS(),16,(0,90,0)); torus(-.066,0,0,.016,.003,BRASS(),(0,0,0),26)
                for a in(-1,1): box(a*.075,-.002,.05,.003,.004,.1,BRASS(),0)
            else:
                with hot('drawer'):
                    with unless('drawer'): box(0,-.003,.03,.15,.006,.055,wood('#7a3a18','x',.3,1.6),.002); sph(0,-.012,.0575,.007,BRASS(),n=16)
                    with only('drawer'):
                        box(0,-.001,.03,.15,.002,.055,P('#050302'),0); 
                        with at(0,-.085,0): box(0,0,.03,.15,.006,.055,wood('#7a3a18','x',.3,1.6),.002); sph(0,-.009,.0575,.007,BRASS(),n=16); box(0,.045,.03,.14,.085,.004,m,0); [box(a*.07,.045,.03,.004,.085,.045,m,0) for a in(-1,1)]; box(.0,.04,.037,.1,.06,.003,PAPER(),0,(6,0,5))
    with at(0,0,h):
        with unless('open'), hot('lid'): 
            box(0,0,0,w+.008,d+.008,.02,m,.005); [box(0,b*(d/2-.012),.0195,w-.03,.003,.002,BRASS(),0) for b in(-1,1)]; [box(a*(w/2-.012),0,.0195,.003,d-.03,.002,BRASS(),0) for a in(-1,1)]; cyl(0,0,.0185,.078,.003,P('#241008',.4),50); sym3d('star',.07,.006,BRASS(),(0,0,.022)); cyl(0,0,.022,.018,.006,P('#241008',.4),30); sym3d('eye',.013,.003,P('#7be0a8',.3,0,0,1,0,0,1.8),(0,0,.029))
        with only('open'), hot('inside'):
            with at(0,d/2,.0,0,104): box(0,-d/2,0,w+.008,d+.008,.02,m,.005); box(0,-d/2,-.002,w-.04,d-.04,.003,P('#5a1018',.95),0)
            box(0,0,-.03,w-.02,d-.02,.004,P('#5a1018',.95,0,.2,30,.1),0); 
            signpiece(0,(-.07,-.05,-.018),.1,(0,0,0)); 
            with at(.08,-.01,-.026,-18): matchbox()
    box(0,1.0,-.2,5,.05,2.4,wood('#3a1c12','x'),0); light('AREA',(-.8,-.9,.7),20,'#ffe0b8',.4,look=(0,0,.1)); light('AREA',(.9,-.6,.6),14,'#ffe8d0',.5,look=(0,0,.1)); light('AREA',(0,.6,1.0),9,'#ffd0a0',.4,look=(0,0,.1)); world((.3,.28,.3),.25)
    view('bx_front',(0,-.62,.2),(0,0,.1),38,['cover']); view('bx_left',(-.52,-.1,.2),(-.1,-.0,.085),36,['pin']); view('bx_right',(.55,-.08,.24),(.12,0,.07),34,['drawer']); view('bx_top',(0,-.4,.62),(0,.0,.17),38,['open'])
def matchbox(): box(0,0,0,.06,.04,.018,P('#b8902a',.7,0,.1,9),.001); box(0,0,.0181,.05,.03,.0006,P('#a01c18',.7),0); sym3d('sun',.012,.0006,P('#e8d8a0',.6),(0,0,.0189),(0,0,0),0); box(0,-.0202,.002,.056,.0006,.014,P('#2a1a14',.95),0); [cyl(.03,-.012+k*.006,.009,.0011,.02,P('#c8a870',.8),8,(0,90,0)) for k in range(4)]; [sph(.051,-.012+k*.006,.009,.0024,P('#a01818',.7),n=8) for k in range(4)]
def Z_clock():
    EXPO[0]=.45; m=MAHO(); sheet_ = box(0,.05,-1,2,.04,2,wood('#3a1a0c'),0); world((.3,.28,.3),.3)
    poly([(-.5,-.36),(.5,-.36),(.5,.2)]+[(.5*math.cos(t),.2+.26*math.sin(t)) for t in [math.pi*i/30 for i in range(1,30)]]+[(-.5,.2)],.06,MAHO('x'),(0,0,0),(90,0,0),.014)
    with hot('face'):
        cyl(0,-.03,0,.262,.025,BRASS(),80,(90,0,0)); cyl(0,-.05,0,.245,.008,P('#e8deC0'.replace('C','c'),.45,0,.08,5),80,(90,0,0)); torus(0,-.058,0,.25,.012,BRASS(),(90,0,0),80)
        N=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']
        for k in range(60): a=k*math.pi/30; box(math.sin(a)*.222,-.0585,math.cos(a)*.222-(.007 if k%5==0 else .004),.006 if k%5==0 else .002,.001,.014 if k%5==0 else .008,P('#140e0a'),0,(0,math.degrees(a),0))
        for k,n in enumerate(N): a=k*math.pi/6; text(n,.045,P('#140e0a',.6),(math.sin(a)*.178,-.0585,math.cos(a)*.178),(90,math.degrees(a),0),.0005,font=FONTS['sc'])
        cyl(0,-.0585,.0,.06,.0015,P('#c8b88a',.5),40,(90,0,0)); 
    fx('centre',(0,-.06,0)); fx('rim',(.2,-.06,0))
    for a in(-1,1): 
        for z in(-.29,.23): sym3d('sun' if z>0 else 'wave',.035,.006,BRASS(),(a*.33,-.05,z),(90,0,0))
    box(0,-.045,-.335,.5,.012,.06,BRASS(),.004); text('WHEN THE SEA IS FURTHEST OUT',.0255,P('#1a1006'),(0,-.0535,-.305),font=FONTS['sc'],ext=.0008)
    light('AREA',(-.5,-1.0,.7),20,'#ffe6c8',.5,look=(0,0,0)); light('AREA',(.7,-.8,.2),6,'#c0d0f8',.6,look=(0,0,0)); 
    view('ck_face',(0,-2,0),(0,0,0),24,(),ortho=1.18)
def Z_lock():
    EXPO[0]=.45; world((.3,.28,.3),.3); box(0,.06,-1,2,.04,2,MAHO(),0); box(0,.03,-1,.02,.04,2,P('#0a0503'),0); 
    for s in(-1,1): box(s*.36,.03,-1,.7,.03,2,wood('#5a2a12'),.01)
    with hot('plaque'): 
        box(0,.0,.115,.92,.02,.2,BRASS(),.006)
        for i,l in enumerate(('Drowned men hear me. Ships obey me.','I have a tongue, but never a throat.','I must hang before I can speak.')): text(l,.043,P('#170d04',.7),(0,-.0115,.265-i*.052),font=FONTS['fell'],ext=.0006)
    with hot('lockb'): box(0,-.01,-.2,.66,.08,.2,P('#a87a30',.35,1,.35,14,.05),.014); 
    for i in range(4):
        x=-.225+i*.15
        with hot('w%d'%i): box(x,-.052,-.165,.106,.004,.13,P('#0a0604'),0); cyl(x-.048,-.0,-.1,.078,.096,IV(),50,(0,90,0)); fx('wheel',(x,-.08,-.1))
        with hot('u%d'%i): poly([(-.03,0),(.03,0),(0,.034)],.012,BRASS(),(x,-.05,.026-.012),(90,0,0),.003)
        with hot('d%d'%i): poly([(-.03,0),(.03,0),(0,-.034)],.012,BRASS(),(x,-.05,-.213),(90,0,0),.003)
    light('AREA',(-.5,-1.1,.8),22,'#ffe6c8',.6,look=(0,0,0)); light('AREA',(.8,-.8,.1),7,'#c0d0f8',.6,look=(0,0,0)); view('lk_close',(0,-2,0.03),(0,0,0.03),24,(),ortho=1.12)
def Z_candles():
    EXPO[0]=.35; world((.12,.13,.2),.4); c=P('#cfc8b4',.9,0,.06,5,.05); sheet(0,0,-.001,4,4,c)
    box(0,0,0,.76,.76,.03,BRASS(),.01); box(0,0,.026,.68,.68,.008,P('#4a3410',.45,.9,.3,9),0)
    for j in range(5):
        for i in range(5):
            x,y=-.26+i*.13,.26-j*.13; h=.13+.018*((i*3+j*5)%3)
            with hot('c%d'%(j*5+i)): lathe([(0,0),(.042,0),(.044,.012),(.02,.02),(0,.02)],BRASS(),x,y,.034,20); candle(x,y,.045,h,.0165,lit=False,holder=False)
            fx('cup',(x,y,.045+h+.016))
    light('AREA',(-.8,-.9,1.4),24,'#ffe0c0',.6,look=(0,0,0)); light('AREA',(.9,.9,1.3),16,'#a8c0f8',.8,look=(0,0,0)); view('cn_tray',(0,-.98,1.12),(0,-.012,.075),43)
def gjug(x,h,t,n):
    g=P('#d8ece8',.04,0,.02,5,0,1); r=.095; o=lathe([(0,0),(r,0),(r,h),(r*1.06,h+.012),(r*.97,h+.012),(r*.95,h),(r*.95,.012),(0,.012)],glass('#dff0ec',.03,.16),x,0,0,40)
    tube([(x+r,0,h*.85),(x+r+.06,0,h*.8),(x+r+.06,0,h*.3),(x+r,0,h*.22)],.011,glass('#dff0ec',.03,.45)); 
    for k in range(1,n+1): z=.012+(h-.02)*k/n; box(x-r*.62,-r*.8,z-.0012,.04 if k<n else .07,.002,.0024,P('#1c3a7a',.4),0)
    text(t,.06,P('#1c3a7a',.4),(x+.02,-r*1.01,.05),ext=.0005,font=FONTS['sc'])
def Z_jugs():
    EXPO[0]=.45; tl=brick('#d4d6c8','#c2c8ba','#77776a',.16,.08,.005,.18,.5,(math.pi/2,0,0),.5,.12,.5); box(0,.3,-1,3,.04,2,tl,0); box(0,0,-.09,3,.7,.09,P('#6e6a64',.55,0,.2,9,.1),.012); box(0,-.33,-.8,3,.04,.7,OAK('x'),0)
    world((.4,.42,.46),.35)
    with hot('sink'): box(-.52,-.02,-.001,.38,.4,.004,P('#141414',.4),0); lathe([(0,0),(.04,0),(.045,.006),(0,.004)],SILVER(),-.52,-.1,.003,24)
    with hot('pump'):
        i=IRON(); lathe([(0,0),(.075,0),(.075,.02),(.045,.04),(.042,.36),(.06,.38),(.06,.42),(0,.45)],i,-.72,.1,0); tube([(-.72,.1,.3),(-.58,.02,.33),(-.52,-.03,.3),(-.52,-.03,.24)],.024,i); tube([(-.72,.1,.42),(-.68,.1,.52),(-.55,.1,.56),(-.4,.1,.5)],.013,i)
    with hot('bucket'):
        tube([(.62,0,1.2),(.62,0,.44)],.009,P('#a8916a',.9)); g=glass('#cfd8dc',.1,.22); lathe([(0,0),(.1,0),(.13,.26),(.122,.26),(.094,.01),(0,.01)],P('#7a828a',.35,.9,.25,9),.62,0,.1,40); tube([(.49,0,.35),(.62,0,.45),(.75,0,.35)],.006,IRON());
    with hot('j7'): gjug(-.13,.392,'VII',7); fx('jug',(-.13-.09,0,.012),(-.13+.09,0,.012+.372))
    with hot('j4'): gjug(.24,.236,'IV',4); fx('jug',(.24-.09,0,.012),(.24+.09,0,.012+.216))
    fx('spout',(-.52,-.03,.235)); fx('drain',(-.52,-.1,.0)); fx('bucket',(.62,0,.36))
    light('AREA',(-.6,-1.1,1.1),30,'#ffe6c8',.7,look=(0,0,.1)); light('AREA',(.9,-.8,.6),10,'#c0d0f8',.7,look=(0,0,.1)); view('jg_sink',(0,-2.2,.62),(0,0,.17),24,(),ortho=1.75)
def Z_queens():
    rig(1.2,.4); felt('#2c1810'); m=MAHO('x'); box(0,0,0,.66,.66,.03,m,.012); 
    t=tex('chess2',lambda im,d:([d.rectangle((i*64,j*64,i*64+64,j*64+64),fill=(222,202,156) if (i+j)%2==0 else (86,46,26)) for i in range(8) for j in range(8)],im.paste(Image.fromarray(np.clip(np.asarray(im)*(.86+.28*noise2(512,512,5,3,6)[...,None]),0,255).astype('uint8')))),(512,512)); sheet(0,0,.0306,.56,.56,imgmat(t,.3)); 
    for a in(-1,1): box(a*.283,0,.03,.006,.572,.004,BRASS(),0); box(0,a*.283,.03,.572,.006,.004,BRASS(),0)
    for r_ in range(8):
        for c in range(8): fx('sq',(-.245+c*.07,.245-r_*.07,.031))
    for c,r_ in QFIX: 
        with hot('fixed'), at(-.245+c*.07,.245-r_*.07,.031): chessman(0,0,0,'q','#26262e',1.18); lathe([(0,0),(.028,0),(.028,.003),(0,.003)],BRASS(),n=30); [cyl(.021*math.cos(k*2.094),.021*math.sin(k*2.094),.003,.003,.003,IRON(),8) for k in range(3)]
    with hot('card'), at(-.5,.12,.002,10): sheet(0,0,.0,.17,.21,imgmat(paper('qcard',['#Eight Queens','and peace','among them.','','No two may see','each other, by','rank, by file,','or aslant.','','Three will','not be moved.'],(400,494),fs=33),.9))
    with hot('tray'): box(.48,0,0,.13,.6,.012,m,.008)
    fx('tray',(.48,.21,.014),(.48,-.21,.014))
    top('qn_board',1.18,(),32,c=(0,-.0,.02))
def Z_rings():
    rig(1.2,.4); felt('#3a2020'); m=wood('#5a2416','x',.3,1.3); box(0,0,0,.66,.5,.05,m,.012); cyl(0,0,.048,.236,.006,P('#1a0c08',.5),90)
    for a in(-1,1):
        for b in(-1,1): box(a*.3,b*.22,.03,.07,.07,.024,BRASS(),.008); sym3d('moon' if a*b>0 else 'star',.018,.003,P('#1a1006'),(a*.3,b*.22,.055))
    poly([(-.02,.24),(.02,.24),(0,.215)],.008,P('#c8201c',.3,0,.1,9,0,1),(0,0,.062)); fx('centre',(0,0,.06)); fx('rim',(.22,0,.06)); top('rg_box',.98)
def ringspr(R0,R1,mm,n):
    lathe([(R1,0),(R0,0),(R0,.008),(R0-.004,.012),(R1+.004,.012),(R1,.008)],mm,n=100); r_=(R0+R1)/2
    for k in range(8): 
        a=math.pi/2-k*math.pi/4; 
        with at(r_*math.cos(a),r_*math.sin(a),.009,-k*45): medal(RSYM[k],min(.0285,(R0-R1)/2*.93),.006)
def pipeseg(kind,rot,wet):
    c=P('#b0623a',.28,1,.25,10) if not wet else P('#2fc8a8',.12,0,.15,9,0,1,.9); r=.0135; dirs={'I':[1,3],'L':[1,0],'T':[1,0,3],'X':[0,1,2,3]}[kind]
    for d_ in dirs:
        a=math.radians(d_*90-rot*90); cyl(0,0,.018,r,.0505,c,18,(0,90,math.degrees(a))); 
        with at(.043*math.cos(a),.043*math.sin(a),.018,math.degrees(a)): cyl(-.008,0,0,r*1.3,.0155,BRASS(),18,(0,90,0))
    sph(0,0,.018,r*1.32,c,n=20); 
    if kind!='I': torus(0,0,.018,r*1.25,.003,BRASS())
def Z_pipes():
    rig(1.1,.4); tl=brick('#8fae9c','#7d9e8c','#3a4a42',.152,.152,.004,.16,0,(0,0,0),.5,.12,.5); sheet(0,0,-.002,3,3,tl); m=IRON(); box(0,0,-.001,.7,.5,.004,P('#121414',.8,.3),0)
    for a in(-1,1): box(a*.345,0,0,.03,.52,.035,m,.006); box(0,a*.245,0,.72,.03,.035,m,.006)
    for x in range(6):
        for y in range(4): box(-.25+x*.1,.15-y*.1,.002,.096,.096,.004,P('#2a3032',.5,.6,.2,9),.003); fx('cell',(-.25+x*.1,.15-y*.1,.02))
    for s,y,t in((-1,.15,'TUB'),(1,-.15,'DRAIN')): cyl(s*.31-.02,y,.018,.0165,.08 if s>0 else .08,BRASS(),18,(0,90,0)) ; cyl(s*.40-.06,y,.018,.0135,.12,P('#b0623a',.28,1,.25,10),18,(0,90,0)); box(s*.42,y+.055,.0,.12,.045,.008,BRASS(),.003); text(t,.032,P('#1a1006'),(s*.42,y+.055,.0085),(0,0,0),.0005,font=FONTS['sc'])
    top('pp_box',1.02)
def Z_safe():
    EXPO[0]=.6; world((.3,.3,.34),.35); i=P('#46505a',.38,.75,.25,7,.12); box(0,.05,-1,3,.04,2,wood('#2c1a10'),0); box(0,0,-.36,.86,.08,.72,i,.02); box(0,-.045,-.3,.74,.015,.6,i,.01); 
    for a in(-1,1):
        for b in(-1,1): cyl(a*.4,-.04,b*.32,.018,.014,BRASS(),16,(90,0,0))
    text('MARSH & SON',.045,BRASS(),(0,-.056,.255),font=FONTS['sc'],ext=.002); text('GREYWATER',.026,BRASS(),(0,-.056,.21),font=FONTS['sc'],ext=.0015)
    box(0,-.05,-.03,.62,.03,.19,P('#a87a30',.35,1,.35,14,.05),.01)
    for k in range(4):
        x=-.21+k*.14
        with hot('w%d'%k): box(x,-.0655,.0,.094,.004,.13,P('#0a0604'),0); cyl(x-.043,-.012,.065,.078,.086,IV(),50,(0,90,0)); fx('wheel',(x,-.09,.065))
        with hot('u%d'%k): poly([(-.028,0),(.028,0),(0,.03)],.012,BRASS(),(x,-.055,.168),(90,0,0),.003)
        with hot('d%d'%k): poly([(-.028,0),(.028,0),(0,-.03)],.012,BRASS(),(x,-.055,-.036),(90,0,0),.003)
    with hot('handle'): cyl(0,-.05,-.2,.075,.03,BRASS(),40,(90,0,0)); cyl(0,-.08,-.2,.03,.04,BRASS(),30,(90,0,0)); [tube([(0,-.11,-.2),(.12*math.cos(t),-.115,-.2+.12*math.sin(t))],.012,BRASS()) for t in(.5,2.6,4.71)]; [sph(.12*math.cos(t),-.115,-.2+.12*math.sin(t),.02,BRASS()) for t in(.5,2.6,4.71)]
    light('AREA',(-.5,-1.1,.8),24,'#ffe6c8',.6,look=(0,0,0)); light('AREA',(.8,-.8,.1),9,'#c0d0f8',.6,look=(0,0,0)); view('sf_close',(0,-2,-.01),(0,0,-.01),24,(),ortho=1.24)
def Z_music():
    rig(1.2,.45); felt('#4a3a30'); m=wood('#5e2c14','x',.3,1.6); W_,D_=.62,.38
    for a in(-1,1): box(a*(W_/2-.012),0,0,.024,D_,.11,m,.006); box(0,a*(D_/2-.012),0,W_,.024,.11,m,.006)
    box(0,0,0,W_-.03,D_-.03,.012,P('#5a1420',.95,0,.2,20),0)
    with at(0,D_/2,.11,0,72): box(0,-D_/2,0,W_,D_,.022,m,.006); box(0,-D_/2,-.002,W_-.06,D_-.06,.003,P('#5a1420',.95),0); sym3d('star',.05,.002,BRASS(),(0,-D_/2,-.004))
    with hot('cyl'):
        cyl(-.25,.085,.06,.045,.5,BRASS(),50,(0,90,0)); [box(a*.262,.085,.01,.016,.07,.06,IRON(),.003) for a in(-1,1)]; r=random.Random(3)
        for k in range(110): a=r.uniform(.2,2.9); x=-.225+.0643*r.randrange(8)+r.choice([-.012,0,.012]); sph(x,.085-.0455*math.cos(a),.06+.0455*math.sin(a),.0035,P('#f0dca0',.2,1),n=8)
    for k in range(8):
        x=-.225+.0643*k
        with hot('t%d'%k): poly([(-.024,-.07),(.024,-.07),(.012,.1),(-.012,.1)],.006,SILVER(),(x,-.05,.058)); 
        with hot('t%d'%k), at(x,-.105,.064,0,16): medal(RSYM[k],.0275,.008)
        fx('tooth',(x,.03,.062)); fx('med',(x,-.105,.07))
    with hot('t_rail'): box(0,-.115,.012,.54,.05,.044,IRON(),.004)
    with hot('crank'): 
        cyl(W_/2-.006,.085,.06,.016,.014,BRASS(),24,(0,90,0))
        with unless('crank_in'): box(W_/2+.0085,.085,.053,.002,.014,.014,P('#050302'),0)
        with only('crank_in'): tube([(W_/2,.085,.06),(W_/2+.05,.085,.06),(W_/2+.055,.04,.075),(W_/2+.055,-.01,.095)],.0085,BRASS()); cyl(W_/2+.05,-.012,.098,.015,.07,MAHO(),20,(0,90,0))
    view('mb_box',(0.03,-.72,.72),(.03,.0,.045),34,['crank_in'])
def Z_piano():
    EXPO[0]=.35; world((.35,.34,.4),.35); bl=P('#14100f',.15,0,.2,4,0,.9); box(0,.3,-.1,3,.3,.6,bl,.01); box(0,-.5,-.1,3,.3,.12,bl,.02); box(0,.14,.0,3,.02,.04,P('#7a1418',.9),0); w=.118
    box(0,-.1,-.1,3,.6,.09,P('#080504'),0)
    ivy=P('#f0e8d2',.22,0,.05,4,0,.7)
    for k in range(-3,11):
        x=(k-3.5)*w; 
        with hot('k%d'%k if 0<=k<8 else 'kx'): box(x,-.1,-.01,w-.004,.47,.032,ivy if 0<=k<8 else P('#b8ae98',.3,0,.1,4,0,.5),.005); 
        if 0<=k<8:
            with hot('k%d'%k), at(x,-.235,.0225): cyl(0,0,0,.042,.0008,PAPER(),40); sym3d(RSYM[k],.029,.0008,P(SC[RSYM[k]],.6),(0,0,.001),(0,0,0),0)
            fx('key',(x,-.235,.023))
        if k%7 not in(2,6) : 
            with hot('kb'): box(x+w/2,.0,.02,.058,.29,.036,P('#0c0b0c',.18,0,.1,4,0,.8),.008)
    for a in(-1,1): box(a*.62,-.1,-.05,.26,.62,.14,bl,.02)
    light('AREA',(-.6,-.9,1.2),24,'#ffe6c8',.6,look=(0,-.1,0)); light('AREA',(.9,-.4,1.0),8,'#c0d0f8',.7,look=(0,-.1,0)); view('pn_keys',(0,-1.1,1.0),(0,-.085,0),44)
def slidepic():
    def f(im,d):
        W=im.size[0]; a=Image.open(seascape('slsea',1,True,True,(512,512))); im.paste(a); 
        d.ellipse((40,384,60,398),fill=(200,200,180))
        for k,(x,s) in enumerate(((60,1),(455,-1))):
            pts=[(x+s*(22*math.sin(i*.35)+i*1.2),512-i*13) for i in range(20)]
            for i in range(19): d.line((pts[i],pts[i+1]),fill=(30,74,62),width=int(26*(1-i/21))+2)
            for i in range(0,18): r_=5*(1-i/22); d.ellipse((pts[i][0]-r_,pts[i][1]-r_,pts[i][0]+r_,pts[i][1]+r_),fill=(140,150,120))
        d.rectangle((0,0,511,511),outline=(150,110,40),width=9); im.paste(im.point(lambda v:min(255,int(v*1.55+8))))
    return tex('slidepic',f,(512,512))
def Z_slide():
    rig(1.2,.35); slidepic(); sheet(0,0,-.05,4,4,planks('#7a5636',.18)); r=P('#8a2c26',.45,0,.2,8,.1,.2); box(0,0,-.04,1.02,.66,.05,r,.02); 
    for a in(-1,1): box(a*.43,0,-.03,.05,.66,.045,BRASS(),.004); box(a*.262,0,.008,.036,.56,.012,BRASS(),.004); box(0,a*.262,.008,.56,.036,.012,BRASS(),.004); sym3d('fish' if a<0 else 'star',.045,.006,BRASS(),(a*.345,0,.012))
    box(0,0,.0095,.49,.49,.001,P('#0c0706'),0); fx('corner',(-.243,.243,.012),(.243,-.243,.012)); top('sl_lid',1.0)
def Z_orrery():
    rig(1.2,.4); felt('#33261c'); lathe([(0,0),(.265,0),(.27,.01),(.262,.018),(.2,.018),(.195,.012),(0,.012)],BRASS(),n=100); cyl(0,0,.0115,.195,.002,P('#14203c',.5,0,.4,9),90)
    for k in range(8): 
        a=math.pi/2-k*math.pi/4
        with at(.231*math.cos(a),.231*math.sin(a),.016): medal(RSYM[k],.03,.007)
        b=a+math.pi/8; box(.231*math.cos(b),.231*math.sin(b),.018,.05,.003,.002,P('#2a1a06'),0,(0,0,math.degrees(b)))
    for r_ in(.055,.09,.125,.16): torus(0,0,.0135,r_,.0009,BRASS(),n=80)
    fx('centre',(0,0,.03)); fx('unit',(.1,0,.03))
    for k,(n,c) in enumerate((('MOON','#d8d8e0'),('MARS','#b83a22'),('VENUS','#e8d8a0'),('SATURN','#c09a50'))):
        with hot('n%d'%k), at(.415 if k%2 else -.415,.1 if k<2 else -.12,0): lathe([(0,0),(.052,0),(.052,.012),(.044,.016),(.044,.034),(.038,.04),(0,.04)],BRASS(),n=14,smooth=True); sph(0,0,.046,.02,P(c,.3,.2,.25,30)); box(0,-.088,0,.14,.042,.008,BRASS(),.003); text(n,.028,P('#1a1006'),(0,-.088,.0085),(0,0,0),.0005,font=FONTS['sc'])
    top('or_disc',1.06)
def armspr(i):
    r_=[.055,.09,.125,.16][i]; c=['#d8d8e0','#b83a22','#e8d8a0','#c09a50'][i]; rr=[.017,.018,.02,.021][i]
    cyl(0,0,.02+i*.004,.014,.004,BRASS(),30); box(0,r_/2,.022+i*.004,.006,r_,.003,BRASS(),0); sph(0,r_,.045,rr,P(c,.3,.2,.3,40)); poly([(-.006,0),(.006,0),(0,.014)],.002,P('#e8c050',.3,1),(0,r_+rr,.03)) 
    if i==3: torus(0,r_,.045,.031,.003,BRASS(),(0,16,0),50)
def Z_scope():
    EXPO[0]=.3; world((.2,.2,.24),.3); rig(1.0,.3)
    lathe([(.86,0),(.232,0),(.226,.02),(.232,.05),(.262,.055),(.28,.03),(.9,.03)],P('#1c1a1a',.5,.4,.3,8),n=120); lathe([(.232,.0),(.232,.056),(.262,.062),(.278,.034)],BRASS(),n=120)
    for k in range(8): a=k*math.pi/4+.39; cyl(.32*math.cos(a),.32*math.sin(a),.03,.009,.006,BRASS(),12)
    for h,x,y,rz in(('u',0,.0,0),): pass
    for h,x,y,rz in(('up',.42,.07,0),('right',.49,0,-90),('down',.42,-.07,180),('left',.35,0,90)):
        with hot(h): poly([(-.026,-.016),(.026,-.016),(0,.026)],.012,BRASS(),(x,y,.036),(0,0,rz),.004)
    top('sc_eye',1.1); VIEWS['sc_eye']['sprite']=True; VIEWS['sc_eye']['keepmask']=True
def Z_cipher():
    rig(1.2,.4); felt('#4a2a18'); lathe([(0,0),(.235,0),(.24,.008),(.234,.016),(0,.016)],BRASS(),-.25,0,0,100); dk=P('#170d04',.6)
    for i in range(26): a=math.pi/2-i*2*math.pi/26; text(chr(65+i),.036,dk,(-.25+.208*math.cos(a),.208*math.sin(a),.0165),(0,0,math.degrees(a)-90),.0004,font=FONTS['sc']); b=a+math.pi/26; box(-.25+.208*math.cos(b),.208*math.sin(b),.016,.05,.0015,.0008,dk,0,(0,0,math.degrees(b)))
    fx('centre',(-.25,0,.02)); fx('rim',(-.25+.175,0,.02)); 
    with hot('left'): poly([(.02,-.03),(.02,.03),(-.03,0)],.012,BRASS(),(-.45,-.235,.01),(0,0,0),.004)
    with hot('right'): poly([(-.02,-.03),(-.02,.03),(.03,0)],.012,BRASS(),(-.05,-.235,.01),(0,0,0),.004)
    with hot('book'), only('liber_on'): box(.235,0,0,.47,.53,.016,P('#0f3a30',.35,0,.4,14,.4,.5),.006); [box(.235,0,.016+.003*k,.445-.004*k,.505,.003,PAPER(),0) for k in range(3)]
    with hot('book'), unless('liber_on'): box(.235,0,0,.44,.5,.006,P('#38160e',.8,0,.2,12),.004); box(.235,0,.006,.4,.46,.001,P('#4a1f14',.8,0,.2,12),0)
    fx('page',(.03,.235,.03),(.44,-.235,.03)); top('cw_desk',1.06,['liber_on'])
def innerwheel():
    lathe([(0,0),(.17,0),(.17,.008),(.166,.011),(0,.011)],SILVER(),n=100); dk=P('#101018',.6); lathe([(0,0),(.1,0),(.1,.004),(0,.004)],P('#1c2a48',.4,0,.4,9),0,0,.011,60); sym3d('eye',.06,.002,BRASS(),(0,0,.016)); 
    for i in range(26): a=math.pi/2-i*2*math.pi/26; text(chr(65+i),.032,dk,(.143*math.cos(a),.143*math.sin(a),.0115),(0,0,math.degrees(a)-90),.0004,font=FONTS['sc'])
GRP=[(-.27,-.02)]
def _gp():
    d=[.26,.24,.20,.26]; an=[24,-34,28,-22]; s=.42
    for i in range(4): x,y=GRP[-1]; a=math.radians(an[i]); GRP.append((x+d[i]*s*1.25*math.cos(a),y+d[i]*s*1.25*math.sin(a)))
_gp(); GU=.42*1.25*.1/1.0
def gr(teeth): return {'D':1.0,'S':.8,'M':1.2,'L':1.6,'E':1.4}[teeth]*GU
def Z_gears():
    rig(1.3,.5); sheet(0,0,-.01,3,3,brick('#7a746a','#5e5a52','#26231f',.3,.15,.01,.9,.5,(0,0,0),1.0,.5)); ip=P('#4a4644',.45,.8,.35,7,.25); box(0,.03,-.004,.86,.36,.02,ip,.01); [cyl(a*.4,.03+b*.155,.016,.012,.006,BRASS(),12) for a in(-1,1) for b in(-1,1)]
    for i,(x,y) in enumerate(GRP): 
        with hot('p%d'%(i-1) if 0<i<4 else 'plate'): cyl(x,y,.016,.009,.03,BRASS(),20); lathe([(0,0),(.018,0),(.016,.004),(0,.004)],IRON(),x,y,.016,24)
        fx('peg',(x,y,.03))
    with hot('crank'): lathe([(0,0),(.03,0),(.028,.008),(0,.008)],IRON(),GRP[0][0]-.1,GRP[0][1]-.0,.016); 
    with hot('tray'): box(0,-.235,-.004,.62,.13,.02,OAK('x'),.008); box(0,-.235,.0165,.58,.1,.001,P('#1a3a2a',.95),0)
    for k in range(3): fx('tray',(-.18+k*.18,-.235,.02))
    fx('unit',(0,0,.03),(.1,0,.03)); top('gr_plate',1.02)
def gearsprite(k):
    n={'D':10,'S':8,'M':12,'L':16,'E':14}[k]; m={'D':IRON(),'S':BRASS(),'M':SILVER(),'L':P('#a85a30',.3,1,.3,12),'E':P('#3f6a5a',.5,.7,.4,12,.2)}[k]; gear(0,0,.01,gr(k),n,.014,(0,0,0),m); lathe([(.006,0),(.013,0),(.013,.022),(.006,.022)],m,n=24)
    if k=='D': tube([(0,0,.03),(0,-.075,.035)],.007,IRON()); cyl(0,-.075,.03,.012,.03,MAHO(),20)
def Z_ritual():
    rig(1.1,.4); world((.2,.5,.42),.4); st=P('#6e726e',.75,0,.4,6,.6); sheet(0,0,-.03,3,3,P('#2a3432',.8,0,.5,4,.6)); cyl(0,.045,-.04,.33,.05,st,90); torus(0,.045,.01,.315,.01,st,n=90)
    for k in range(5):
        a=math.pi/2-k*2*math.pi/5; fx('slot',(.142*math.cos(a),.045+.142*math.sin(a),.012))
    for p_,hs in symbol('star',.27): poly(p_,.004,P('#0c1412',1),(0,.045,.0095),(0,0,0),0)
    fx('centre',(0,.045,.012)); fx('unit',(.1,.045,.012))
    for i in range(8):
        x=(-.47 if i<4 else .47); y=.215-(i%4)*.105
        with hot('w%d'%i): box(x,y,-.02,.2,.082,.034,st,.016,(0,0,RNG.uniform(-2,2)),3); fx('word',(x,y,.016))
    light('POINT',(0,-.5,.3),4,'#58ffc0',.2); top('rt_stone',1.2)
def pieceT(k):
    m=P('#8d968a',.6,0,.3,16,.25); a=math.pi*2/5; p=[(0,-.142),(.4*.27*math.sin(a/2),.4*.27*math.cos(a/2)-.142),(0,.27-.142),(-.4*.27*math.sin(a/2),.4*.27*math.cos(a/2)-.142)]
    c=[(x*.955,y*.955) for x,y in p]; poly(c,.016,m,(0,0,.012),(0,0,0),.004); sym3d(RSYM[k],.021,.003,P('#7be0a8',.3,0,0,1,0,0,2.0),(0,-.03,.0245)); tube([(0,.015,.0235),(0,.098,.0235)],.003,P('#7be0a8',.3,0,0,1,0,0,2.0))
# ---- figures & items ----
def fig(k):
    sk=P('#e0b898',.5,0,.05,20); bk=P('#1c1a20',.7)
    if k=='dog':
        c=P('#6a4a2a',.8,0,.3,40,.2); sph(0,0,.055,.028,c,1.9,1,1); sph(.055,-.01,.085,.02,c); cyl(.06,-.01,.08,.01,.028,c,12,(0,90,0),.007); [cyl(x,y,0,.006,.045,c,10) for x in(-.035,.035) for y in(-.013,.013)]; tube([(-.05,0,.065),(-.07,0,.09),(-.066,0,.105)],.005,c); [poly([(0,0),(.008,-.022),(-.008,-.022)],.004,c,(.05,-.02*s,.1),(90,0,0)) for s in(-1,1)]; sph(.088,-.01,.083,.005,bk,n=8); torus(.042,-.005,.075,.016,.0035,P('#b0201c',.4),(0,60,0),20); return
    coat={'josiah':'#22222c','abigail':'#5f7c84','ruth':'#e8e4dc','nell':'#2c2c34'}[k]; s=.78 if k=='ruth' else 1.0; m=P(coat,.7,0,.12,30)
    with at(0,0,0,0,0,0,s):
        cyl(0,0,0,.034,.006,OAK(),30)
        if k=='josiah': lathe([(0,0),(.022,0),(.021,.06),(.03,.075),(.032,.12),(.018,.15),(0,.152)],m,0,0,.006,26,(0,0,0),True,1,.75); box(0,-.0215,.1,.011,.004,.04,P('#e0d8c8',.6),0); rock(0,-.016,.168,.015,P('#a8a49c',.95),1,.8,1.4,2,.2,3); cyl(0,0,.196,.021,.004,bk,30); cyl(0,0,.196,.0145,.03,bk,30)
        else: lathe([(0,0),(.044,0),(.038,.03),(.02,.085),(.018,.09),(.024,.115),(.022,.135),(.009,.15),(0,.152)],m,0,0,.006,30)
        for q in(-1,1): tube([(q*.022,0,.135),(q*.034,-.004,.105),(q*.024,-.022,.085)],.0065,m); sph(q*.022,-.024,.084,.006,sk,n=10)
        sph(0,0,.176,.0185,sk,1,1,1.12)
        if k=='abigail': sph(0,.004,.184,.02,P('#2c1a12',.8,0,.2,40)); sph(0,.016,.196,.011,P('#2c1a12',.8,0,.2,40)); 
        if k=='ruth': sph(0,.005,.182,.021,P('#7a4c24',.8,0,.2,40)); [tube([(q*.017,.002,.18),(q*.024,.0,.15)],.007,P('#7a4c24',.8)) for q in(-1,1)]; [sph(q*.018,-.004,.19,.007,P('#3a6ab0',.5),n=10) for q in(-1,1)]
        if k=='nell': sph(0,.004,.182,.0195,P('#b05a24',.8,0,.2,40)); lathe([(0,0),(.022,0),(.024,.008),(.016,.02),(0,.022)],P('#f0ece4',.8),0,.003,.186,24); poly([(-.016,0),(.016,0),(.026,-.09),(-.026,-.09)],.003,P('#f0ece4',.8),(0,-.027,.105),(76,0,0),.001)
        for q in(-1,1): sph(q*.0065,-.0172,.179,.0021,P('#0a0a0a',.2),n=8)
def scroll(): 
    with at(0,0,.004,18): sheet(0,0,.0,.16,.2,PAPER()); [box(0,.06-k*.022,.0005,.11-.03*(k%3==2),.004,.0005,P('#3a2a1c',.9),0) for k in range(6)]; cyl(.045,-.07,.001,.016,.004,P('#a01c1c',.3,0,.1,9,0,.6),20)
ICON={'journal':(lambda:(box(0,0,0,.15,.2,.03,P('#6a201c',.6,0,.3,12,.2),.006),box(.004,0,.004,.148,.193,.022,PAPER(),.001),sym3d('star',.04,.003,BRASS(),(0,.03,.033)),box(0,-.055,.0295,.152,.02,.003,P('#2a1408',.6),0)),.27),
 'liber':(lambda:(box(0,0,0,.15,.2,.045,P('#0f4a3a',.35,0,.4,14,.4,.5),.007),sym3d('eye',.05,.005,P('#7be0a8',.3,0,0,1,0,0,2),(0,0,.048)),*[box(a*.06,b*.085,.043,.034,.034,.005,BRASS(),.002) for a in(-1,1) for b in(-1,1)]),.27),
 'poker':(lambda:(tube([(-.11,.11,.01),(.09,-.09,.01),(.11,-.09,.01),(.115,-.07,.01)],.007,IRON()),sph(-.12,.12,.012,.016,BRASS()),tube([(-.115,.115,.01),(-.06,.06,.01)],.01,BRASS())),.32),
 'matches':(lambda:[None for _ in [0] if matchbox() is None],.1),'whisky':(lambda:bottle(0,0,0,'#8a5210',.75),.3),'laudanum':(lambda:(lathe([(0,0),(.035,0),(.036,.09),(.014,.115),(.014,.135),(.019,.137),(.019,.147),(0,.147)],P('#5a2a10',.08,0,.1,6,0,.7)),lathe([(.0368,.025),(.0368,.075)],PAPER()),cyl(0,0,.145,.012,.015,P('#a8804a',.9),14)),.2),
 'gearL':(lambda:gear(0,0,.01,.1,16,.018,(0,0,0),P('#a85a30',.3,1,.3,12)),.26),'gearM':(lambda:gear(0,0,.01,.078,12,.018,(0,0,0),SILVER()),.26),'gearS':(lambda:gear(0,0,.01,.055,8,.018,(0,0,0)),.26),
 'key_silver':(lambda:[key3d('silver') for _ in[0]],.2),'key_iron':(lambda:[key3d('iron') for _ in[0]],.2),'key_brass':(lambda:[key3d('brass') for _ in[0]],.2),'key_copper':(lambda:[key3d('copper') for _ in[0]],.2),'key_green':(lambda:[key3d('green') for _ in[0]],.2),
 'lantern':(lambda:lantern3d(False,1),.33),'lantern_on':(lambda:(lantern3d(False,1),sph(0,0,.095,.026,emit('#ffd070',9),sz=1.6)),.33),'crank':(lambda:crank3d(),.24),'locket':(lambda:locket3d(),.17),'letter':(lambda:scroll(),.26),
 'lens':(lambda:(torus(0,0,.012,.07,.011,BRASS()),cyl(0,0,.006,.066,.01,P('#a8d8f0',.02,0,.05,3,0,1),40)),.21),'diary':(lambda:(box(0,0,0,.14,.19,.026,P('#46607a',.7,0,.3,14,.2),.006),box(.004,0,.004,.138,.183,.018,PAPER(),.001),sym3d('wave',.035,.002,P('#c0a050',.4,.8),(0,.02,.0275))),.26)}
for _n in range(1,6): ICON['sign%d'%_n]=((lambda n:(lambda:[signpiece(k,(0,0,.01),.11,(0,0,0)) for k in range(n)]))(_n),.27)
SPR={}
def S(name,fn,px,m,tilt=0,cz=0): SPR[name]=(fn,px,m,tilt,cz)
for k in RSYM: S('med_'+k,(lambda k:lambda:medal(k))(k),68,.058)
S('rg_o',lambda:ringspr(.222,.158,BRASS(),0),294,.45); S('rg_m',lambda:ringspr(.154,.094,SILVER(),0),206,.45*206/294); S('rg_i',lambda:ringspr(.09,.034,BRASS(),0),122,.45*122/294); S('rg_g',lambda:lathe([(0,0),(.03,0),(.028,.02),(.018,.03),(0,.032)],P('#b0101c',.04,0,.25,20,0,1)),44,.45*44/294)
for kd,rs in(('I',2),('L',4),('T',4)):
    for q in range(rs):
        for w in(0,1): S(f'pp_{kd}{q}{w}',(lambda a,b,c:lambda:pipeseg(a,b,c))(kd,q,w),64,.102)
S('queen',lambda:chessman(0,0,0,'q','#f0e4c8',1.18),64,64*1.18/640,32,.03)
for i in range(4): S('arm%d'%i,(lambda i:lambda:armspr(i))(i),256,256*1.06/640)
S('cw_in',innerwheel,214,214*1.06/640)
for k in 'DSMLE': S('gr_'+k,(lambda k:lambda:gearsprite(k))(k),140,140*1.02/640)
for k in range(5): S('rt_%d'%k,(lambda k:lambda:pieceT(k))(k),190,190*1.2/640)
for k in('josiah','abigail','ruth','nell','dog'): S('fig_'+k,(lambda k:lambda:fig(k))(k),96,.26,80,.1)
for k,(f,m) in ICON.items(): S('ic_'+k,f,64,m,{'whisky':62,'laudanum':62,'lantern':70,'lantern_on':70}.get(k,22 if not k.startswith('key') else 0),{'whisky':.1,'laudanum':.075,'lantern':.12,'lantern_on':.12}.get(k,.01))
def Z_sprites(names=None):
    rig(1.0,.45); 
    for n,(fn,px,m,t,cz) in SPR.items():
        if names and n not in names: continue
        with only('s:'+n): fn()
        a=math.radians(t); view('s_'+n,(0,-3*math.sin(a)-1e-4,cz+3*math.cos(a)),(0,0,cz),24,(),ortho=m,res=(px,px),sprite=True); VIEWS['s_'+n]['sf']=['s:'+n]
    with only('s:ghost'): ruth3d(True)
    view('s_ghost',(0,-3.2,1.0),(0,0,.66),60,(),res=(240,320),sprite=True); VIEWS['s_ghost']['sf']=['s:ghost']
