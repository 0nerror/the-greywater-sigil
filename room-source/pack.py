"""Put finished renders from out/ into the game's ../data.js.
Views and sprites that have not been rendered here are left as they are."""
import os,json,base64,io,glob,sys
import numpy as np
from PIL import Image,ImageFilter,ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
GAME='../data.js'
O='out/'
def uri(im,q=88,lossless=False): b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6,lossless=lossless); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def grade(a): # gentle lift and sharpening so scenes stay readable
    im=Image.fromarray(a); im=im.filter(ImageFilter.UnsharpMask(1.1,55,2)); return np.asarray(im)
LUT=(255*(np.arange(256)/255.)**.90).astype('uint8')
def load(p,size=(640,400)):
    im=Image.open(p).convert('RGB'); im=im if im.size==size else im.resize(size,Image.LANCZOS); return LUT[np.asarray(im)]
def rle(m):
    f=m.reshape(-1); out=bytearray(); i=0
    while i<len(f):
        v=f[i]; n=1
        while i+n<len(f) and n<255 and f[i+n]==v: n+=1
        out+=bytes((n,int(v))); i+=n
    return base64.b64encode(bytes(out)).decode()
DATA=json.loads(open(GAME).read()[len('const DATA='):].rstrip().rstrip(';'))
views=DATA['views'];spr=DATA['sprites'];done=[]
names=json.load(open('views.json'))
for n,meta in names.items():
    base=O+n+'.png'
    if not(os.path.exists(base) and os.path.exists(O+n+'.json')): continue
    J=json.load(open(O+n+'.json')); raw=Image.open(base); a=grade(load(base)); v=dict(fx=J['fx'],ids=J['ids'],mask=rle(np.load(O+n+'.m.npy')),patches=[])
    if raw.mode=='RGBA': im=Image.fromarray(a).convert('RGBA'); im.putalpha(raw.getchannel('A').resize((640,400))); v['src']=uri(im,88)
    else: v['src']=uri(Image.fromarray(a),88)
    v['k']=meta['lens']/36*640*.036/16 if not meta['ortho'] else .036*640/meta['ortho']*3/16
    diffs={}
    for f in J['flags']:
        if not os.path.exists(O+n+'~'+f+'.png'):
            v['patches'].append(dict(flags=sorted(f.split('+')),x=0,y=0,src=uri(Image.new('RGBA',(2,2))),mask=rle(np.load(O+n+'~'+f+'.m.npy')))); continue
        rb=load(O+n+'~'+f+'.png')
        if f in J.get('border',{}):
            x0,y0,x1,y1=J['border'][f]; A0=load(base).copy(); A0[y0+2:y1-2,x0+2:x1-2]=rb[y0+2:y1-2,x0+2:x1-2]; rb=A0
        b=grade(rb); d=np.abs(b.astype(int)-a.astype(int)).max(-1); m0=np.load(O+n+'.m.npy'); m1=np.load(O+n+'~'+f+'.m.npy')
        dm=np.asarray(Image.fromarray(((m0!=m1)*255).astype('uint8')).resize((640,400),0))>0
        dd=np.asarray(Image.fromarray(np.clip(d*6,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)))>70
        diffs[f]=(b,dd|dm,m1)
    for f,(b,dd,m1) in diffs.items():
        S=set(f.split('+')); M=dd.copy()
        for g,(q,d2,_) in diffs.items():
            if g!=f and set(g.split('+'))<S: M|=d2
        al=np.asarray(Image.fromarray((M*255).astype('uint8')).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(2.5))); ys,xs=np.where(al>3)
        if len(ys)==0: print('no change',n,f); continue
        y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; im=Image.fromarray(b).convert('RGBA'); im.putalpha(Image.fromarray(al)); v['patches'].append(dict(flags=sorted(S),x=int(x0),y=int(y0),src=uri(im.crop((x0,y0,x1,y1)),86),mask=rle(m1)))
    nn=O+n+'@none.png'
    for k in('fire','storm'):
        p=O+n+'@'+k+'.png'
        if os.path.exists(p):
            sz=(320,200); q=np.asarray(Image.open(p).convert('RGB').resize(sz,Image.LANCZOS)).astype(int)-np.asarray(Image.open(nn).convert('RGB').resize(sz,Image.LANCZOS)).astype(int)
            q=np.clip(q,0,255).astype('uint8')
            if q.max()>12: v[k]=uri(Image.fromarray(q).filter(ImageFilter.GaussianBlur(1)),72)
    views[n]=v; done.append(n)
for f in sorted(glob.glob(O+'s_*.png')):
    n=os.path.basename(f)[2:-4]; im=Image.open(f).convert('RGBA'); r,g,b,al=im.split(); rgb=Image.merge('RGB',(r,g,b)).point([int(x) for x in LUT]*3); im=Image.merge('RGBA',(*rgb.split(),al)); spr[n]=uri(im,90)
if os.path.exists('tex/slidepic.png'): spr['slidepic']=uri(Image.open('tex/slidepic.png').convert('RGB').resize((456,456),Image.LANCZOS),88)
s='const DATA='+json.dumps(dict(views=views,sprites=spr),separators=(',',':'))+';'
open(GAME,'w').write(s); print('updated',len(done),'views:',*done); print(len(views),'views',len(spr),'sprites',round(len(s)/1e6,2),'MB')
