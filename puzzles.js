'use strict';
/* =====================================================================
   PUZZLES — close-up interactive screens (scene area 320x144)
   ===================================================================== */
let PZL=[],PZB=[];
function lab(s,x,y,col='#e8dcc0',size=18,align='center'){PZL.push([s,x,y,col,size,align])}
function flushLabels(){for(const l of PZL)TX(...l);PZL=[]}
function btn(id,x,y,w,h,label,r='0IJKL',col='#2a1a08'){const hv=inBox(mx,my,x,y,w,h);box(x,y,w,h,hv?'0xyzZ':r);PZB.push({id,x,y,w,h});if(label)lab(label,x+w/2,y+h/2-4.5,hv?'#1a0e04':col,18)}
function hitBtn(x,y){for(let i=PZB.length-1;i>=0;i--){const b=PZB[i];if(inBox(x,y,b.x,b.y,b.w,b.h))return b.id}return null}
function pzStart(){PZB=[]}
function arrowBtn(id,x,y,dir){const hv=inBox(mx,my,x,y,16,16);box(x,y,16,16,hv?'0xyzZ':'0IJKL');PZB.push({id,x,y,w:16,h:16});const c=hv?'0':'a';
  for(let i=0;i<5;i++){if(dir==='l')R(x+5+i,y+8-i,1,i*2+1,c);if(dir==='r')R(x+11-i,y+8-i,1,i*2+1,c);if(dir==='u')R(x+8-i,y+5+i,i*2+1,1,c);if(dir==='d')R(x+8-i,y+11-i,i*2+1,1,c)}}
function feltBg(r=['b','a']){dith(0,0,320,144,r[0],r[1],.5)}
const SYM={
  eye:["..zzz..",".z...z.","z..0..z","z.000.z","z..0..z",".z...z.","..zzz.."],
  moon:["..zzz..",".zz....","zz.....","zz.....","zz.....",".zz....","..zzz.."],
  star:["...z...","...z...","zzzzzzz",".zzzzz.","..zzz..",".zz.zz.","z.....z"],
  wave:[".......",".z...z.","z.z.z.z","...z...",".z...z.","z.z.z.z","...z..."],
  fish:[".......","..zzz.z",".z0zzzz","zzzzz.z",".zzzzzz","..zzz.z","......."],
  key:[".zzz...","z...z..","z...z..",".zzzzzz",".....z.",".....zz","......."],
  skull:[".zzzzz.","zzzzzzz","z0zzz0z","zzz0zzz",".zzzzz.",".z.z.z.","......."],
  sun:["...z...","z..z..z",".zzzzz.","zzz0zzz",".zzzzz.","z..z..z","...z..."]};
for(const k in SYM){SPR['sym_'+k]=SYM[k];['v','m','q','7','0','D'].forEach(c=>SPR['sym_'+k+'_'+c]=recolor(SYM[k],{z:c,'0':c==='0'?'z':'0'}))}

/* ---------------- 1. puzzle box (study) ---------------- */
const BOXSYM=['moon','star','wave','eye'],BOXCOL=['v','m','q','z'],BOXHEX=['#8cb4f0','#e05848','#5cc07a','#e8c050'];
const RCOL={eye:'#e8c050',moon:'#9cc4f4',star:'#e85a48',wave:'#4cc488',fish:'#3ab0b0',key:'#c8c8d4',skull:'#ece4cc',sun:'#f09a30'};
PUZ.box={title:"Uncle's puzzle box",enter(){F.bx_view=F.bx_view||0;if(!F.bx_d)F.bx_d=[2,0,3,1];if(F.bx_slide==null)F.bx_slide=F.bx_cover?1:0},
  draw(){pzStart();feltBg(['k','j']);const v=F.bx_view;if(F.bx_cover&&F.bx_slide<1)F.bx_slide=Math.min(1,F.bx_slide+.06);
    if(F.pz_box&&v===3){// open lid
      box(60,30,200,90,MAHO);R(66,36,188,78,'k');dith(66,36,188,78,'k','j',.4);R(66,36,188,2,'0');lab('The box lies open. Its velvet lining is empty now.',160,124,'#c8b890',18);
      for(let i=0;i<4;i++)R(70+i*46,40,1,70,'j');arrowBtn('front',152,4,'d');return}
    if(v===0){// front
      for(let j=0;j<16;j++)R(60+j,28-j+16,200,1,j===15?'e':'d');R(60,28,200,16,'c');for(let j=0;j<16;j++)R(60+16-j,28+j,200,1,j%5?'d':'c');
      box(60,44,200,80,MAHO);for(let i=0;i<3;i++)R(66+i,50+i,188-i*2,1,'y');R(66,116,188,1,'y');R(66,50,1,66,'y');R(253,50,1,66,'y');
      [[60,44],[252,44],[60,116],[252,116]].forEach(([a,b])=>{R(a,b,8,8,'x');R(a+1,b+1,6,6,'z');P(a+3,b+3,'Z')});
      R(96,62,128,40,'0');R(97,63,126,38,'a');
      for(let i=0;i<4;i++){const cx=113+i*31,cy=82;E(cx,cy,11,11,'0');E(cx,cy,10,10,'y');E(cx,cy,9,9,'x');E(cx,cy,8,8,'1');if(cx+10<96+Math.round(F.bx_slide*120))SYMH(BOXSYM[F.bx_d[i]],cx,cy,18,BOXHEX[F.bx_d[i]]);
        if(F.bx_cover)PZB.push({id:'d'+i,x:cx-11,y:cy-11,w:22,h:22})}
      const off=Math.round(F.bx_slide*120);if(off<128){g.save();g.beginPath();g.rect(96,62,128,40);g.clip();box(96+off,62,128,40,'0fgcd');for(let i=0;i<5;i++)R(104+off+i*24,66,1,32,'c');E(160+off,82,8,8,'y');E(160+off,82,6,6,'x');if(off<30)SYMH('eye',160+off,82,13,'#e8c050');g.restore();if(!F.bx_cover)PZB.push({id:'cover',x:96,y:62,w:128,h:40})}
      if(F.bx_ok)lab('Something inside the lid has unlatched.',160,128,'#c8e8a0',18);
      arrowBtn('left',6,64,'l');arrowBtn('right',298,64,'r');arrowBtn('top',152,4,'u');lab('turn',14,82,'#a89870',16);lab('turn',306,82,'#a89870',16);lab('lid',160,0,'#a89870',14);
    }else if(v===1||v===2){// sides
      box(90,30,140,90,MAHO);R(96,36,128,78,'0');bevel(97,37,126,76,MAHO);for(let i=0;i<4;i++)R(100+i*30,40,1,70,'c');
      if(v===1){lab('LEFT SIDE',160,6,'#a89870',16);E(160,74,9,9,'x');E(160,74,7,7,'z');E(160,74,3,3,'0');if(F.bx_pin){R(160,72,60,4,'y');R(160,72,60,1,'Z');E(222,74,5,5,'z');E(222,74,2,2,'0');lab('The pin is out.',160,124,'#c8b890',18)}else PZB.push({id:'pin',x:148,y:62,w:24,h:24});arrowBtn('front',298,64,'r')}
      else{lab('RIGHT SIDE',160,6,'#a89870',16);if(F.bx_drawer){R(120,92,80,16,'0');box(118,96,84,18,'0fgcd');R(126,98,68,6,'7');R(128,100,50,1,'4');R(128,102,40,1,'4');PZB.push({id:'note',x:118,y:92,w:84,h:22})}
        else{R(120,92,80,14,'0');inset(121,93,78,12,MAHO);R(156,98,8,2,'z');PZB.push({id:'drawer',x:118,y:90,w:84,h:18})}arrowBtn('front',6,64,'l')}
    }else if(v===3){// top
      box(60,20,200,104,MAHO);for(let i=0;i<5;i++)R(66,26+i*20,188,1,'c');const cx=160,cy=72;
      for(let k=0;k<5;k++){const a=-Math.PI/2+k*2*Math.PI/5,b=a+Math.PI/5;L(cx+Math.cos(a)*36,cy+Math.sin(a)*36,cx+Math.cos(b)*15,cy+Math.sin(b)*15,F.bx_ok?'Z':'y');L(cx+Math.cos(b)*15,cy+Math.sin(b)*15,cx+Math.cos(a+2*Math.PI/5)*36,cy+Math.sin(a+2*Math.PI/5)*36,F.bx_ok?'Z':'y')}
      E(cx,cy,8,8,F.bx_ok?'z':'x');SYMH('eye',cx,cy,15,'#e8c050');PZB.push({id:'star',x:cx-36,y:cy-36,w:72,h:72});arrowBtn('front',152,128,'d');lab('LID',160,6,'#a89870',16)}
  },
  click(x,y){const b=hitBtn(x,y);if(!b)return;
    if(b==='left'){F.bx_view=1;return beep(200,.05)}if(b==='right'){F.bx_view=2;return beep(200,.05)}if(b==='top'){F.bx_view=3;return beep(200,.05)}if(b==='front'){F.bx_view=0;return beep(200,.05)}
    if(b==='cover'){if(!F.bx_pin){creak();return say('The panel shifts a hair, then stops dead. Something inside is holding it.')}F.bx_cover=1;clunk();return}
    if(b==='pin'){F.bx_pin=1;clunk();return say('You pull a long brass pin out of the side of the box. Something inside shifts.')}
    if(b==='drawer'){F.bx_drawer=1;beep(300,.05);return}
    if(b==='note')return say('A slip of paper in your uncle\'s hand: "The dials keep the order of the light that falls through Josiah\'s door."');
    if(b[0]==='d'){const i=+b[1];F.bx_d[i]=(F.bx_d[i]+1)%4;beep(500+i*60,.04);const ok=F.bx_d.join()==='0,1,2,3';if(ok&&!F.bx_ok){F.bx_ok=1;clunk();say('As the fourth dial clicks into place, you hear something unlatch inside the lid.')}else if(!ok)F.bx_ok=0;return}
    if(b==='star'){if(!F.bx_ok){return say('The inlaid star is set flush in the lid. It does not move.')}
      F.bx_view=3;solved('pz_box',['You press the star. It sinks, turns, and the lid springs open.','Inside, on worn velvet: a box of matches, and a wedge of grey soapstone carved with part of a star.'],()=>{give('matches');addFrag('Crown Point')})}}};

