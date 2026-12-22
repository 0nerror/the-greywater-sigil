'use strict';
/* THE GREYWATER SIGIL - engine. 640x480 screen: 640x400 pre-rendered scene + 80px bar. */
const cv=document.getElementById('c'),X=cv.getContext('2d');
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const SB=mk(640,400),G=SB.getContext('2d',{willReadFrequently:true}),OLD=mk(640,400),OG=OLD.getContext('2d');
const clamp=(v,a,b)=>v<a?a:v>b?b:v,pick=a=>a[Math.random()*a.length|0],mod=(a,n)=>((a%n)+n)%n,TAU=Math.PI*2;
let S,F,mode='load',now=0,dt=0,mx=-99,my=-99,down=false,hov=null,busy=0;
const SAVE='greywater-3',OPT={dither:1,snd:1};
try{Object.assign(OPT,JSON.parse(localStorage.getItem(SAVE+'-opt')||'{}'))}catch(e){}
const saveOpt=()=>{try{localStorage.setItem(SAVE+'-opt',JSON.stringify(OPT))}catch(e){}};
function fresh(){S={view:'study',inv:[],mind:100,ms:0,f:{},docs:[],hint:{},seen:{},pz:{}};F=S.f}
fresh();
function save(){if(mode!=='game')return;try{localStorage.setItem(SAVE,JSON.stringify(S))}catch(e){}}
function hasSave(){try{return !!localStorage.getItem(SAVE)}catch(e){return false}}
function load(){try{const d=JSON.parse(localStorage.getItem(SAVE));if(!d)return false;S=d;F=S.f;return true}catch(e){return false}}

/* ---------- assets ---------- */
const IMG={},V=DATA.views,SPR=DATA.sprites;let toLoad=0,loaded=0;
function loadAll(cb){const q=[];const add=(k,s)=>{if(s)q.push([k,s])};
  for(const k in V){const v=V[k];add(k,v.src);add(k+'@fire',v.fire);add(k+'@storm',v.storm);v.patches.forEach((p,i)=>add(k+'~'+i,p.src))}
  for(const k in SPR)add('s:'+k,SPR[k]);toLoad=q.length;
  q.forEach(([k,s])=>{const im=new Image();const done=()=>{if(++loaded===toLoad)cb()};im.onload=done;im.onerror=()=>{console.error('image',k);done()};im.src=s;IMG[k]=im});
  for(const k in V){const v=V[k];v.m=rle(v.mask);v.patches.forEach(p=>p.m=rle(p.mask))}}
function rle(s){if(!s)return null;const b=atob(s),o=new Uint8Array(64000);let p=0;for(let i=0;i<b.length;i+=2){const n=b.charCodeAt(i),v=b.charCodeAt(i+1);for(let k=0;k<n;k++)o[p++]=v}return o}
const spr=(g,n,x,y,rot=0,s=1,a=1)=>{const im=IMG['s:'+n];if(!im)return;g.save();g.globalAlpha*=a;g.translate(x,y);if(rot)g.rotate(rot);if(s!==1)g.scale(s,s);g.drawImage(im,-im.width/2,-im.height/2);g.restore()};
const shadowSpr=(g,n,x,y,rot=0,s=1,o=4)=>{g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=6;g.shadowOffsetX=o;g.shadowOffsetY=o;spr(g,n,x,y,rot,s);g.restore()};

/* ---------- text (drawn at full 1280 resolution for legibility) ---------- */
const FN={vt:'"GWvt",monospace',fell:'"GWfell",Georgia,serif',it:'"GWfelli",Georgia,serif',sc:'"GWsc",Georgia,serif'};
function T(s,x,y,o={}){X.save();X.font=(o.s||18)*2+'px '+FN[o.f||'vt'];X.textAlign=o.al||'left';X.textBaseline='alphabetic';if(o.a!=null)X.globalAlpha=o.a;
  if(o.rot){X.translate(x*2,y*2);X.rotate(o.rot);x=y=0}
  if(o.sh!==0){X.fillStyle='rgba(0,0,0,.85)';X.fillText(s,x*2+2,y*2+2)}X.fillStyle=o.c||'#efe4c6';X.fillText(s,x*2,y*2);X.restore()}
