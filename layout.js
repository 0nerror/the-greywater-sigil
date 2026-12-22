'use strict';
/* ---------- screen layouts ----------
   desk: 640x480, scene above a bar (computers, tablets held sideways)
   side: scene at full height, controls down the right (phones held sideways)
   tall: big scene you can swipe across, controls underneath (phones held upright)
   All drawing uses "units"; TF moves and scales units onto the canvas. */
let L={m:'desk',W:640,H:480,sc:[0,0,640,400]},RES=1,TF={x:0,y:0,z:1},CAM={x:0,y:0,z:1},touch=false,ux=-99,uy=-99,inS=false,panX=0,panV='',swipe=null,BTQ=null;
const setTF=(x=0,y=0,z=1)=>{TF={x,y,z};X.setTransform(RES*z,0,0,RES*z,RES*x*2,RES*y*2)};
/* fit a 640x400 design, or just its columns a..b, onto the whole screen */
const fitTF=(a=0,b=640,top=0,bot=400)=>{if(L.m!=='tall')return setTF();const z=Math.min((L.W-8)/(b-a),(L.H-12)/(bot-top),1.45);setTF(L.W/2-(a+b)/2*z,L.H/2-(top+bot)/2*z,z)};
const over=(x,y,w,h)=>{const a=(ux-TF.x)/TF.z,b=(uy-TF.y)/TF.z;return a>=x&&a<x+w&&b>=y&&b<y+h};
const fillAll=c=>{const t=TF;setTF();X.fillStyle=c;X.fillRect(0,0,L.W*2,L.H*2);setTF(t.x,t.y,t.z)};
function layout(){const box=document.querySelector('.crt'),coarse=matchMedia('(pointer:coarse)').matches,vw=innerWidth,vh=innerHeight,phone=Math.min(vw,vh)<520||(coarse&&vw/vh<.85)||vw/vh<.85;
  box.classList.toggle('phone',phone);const cs=getComputedStyle(box),aw=Math.max(200,box.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)),full=document.fullscreenElement===box,ah=Math.max(200,(phone||full?box.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom):aw*.75)),ar=aw/ah;
  if(phone&&ar<.95){const W=400,H=Math.max(520,Math.round(W/ar)),ui=H<600?250:306,h=clamp(H-ui,240,500);L={m:'tall',W,H,sc:[0,0,W,h]}}
  else if(phone&&ar>1.68){const W=clamp(Math.round(400*ar),776,900);L={m:'side',W,H:400,sc:[0,0,640,400]}}
  else L={m:'desk',W:640,H:480,sc:[0,0,640,400]};
  const s=Math.min(aw/L.W,ah/L.H),dpr=Math.min(3,devicePixelRatio||1);RES=clamp(s*dpr/2,1,1.6);const cw=Math.round(L.W*2*RES),ch=Math.round(L.H*2*RES);if(cv.width!==cw||cv.height!==ch){cv.width=cw;cv.height=ch}
  cv.style.width=Math.floor(L.W*s)+'px';cv.style.height=Math.floor(L.H*s)+'px';panV='';if(phone)scrollTo(0,0)}
function camera(){const[sx,sy,sw,sh]=L.sc;if(L.m!=='tall'){CAM={x:sx,y:sy,z:1};return}
  if(typeof PZid!=='undefined'&&PZid){const[a,b]=(P.crop||[0,640]),z=Math.min(sw/(b-a),sh/400);CAM={z,x:sx+sw/2-(a+b)/2*z,y:sy+(sh-400*z)/2};return}
  const z=Math.max(sh/400,sw/640),vis=sw/z;if(panV!==S.view){panV=S.view;panX=320-vis/2}panX=clamp(panX,0,640-vis);CAM={z,x:sx-panX*z,y:sy}}
const canPan=()=>L.m==='tall'&&!PZid&&L.sc[2]/CAM.z<636;
function point(){const[sx,sy,sw,sh]=L.sc;inS=ux>=sx&&ux<sx+sw&&uy>=sy&&uy<sy+sh;mx=(ux-CAM.x)/CAM.z;my=(uy-CAM.y)/CAM.z}
const away=()=>{ux=uy=mx=my=-99;inS=false};
/* columns of each puzzle picture that matter, so upright phones can zoom in on them */
const CROPS={box:[92,548],clock:[160,480],lock:[54,586],candles:[104,536],jugs:[28,606],queens:[126,632],rings:[122,518],pipes:[14,628],safe:[112,528],music:[96,560],piano:[24,616],slide:[66,574],doll:[0,604],orrery:[20,620],scope:[110,640],cipher:[18,622],gears:[52,588],ritual:[8,632]};
for(const k in CROPS)PZL[k].crop=CROPS[k];
for(const e of['resize','orientationchange','fullscreenchange'])addEventListener(e,()=>{layout();setTimeout(layout,250)});
if(window.visualViewport)visualViewport.addEventListener('resize',layout);

/* fingers are blunt: a touch goes to the nearest small thing within reach, unless it is squarely on one already */
function touchPick(k,x,y,valid){const v=V[k];if(!v||!v.m)return null;const h=maskAt(k,x,y),reach=17/CAM.z,near_={};let act=v;for(const[p]of patchesOf(v))act=p.m?p:act;const c=act.ar||(act.ar=areas(act.m)),area=id=>c[v.ids.indexOf(id)+1]||0,ok=h&&valid(h);if(ok&&(PZid||area(h)<900))return h;
  for(let b=-reach;b<=reach;b+=2)for(let a=-reach;a<=reach;a+=2){const d=Math.hypot(a,b);if(d>reach||x+a<0||x+a>639||y+b<0||y+b>399)continue;const q=maskAt(k,x+a|0,y+b|0);if(q&&q!==h&&!(near_[q]<=d))near_[q]=d}
  let r=ok?h:null,best=ok?reach*.6:reach+1;for(const q in near_)if(near_[q]<best&&valid(q)&&(!ok||area(q)<900)){best=near_[q];r=q}return r||h}
/* candles overlap: a flame belongs to its own candle, then whichever wax is touched, then the nearest wick */
PZL.candles.snap=(x,y)=>{const w=slot('cn_tray','cup').map(([p],i)=>[p[0],p[1],i]);for(const[a,b,i]of w)if(S.pz.candles[i]&&Math.hypot(a-x,b-10-y)<9)return'c'+i;const h=maskAt('cn_tray',x|0,y|0);if(h&&h[0]==='c')return h;const n=w.sort((p,q)=>Math.hypot(p[0]-x,p[1]-y)-Math.hypot(q[0]-x,q[1]-y))[0];return Math.hypot(n[0]-x,n[1]-y)<36?'c'+n[2]:null};
/* the cipher page is too fine to read on an upright phone, so it is repeated large under the wheel */
PZL.cipher.sheet=()=>F.liber_on&&PZL.cipher.PT.map(q=>PZL.cipher.sh(q,7-S.pz.cipher.k));
