'use strict';
/* =====================================================================
   THE GREYWATER SIGIL — engine
   320x200 logical screen: 320x144 scene + 320x56 interface, drawn at 2x.
   ===================================================================== */
const cv=document.getElementById('c'),ctx=cv.getContext('2d');
cv.width=640;cv.height=400;ctx.imageSmoothingEnabled=false;
function mkc(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c}
const buf=mkc(320,144),bx=buf.getContext('2d',{willReadFrequently:true});
const bgc=mkc(320,144),bgx=bgc.getContext('2d');
let g=bx,curRoom=null;bx.imageSmoothingEnabled=false;

/* ---------- 56-colour VGA palette, organised as ramps ---------- */
const PAL={
'0':'#0b0a10','1':'#1c1820','2':'#2f2a35','3':'#4a4452','4':'#6d6676','5':'#968fa0','6':'#c3bcc8','7':'#efe9e0',
'a':'#24140c','b':'#40240f','c':'#663a1b','d':'#91592c','e':'#bd8447',
'f':'#4e2a1e','g':'#8f5a40','h':'#c99272','i':'#ecc4a0',
'j':'#330a10','k':'#5e1620','l':'#952a2c','m':'#cf5845',
'n':'#0b2016','o':'#173d2b','p':'#2a6644','q':'#56a06e','r':'#a0d8a8',
's':'#0b0f26','t':'#1a274d','u':'#2c4880','v':'#5a7fb6','w':'#a2c2e2',
'x':'#4f3a0e','y':'#9a7420','z':'#e2ba4c','Z':'#fff2b2',
'A':'#071a22','B':'#0f323c','C':'#1b5a62','D':'#3a9a98',
'E':'#1a0b22','F':'#381a48','G':'#683a78','H':'#a06aac',
'I':'#3a2a17','J':'#66502d','K':'#977c46','L':'#c4a86d',
'M':'#76600e','N':'#b39820','O':'#ddc845',
'P':'#cfeef4','Q':'#86b6cc',
'R':'#24261a','S':'#45482e','T':'#4a1a40','U':'#7a3a66','V':'#3a3020','W':'#5e5038',
};
const C=c=>PAL[c]||c;
let seed=1;
const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const ri=(a,b)=>a+Math.floor(rnd()*(b-a+1));
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const pick=a=>a[Math.floor(Math.random()*a.length)];

/* ---------- primitives ---------- */
function R(x,y,w,h,c){if(w<=0||h<=0)return;g.fillStyle=C(c);g.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))}
const P=(x,y,c)=>R(x,y,1,1,c);
function L(x0,y0,x1,y1,c){x0=Math.round(x0);y0=Math.round(y0);x1=Math.round(x1);y1=Math.round(y1);const dx=Math.abs(x1-x0),dy=-Math.abs(y1-y0),sx=x0<x1?1:-1,sy=y0<y1?1:-1;let e=dx+dy;g.fillStyle=C(c);for(let n=0;n<2000;n++){g.fillRect(x0,y0,1,1);if(x0===x1&&y0===y1)break;const e2=2*e;if(e2>=dy){e+=dy;x0+=sx}if(e2<=dx){e+=dx;y0+=sy}}}
function E(cx,cy,rx,ry,c){for(let dy=-ry;dy<=ry;dy++){const w=Math.round(rx*Math.sqrt(Math.max(0,1-(dy/ry)**2)));R(cx-w,cy+dy,w*2+1,1,c)}}
function ER(cx,cy,rx,ry,c){g.fillStyle=C(c);for(let a=0;a<6.3;a+=.6/Math.max(rx,ry))g.fillRect(Math.round(cx+Math.cos(a)*rx),Math.round(cy+Math.sin(a)*ry),1,1)}
const BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(v=>(v+.5)/16);
function dith(x,y,w,h,c1,c2,lv){x=Math.round(x);y=Math.round(y);R(x,y,w,h,c1);g.fillStyle=C(c2);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const X=x+i,Y=y+j;if(BAY[(Y&3)*4+(X&3)]<lv)g.fillRect(X,Y,1,1)}}
function vgrad(x,y,w,h,c1,c2,a=0,b=1){x=Math.round(x);y=Math.round(y);R(x,y,w,h,c1);g.fillStyle=C(c2);for(let j=0;j<h;j++){const lv=a+(b-a)*j/Math.max(1,h-1);for(let i=0;i<w;i++){const X=x+i,Y=y+j;if(BAY[(Y&3)*4+(X&3)]<lv)g.fillRect(X,Y,1,1)}}}
function hgrad(x,y,w,h,c1,c2,a=0,b=1){x=Math.round(x);y=Math.round(y);R(x,y,w,h,c1);g.fillStyle=C(c2);for(let i=0;i<w;i++){const lv=a+(b-a)*i/Math.max(1,w-1);for(let j=0;j<h;j++){const X=x+i,Y=y+j;if(BAY[(Y&3)*4+(X&3)]<lv)g.fillRect(X,Y,1,1)}}}
function noise(x,y,w,h,c,d){g.fillStyle=C(c);for(let j=0;j<h;j++)for(let i=0;i<w;i++)if(rnd()<d)g.fillRect(Math.round(x+i),Math.round(y+j),1,1)}
/* ramp = 5 chars: outline, shadow, base, light, highlight */
function box(x,y,w,h,r){R(x,y,w,h,r[0]);R(x+1,y+1,w-2,h-2,r[2]);R(x+1,y+1,w-2,1,r[3]);R(x+1,y+1,1,h-2,r[3]);R(x+1,y+h-2,w-2,1,r[1]);R(x+w-2,y+1,1,h-2,r[1]);if(w>3&&h>3)P(x+1,y+1,r[4])}
function bevel(x,y,w,h,r){R(x,y,w,h,r[2]);R(x,y,w,1,r[3]);R(x,y,1,h,r[3]);R(x,y+h-1,w,1,r[1]);R(x+w-1,y,1,h,r[1]);P(x,y,r[4])}
function inset(x,y,w,h,r){R(x,y,w,h,r[2]);R(x,y,w,1,r[1]);R(x,y,1,h,r[1]);R(x,y+h-1,w,1,r[3]);R(x+w-1,y,1,h,r[3])}
function tile(x,y,w,h,pat,map,ox=0,oy=0){const ph=pat.length,pw=pat[0].length;for(let j=0;j<h;j++){const row=pat[((j+oy)%ph+ph)%ph];for(let i=0;i<w;i++){const ch=row[((i+ox)%pw+pw)%pw];const c=map[ch];if(c){g.fillStyle=C(c);g.fillRect(x+i,y+j,1,1)}}}}
function recolor(rows,map){return rows.map(r=>[...r].map(ch=>map[ch]??ch).join(''))}