function wrap(s,w,o={}){X.save();X.font=(o.s||18)*2+'px '+FN[o.f||'vt'];const out=[];for(const p of String(s).split('\n')){let l='';for(const k of p.split(' ')){const t=l?l+' '+k:k;if(X.measureText(t).width>w*2&&l){out.push(l);l=k}else l=t}out.push(l)}X.restore();return out}
const tw=(s,o={})=>{X.save();X.font=(o.s||18)*2+'px '+FN[o.f||'vt'];const w=X.measureText(s).width/2;X.restore();return w};
function box(x,y,w,h,fill='rgba(14,10,12,.9)',edge='#8a6a34'){X.fillStyle=fill;X.fillRect(x*2,y*2,w*2,h*2);X.lineWidth=2;X.strokeStyle=edge;X.strokeRect(x*2+3,y*2+3,w*2-6,h*2-6);X.strokeStyle='rgba(0,0,0,.7)';X.strokeRect(x*2+1,y*2+1,w*2-2,h*2-2)}

/* ---------- buttons: anything drawn with btn() is clickable that frame ---------- */
let BT=[],BTn=[];
function btn(id,x,y,w,h,label,fn,o={}){if(BTQ){BTQ.push({id,label,fn});return false}const hv=over(x,y,w,h);hit(id,x,y,w,h,fn,{label});
  if(!o.bare){const g=X.createLinearGradient(0,y*2,0,(y+h)*2);g.addColorStop(0,hv?'#d8ac54':'#8d6a34');g.addColorStop(1,hv?'#a27a34':'#533c1c');X.fillStyle=g;X.fillRect(x*2,y*2,w*2,h*2);X.strokeStyle='#120b06';X.lineWidth=2;X.strokeRect(x*2+1,y*2+1,w*2-2,h*2-2);X.fillStyle=hv?'rgba(255,240,190,.7)':'rgba(255,230,170,.35)';X.fillRect(x*2+2,y*2+2,w*2-4,2)}
  if(label)T(label,x+w/2,y+h/2+(o.s||17)*.31,{al:'center',c:o.bare?(hv?'#ffdf8a':o.c||'#e8d8b0'):(hv?'#1a0e04':'#f4e4b8'),s:o.s||17,sh:hv&&!o.bare?0:1,f:o.f});return hv}
const hit=(id,x,y,w,h,fn,o)=>BTn.push(Object.assign({id,x:TF.x+x*TF.z,y:TF.y+y*TF.z,w:w*TF.z,h:h*TF.z,fn},o));
/* fingers get some slack: the nearest button within a few units still counts */
function hitBtn(){for(let i=BT.length-1;i>=0;i--){const b=BT[i];if(ux>=b.x&&ux<b.x+b.w&&uy>=b.y&&uy<b.y+b.h)return b}if(!touch)return null;let r=null,d=11;for(const b of BT){const e=Math.hypot(Math.max(b.x-ux,0,ux-b.x-b.w),Math.max(b.y-uy,0,uy-b.y-b.h));if(e<d){d=e;r=b}}return r}