/* ---------------- 2. clock (foyer) ---------------- */
PUZ.clock={title:'Grandfather clock',enter(){if(F.ck_h==null){F.ck_h=11;F.ck_m=57}},
  draw(){pzStart();feltBg(['c','b']);const cx=160,cy=70;box(90,0,140,144,MAHO);E(cx,cy,56,56,'0');E(cx,cy,54,54,'y');E(cx,cy,51,51,'x');E(cx,cy,49,49,'6');E(cx,cy,47,47,'7');
    for(let k=0;k<60;k++){const a=k/60*6.283,r=k%5?44:42;R(cx+Math.sin(a)*45-.5,cy-Math.cos(a)*45-.5,k%5?1:2,k%5?1:2,'3')}
    E(cx,cy+24,10,6,'t');E(cx+3,cy+23,4,4,'6');noise(cx-10,cy+20,20,8,'7',.08);
    const ha=((F.ck_h%12)+F.ck_m/60)/12*6.283,ma=F.ck_m/60*6.283;
    for(let w=-1;w<=1;w++){L(cx+w,cy,cx+Math.sin(ha)*26+w,cy-Math.cos(ha)*26,'0')}L(cx,cy,cx+Math.sin(ma)*40,cy-Math.cos(ma)*40,'0');L(cx+1,cy,cx+Math.sin(ma)*40+1,cy-Math.cos(ma)*40,'0');
    E(cx,cy,3,3,'y');P(cx,cy,'Z');
    if(F.pz_clock){R(110,128,100,16,'0');lab('The pendulum case stands open.',160,128,'#c8e8a0',16)}
    lab('drag the hands · near the rim: minutes · near the centre: hours',160,130,'#c8b890',15);},
  text(){const cx=160,cy=70,N=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'];N.forEach((n,k)=>{const a=k/12*6.283;TX(n,cx+Math.sin(a)*37,cy-Math.cos(a)*37-4,'#2a2030',16,'center',false)})},
  set(x,y){if(F.pz_clock)return;const dx=x-160,dy=y-70,d=Math.hypot(dx,dy);if(d>58)return;let a=Math.atan2(dx,-dy);if(a<0)a+=6.283;
    if(d>28){const m=Math.round(a/6.283*60)%60;if(m!==F.ck_m){F.ck_m=m;if(m%5===0)beep(1200,.01,'square',.05)}}else{const h=Math.round(a/6.283*12)%12;if(h!==F.ck_h%12){F.ck_h=h;beep(800,.02)}}},
  click(x,y){this.set(x,y)},drag(x,y){this.set(x,y)},
  up(){if(F.pz_clock)return;if(F.ck_h%12===3&&F.ck_m===33){chime(392,2);chime(523,2,.2,.3);solved('pz_clock',['The clock strikes once, deep and wrong, like a bell under water.','The pendulum case swings open. Hanging inside: a small silver key with a chess knight for a bow.'],()=>{give('gamekey')})}}};

/* ---------------- 3. candle-tree lights out (dining) ---------------- */
PUZ.candles={title:'The candle-tree',enter(){if(!F.cgrid){const gr=Array(25).fill(1);[0,6,12,18,24,4,20,2].forEach(i=>this.tog(gr,i));F.cgrid=gr}},
  tog(gr,i){const x=i%5,y=i/5|0;[[0,0],[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{const X=x+a,Y=y+b;if(X>=0&&X<5&&Y>=0&&Y<5)gr[Y*5+X]^=1})},
  draw(){pzStart();feltBg(['t','s']);box(70,6,180,132,'0xyzZ');R(76,12,168,120,'1');dith(76,12,168,120,'1','2',.3);
    for(let y=0;y<5;y++)for(let x=0;x<5;x++){const cx=96+x*32,cy=24+y*22,on=F.cgrid[y*5+x],hv=inBox(mx,my,cx-12,cy-4,24,22);
      R(cx-8,cy+14,16,3,'y');R(cx-7,cy+14,14,1,'z');R(cx-3,cy+2,6,12,'7');R(cx-3,cy+2,2,12,'6');R(cx+2,cy+2,1,12,'5');if(hv)R(cx-12,cy+17,24,1,'Z');
      if(on){const f=(t>>2)+x*3+y;E(cx,cy-2,3,5,'l');E(cx,cy-1,2,4,'m');E(cx,cy,1,3,'z');P(cx,cy-3+(f%2),'Z');if(f%3===0)P(cx+1,cy-4,'m')}else{P(cx,cy,'0');if((t+x*7)%40<20)P(cx+((t>>3)%2),cy-3-((t>>2)%4),'3')}
      PZB.push({id:'c'+(y*5+x),x:cx-12,y:cy-4,w:24,h:22})}
    btn('reset',258,110,52,16,'RESET');lab(F.cgrid.filter(Boolean).length+' / 25 lit',284,92,'#c8b890',16);},
  click(x,y){if(F.pz_candles)return;const b=hitBtn(x,y);if(!b)return;if(b==='reset'){F.cgrid=null;this.enter();return beep(200,.1)}
    const i=+b.slice(1);this.tog(F.cgrid,i);beep(F.cgrid[i]?660:330,.06,'triangle');
    if(F.cgrid.every(Boolean)){F.cgrid=Array(25).fill(1);solved('pz_candles',['All twenty-five candles burn at once. The flames lean, all together, toward the sideboard.','With a click, a hidden drawer slides out of the sideboard. Inside: an iron key tagged "E.M. bedroom".'],()=>{give('bedkey');dirty=true})}}};

/* ---------------- 4. water jugs (kitchen) ---------------- */
PUZ.jugs={title:'Pump, jugs and bucket',enter(){if(F.j3==null){F.j3=0;F.j5=0}},
  jug(x,y,cap,amt,label){const h=cap*9;R(x,y+46-h,26,h,'0');R(x+1,y+47-h,24,h-2,'5');R(x+2,y+47-h,2,h-2,'6');R(x+22,y+47-h,2,h-2,'4');const wh=amt*9;if(wh>0){R(x+3,y+45-wh,20,wh,'u');R(x+3,y+45-wh,20,1,'w');dith(x+3,y+46-wh,20,wh-1,'u','t',.3)}
    for(let i=1;i<cap;i++)R(x+20,y+45-i*9,3,1,'2');R(x+25,y+50-h,5,10,'4');lab(label,x+13,y+48,'#2a2030',18)},
  draw(){pzStart();R(0,0,320,144,'7');tile(0,0,320,70,SUBWAY,{l:'6',d:'5'});R(0,70,320,74,'S');R(0,70,320,3,'W');R(0,73,320,1,'0');
    R(30,20,10,52,'1');R(31,20,3,52,'3');R(24,16,22,6,'1');L(36,16,60,0,'2');L(37,16,61,0,'3');R(38,30,16,4,'2');lab('PUMP',35,74,'#e8dcc0',16);
    R(16,74,40,10,'5');R(17,75,38,6,'3');lab('SINK',36,86,'#e8dcc0',16);
    this.jug(78,20,3,F.j3,'III');this.jug(138,2,5,F.j5,'V');
    L(250,0,250,20,'K');R(236,20,28,30,'0');R(237,21,26,28,'3');R(238,22,24,26,'2');R(238,34,24,1,'z');lab('IV',250,26,'#d8b040',16);
    btn('f3',70,82,42,12,'FILL');btn('e3',70,96,42,12,'EMPTY');btn('p3',70,110,42,12,'→ V');btn('b3',70,124,42,12,'→ BUCKET');
    btn('f5',130,82,42,12,'FILL');btn('e5',130,96,42,12,'EMPTY');btn('p5',130,110,42,12,'→ III');btn('b5',130,124,42,12,'→ BUCKET');
    lab('One pour must reach',250,54,'#2a1a08',15);lab('the line exactly, or',250,61,'#2a1a08',15);lab('the bucket tips.',250,68,'#2a1a08',15);},
  click(x,y){if(F.pz_jugs)return say('The dumbwaiter has already risen.');const b=hitBtn(x,y);if(!b)return;const pour=()=>{noiseBurst(.3,900,.4)};
    if(b==='f3'){F.j3=3;pour()}else if(b==='f5'){F.j5=5;pour()}else if(b==='e3'){F.j3=0;pour()}else if(b==='e5'){F.j5=0;pour()}
    else if(b==='p3'){const m=Math.min(F.j3,5-F.j5);F.j3-=m;F.j5+=m;pour()}else if(b==='p5'){const m=Math.min(F.j5,3-F.j3);F.j5-=m;F.j3+=m;pour()}
    else if(b==='b3'||b==='b5'){const a=b==='b3'?F.j3:F.j5;if(!a)return say('That jug is empty.');if(b==='b3')F.j3=0;else F.j5=0;pour();
      if(a===4){creak();solved('pz_jugs',['The water reaches the line exactly. The rope groans, the counterweight sinks, and the dumbwaiter rises from below with a rattle.','On its shelf sits a small brass gear.'],()=>{dirty=true})}
      else{clunk();say(a>4?'Too much. The bucket plunges, then tips and empties itself with a crash.':`${a} pint${a>1?'s':''}. Not enough. The bucket swings, tips, and spills onto the floor.`)}}}};

/* ---------------- 5. letter lock (den cabinet) ---------------- */
PUZ.lock={title:'Brass letter lock',enter(){if(!F.lk)F.lk=[0,0,0,0]},
  draw(){pzStart();feltBg(['k','j']);box(40,4,240,40,'0xyzZ');R(44,8,232,32,'L');dith(44,8,232,32,'L','K',.15);
    box(80,52,160,64,'0xyzz');for(let i=0;i<4;i++){const x=96+i*34;R(x,60,26,48,'0');R(x+1,61,24,46,'6');R(x+1,61,24,10,'5');R(x+1,97,24,10,'5');R(x+1,80,24,8,'7');arrowBtn('u'+i,x+5,46,'u');arrowBtn('d'+i,x+5,110,'d')}
    if(F.pz_lock)lab('The lock hangs open.',160,128,'#c8e8a0',16)},
  text(){TX('I climb without legs and fall without falling.',160,9,'#2a1a08',17,'center',false);TX('The moon is my master; twice a day I come and go.',160,18,'#2a1a08',17,'center',false);TX('Sailors wait on me. What am I?',160,27,'#2a1a08',17,'center',false);
    for(let i=0;i<4;i++){const x=96+i*34,L_=k=>String.fromCharCode(65+((F.lk[i]+k+26)%26));TX(L_(-1),x+13,64,'#6a6070',16,'center',false);TX(L_(0),x+13,76,'#1a1018',26,'center',false);TX(L_(1),x+13,96,'#6a6070',16,'center',false)}},
  click(x,y){if(F.pz_lock)return;const b=hitBtn(x,y);if(!b)return;const i=+b[1];F.lk[i]=(F.lk[i]+(b[0]==='u'?-1:1)+26)%26;beep(900,.02);
    if(F.lk.map(v=>String.fromCharCode(65+v)).join('')==='TIDE')solved('pz_lock',['T-I-D-E. The shackle drops open. The cabinet doors swing wide.','Behind the bottles of brandy: a large brass-and-iron gear, and half a bottle of good Scotch.'],()=>{give('gearL');give('whisky',1)})}};

/* ---------------- 6. piano (den) ---------------- */
const NOTES=[262,294,330,349,392,440,494,523],NN=['C','D','E','F','G','A','B','C'],MELODY=[2,4,5,4,2,1,0,1];
PUZ.piano={title:'Upright piano',enter(){F.pn=F.pn||[];this.hl=-1;this.ht=0},
  draw(){pzStart();R(0,0,320,144,'0');box(10,4,300,60,LACQ);R(110,10,100,40,'6');R(112,12,96,36,'7');for(let i=0;i<5;i++)R(116,16+i*6,88,1,'4');
    if(F.pz_music){for(let i=0;i<8;i++){const nx=124+i*10,ny=40-MELODY[i]*3;E(nx,ny,2,1,'0');R(nx+2,ny-8,1,8,'0')}lab("Ruth's song (you hum it)",160,52,'#c8b890',15)}else lab('The music stand is empty.',160,26,'#6a6070',16);
    R(10,64,300,8,'1');R(10,64,300,1,'4');if(this.ht>0)this.ht--;
    for(let i=0;i<8;i++){const x=22+i*35,down=this.hl===i&&this.ht>0;R(x,72,34,66,'0');R(x+1,72+(down?2:0),32,64,down?'6':'7');R(x+1,134,32,2,'5');PZB.push({id:'k'+i,x,y:72,w:34,h:66});lab(NN[i],x+17,120,'#6a6070',18)}
    for(let i=0;i<7;i++){if(i===2||i===6)continue;const x=22+i*35+24;R(x,72,20,38,'0');R(x+2,72,16,34,'2');R(x+3,72,3,30,'3')}},
  click(x,y){const b=hitBtn(x,y);if(!b)return;const i=+b[1];pianoNote(NOTES[i]);this.hl=i;this.ht=10;if(F.pz_piano)return;F.pn.push(i);if(F.pn.length>8)F.pn.shift();
    if(F.pn.join()===MELODY.join()){solved('pz_piano',['As the last note fades, the carved panel above the piano slides aside with a sigh of old air.','A hidden niche. Inside, something grey and star-shaped.'],()=>{dirty=true;closePuz()})}}};

/* ---------------- 7. eight queens (game room) ---------------- */
PUZ.queens={title:'Eight queens',enter(){if(!F.qn)F.qn=[]},
  attacked(a,b){return a[0]===b[0]||a[1]===b[1]||Math.abs(a[0]-b[0])===Math.abs(a[1]-b[1])},
  draw(){pzStart();feltBg(['b','a']);box(86,0,148,144,MAHO);const ox=96,oy=8;
    for(let y=0;y<8;y++)for(let x=0;x<8;x++){const dark=(x+y)%2;R(ox+x*16,oy+y*16,16,16,dark?'c':'L');if(dark)dith(ox+x*16,oy+y*16,16,16,'c','b',.15);else dith(ox+x*16,oy+y*16,16,16,'L','K',.1);PZB.push({id:x+','+y,x:ox+x*16,y:oy+y*16,w:16,h:16})}
    const qs=F.qn;qs.forEach(q=>{const bad=qs.some(o=>o!==q&&this.attacked(o,q));const x=ox+q[0]*16,y=oy+q[1]*16;if(bad)dith(x,y,16,16,'l','k',.5);
      R(x+4,y+12,8,2,'0');R(x+5,y+11,6,1,bad?'m':'7');R(x+6,y+5,4,6,bad?'m':'7');R(x+5,y+3,6,2,bad?'m':'6');P(x+5,y+2,'z');P(x+8,y+1,'z');P(x+10,y+2,'z');R(x+6,y+5,1,6,'5')});
    lab(`Queens: ${qs.length} / 8`,280,40,'#c8b890',18);lab('No queen may',280,60,'#a89870',15);lab('threaten another.',280,68,'#a89870',15);btn('clear',254,100,52,16,'CLEAR')},
  click(x,y){if(F.pz_queens)return;const b=hitBtn(x,y);if(!b)return;if(b==='clear'){F.qn=[];return beep(200,.1)}const[qx,qy]=b.split(',').map(Number);
    const i=F.qn.findIndex(q=>q[0]===qx&&q[1]===qy);if(i>=0){F.qn.splice(i,1);beep(300,.04);return}if(F.qn.length>=8)return say('There are only eight queens.');F.qn.push([qx,qy]);beep(600,.04);
    if(F.qn.length===8&&!F.qn.some(a=>F.qn.some(b2=>a!==b2&&this.attacked(a,b2))))solved('pz_queens',['As the eighth queen settles into place, the board sinks a quarter-inch. A drawer slides out of the table\'s edge.','Inside, on green baize: a grey soapstone wedge.'],()=>addFrag('Left Arm'))}};

/* ---------------- 8. concentric rings (guest jewelry box) ---------------- */
const RSYM=['eye','moon','star','wave','fish','key','skull','sun'];
PUZ.rings={title:'Jewelry box',enter(){if(!F.rg)F.rg=[3,6,5];this.an=this.an||F.rg.slice()},
  draw(){pzStart();feltBg(['F','E']);const cx=160,cy=70;box(70,0,180,144,'0fgcd');R(76,6,168,132,'c');dith(76,6,168,132,'c','b',.2);
    const radii=[60,43,26],ramps=['0xyzZ','02345','0xyzZ'];for(let r=0;r<3;r++){this.an[r]+=(F.rg[r]-this.an[r])*.25;const R0=radii[r];E(cx,cy,R0+1,R0+1,'0');E(cx,cy,R0,R0,ramps[r][2]);E(cx,cy,R0-1,R0-1,ramps[r][3]);E(cx,cy,R0-15,R0-15,'0')}
    E(cx,cy,10,10,'k');E(cx,cy,8,8,'l');
    for(let r=0;r<3;r++){const R0=radii[r]-8;for(let s=0;s<8;s++){const a=(s-this.an[r])/8*6.283;const x=cx+Math.sin(a)*R0-3,y=cy-Math.cos(a)*R0-3;SYMH(RSYM[s],x+3,y+3,18,RCOL[RSYM[s]])}}
    R(cx-1,0,3,8,'Z');R(cx-3,6,7,2,'Z');
    lab('outer',36,18,'#c8b890',15);lab('middle',36,30,'#c8b890',15);lab('inner',36,42,'#c8b890',15);
    lab('Turn a ring by clicking it.',284,40,'#a89870',14);lab('The rings are linked.',284,50,'#a89870',14);lab('Bring all three eyes',284,64,'#a89870',14);lab('to the top mark.',284,72,'#a89870',14)},
  click(x,y){if(F.pz_rings)return;const d=Math.hypot(x-160,y-70);let r=-1;if(d<=61&&d>45)r=0;else if(d<=44&&d>28)r=1;else if(d<=27&&d>10)r=2;if(r<0)return;
    const add=(i)=>{F.rg[i]=F.rg[i]+1};if(r===0){add(0);add(1)}else if(r===1)add(1);else{add(2);add(0)}creak();
    if(F.rg.every(v=>v%8===0))solved('pz_rings',['Three eyes align at the top mark. The rings lock with a soft chime, and the lid lifts.','Nestled among tarnished rings and a lock of dark hair: a grey soapstone wedge.'],()=>addFrag('Right Arm'))}};

/* ---------------- 9. pipes (bath 2) ---------------- */
const PT={I:5,L:3,T:7},rotM=(m,r)=>{for(let i=0;i<r;i++)m=((m<<1)|(m>>3))&15;return m};
PUZ.pipes={title:'Valve panel',can:()=>F.tileOff?true:'One green tile sits slightly proud of the wall. You need something to pry it off.',
  enter(){if(!F.pp){seed=909;const sol={'0,0':['I',1],'1,0':['L',2],'1,1':['I',0],'1,2':['L',0],'2,2':['I',1],'3,2':['L',2],'3,3':['L',0],'4,3':['I',1]};const g2=[];
    for(let y=0;y<4;y++)for(let x=0;x<5;x++){const s=sol[x+','+y];const type=s?s[0]:['I','L','T','L'][ri(0,3)];let r=ri(0,3);if(s&&r===s[1])r=(r+1)%4;g2.push([type,r])}F.pp=g2}},
  flow(){const seen=new Set(),q=[];const m=(x,y)=>rotM(PT[F.pp[y*5+x][0]],F.pp[y*5+x][1]);if(m(0,0)&8){q.push([0,0]);seen.add('0,0')}
    while(q.length){const[x,y]=q.shift();const mm=m(x,y);[[1,0,-1,2,8],[2,1,0,4,1],[4,0,1,8,2],[8,-1,0,1,4]].forEach(([bit,dx,dy,_,opp])=>{});
      const dirs=[[1,0,-1,4],[2,1,0,8],[4,0,1,1],[8,-1,0,2]];for(const[bit,dx,dy,opp]of dirs){if(!(mm&bit))continue;const X=x+dx,Y=y+dy;if(X<0||X>4||Y<0||Y>3)continue;if(!(m(X,Y)&opp))continue;const k=X+','+Y;if(!seen.has(k)){seen.add(k);q.push([X,Y])}}}
    return{seen,done:seen.has('4,3')&&(m(4,3)&2)}},
  draw(){pzStart();R(0,0,320,144,'p');tile(0,0,320,144,["qqqqqqqo","qpppppqo","qpppppqo","qpppppqo","qpppppqo","qqqqqqqo","oooooooo","oooooooo"],{q:'q',p:'p',o:'o'});
    box(90,10,140,116,IRON);R(96,16,128,104,'0');const f=this.flow();
    for(let y=0;y<4;y++)for(let x=0;x<5;x++){const X=100+x*24,Y=20+y*24,[ty,r]=F.pp[y*5+x],m=rotM(PT[ty],r),wet=f.seen.has(x+','+y);R(X,Y,24,24,'1');R(X,Y,24,1,'2');R(X,Y,1,24,'2');
      const pc=wet?['0','B','C','D']:['0','c','d','e'];const seg=(a,b,w,h)=>{R(a,b,w,h,pc[0]);R(a+1,b+1,w-2,h-2,pc[1]);if(w>h)R(a+1,b+1,w-2,1,pc[3]);else R(a+1,b+1,1,h-2,pc[3])};
      if(m&1)seg(X+9,Y,6,15);if(m&4)seg(X+9,Y+9,6,15);if(m&8)seg(X,Y+9,15,6);if(m&2)seg(X+9,Y+9,15,6);E(X+12,Y+12,4,4,pc[0]);E(X+12,Y+12,3,3,pc[2]);P(X+11,Y+11,pc[3]);PZB.push({id:x+','+y,x:X,y:Y,w:24,h:24})}
    R(76,24,24,8,'0');R(77,25,22,6,'B');lab('TUB',84,36,'#e8dcc0',16);R(220,92,24,8,'0');R(221,93,22,6,f.done?'B':'c');lab('DRAIN',236,104,'#e8dcc0',16);lab('Click a pipe joint to turn it.',160,128,'#e8dcc0',16)},
  click(x,y){if(F.pz_pipes)return;const b=hitBtn(x,y);if(!b)return;const[px,py]=b.split(',').map(Number);F.pp[py*5+px][1]=(F.pp[py*5+px][1]+1)%4;clunk();
    if(this.flow().done){noiseBurst(2,300,.8);solved('pz_pipes',['Water hammers through the pipes. From the tub comes a long, sucking gurgle as the black water drains away.','Something gold glints in the scum at the bottom of the tub.'],()=>{dirty=true;closePuz()})}}};

/* ---------------- 10. safe (master bedroom) ---------------- */
PUZ.safe={title:'Wall safe',enter(){if(!F.sf)F.sf=[0,0,0,0]},
  draw(){pzStart();feltBg(['t','s']);box(60,4,200,136,IRON);R(66,10,188,124,'2');dith(66,10,188,124,'2','1',.2);for(let k=0;k<4;k++){R(70+k*60%120,14,2,2,'4')}
    box(86,32,148,52,'0xyzz');for(let i=0;i<4;i++){const x=98+i*32;R(x,40,24,36,'0');R(x+1,41,22,34,'6');R(x+1,41,22,8,'5');R(x+1,67,22,8,'5');R(x+1,54,22,8,'7');arrowBtn('u'+i,x+4,22,'u');arrowBtn('d'+i,x+4,86,'d')}
    E(160,118,12,12,'0');E(160,118,10,10,'y');E(160,118,7,7,'z');R(146,116,28,4,'x');R(146,116,28,1,'Z');PZB.push({id:'handle',x:146,y:106,w:28,h:24});lab('HANDLE',160,132,'#c8b890',14);
    lab('MARSH & SON',160,6,'#8c8c9c',16)},
  text(){for(let i=0;i<4;i++){const x=98+i*32;TX(String((F.sf[i]+9)%10),x+12,42,'#6a6070',14,'center',false);TX(String(F.sf[i]),x+12,51,'#1a1018',24,'center',false);TX(String((F.sf[i]+1)%10),x+12,67,'#6a6070',14,'center',false)}},
  click(x,y){if(F.pz_safe)return;const b=hitBtn(x,y);if(!b)return;if(b==='handle'){if(F.sf.join('')==='2908'){clunk();solved('pz_safe',['The handle turns. The safe door swings open.','Inside: an ornate brass key engraved with a crescent moon, and a sealed letter addressed "To whoever comes after me".'],()=>{give('attickey');give('letter',1);dirty=true;later(()=>closePuz())})}else{clunk();say('The handle won\'t turn.')}return}
    const i=+b[1];F.sf[i]=(F.sf[i]+(b[0]==='u'?9:1))%10;beep(1000,.015)}};

/* ---------------- 11. music box (nursery) ---------------- */
PUZ.music={title:"Ruth's music box",enter(){this.play=-1;this.pt=0},
  useItem(i){if(i==='crank'){F.crankIn=1;take('crank');dirty=true;clunk();say('The crank fits the socket perfectly.');return}return false},
  draw(){pzStart();feltBg(['F','E']);box(30,10,260,124,'0fgcd');R(38,18,244,108,'k');dith(38,18,244,108,'k','j',.3);
    box(70,30,150,40,'0xyzZ');for(let i=0;i<14;i++)R(76+i*10,34,2,32,'x');
    const off=this.play>=0?(this.pt/2|0)%10:0;for(let i=0;i<30;i++){const px=76+((i*37+off*3)%140),py=36+((i*11)%28);P(px,py,'Z')}
    for(let i=0;i<8;i++){const x=80+i*16,act=this.play>=0&&MELODY[this.play]===i&&this.pt%22<12;R(x,74,10,30,'0');R(x+1,74,8,28,act?'Z':'6');R(x+1,74,2,28,act?'Z':'7');lab(NN[i],x+5,106,act?'#fff2b2':'#c8b890',16)}
    if(F.crankIn){R(222,44,30,6,'2');R(250,30,6,30,'3');R(250,26,10,6,'c');PZB.push({id:'crank',x:220,y:22,w:44,h:42});lab('turn',254,64,'#c8b890',15)}else{R(224,44,8,8,'0');lab('socket',228,56,'#c8b890',15)}
    if(this.play>=0){this.pt++;if(this.pt%22===0){this.play++;if(this.play>=MELODY.length){this.play=-1;this.done()}else chime(NOTES[MELODY[this.play]]*2,1.2,.22)}}},
  done(){if(!F.pz_music){F.knowMelody=1;solved('pz_music',['The last note hangs in the air. The temperature drops. Your breath fogs.','Someone is standing behind you. Someone small.'],()=>{hurt(6,'ruthappear');closePuz();dirty=true})}},
  click(x,y){const b=hitBtn(x,y);if(b==='crank'&&this.play<0){creak();this.play=0;this.pt=0;chime(NOTES[MELODY[0]]*2,1.2,.22)}else if(!F.crankIn&&inBox(x,y,210,30,60,40))say('There is a square socket here. You need a crank to wind it.')}};

/* ---------------- 12. sliding picture (nursery toy chest) ---------------- */
const SLIDEIMG=mkc(96,96);
function buildSlideImg(){const og=g;g=SLIDEIMG.getContext('2d');vgrad(0,0,96,60,'s','u');noise(0,0,96,40,'7',.02);E(70,16,8,8,'6');E(68,14,6,6,'7');seaBand(56,40);R(0,56,96,40,'B');for(let y=58;y<96;y+=3)for(let x=(y*5)%9;x<96;x+=11)R(x,y,5,1,'C');
  R(22,46,40,8,'a');R(24,44,36,3,'c');R(40,14,2,32,'a');for(let j=0;j<20;j++)R(42,16+j,Math.max(1,18-j),1,j%3?'7':'6');for(let j=0;j<14;j++)R(26+j/2,24+j,Math.max(1,j),1,'6');
  for(let k=0;k<3;k++)for(let s=0;s<20;s++){const x=60+k*10+Math.sin(s*.4+k)*5,y=94-s*2.4;R(x,y,Math.max(1,5-s*.2),3,s%3?'o':'p')}E(14,74,5,3,'z');R(13,73,2,4,'0');g=og}
PUZ.slide={title:'Toy chest lid',enter(){if(!F.sl){buildSlideImg();const a=[0,1,2,3,4,5,6,7,8];seed=4242;let e=8;for(let i=0;i<80;i++){const ex=e%3,ey=e/3|0,n=[];if(ex>0)n.push(e-1);if(ex<2)n.push(e+1);if(ey>0)n.push(e-3);if(ey<2)n.push(e+3);const j=n[ri(0,n.length-1)];a[e]=a[j];a[j]=8;e=j}F.sl=a}else buildSlideImg()},
  draw(){pzStart();feltBg(['k','j']);box(100,14,120,120,'0klmm');R(108,22,104,104,'0');
    for(let i=0;i<9;i++){const v=F.sl[i];const x=110+(i%3)*34,y=24+(i/3|0)*34;if(v===8&&!F.pz_slide){R(x,y,32,32,'1');continue}const sx=(v%3)*32,sy=(v/3|0)*32;g.drawImage(SLIDEIMG,sx,sy,32,32,x,y,32,32);R(x,y,32,1,'7');R(x,y,1,32,'7');R(x+31,y,1,32,'0');R(x,y+31,32,1,'0');PZB.push({id:'t'+i,x,y,w:32,h:32})}
    lab('Slide the tiles to',272,50,'#c8b890',15);lab('restore the picture.',272,58,'#c8b890',15);g.drawImage(SLIDEIMG,0,0,96,96,250,76,44,44);R(249,75,46,1,'y');lab('(painted on the latch)',272,124,'#a89870',13)},
  click(x,y){if(F.pz_slide)return;const b=hitBtn(x,y);if(!b)return;const i=+b.slice(1),e=F.sl.indexOf(8);const ok=(Math.abs(i-e)===3)||(Math.abs(i-e)===1&&(i/3|0)===(e/3|0));if(!ok)return;F.sl[e]=F.sl[i];F.sl[i]=8;beep(250,.03);
    if(F.sl.every((v,k)=>v===k))solved('pz_slide',['The last tile clicks home. The latch on the toy chest springs open.','Under a moth-eaten blanket and a wooden boat: a grey soapstone wedge.'],()=>addFrag('Left Foot'))}};

/* ---------------- 13. telescope (observatory) ---------------- */
const STARF={W:900,H:420,stars:[],cons:{}};
(function(){seed=777;for(let i=0;i<520;i++)STARF.stars.push([ri(0,899),ri(0,419),rnd()<.15?2:1]);
  const serp=[];for(let i=0;i<10;i++)serp.push([120+i*40,90+Math.sin(i*.9)*28+i*9]);STARF.cons.serpent=serp;
  STARF.cons.lamp=[[640,250],[630,264],[650,264],[624,280],[656,280],[632,296],[648,296]];STARF.cons.trident=[[90,320],[110,300],[110,340],[130,320],[150,320]];
  STARF.cons.crab=[[760,90],[780,80],[800,92],[790,110],[770,110],[780,96]]})();
PUZ.scope={title:'Telescope',enter(){if(F.sc_x==null){F.sc_x=60;F.sc_y=40}},
  draw(){pzStart();R(0,0,320,144,'0');const cx=160,cy=68,rr=58;const vx=F.sc_x,vy=F.sc_y;
    g.save();g.beginPath();g.arc(cx,cy,rr,0,6.283);g.clip();R(cx-rr,cy-rr,rr*2,rr*2,'s');
    for(const s of STARF.stars){const x=s[0]-vx,y=s[1]-vy;if(x>-2&&x<120&&y>-2&&y<120){const X=cx-rr+x,Y=cy-rr+y;P(X,Y,s[2]>1?'7':'5');if(s[2]>1){P(X+1,Y,'4');P(X,Y+1,'4')}}}
    for(const k in STARF.cons){const pts=STARF.cons[k];for(let i=0;i<pts.length;i++){const x=pts[i][0]-vx+cx-rr,y=pts[i][1]-vy+cy-rr;E(x,y,1,1,'7');P(x,y,'Z');if(k==='lamp'&&F.pz_scope)ER(x,y,3,3,'z')}}
    if(F.pz_scope){const lp=STARF.cons.lamp;const dx=lp[0][0]-vx+cx-rr,dy=lp[0][1]-vy+cy-rr;if(t%200<6)E(dx+4,dy+30,2,1,'s')}
    g.restore();ER(cx,cy,rr,rr,'y');ER(cx,cy,rr+1,rr+1,'x');ER(cx,cy,rr+2,rr+2,'0');R(cx-6,cy,4,1,'l');R(cx+3,cy,4,1,'l');R(cx,cy-6,1,4,'l');R(cx,cy+3,1,4,'l');
    arrowBtn('u',cx-8,0,'u');arrowBtn('d',cx-8,128,'d');arrowBtn('l',cx-rr-22,cy-8,'l');arrowBtn('r',cx+rr+6,cy-8,'r');
    lab('drag or use the arrows',40,120,'#8c8c9c',14);lab(`RA ${Math.floor((F.sc_x+60)/40)}h ${((F.sc_x+60)%40)*1.5|0}m`,276,40,'#c8b890',16);lab(`DEC +${70-((F.sc_y+60)/6|0)}°`,276,52,'#c8b890',16);
    if(F.pz_scope)lab('THE DROWNED LAMP',276,80,'#d8b040',16)},
  pan(dx,dy){F.sc_x=clamp(F.sc_x+dx,-60,STARF.W-60);F.sc_y=clamp(F.sc_y+dy,-60,STARF.H-60);this.check()},
  check(){if(F.pz_scope)return;const lp=STARF.cons.lamp;let ax=0,ay=0;lp.forEach(p=>{ax+=p[0];ay+=p[1]});ax/=lp.length;ay/=lp.length;const vx=F.sc_x+58,vy=F.sc_y+58;
    if(Math.hypot(ax-vx,ay-vy)<16)solved('pz_scope',['There. Below the Serpent\'s tail: a cluster of stars in the shape of a hanging ship\'s lamp. The Drowned Lamp.','As you watch, one of its stars goes dark for a moment, as if something vast passed in front of it. Then it blinks back.','(Count its stars. That is the key to the cipher.)'],()=>hurt(5,'lampblink'))},
  click(x,y){const b=hitBtn(x,y);if(b==='u')this.pan(0,-20);else if(b==='d')this.pan(0,20);else if(b==='l')this.pan(-20,0);else if(b==='r')this.pan(20,0);else{this.dx=x;this.dy=y}if(b)beep(150,.03)},
  drag(x,y){if(this.dx==null)return;this.pan(this.dx-x,this.dy-y);this.dx=x;this.dy=y},up(){this.dx=null}};

/* ---------------- 14. cipher wheel (observatory) ---------------- */
const PLAIN='HOLD THE WHOLE SIGN AND SPEAK THE WORDS IN THEIR ORDER. FIRST VORR, THEN NGA, THEN ULTHA, AND LAST ZEB. THEN THE SLEEPER SHALL SLEEP.';
const CIPH=PLAIN.replace(/[A-Z]/g,c=>String.fromCharCode(65+(c.charCodeAt(0)-65+7)%26));
PUZ.cipher={title:'Cipher wheel',enter(){if(F.cw==null)F.cw=0;this.an=F.cw},
  useItem(i){if(i==='liber'){F.liberOn=1;beep(300,.05);say('You open the Liber beside the wheel, to the page your uncle marked.');return}return false},
  draw(){pzStart();feltBg(['b','a']);const cx=78,cy=72;this.an+=(F.cw-this.an)*.3;E(cx,cy,66,66,'0');E(cx,cy,64,64,'y');E(cx,cy,62,62,'z');E(cx,cy,50,50,'0');E(cx,cy,48,48,'5');E(cx,cy,46,46,'6');E(cx,cy,34,34,'0');E(cx,cy,32,32,'x');E(cx,cy,10,10,'y');P(cx,cy,'Z');
    R(cx-1,cy-66,3,6,'l');arrowBtn('l',2,128,'l');arrowBtn('r',138,128,'r');lab('turn inner ring',78,132,'#c8b890',14);
    box(162,6,154,132,'0IJKL');R(166,10,146,124,'L');dith(166,10,146,124,'L','K',.12)},
  text(){const cx=78,cy=72;for(let i=0;i<26;i++){const a=i/26*6.283;TX(String.fromCharCode(65+i),cx+Math.sin(a)*56,cy-Math.cos(a)*56-4.5,'#2a1a08',16,'center',false);
      const b=(i+this.an)/26*6.283;TX(String.fromCharCode(65+i),cx+Math.sin(b)*40,cy-Math.cos(b)*40-4.5,'#1a1a28',16,'center',false)}
    TX('KEY',cx,cy-28,'#d8b040',14,'center',false);
    if(!F.liberOn){wrapText('Place the text to be read beside the wheel. (Use the Liber here.)',270,18).forEach((l,i)=>TX(l,170,14+i*9,'#3a2a14',18,'left',false));return}
    TX('LIBER IGNOTVM',170,12,'#5a1a1a',16,'left',false);wrapText(CIPH,262,15).forEach((l,i)=>TX(l,170,20+i*7.5,'#3a3a5a',15,'left',false));
    TX('READS AS:',170,74,'#5a1a1a',16,'left',false);const k=((F.cw%26)+26)%26;const dec=CIPH.replace(/[A-Z]/g,c=>String.fromCharCode(65+(c.charCodeAt(0)-65-k+26)%26));
    wrapText(dec,262,15).forEach((l,i)=>TX(l,170,82+i*7.5,F.pz_cipher||k===7?'#1a3a1a':'#2a1a08',15,'left',false))},
  click(x,y){const b=hitBtn(x,y);let d=0;if(b==='l')d=-1;else if(b==='r')d=1;else if(Math.hypot(x-78,y-72)<50)d=x<78?-1:1;if(!d)return;F.cw+=d;beep(700,.02);
    const k=((F.cw%26)+26)%26;if(k===7&&F.liberOn&&!F.pz_cipher)solved('pz_cipher',['The letters fall into place. English. The Words of binding, and their order.','You read them once, and they burn themselves into your memory: VORR. NGA. ULTHA. ZEB.'],()=>hurt(6,'words'))}};

/* ---------------- 15. gear train (cellar) ---------------- */
const GR={S:8,M:12,L:16},GSP={S:'g_s',M:'g_m',L:'g_l'},GID={S:'gearS',M:'gearM',L:'gearL'};
const GPOS=(()=>{const p=[[64,84]],d=[26,24,20,26],ang=[-28,22,-24,26];for(let i=0;i<4;i++){const a=ang[i]*Math.PI/180,[x,y]=p[i];p.push([x+Math.cos(a)*d[i]*2,y+Math.sin(a)*d[i]*2])}return p})();
PUZ.gears={title:'Gear mechanism',enter(){if(!F.gp)F.gp=[null,null,null];this.sel=null;this.spin=0},
  useItem(i){if(GID.S===i||GID.M===i||GID.L===i){this.sel=Object.keys(GID).find(k=>GID[k]===i);say('Now click an empty peg.');return}return false},
  gearAt(cx,cy,sz,sp,dir){const r=sz*2,s=r*2+5;const c=mkc(1,1);g.save();g.translate(cx,cy);g.rotate(sp*dir/(sz)*2);g.scale(2,2);S_(GSP[Object.keys(GR).find(k=>GR[k]===sz)]||'g_d',-(sz*2+5)/2,-(sz*2+5)/2);g.restore()},
  draw(){pzStart();stoneWall(0,144);box(20,10,280,104,IRON);R(26,16,268,92,'1');dith(26,16,268,92,'1','2',.25);if(F.pz_gears)this.spin+=.1;
    const sp=this.spin;const draw=(cx,cy,spr,r,dir)=>{g.save();g.translate(cx,cy);g.rotate(sp*dir*10/r);g.scale(2,2);const n=SPR[spr][0].length;g.drawImage(_SC[spr]||(_SC[spr]=mkSprite(SPR[spr],false)),-n/2,-n/2);g.restore()};
    const[p0,p1,p2,p3,p4]=GPOS;draw(p0[0],p0[1],'g_d',10,1);R(p0[0]-3,p0[1]-3,6,6,'z');L(p0[0],p0[1],p0[0]-18,p0[1]+18,'4');R(p0[0]-22,p0[1]+16,6,6,'c');PZB.push({id:'crank',x:p0[0]-26,y:p0[1]-10,w:30,h:36});
    draw(p4[0],p4[1],'g_door',14,(F.gp.filter(Boolean).length%2)?1:-1);
    for(let i=0;i<3;i++){const[x,y]=GPOS[i+1];const gk=F.gp[i];E(x,y,3,3,'0');E(x,y,2,2,'4');if(gk){draw(x,y,GSP[gk],GR[gk],i%2?1:-1)}PZB.push({id:'p'+i,x:x-14,y:y-14,w:28,h:28})}
    lab('crank',p0[0]-18,p0[1]+28,'#c8b890',14);lab('door',p4[0],p4[1]+34,'#c8b890',14);
    R(20,118,280,24,'1');let tx=30;['S','M','L'].forEach(k=>{if(has(GID[k])){const hv=this.sel===k;box(tx,120,40,20,hv?'0xyzZ':'0234'+'5');S_('i_gear'+k,tx+12,122);PZB.push({id:'s'+k,x:tx,y:120,w:40,h:20});tx+=46}});
    lab(tx===30?'Your gears are on the pegs.':'Choose a gear, then a peg.',230,124,'#c8b890',15)},
  click(x,y){if(F.pz_gears)return;const b=hitBtn(x,y);if(!b)return;
    if(b[0]==='s'){this.sel=b[1];beep(500,.03);return}
    if(b[0]==='p'){const i=+b[1];if(F.gp[i]){give(GID[F.gp[i]],1);F.gp[i]=null;clunk();return}if(!this.sel)return say('Choose a gear from the tray first.');if(!has(GID[this.sel]))return;take(GID[this.sel]);F.gp[i]=this.sel;this.sel=null;clunk();return}
    if(b==='crank'){if(F.gp.join()==='L,S,M'){creak();noiseBurst(2,200,.9);solved('pz_gears',['The teeth bite. Every gear turns together, and with a scream of rust the iron door grinds open.','Beyond it: a rough passage, sloping down toward the sound of the sea.'],()=>{dirty=true})}
      else{clunk();say(F.gp.every(Boolean)?'The crank turns a little, then jams. The gears don\'t mesh properly. Some are too big for their gaps, others too small.':'The crank spins freely. The train is incomplete.')}}}};

/* ---------------- 16. the ritual (cave) ---------------- */
const WORDS=['ULTHA','ZEB','YOG','VORR','THUL','NGA'];
PUZ.ritual={title:'The ritual stone',can:()=>(F.frags||0)>=5?true:`A star-shaped recess in five parts. You have ${F.frags||0} of the five pieces.`,
  enter(){if(!F.rr)F.rr=[2,4,1,3,2];if(!F.ch)F.ch=[]},
  draw(){pzStart();dith(0,0,320,144,'A','1',.5);E(160,62,62,40,'2');E(160,62,60,38,'3');noise(100,24,120,76,'4',.1);const cx=160,cy=62,ok=F.rr.every(v=>v===0);
    for(let k=0;k<5;k++){const a=-Math.PI/2+k*2*Math.PI/5,a1=a-Math.PI/5,a2=a+Math.PI/5,ri_=16,ro=48;const tip=[cx+Math.cos(a)*ro,cy+Math.sin(a)*ro*.8],b1=[cx+Math.cos(a1)*ri_,cy+Math.sin(a1)*ri_*.8],b2=[cx+Math.cos(a2)*ri_,cy+Math.sin(a2)*ri_*.8];
      const mcx=(tip[0]+b1[0]+b2[0])/3,mcy=(tip[1]+b1[1]+b2[1])/3,rot=F.rr[k]*2*Math.PI/5;const rp=p=>{const dx=p[0]-mcx,dy=p[1]-mcy;return[mcx+dx*Math.cos(rot)-dy*Math.sin(rot),mcy+dx*Math.sin(rot)+dy*Math.cos(rot)]};
      const [T1,B1,B2]=[tip,b1,b2].map(rp);g.fillStyle=C(F.rr[k]===0?(ok?'D':'5'):'4');g.beginPath();g.moveTo(...T1);g.lineTo(...B1);g.lineTo(...B2);g.closePath();g.fill();L(...T1,...B1,'0');L(...B1,...B2,'0');L(...B2,...T1,'0');
      if(F.rr[k]===0)L(...T1,mcx,mcy,ok?'r':'6');PZB.push({id:'r'+k,x:mcx-12,y:mcy-12,w:24,h:24})}
    E(cx,cy,14,11,'0');E(cx,cy,13,10,ok?'q':'4');SYMH('eye',cx,cy,20,ok?'#5cc07a':'#a0a0b0');
    if(ok){lab('Speak the Words:',160,104,'#c8e8d0',16);WORDS.forEach((w,i)=>btn('w'+i,14+i*50,114,46,14,w,'0BCDD','#081c22'));lab(F.ch.map(i=>WORDS[i]).join('  ·  ')||'...',160,132,'#d8f0e0',16)}
    else lab('Turn each piece until every point faces outward.',160,120,'#a8c8c0',16)},
  click(x,y){const b=hitBtn(x,y);if(!b)return;if(b[0]==='r'){if(F.rr.every(v=>v===0))return;const k=+b[1];F.rr[k]=(F.rr[k]+1)%5;clunk();if(F.rr.every(v=>v===0)){success();say('The five pieces lock together into a single star. The Elder Sign blazes with a cold green light.','Now: the Words.')}return}
    if(b[0]==='w'){const i=+b[1];F.ch.push(i);chime(110+i*30,1.5,.25);if(F.ch.length===4){const ans=['VORR','NGA','ULTHA','ZEB'];if(F.ch.map(j=>WORDS[j]).join()===ans.join()){F.pz_sign=1;save();later(()=>win())}else{F.ch=[];say('The words come out wrong. The pool surges. A voice from everywhere speaks back one syllable of your name.');hurt(12)}}}}};

/* ---------------- fanlight close-up (foyer clue) ---------------- */
PUZ.fanlight={title:'The fanlight',enter(){F.sawFan=1},
  draw(){pzStart();feltBg(['o','n']);const cx=160,cy=120;box(40,6,240,124,MAHO);
    for(let y=14;y<=cy;y++){const w=Math.round(Math.sqrt(Math.max(0,1-((y-cy)/106)**2))*112);for(let x=cx-w;x<=cx+w;x++){const a=Math.atan2(cy-y,x-cx),seg=Math.min(3,Math.floor((Math.PI-a)/(Math.PI/4)));R(x,y,1,1,['t','k','o','x'][seg])}}
    for(let k=0;k<4;k++){const a0=Math.PI-k*Math.PI/4,a1=a0-Math.PI/4;for(let rr=20;rr<104;rr+=8)for(let a=a1+.05;a<a0-.05;a+=.06)P(cx+Math.cos(a)*rr,cy-Math.sin(a)*rr,['u','l','p','y'][k])}
    for(let k=0;k<=4;k++){const a=Math.PI*k/4;for(let w=-1;w<=1;w++)L(cx+w,cy,cx+Math.cos(a)*112+w,cy-Math.sin(a)*106,'0')}for(let a=0;a<=Math.PI;a+=.004){P(cx+Math.cos(a)*112,cy-Math.sin(a)*106,'0');P(cx+Math.cos(a)*111,cy-Math.sin(a)*105,'0')}E(cx,cy,14,14,'0');E(cx,cy,12,12,'y');
    for(let k=0;k<4;k++){const a=Math.PI-(k+.5)*Math.PI/4;SYMH(BOXSYM[k],cx+Math.cos(a)*66,cy-Math.sin(a)*62,40,BOXHEX[k])}
    lab('left to right',160,132,'#c8b890',16)},
  click(){}};