/* ---------- sprites ---------- */
const SPR={},_SC={};
function mkSprite(rows,flip){const h=rows.length,w=Math.max(...rows.map(r=>r.length));const c=mkc(w,h),x=c.getContext('2d');
  rows.forEach((r,j)=>{for(let i=0;i<r.length;i++){const ch=r[i];if(ch==='.'||ch===' ')continue;const col=PAL[ch];if(!col)continue;x.fillStyle=col;x.fillRect(flip?w-1-i:i,j,1,1)}});return c}
function S_(name,x,y,flip=false,alpha=1){const k=name+(flip?'|f':'');let c=_SC[k];if(!c){if(!SPR[name])return;c=_SC[k]=mkSprite(SPR[name],flip)}
  if(alpha<1)g.globalAlpha=alpha;g.drawImage(c,Math.round(x),Math.round(y));if(alpha<1)g.globalAlpha=1}
const sprW=n=>SPR[n]?Math.max(...SPR[n].map(r=>r.length)):0, sprH=n=>SPR[n]?SPR[n].length:0;

/* ---------- dithered lighting ---------- */
const HW=640,HH=288,LN=HW*HH,LB=new Float32Array(LN),WB=new Float32Array(LN),LK=new Float32Array(LN),WK=new Float32Array(LN),VIG=new Float32Array(LN);
const hb=mkc(HW,HH),hbx=hb.getContext('2d',{willReadFrequently:true});
for(let y=0;y<HH;y++)for(let x=0;x<HW;x++){const dx=(x-320)/360,dy=(y-144)/220;VIG[y*HW+x]=clamp(1.2-(dx*dx+dy*dy)*.6,.72,1)}
function addLight(Lm,Wm,l){const lx=l.x*2,ly=l.y*2,r=l.r*2,sy0=l.sy||1,x0=Math.max(0,Math.floor(lx-r)),x1=Math.min(HW-1,Math.ceil(lx+r)),y0=Math.max(0,Math.floor(ly-r*sy0)),y1=Math.min(HH-1,Math.ceil(ly+r*sy0));const sy=1/sy0,ir=1/r;
  for(let y=y0;y<=y1;y++){const dy=(y-ly)*sy,dy2=dy*dy;for(let x=x0;x<=x1;x++){const dx=x-lx,d2=dx*dx+dy2;if(d2>=r*r)continue;let f=1-Math.sqrt(d2)*ir;f=f*f*(3-2*f)*l.i;const k=y*HW+x;Lm[k]+=f;if(l.warm)Wm[k]+=f*l.warm}}}
function buildLight(room){const a=room.amb??.35;LB.fill(a+(a>.1?.22:.07));WB.fill(0);(room.slights||[]).forEach(l=>addLight(LB,WB,l))}
const MUL=[[.13,.13,.2],[.31,.31,.41],[.53,.53,.61],[.77,.77,.81],[1,1,1]];
function shade(dyn,add,useVig){
  if(useVig){LK.set(VIG);WK.fill(0)}else{LK.set(LB);WK.set(WB);dyn.forEach(l=>addLight(LK,WK,l))}
  const id=hbx.getImageData(0,0,HW,HH),d=id.data;
  for(let y=0,k=0;y<HH;y++){const by=(y&3)*4;for(let x=0;x<HW;x++,k++){let Lv=LK[k]+add;const w=WK[k];if(Lv>=1&&w<=0)continue;
    Lv=Lv<0?0:Lv>1?1:Lv;const lv=Lv*4,b=lv|0,s=(lv-b)>BAY[by+(x&3)]?(b<4?b+1:4):b,m=MUL[s],ww=w>1?1:w,i=k*4;
    d[i]=Math.min(255,d[i]*m[0]*(1+.25*ww));d[i+1]=Math.min(255,d[i+1]*m[1]*(1+.06*ww));d[i+2]=d[i+2]*m[2]*(1-.2*ww)}}
  hbx.putImageData(id,0,0);
}
/* ---------- Scale2x upscaler (pixel-art edge smoothing) ---------- */
function scale2x(srcCtx,sw,sh,dstCtx,dy0=0){const s=new Uint32Array(srcCtx.getImageData(0,0,sw,sh).data.buffer);const out=dstCtx.createImageData(sw*2,sh*2),d=new Uint32Array(out.data.buffer),W2=sw*2;
  for(let y=0;y<sh;y++){const yu=(y>0?y-1:0)*sw,yd=(y<sh-1?y+1:y)*sw,yc=y*sw;for(let x=0;x<sw;x++){const xl=x>0?x-1:0,xr=x<sw-1?x+1:x;const E_=s[yc+x],B=s[yu+x],D=s[yc+xl],F_=s[yc+xr],H_=s[yd+x];
    let e0=E_,e1=E_,e2=E_,e3=E_;if(B!==H_&&D!==F_){if(D===B)e0=D;if(B===F_)e1=F_;if(D===H_)e2=D;if(H_===F_)e3=F_}const o=y*2*W2+x*2;d[o]=e0;d[o+1]=e1;d[o+W2]=e2;d[o+W2+1]=e3}}
  dstCtx.putImageData(out,0,dy0)}