/* ---------- sound: everything synthesised ---------- */
let AC=null,MG,rev,amb={};
const SND={
  init(){if(AC){if(AC.state==='suspended')AC.resume();return}try{AC=new(window.AudioContext||window.webkitAudioContext)()}catch(e){return}
    MG=AC.createGain();MG.gain.value=OPT.snd?.55:0;const cp=AC.createDynamicsCompressor();MG.connect(cp);cp.connect(AC.destination);
    rev=AC.createConvolver();const L=AC.sampleRate*2.6,b=AC.createBuffer(2,L,AC.sampleRate);for(let c=0;c<2;c++){const d=b.getChannelData(c);for(let i=0;i<L;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/L,2.6)}rev.buffer=b;const rg=AC.createGain();rg.gain.value=.35;rev.connect(rg);rg.connect(MG);
    const nb=AC.createBuffer(1,AC.sampleRate*3,AC.sampleRate),nd=nb.getChannelData(0);let br=0;for(let i=0;i<nd.length;i++){const w=Math.random()*2-1;br=(br+.02*w)/1.02;nd[i]=w*.4+br*2.2}SND.nb=nb;
    const loop=(k,type,f,q,v)=>{const s=AC.createBufferSource();s.buffer=nb;s.loop=true;const fl=AC.createBiquadFilter();fl.type=type;fl.frequency.value=f;fl.Q.value=q;const g=AC.createGain();g.gain.value=0;s.connect(fl);fl.connect(g);g.connect(MG);s.start(0,Math.random()*2);amb[k]={g,v}};
    loop('rain','bandpass',1500,.35,.05);loop('wind','bandpass',320,1.4,.16);loop('sea','lowpass',420,.4,.2);loop('fire','bandpass',620,.6,.04);loop('drip','lowpass',140,.4,.25);
    const dg=AC.createGain();dg.gain.value=0;const df=AC.createBiquadFilter();df.type='lowpass';df.frequency.value=210;dg.connect(df);df.connect(MG);df.connect(rev);[41.2,55,55.4,82.6,123.8].forEach((f,i)=>{const o=AC.createOscillator(),g=AC.createGain();o.type=i%2?'triangle':'sawtooth';o.frequency.value=f;g.gain.value=[.3,.25,.25,.16,.05][i];const l=AC.createOscillator(),lg=AC.createGain();l.frequency.value=.03+.021*i;lg.gain.value=g.gain.value*.6;l.connect(lg);lg.connect(g.gain);l.start();o.connect(g);g.connect(dg);o.start()});amb.drone={g:dg,v:.2};SND.scene(S.view)},
  mix(m){if(!AC)return;for(const k in amb)amb[k].g.gain.setTargetAtTime((m[k]||0)*amb[k].v,AC.currentTime,.7)},
  scene(v){const r=ROOM(v);SND.mix(Object.assign({drone:.6,rain:.7},r&&r.amb))},
  tone(f,d=.3,ty='sine',v=.2,t=0,wet=.5,f2){if(!AC)return;const n=AC.currentTime+t,o=AC.createOscillator(),g=AC.createGain();o.type=ty;o.frequency.setValueAtTime(f,n);if(f2)o.frequency.exponentialRampToValueAtTime(f2,n+d);g.gain.setValueAtTime(.0001,n);g.gain.linearRampToValueAtTime(v,n+.006);g.gain.exponentialRampToValueAtTime(.0005,n+d);o.connect(g);g.connect(MG);if(wet){const w=AC.createGain();w.gain.value=wet;g.connect(w);w.connect(rev)}o.start(n);o.stop(n+d+.05)},
  noise(d,f,v,t=0,ty='lowpass',f2,wet=.3){if(!AC)return;const n=AC.currentTime+t,s=AC.createBufferSource(),fl=AC.createBiquadFilter(),g=AC.createGain();s.buffer=SND.nb;s.loop=true;fl.type=ty;fl.frequency.setValueAtTime(f,n);if(f2)fl.frequency.exponentialRampToValueAtTime(f2,n+d);g.gain.setValueAtTime(.0001,n);g.gain.linearRampToValueAtTime(v,n+.008);g.gain.exponentialRampToValueAtTime(.0004,n+d);s.connect(fl);fl.connect(g);g.connect(MG);const w=AC.createGain();w.gain.value=wet;g.connect(w);w.connect(rev);s.start(n,Math.random()*2);s.stop(n+d+.05)},
  click(){SND.noise(.04,3200,.25,0,'bandpass');SND.tone(420,.04,'square',.03,0,0)},
  tick(){SND.noise(.025,4200,.22,0,'bandpass')},
  clunk(){SND.noise(.18,420,.9);SND.tone(82,.22,'sine',.4)},
  stone(){SND.noise(.45,260,1,0,'lowpass',120);SND.noise(.3,1500,.12,0,'bandpass')},
  creak(){for(let i=0;i<9;i++)SND.tone(170+Math.random()*90+i*9,.09,'sawtooth',.018,i*.055+Math.random()*.02,.8)},
  door(){SND.creak();SND.noise(.2,300,.8,.55)},step(){SND.noise(.1,240,.5);SND.noise(.1,220,.4,.27)},
  paper(){SND.noise(.16,3600,.12,0,'highpass')},take(){SND.noise(.06,2600,.2,0,'bandpass');SND.tone(660,.18,'triangle',.08,.02);SND.tone(990,.25,'triangle',.06,.09)},
  bell(f,t=0,v=.16){SND.tone(f,1.6,'sine',v,t,.9);SND.tone(f*2.76,.7,'sine',v*.3,t,.9);SND.tone(f*5.4,.3,'sine',v*.12,t,.9)},
  piano(f){SND.tone(f,1.7,'triangle',.26,0,.5);SND.tone(f*2,.9,'sine',.09,0,.5);SND.tone(f*3,.4,'sine',.03,0,.5);SND.noise(.02,1800,.1,0,'bandpass')},
  solve(){[392,494,587,784].forEach((f,i)=>SND.bell(f,i*.11,.1));SND.clunk()},
  piece(){[220,277,330,440,554].forEach((f,i)=>SND.bell(f,i*.16,.12));SND.tone(110,2.6,'sine',.2,0,1)},
  dread(v=1){[92.5,98,138.6,146.8,207].forEach((f,i)=>SND.tone(f,2.2,'sawtooth',.045*v,i*.02,1));SND.noise(1.6,200,.7*v)},
  sting(){[523,554,587,622,1109].forEach((f,i)=>SND.tone(f,1.1,'sawtooth',.04,i*.012,1));SND.noise(.5,2200,.18,0,'bandpass',500);SND.tone(62,1.6,'sine',.5)},
  thunder(){SND.noise(3.4,520,1.5,0,'lowpass',70,1);SND.noise(.35,1800,.3,0,'lowpass',300)},water(){SND.noise(.7,900,.35,0,'bandpass',420)},match(){SND.noise(.35,3000,.3,0,'bandpass',900)},
  knock(){for(let i=0;i<3;i++){SND.noise(.12,230,1.2,i*.42);SND.tone(74,.16,'sine',.5,i*.42)}},heart(){SND.tone(52,.16,'sine',.5,0,0);SND.tone(46,.2,'sine',.4,.22,0)}};