/* ---------- crisp hi-res symbols (drawn at native 640 resolution) ---------- */
const HQ=[],_SYC={};
function SYMH(kind,gx,gy,size,col){HQ.push([kind,gx,gy,size,col])}
function inPoly(x,y,p){let c=false;for(let i=0,j=p.length-1;i<p.length;j=i++){if(((p[i][1]>y)!==(p[j][1]>y))&&(x<(p[j][0]-p[i][0])*(y-p[i][1])/(p[j][1]-p[i][1])+p[i][0]))c=!c}return c}
const STARP=Array.from({length:10},(_,i)=>{const a=-Math.PI/2+i*Math.PI/5,r=i%2?.4:.98;return[Math.cos(a)*r,Math.sin(a)*r+.06]});
const SHAPES={
  eye:(u,v)=>{const h=.62*(1-u*u);if(Math.abs(v)>=h||Math.abs(u)>.98)return 0;if(Math.abs(u)<.11&&Math.abs(v)<.33)return 3;if(Math.hypot(u,v)<.42)return 2;return 4},
  moon:(u,v)=>Math.hypot(u,v)<.9&&Math.hypot(u-.42,v+.14)>.7?1:0,
  star:(u,v)=>inPoly(u,v,STARP)?1:0,
  wave:(u,v)=>Math.abs(u)<.94&&(Math.abs(v+.3-.2*Math.sin(u*5))<.15||Math.abs(v-.32-.2*Math.sin(u*5))<.15)?1:0,
  fish:(u,v)=>{if(Math.hypot(u+.45,v+.08)<.1)return 3;if(((u+.15)/.62)**2+(v/.4)**2<1)return 1;if(u>.38&&u<.96&&Math.abs(v)<(u-.38)*1.15)return 1;return 0},
  key:(u,v)=>{const r=Math.hypot(u+.52,v);if(r>.2&&r<.42)return 1;if(u>-.14&&u<.94&&Math.abs(v)<.11)return 1;if((u>.48&&u<.62&&v>0&&v<.4)||(u>.76&&u<.9&&v>0&&v<.32))return 1;return 0},
  skull:(u,v)=>{const inS=Math.hypot(u,v+.16)<.64||(Math.abs(u)<.38&&v>.1&&v<.66);if(!inS)return 0;if(Math.hypot(u+.25,v+.1)<.17||Math.hypot(u-.25,v+.1)<.17)return 3;if(v>.12&&v<.3&&Math.abs(u)<(v-.1)*.5)return 3;if(v>.44&&Math.abs(u)<.3&&(Math.floor((u+1)*9)%2===0))return 3;return 1},
  sun:(u,v)=>{const r=Math.hypot(u,v);if(r<.44)return 1;const fr=((Math.atan2(v,u)*12/(2*Math.PI))%1+1)%1;return r<.97&&r>.52&&(fr<.17||fr>.83)?1:0}};
function shadeHex(h,f){const n=parseInt(h.slice(1),16);const c=[n>>16,(n>>8)&255,n&255].map(v=>Math.max(0,Math.min(255,Math.round(v*f))));return`rgb(${c})`}
function symCanvas(kind,size,col){const key=kind+size+col;if(_SYC[key])return _SYC[key];const c=mkc(size+2,size+2),x=c.getContext('2d'),fn=SHAPES[kind],val=[];
  for(let j=0;j<size;j++)for(let i=0;i<size;i++){const u=(i+.5)/size*2-1,v=(j+.5)/size*2-1;val[j*size+i]=fn(u,v)}
  const at=(i,j)=>i<0||j<0||i>=size||j>=size?0:val[j*size+i],light=shadeHex(col,1.35),dark=shadeHex(col,.7);
  for(let j=-1;j<=size;j++)for(let i=-1;i<=size;i++){const v=at(i,j);let c2=null;
    if(!v){for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,-1],[1,-1],[-1,1]])if(at(i+a,j+b)){c2='#0b0a10';break}}
    else if(v===3)c2='#0b0a10';else if(v===4)c2='#f2eee4';else{const edgeTL=!at(i-1,j)||!at(i,j-1),edgeBR=!at(i+1,j)||!at(i,j+1);c2=v===2?col:(edgeTL?light:edgeBR?dark:col);if(v===2&&!at(i,j-1))c2=light}
    if(c2){x.fillStyle=c2;x.fillRect(i+1,j+1,1,1)}}
  if(kind==='eye'){x.fillStyle='#ffffff';x.fillRect(Math.round(size*.4),Math.round(size*.36),Math.max(1,size/9|0),Math.max(1,size/9|0))}
  return _SYC[key]=c}
function flushHQ(){for(const[k,gx,gy,size,col]of HQ){const c=symCanvas(k,size,col);hbx.drawImage(c,Math.round(gx*2-c.width/2),Math.round(gy*2-c.height/2))}HQ.length=0}
/* ---------- hi-res text ---------- */
const FONT='VT323, "Courier New", monospace';
let TXQ=null;
function TX(s,x,y,col='#e8e0c8',size=18,align='left',shadow=true){if(TXQ){TXQ.push([s,x,y,col,size,align,shadow]);return}ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.font=size+'px '+FONT;ctx.textBaseline='top';ctx.textAlign=align;
  if(shadow){ctx.fillStyle='#000';ctx.fillText(s,x*2+2,y*2+2)}ctx.fillStyle=col;ctx.fillText(s,x*2,y*2);ctx.restore()}
function wrapText(s,maxW,size){ctx.save();ctx.font=size+'px '+FONT;const out=[];for(const para of String(s).split('\n')){let line='';for(const w of para.split(' ')){const tt=line?line+' '+w:w;if(ctx.measureText(tt).width>maxW&&line){out.push(line);line=w}else line=tt}out.push(line)}ctx.restore();return out}

/* ---------- audio ---------- */
let AC=null,master=null,muted=false,droneG=null;
function initAudio(){
  if(AC)return;try{AC=new (window.AudioContext||window.webkitAudioContext)()}catch(e){return}
  master=AC.createGain();master.gain.value=.16;master.connect(AC.destination);
  const f=AC.createBiquadFilter();f.type='lowpass';f.frequency.value=170;f.connect(master);
  droneG=AC.createGain();droneG.gain.value=.3;droneG.connect(f);
  [55,55.5,82.4,41.2].forEach(fr=>{const o=AC.createOscillator();o.type='sawtooth';o.frequency.value=fr;o.connect(droneG);o.start()});
  const lfo=AC.createOscillator(),lg=AC.createGain();lfo.frequency.value=.06;lg.gain.value=80;lfo.connect(lg);lg.connect(f.frequency);lfo.start();
}
function beep(fr=440,d=.1,type='square',v=.22,delay=0){if(!AC||muted)return;const o=AC.createOscillator(),gn=AC.createGain(),n=AC.currentTime+delay;
  o.type=type;o.frequency.value=fr;gn.gain.setValueAtTime(.0001,n);gn.gain.linearRampToValueAtTime(v,n+.005);gn.gain.exponentialRampToValueAtTime(.001,n+d);o.connect(gn);gn.connect(master);o.start(n);o.stop(n+d+.05)}
function chime(fr,d=1.2,v=.25,delay=0){beep(fr,d,'triangle',v,delay);beep(fr*2.01,d*.6,'sine',v*.3,delay)}
function pianoNote(fr,delay=0){beep(fr,1.4,'triangle',.3,delay);beep(fr*2,.6,'square',.04,delay);beep(fr/2,1.0,'sine',.12,delay)}
function noiseBurst(len,freq,vol){if(!AC||muted)return;const n=AC.currentTime,b=AC.createBuffer(1,AC.sampleRate*len,AC.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/d.length,2);
  const s=AC.createBufferSource(),f=AC.createBiquadFilter(),gn=AC.createGain();s.buffer=b;f.type='lowpass';f.frequency.value=freq;gn.gain.value=vol;s.connect(f);f.connect(gn);gn.connect(master);s.start(n)}
const thunder=()=>noiseBurst(2.4,240,1.5), creak=()=>{beep(90,.5,'sawtooth',.08);beep(97,.6,'sawtooth',.06,.1)}, clunk=()=>{noiseBurst(.25,500,.8);beep(70,.2,'square',.2)};
function dread(){[98,104,147,156].forEach(fr=>beep(fr,1.6,'sawtooth',.1))}
function success(){[523,659,784,1046].forEach((f,i)=>chime(f,.8,.18,i*.12))}

/* ---------- state ---------- */
let S,F,mode='boot',t=0,dirty=true,flash=0,shake=0,tear=0,fade=0,mx=-99,my=-99,mdown=false,banner=0,bootT=0,lastTick=0,titleSel=0,hasSave=false;
function fresh(){S={room:'study',px:70,py:126,tx:70,ty:126,dir:1,walking:false,pending:null,inv:[],verb:'Walk',sel:null,san:100,msgs:[],dialog:null,puz:null,ending:null,ms:0};F=S.f={}}
fresh();
const SAVEKEY='greywater-sigil-2';
function save(){try{localStorage.setItem(SAVEKEY,JSON.stringify({room:S.room,px:S.px,py:S.py,inv:S.inv,san:S.san,f:F,ms:S.ms}));hasSave=true}catch(e){}}
function loadSave(){try{const d=JSON.parse(localStorage.getItem(SAVEKEY));if(!d)return false;fresh();Object.assign(S,{room:d.room,px:d.px,py:d.py,tx:d.px,ty:d.py,inv:d.inv,san:d.san,ms:d.ms||0});S.f=F=d.f;return true}catch(e){return false}}
try{hasSave=!!localStorage.getItem(SAVEKEY)}catch(e){}

const has=id=>S.inv.includes(id);
function give(id,quiet){if(!has(id))S.inv.push(id);if(!quiet){beep(988,.07);beep(1318,.1,'square',.2,.08)}}
function take(id){S.inv=S.inv.filter(i=>i!==id);if(S.sel===id)S.sel=null}
const say=(...l)=>{S.msgs.push(...l)};
const later=fn=>S.msgs.push(fn);
function runFns(){while(S.msgs.length&&typeof S.msgs[0]==='function')S.msgs.shift()()}
function hurt(n,key){if(key){if(F['h_'+key])return;F['h_'+key]=1}if(n<=0)return;S.san=Math.max(0,S.san-n);shake=14;tear=22;dread();if(S.san<=0&&!F.doomed){F.doomed=1;later(()=>madness())}}
function heal(n){S.san=Math.min(100,S.san+n);chime(392,1,.15);chime(523,1,.12,.2)}
function madness(){S.msgs=[];S.dialog=null;S.puz=null;S.ending='mad';mode='end';dread()}
const nm=id=>{const it=ITEMS[id];const n=it.n;return typeof n==='function'?n():n};
function lookItem(id){const l=ITEMS[id].look;typeof l==='function'?l():say(l)}

/* ---------- rooms & movement ---------- */
let ROOMS={},PUZ={},ITEMS={};
function go(room,x,y,dir){const r=ROOMS[room];F['v_'+room]=1;S.room=room;S.px=S.tx=x;S.py=S.ty=y;S.walking=false;S.pending=null;if(dir)S.dir=dir;dirty=true;fade=14;banner=150;
  clunk();if(r.enter)r.enter();save();runFns()}