const SCALE=[262,294,330,349,392,440,494,523];

/* ---------- effects ---------- */
const Q=(p,u,v)=>{const a=p[0],b=p[1],c=p[2],d=p[3];return[(a[0]*(1-u)+b[0]*u)*(1-v)+(d[0]*(1-u)+c[0]*u)*v,(a[1]*(1-u)+b[1]*u)*(1-v)+(d[1]*(1-u)+c[1]*u)*v]};
const hash=n=>{const s=Math.sin(n*127.1+3.7)*43758.5453;return s-Math.floor(s)};
function flameAt(g,x,y,s,seed=0){const t=now*.001,fl=.85+.15*Math.sin(t*13+seed*3)+.1*Math.sin(t*23+seed),sw=Math.sin(t*5+seed*2)*.12*s;
  g.save();g.globalCompositeOperation='lighter';let r=s*4.2*fl,gr=g.createRadialGradient(x,y-s*.5,0,x,y-s*.5,r);gr.addColorStop(0,'rgba(255,170,70,.34)');gr.addColorStop(1,'rgba(255,120,30,0)');g.fillStyle=gr;g.fillRect(x-r,y-s*.5-r,r*2,r*2);g.restore();
  for(const[k,c]of[[1,'#f08a28'],[.72,'#ffc04a'],[.42,'#fff3c4']]){const h=s*1.35*fl*k,w=s*.36*k;g.fillStyle=c;g.beginPath();g.moveTo(x-w,y-h*.18);g.quadraticCurveTo(x-w*1.1,y-h*.55,x+sw*k,y-h);g.quadraticCurveTo(x+w*1.1,y-h*.55,x+w,y-h*.18);g.quadraticCurveTo(x,y+h*.1,x-w,y-h*.18);g.fill()}}
function fireAt(g,p){const t=now*.001,A=p[0],B=p[1],C=p[2],D=p[3],w=Math.hypot(B[0]-A[0],B[1]-A[1]),h=Math.hypot(D[0]-A[0],D[1]-A[1]);g.save();g.globalCompositeOperation='lighter';
  for(let i=0;i<46;i++){const life=(t*(.7+hash(i)*.7)+hash(i*3.3))%1,u=clamp(.5+(hash(i*7.7)-.5)*(1-life*.55)+Math.sin(t*4+i)*.05*life,0,1),env=1-Math.abs(u-.5)*1.1,v=life*env,q=Q(p,u,v),r=w*.12*(1-life*.75)+1,a=(1-life)*.5;
    const gr=g.createRadialGradient(q[0],q[1],0,q[0],q[1],r);gr.addColorStop(0,`rgba(255,${190-life*130|0},${90-life*80|0},${a})`);gr.addColorStop(1,'rgba(200,40,0,0)');g.fillStyle=gr;g.fillRect(q[0]-r,q[1]-r*1.6,r*2,r*3.2)}
  for(let i=0;i<7;i++){const l=(t*.45+hash(i*9))%1,q=Q(p,.2+hash(i*5+Math.floor(t*.45+hash(i*9)))*.6,l*1.05);g.fillStyle=`rgba(255,180,80,${1-l})`;g.fillRect(q[0]|0,q[1]|0,1,1)}g.restore()}
function rainQuad(g,p){g.save();g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.clip();const xs=p.map(q=>q[0]),ys=p.map(q=>q[1]),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),w=x1-x0,h=y1-y0,t=now*.001;g.strokeStyle='rgba(170,195,235,.3)';g.lineWidth=1;g.beginPath();
  for(let i=0;i<w*h/110+8;i++){const sp=.9+hash(i)*.8,y=y0+((hash(i*3)+t*sp)%1)*(h+16)-8,x=x0+((hash(i*7)-t*sp*.12)%1+1)%1*w;g.moveTo(x,y);g.lineTo(x-1.4,y+6+hash(i)*5)}g.stroke();g.restore()}
function rainAll(g){const t=now*.001;g.save();g.lineWidth=1;for(const[n,a,l,s]of[[130,.16,9,1.5],[60,.26,17,2.1]]){g.strokeStyle=`rgba(180,200,235,${a})`;g.beginPath();for(let i=0;i<n;i++){const y=((hash(i*3+n)+t*s*(1+hash(i)*.3))%1)*440-20,x=((hash(i*7+n)*1.2-t*.22*s)%1+1)%1*700-20;g.moveTo(x,y);g.lineTo(x-l*.16,y+l)}g.stroke()}g.restore()}
let flash=0,shake=0,nextStorm=9000,flick=0,tear=0;
function drawFx(g,v){const T0=now*.001;for(const e of v.fx){if(e.tags&&!e.tags.every(t=>t[0]==='+'?on(t.slice(1)):!on(t.slice(1))))continue;const p=e.pts,q=p[0];
    if(e.kind==='flame')flameAt(g,q[0],q[1],clamp(16/q[2]*v.k,2.2,34),q[0]);
    else if(e.kind==='fire')fireAt(g,p);else if(e.kind==='rain')rainQuad(g,p);else if(e.kind==='rainall')rainAll(g);
    else if(e.kind==='glow'){const r=clamp(70/q[2]*v.k,6,90)*(1+.05*Math.sin(T0*9+q[0]));g.save();g.globalCompositeOperation='lighter';const gr=g.createRadialGradient(q[0],q[1],0,q[0],q[1],r);gr.addColorStop(0,'rgba(255,190,90,.3)');gr.addColorStop(1,'rgba(255,140,40,0)');g.fillStyle=gr;g.fillRect(q[0]-r,q[1]-r,r*2,r*2);g.restore()}
    else if(e.kind==='smoke'||e.kind==='smoke2'){const k=(e.kind==='smoke'?20/q[2]:12);for(let i=0;i<7;i++){const l=(T0*.22+i/7)%1;g.fillStyle=`rgba(170,175,190,${.16*(1-l)})`;g.beginPath();g.arc(q[0]+Math.sin(T0+i*2)*k*.25*l+l*k*.6,q[1]-l*k*2.2,k*(.12+l*.34),0,TAU);g.fill()}}
    else if(e.kind==='beam'){const a=T0*.55,c=Math.cos(a);g.save();g.globalCompositeOperation='lighter';const L=520*c,w=10+Math.abs(c)*46;const gr=g.createLinearGradient(q[0],0,q[0]+L,0);gr.addColorStop(0,`rgba(255,235,170,${.42*Math.abs(c)})`);gr.addColorStop(1,'rgba(255,235,170,0)');g.fillStyle=gr;g.beginPath();g.moveTo(q[0],q[1]);g.lineTo(q[0]+L,q[1]-w);g.lineTo(q[0]+L,q[1]+w*.6);g.fill();const r=6+16*Math.max(0,Math.sin(a));const g2=g.createRadialGradient(q[0],q[1],0,q[0],q[1],r);g2.addColorStop(0,'rgba(255,245,200,.9)');g2.addColorStop(1,'rgba(255,240,180,0)');g.fillStyle=g2;g.fillRect(q[0]-r,q[1]-r,r*2,r*2);g.restore()}}}