function walkTo(x,y,cb){const w=ROOMS[S.room].walk;S.tx=clamp(x,w[0],w[1]);S.ty=clamp(y,w[2],w[3]);S.walking=true;S.pending=cb||null}
function visHs(){return ROOMS[S.room].hs.filter(h=>!h.vis||h.vis())}
function hit(x,y){return visHs().find(h=>x>=h.x&&x<h.x+h.w&&y>=h.y&&y<h.y+h.h)}
function doExit(h){const e=h.exit;if(typeof e==='function')return e();go(...e)}
function act(h,verb,item){
  if(item){if(h.useItem&&h.useItem(item)!==false)return;return say(pick(["That won't work.","Nothing happens.","You can't see how that would help."]))}
  switch(verb){
    case'Walk':if(h.exit)return doExit(h);if(h.zoom)return openPuz(h.zoom);if(h.walkTo)return h.walkTo();return;
    case'Look':return typeof h.look==='function'?h.look():say(h.look||'Nothing special.');
    case'Take':if(h.take)return h.take();return say(pick(["You can't take that.","It won't budge.","What would you do with that?"]));
    case'Use':if(h.use)return h.use();if(h.zoom)return openPuz(h.zoom);if(h.exit)return doExit(h);return say(pick(["You can't use that.","Nothing happens.","That does nothing."]));
    case'Talk':if(h.talk)return h.talk();return say(pick(["It doesn't answer. Thankfully.","Silence.","You feel foolish talking to it."]));
  }
}
function doHotspot(h,verb){const item=S.sel,w=h.walk||[h.x+h.w/2,h.y+h.h+4];
  walkTo(w[0],w[1],()=>{S.dir=(h.x+h.w/2)>S.px?1:-1;act(h,verb,item);S.verb='Walk';S.sel=null;runFns()})}
function openPuz(id){const p=PUZ[id];if(p.can){const m=p.can();if(m!==true){say(m);return}}S.puz=id;if(p.enter)p.enter();beep(300,.05)}
function closePuz(){const p=PUZ[S.puz];S.puz=null;if(p&&p.leave)p.leave();save()}
function solved(key,msgs,fn){F[key]=1;success();if(msgs)say(...msgs);if(fn)later(fn);save()}

/* ---------- drawing: actors ---------- */
function drawPlayer(){const x=Math.round(S.px),y=Math.round(S.py),f=S.walking?1+Math.floor(t/7)%4:0,fl=S.dir<0;
  g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x-7,y-1,14,2);g.fillRect(x-5,y,10,1);
  S_('pl'+[0,1,2,3,2][f],x-8,y-36,fl);
  if(has('lantern')){const lx=fl?x-11:x+6,ly=y-17+(S.walking?(t>>3)%2:0);S_(F.lit?'lan_on':'lan_off',lx,ly);if(F.lit&&t%11<1)P(lx+2,ly+3,'m')}
}

/* ---------- interface panel ---------- */
const VERBS=[['Walk',6,150],['Look',50,150],['Take',94,150],['Use',6,168],['Talk',50,168]];
const slot=i=>[150+(i%6)*28,149+Math.floor(i/6)*25];
const inBox=(x,y,bx,by,bw,bh)=>x>=bx&&x<bx+bw&&y>=by&&y<by+bh;
function hoverName(){if(S.puz)return'';if(my<144){const h=hit(mx,my);return h?h.name:''}
  for(let i=0;i<S.inv.length;i++){const[sx,sy]=slot(i);if(inBox(mx,my,sx,sy,26,23))return nm(S.inv[i])}return''}
function sentence(){if(S.puz&&!S.sel)return PUZ[S.puz].title||'';let s=S.verb==='Walk'?'Walk to':S.verb;if(S.sel)s='Use '+nm(S.sel)+(S.puz?' here':' with');return s+' '+hoverName()}
const pb=mkc(320,56),pbx=pb.getContext('2d',{willReadFrequently:true});
function drawPanel(){TXQ=[];g=pbx;pbx.setTransform(1,0,0,1,0,-144);panelInner();pbx.setTransform(1,0,0,1,0,0);scale2x(pbx,320,56,ctx,288);const q=TXQ;TXQ=null;q.forEach(a=>TX(...a))}
function panelInner(){
  R(0,144,320,56,'a');tile(0,145,320,55,['cbbcbbbbcbbbcbbb','bbbbbbbbbbbbbbbb','bbcbbbbbbcbbbbbc','bbbbbbbbbbbbbbbb'],{c:'c',b:'b'});
  R(0,144,320,1,'0');R(0,145,320,1,'d');R(0,199,320,1,'0');
  inset(3,147,140,51,'0abcd');inset(147,146,170,52,'0abcd');
  if(S.dialog){R(3,146,314,53,'0');inset(3,146,314,53,'0s'+'tuv');const o=S.dialog.opts();
    o.forEach((op,i)=>{const y=148+i*8.4,hv=!S.msgs.length&&inBox(mx,my,0,y,320,8.4);TX((hv?'\u25B8 ':'  ')+op.t,8,y,hv?'#f0d060':'#9ccccc',17)});return}
  VERBS.forEach(([v,x,y])=>{const sel=S.verb===v&&!S.puz,hv=inBox(mx,my,x,y,40,15);box(x,y,40,15,sel?'0xyzZ':hv?'0xyzz':'0IJKL');if(sel)dith(x+2,y+2,36,11,'z','O',.3);
    TX(v.toUpperCase(),x+20,y+1.5,sel?'#2a1404':hv?'#1a1008':'#2a2010',20,'center',false)});
  // sanity vial
  TX('MIND',96,168.5,'#c4a86d',16);box(96,177,44,9,'01234');const sw=Math.round(40*S.san/100),sc=S.san>60?'0opq':S.san>30?'0xyz':'0klm';
  if(sw>0){R(98,179,sw,5,sc[2]);R(98,179,sw,1,sc[3]);P(98+sw-1,180,sc[3])}
  TX(S.san+'%',118,187,S.san>30?'#c4a86d':'#d05040',15,'center');
  for(let i=0;i<12;i++){const[sx,sy]=slot(i),id=S.inv[i],hv=id&&inBox(mx,my,sx,sy,26,23);
    inset(sx,sy,26,23,'0'+'1'+'2'+'3'+'4');R(sx+1,sy+1,24,21,'1');
    if(id){icon(id,sx+5,sy+3);if(id==='frags')TX((F.frags||0)+'/5',sx+24,sy+14,'#b8e8e0',14,'right');if(S.sel===id){R(sx,sy,26,1,'Z');R(sx,sy+22,26,1,'Z');R(sx,sy,1,23,'Z');R(sx+25,sy,1,23,'Z')}else if(hv)R(sx+1,sy+21,24,1,'z')}}
  TX(sentence(),6,138.5,'#b8e8e0',18);
}
function icon(id,x,y){const it=ITEMS[id];const sp=typeof it.icon==='function'?it.icon():it.icon||('i_'+id);if(SPR[sp])S_(sp,x,y);else if(it.draw)it.draw(x,y)}