const on=f=>{if(P&&P.flags){const o=P.flags();if(f in o)return !!o[f]}return f==='ghost'?!!F.ghost||(S.view==='nursery'&&!!F.pz_music):!!F[f]};
function patchesOf(v){return v.patches.map((p,i)=>[p,i]).filter(([p])=>p.flags.every(on)).sort((a,b)=>a[0].flags.length-b[0].flags.length)}
function drawView(g,k){const v=V[k];g.drawImage(IMG[k],0,0,640,400);for(const[p,i]of patchesOf(v))g.drawImage(IMG[k+'~'+i],p.x,p.y);
  if(v.fire){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.10+.10*flick;g.drawImage(IMG[k+'@fire'],0,0,640,400);g.restore()}
  if(flash>0&&v.storm){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=Math.min(1,flash);g.drawImage(IMG[k+'@storm'],0,0,640,400);g.restore()}}
function maskAt(k,x,y){const v=V[k];if(!v||!v.m)return null;const i=(clamp(y>>1,0,199))*320+clamp(x>>1,0,319);let id=v.m[i];for(const[p]of patchesOf(v))if(p.m&&p.m[i]!==v.m[i])id=p.m[i];return id?v.ids[id-1]:null}
/* small things are magnetic: a near miss still counts */
function areas(m){const c=new Int32Array(256);for(let i=0;i<64000;i++)c[m[i]]++;return c}
function pickAt(k,x,y,valid){const v=V[k];if(!v||!v.m)return null;let act=v;for(const[p]of patchesOf(v))act=p.m?p:act;const c=act.ar||(act.ar=areas(act.m)),small=id=>id&&c[v.ids.indexOf(id)+1]<420;const h=maskAt(k,x,y);if(small(h)&&valid(h))return h;
  for(const r of[4,8,13])for(let a=0;a<8;a++){const q=maskAt(k,(x+Math.cos(a*.785)*r)|0,(y+Math.sin(a*.785)*r)|0);if(small(q)&&valid(q))return q}return h}
const BAY=new Float32Array([0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(v=>(v+.5)/16-.5));
function post(g){if(!OPT.dither)return;const im=g.getImageData(0,0,640,400),d=im.data;for(let y=0,i=0;y<400;y++){const b=(y&3)*4;for(let x=0;x<640;x++,i+=4){const o=BAY[b+(x&3)]*10;for(let c=0;c<3;c++){const v=d[i+c]+o;d[i+c]=v<0?0:v>255?255:((v+4)>>3)*8.226}}}g.putImageData(im,0,0)}