/* ---------- message box ---------- */
function drawMsg(s){ctx.setTransform(1,0,0,1,0,0);const lines=wrapText(s,520,20),h=lines.length*20+26,y=18;
  ctx.fillStyle='rgba(0,0,0,.55)';ctx.fillRect(54,y+6,548,h);ctx.fillStyle='#0c0c3c';ctx.fillRect(46,y,548,h);
  ctx.strokeStyle='#b8b0a0';ctx.lineWidth=2;ctx.strokeRect(50,y+4,540,h-8);ctx.strokeStyle='#6a6458';ctx.strokeRect(55,y+9,530,h-18);
  ctx.font='20px '+FONT;ctx.textBaseline='top';ctx.textAlign='left';
  lines.forEach((l,i)=>{ctx.fillStyle='#000';ctx.fillText(l,68,y+14+i*20);ctx.fillStyle='#ece4cc';ctx.fillText(l,66,y+13+i*20)});
  if(t%40<26){ctx.fillStyle='#d8b040';ctx.beginPath();ctx.moveTo(566,y+h-22);ctx.lineTo(578,y+h-22);ctx.lineTo(572,y+h-15);ctx.fill()}}

/* ---------- cursor ---------- */
const CUR={
  cross:["...0...","..0w0..","...0...","0w.0.w0","...0...","..0w0..","...0..."],
  arrow:["0......","00.....","0w0....","0ww0...","0www0..","0wwww0.","0www00.","0w0w0..","00.0w0.","....0.."],
};
function drawCursor(){if(mx<0)return;ctx.setTransform(2,0,0,2,0,0);g=ctx;const x=Math.round(mx),y=Math.round(my);
  let hl=false,exit=null,zoom=false;
  if(mode==='game'&&!S.msgs.length&&!S.dialog&&!S.puz&&my<144){const h=hit(mx,my);if(h){hl=true;if(h.exit)exit=h.arrow||'up';if(h.zoom)zoom=true}}
  const c=hl?'#f0d060':'#e8e8e8';
  if(mode==='game'&&S.msgs.length){R(x-1,y-1,3,3,'0');P(x,y,c);return}
  if(exit){g.fillStyle='#000';const d={up:[0,-1],down:[0,1],left:[-1,0],right:[1,0]}[exit];
    for(let i=0;i<6;i++){const w=6-i;if(d[0])R(x+d[0]*i-.5,y-w,1,w*2+1,'0');else R(x-w,y+d[1]*i,w*2+1,1,'0')}
    for(let i=0;i<5;i++){const w=5-i;if(d[0])R(x+d[0]*i,y-w+1,1,w*2-1,c);else R(x-w+1,y+d[1]*i,w*2-1,1,c)}return}
  if(zoom){ER(x,y,4,4,'0');ER(x,y,3,3,c);L(x+3,y+3,x+6,y+6,'0');L(x+3,y+4,x+5,y+6,c);return}
  if(S.puz&&mode==='game'&&my<144){CUR.arrow.forEach((r,j)=>{for(let i=0;i<r.length;i++)if(r[i]!=='.')P(x+i,y+j,r[i]==='0'?'0':'7')});return}
  R(x-4,y,3,1,'0');R(x+2,y,3,1,'0');R(x,y-4,1,3,'0');R(x,y+2,1,3,'0');
  R(x-4,y-1,3,1,c);R(x+2,y-1,3,1,c);R(x-1,y-4,1,3,c);R(x-1,y+2,1,3,c);
}

/* ---------- game frame ---------- */
function drawRain(room){if(!room.wins)return;for(const w of room.wins){g.save();g.beginPath();g.rect(w[0],w[1],w[2],w[3]);g.clip();
  for(let i=0;i<w[2]*w[3]/60;i++){const x=w[0]+((i*37+t*.4)%w[2]),y=w[1]+((i*53+t*3.5)%(w[3]+6))-3;R(x,y,1,3,'u')}
  if(flash>6){g.fillStyle='rgba(220,230,255,.55)';g.fillRect(w[0],w[1],w[2],w[3])}g.restore()}}
function drawGame(){
  const room=ROOMS[S.room];
  if(S.puz){const p=PUZ[S.puz];g=bx;bx.fillStyle='#000';bx.fillRect(0,0,320,144);p.draw();
    g=bx;box(286,130,32,13,'0bcd'+'e');scale2x(bx,320,144,hbx);flushHQ();shade([],0,true);
    ctx.setTransform(1,0,0,1,0,0);ctx.drawImage(hb,0,0);
    TX('BACK',302,131.5,'#f0e0b0',18,'center',true);flushLabels();if(p.text)p.text();
  }else{
    if(dirty){curRoom=room;g=bgx;bgx.clearRect(0,0,320,144);seed=room.seed||7;room.wins=[];room.draw();dirty=false;buildLight(room)}
    g=bx;bx.drawImage(bgc,0,0);
    drawRain(room);
    if(room.over)room.over();
    drawPlayer();
    if(room.front)room.front();
    const dyn=room.lights?room.lights():[];
    if(F.lit&&has('lantern'))dyn.push({x:S.px+S.dir*9,y:S.py-15,r:78+Math.sin(t/9)*2,i:.85,warm:.9});
    scale2x(bx,320,144,hbx);flushHQ();shade(dyn,room.storm&&flash>0?flash/12*.5:0);
    if(S.san<45&&Math.random()<(45-S.san)/700)tear=6;
    ctx.setTransform(1,0,0,1,0,0);
    const ox=shake>0?Math.round(Math.random()*6-3):0,oy=shake>0?Math.round(Math.random()*4-2):0;
    ctx.drawImage(hb,ox,oy);
    if(tear>0)for(let k=0;k<3;k++){const y=Math.random()*280|0,h=4+Math.random()*14|0;ctx.drawImage(cv,0,y,640,h,(Math.random()-.5)*26,y,640,h)}
    if(S.san<50){const v=(50-S.san)/50,gr=ctx.createRadialGradient(320,144,120,320,144,420);gr.addColorStop(0,'rgba(90,0,0,0)');gr.addColorStop(1,`rgba(100,0,0,${v*.55+Math.sin(t/18)*.08*v})`);ctx.fillStyle=gr;ctx.fillRect(0,0,640,288)}
    if(shake>0){ctx.fillStyle=`rgba(150,0,0,${shake/50})`;ctx.fillRect(0,0,640,288)}
    if(fade>0){ctx.fillStyle=`rgba(0,0,0,${fade/14})`;ctx.fillRect(0,0,640,288)}
    if(banner>0&&!S.msgs.length){const a=Math.min(1,banner/30);ctx.globalAlpha=a;TX(room.floor.toUpperCase(),8,4,'#8c8c9c',16);TX(room.name,8,11,'#e8dcc0',22);ctx.globalAlpha=1}
  }
  drawPanel();
  if(S.msgs.length&&typeof S.msgs[0]==='string')drawMsg(S.msgs[0]);
}

/* ---------- title / boot / end ---------- */
const tlc=mkc(320,200),tlh=mkc(640,400);let titleBuilt=false;
function drawBoot(){const BOOT=['VGA BIOS v2.11  (C) 1991','Memory Test: 640K OK','','C:\\>CD \\GAMES\\GREYWATR','C:\\GAMES\\GREYWATR>GREYWATR.EXE','','Initializing VGA 320x200x256 ... OK','Sound card found at A220 I5 D1','Loading HOUSE.DAT ... 18 locations','Loading PUZZLES.DAT ... OK'];
  bootT++;let n=Math.floor(bootT*1.8),y=8;for(const l of BOOT){const s=l.slice(0,Math.max(0,n));n-=l.length+3;TX(s,6,y,'#a8a8a8',18,'left',false);y+=10;if(n<0){if(t%30<15)TX('_',6+s.length*4.6,y-10,'#a8a8a8',18,'left',false);break}}
  if(n>40)mode='title'}
function drawTitle(){
  if(!titleBuilt){g=tlc.getContext('2d',{willReadFrequently:true});buildTitle();scale2x(g,320,200,tlh.getContext('2d'));titleBuilt=true}
  ctx.setTransform(1,0,0,1,0,0);ctx.drawImage(tlh,0,0);g=ctx;ctx.setTransform(2,0,0,2,0,0);
  const a=t*.012,dx=Math.cos(a);ctx.fillStyle=`rgba(240,224,150,${.16*Math.abs(dx)})`;ctx.beginPath();ctx.moveTo(281,62);ctx.lineTo(281+dx*330,32);ctx.lineTo(281+dx*330,92);ctx.fill();
  for(let i=0;i<14;i++){const x=(i*41+t*.25)%340-10;R(x,140+(i*7)%56,8,1,'C')}
  for(let i=0;i<50;i++){const x=((i*53-t*1.2)%330+330)%330,y=(i*37+t*4)%200;R(x,y,1,3,'t')}
  if(flash>0){ctx.fillStyle=`rgba(190,200,240,${flash/22})`;ctx.fillRect(0,0,320,200)}
  ctx.setTransform(1,0,0,1,0,0);
  TX('MISKATONIC SOFTWORKS PRESENTS',160,12,'#8c8c9c',18,'center');
  ctx.save();ctx.font='72px '+FONT;ctx.textAlign='center';ctx.textBaseline='top';ctx.fillStyle='#3a0606';ctx.fillText('THE GREYWATER SIGIL',325,57);ctx.fillStyle='#0b1a14';ctx.fillText('THE GREYWATER SIGIL',322,54);ctx.fillStyle='#b8dcb0';ctx.fillText('THE GREYWATER SIGIL',320,52);ctx.restore();
  TX('A tale of cosmic dread \u00b7 Greywater, Massachusetts, 1924',160,64,'#a8a8b8',20,'center');
  const opts=hasSave?['CONTINUE','NEW GAME']:['NEW GAME'];
  opts.forEach((o,i)=>{const y=150+i*14,hv=inBox(mx,my,100,y-2,120,13);TX((hv?'\u25B8 ':'')+o+(hv?' \u25C2':''),160,y,hv?'#f0d060':'#c8a850',24,'center')});
}
function titleClick(){const opts=hasSave?['CONTINUE','NEW GAME']:['NEW GAME'];opts.forEach((o,i)=>{const y=150+i*14;if(inBox(mx,my,60,y-2,200,13)){if(o==='CONTINUE'){if(loadSave()){mode='game';dirty=true;fade=30;banner=150;say('You blink. The house is exactly as you left it. Waiting.')}}else newGame()}})}
function drawEnd(){ctx.setTransform(1,0,0,1,0,0);const win=S.ending==='win';ctx.fillStyle=win?'#04040c':'#120202';ctx.fillRect(0,0,640,400);
  const mins=Math.round(S.ms/60000),solvedN=Object.keys(F).filter(k=>k.startsWith('pz_')&&F[k]===1).length;
  const rating=S.san>=70?'Your mind came through mostly whole.':S.san>=40?'You sleep with the lights on now.':'Some nights you still hear singing.';
  const lines=win?['THE END','','The Sign blazes. The deep things sleep.','Greywater wakes to a calm and ordinary sea.','The house is sold in the spring.','You never go near the water again.','',`Mind remaining: ${S.san}%   \u00b7   Time: ${mins} min   \u00b7   Puzzles: ${solvedN}`,rating]
    :['YOUR MIND IS LOST','','They find you at dawn on the cliff,','laughing at the calm water.','You keep saying a name.','No one can pronounce it.','','(The nightmare can be undone. You will wake at your last step.)'];
  lines.forEach((l,i)=>TX(l,160,28+i*13,i===0?(win?'#b8dcb0':'#c02020'):'#c8c0b0',i===0?44:20,'center'));
  if(t%60<40)TX(win?'CLICK TO RETURN TO THE TITLE':'CLICK TO WAKE',160,178,'#d8b040',20,'center')}
function endClick(){if(S.ending==='mad'&&loadSave()){S.san=Math.max(S.san,40);F.doomed=0;mode='game';dirty=true;fade=30;say('You wake on the floor, gasping. It was a dream. Or it was a warning.')}else{mode='title';if(S.ending==='win'){try{localStorage.removeItem(SAVEKEY)}catch(e){}hasSave=false}}}

/* ---------- loop ---------- */
function update(dt){
  if(flash>0)flash--;if(shake>0)shake--;if(tear>0)tear--;if(fade>0)fade--;if(banner>0)banner--;
  const room=ROOMS[S.room];
  if((mode==='title'||(mode==='game'&&!S.puz&&room&&room.storm))&&Math.random()<.0025&&!flash){flash=12;setTimeout(thunder,300+Math.random()*900)}
  if(mode!=='game')return;S.ms+=dt;
  if(room&&room.tick)room.tick();
  if(!S.walking)return;const dx=S.tx-S.px,dy=S.ty-S.py,d=Math.hypot(dx,dy);
  if(d<1.4){S.px=S.tx;S.py=S.ty;S.walking=false;const p=S.pending;S.pending=null;if(p)p()}
  else{S.px+=dx/d*1.35;S.py+=dy/d*1.1;if(Math.abs(dx)>.6)S.dir=dx>0?1:-1;if(t%14===0)beep(60,.03,'square',.05)}
}
function mainLoop(now){const dt=Math.min(100,now-(lastTick||now));lastTick=now;t++;update(dt);
  ctx.setTransform(1,0,0,1,0,0);ctx.fillStyle='#000';ctx.fillRect(0,0,640,400);
  if(mode==='boot')drawBoot();else if(mode==='title')drawTitle();else if(mode==='end')drawEnd();else drawGame();
  drawCursor();requestAnimationFrame(mainLoop)}

/* ---------- input ---------- */
function toGame(e){const r=cv.getBoundingClientRect();return[(e.clientX-r.left)/r.width*320,(e.clientY-r.top)/r.height*200]}
cv.addEventListener('pointermove',e=>{[mx,my]=toGame(e);if(mdown&&mode==='game'&&S.puz&&!S.msgs.length&&PUZ[S.puz].drag)PUZ[S.puz].drag(mx,my)});
cv.addEventListener('pointerleave',()=>{mx=my=-99});
cv.addEventListener('pointerup',()=>{mdown=false;if(mode==='game'&&S.puz&&PUZ[S.puz].up)PUZ[S.puz].up(mx,my)});
cv.addEventListener('contextmenu',e=>e.preventDefault());
cv.addEventListener('pointerdown',e=>{
  e.preventDefault();initAudio();if(AC&&AC.state==='suspended')AC.resume();
  [mx,my]=toGame(e);const right=e.button===2;mdown=!right;
  if(mode==='boot'){mode='title';return}
  if(mode==='title'){titleClick();return}
  if(mode==='end'){endClick();return}
  if(S.msgs.length){S.msgs.shift();runFns();beep(330,.02,'square',.06);return}
  if(S.dialog){if(my>=148){const o=S.dialog.opts(),i=Math.floor((my-148)/8.4);if(o[i]){beep(520,.04);o[i].f();runFns()}}return}
  if(my<144){
    if(S.puz){const p=PUZ[S.puz];
      if(right||inBox(mx,my,286,130,32,13)){if(S.sel){S.sel=null;return}closePuz();return}
      if(S.sel){const it=S.sel;S.sel=null;if(!p.useItem||p.useItem(it,mx,my)===false)say("That doesn't fit anywhere here.");runFns();return}
      p.click(mx,my);runFns();return}
    const h=hit(mx,my);
    if(right){if(h){S.sel=null;doHotspot(h,'Look')}return}
    if(S.walking&&h&&h.exit&&S.pending&&S._lastExit===h){S.walking=false;S.pending=null;doExit(h);runFns();return}
    S._lastExit=h&&h.exit?h:null;
    if(!h||(S.verb==='Walk'&&!S.sel&&!h.exit&&!h.zoom&&!h.walkTo)){walkTo(mx,my);return}
    doHotspot(h,S.sel?'Use':S.verb);return}
  for(const[v,x,y]of VERBS)if(inBox(mx,my,x,y,40,15)){S.verb=v;S.sel=null;beep(440,.03);return}
  for(let i=0;i<S.inv.length;i++){const[sx,sy]=slot(i);if(inBox(mx,my,sx,sy,26,23)){const id=S.inv[i];
    if(right||(S.verb==='Look'&&!S.puz)){lookItem(id);runFns();return}
    if(S.puz){S.sel=S.sel===id?null:id;beep(600,.03);return}
    if(ITEMS[id].use&&S.verb==='Use'&&!S.sel&&ITEMS[id].useSelf){ITEMS[id].use();runFns();return}
    if(S.verb==='Use'){if(!S.sel){S.sel=id;beep(600,.03);return}if(S.sel===id){S.sel=null;return}combine(S.sel,id);S.sel=null;S.verb='Walk';runFns();return}
    if(S.verb==='Take'){say('You already have it.');return}
    if(S.verb==='Talk'){say("You mutter at it. It doesn't answer.");return}
    lookItem(id);runFns();return}}
});
window.addEventListener('keydown',e=>{if(e.key==='m'||e.key==='M'){muted=!muted;if(master)master.gain.value=muted?0:.16}if(e.key==='Escape'&&mode==='game'){if(S.sel)S.sel=null;else if(S.puz&&!S.msgs.length)closePuz()}});

function newGame(){fresh();mode='game';dirty=true;fade=30;banner=200;try{localStorage.removeItem(SAVEKEY)}catch(e){}intro()}
function boot(){const go1=()=>{if(!boot.s){boot.s=1;requestAnimationFrame(mainLoop)}};if(document.fonts&&document.fonts.load){document.fonts.load('20px VT323').then(go1,go1);setTimeout(go1,1500)}else go1()}
