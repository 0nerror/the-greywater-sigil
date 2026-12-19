'use strict';
/* =====================================================================
   ART — hand-authored sprites and a furniture kit built from ramps.
   Every ramp is 5 palette chars: outline, shadow, base, light, highlight.
   ===================================================================== */
const WOOD='abcde',DWOOD='0abcd',MAHO='0fgcd',STONE='12345',IRON='01234',GOLD='0xyzZ',BRASS='xyzZZ',RED='0jklm',GRN='0nopq',BLU='0stuv',
  TEAL='0ABCD',PURP='0EFGH',PORC='34567',KHAKI='IJKLL',OLIVE='0RSWW',PLUM='0ETUH',LACQ='00123';

/* ---------------- characters ---------------- */
const PL_TOP=[
"......0000......",
".....011210.....",
".....023320.....",
"....0kkkkkk0....",
"..002222222200..",
"...0001111000...",
"....0fhhhhh0....",
"....0ghhhhhi0...",
"....0gh0hhhi0...",
"....0ghhhhhh0...",
"....0fghhhg0....",
".....0fgg00.....",
"....0llkkll0....",
"...0JKKlkKKKJ0..",
"..0JKKKKlLKKKJ0.",
"..0JKK0KlLKKKJ0.",
"..0JK00KKLKKJJ0.",
"..0JK0JKKLKKJJ0.",
"..0JK0JKKLKKJ0..",
"..0JK0IIIIIIJ0..",
"..0gh0JKKLKKJ0..",
"..0hi0JKKLKKJ0..",
"...00JKKKLKKJ0..",
"....0JKKKLKKKJ0.",
"....0JKKKLKKKJ0.",
"....0IJJJJJJJI0.",
"....00000000000."];
const PL_LEGS=[
[".....0230.0230..",".....0230.0230..",".....0230.0230..",".....0230.0230..",".....0230.0230..",".....0230.0230..",".....0230.0230..","....01110.01110.","....00000.00000."],
[".....0230.0230..","....0230...0230.","....0230...0230.","...0230.....0230","...0230.....0230","...0230.....0230","..0230......0230","..01110.....0111","..00000.....0000"],
[".....0230.0230..",".....0230.0230..",".....0230.0230..",".....0230.0230..","......02302300..","......0230230...",".....0230.0230..",".....01110.0110.",".....00000.0000."],
[".....0230.0230..","....0230..0230..","....0230...0230.","....0230....0230","...0230.....0230","...0230.....0230","..0230.......023","..01110......011","..00000......000"]];
for(let i=0;i<4;i++)SPR['pl'+i]=PL_TOP.concat(PL_LEGS[i]);
SPR.lan_on=["..00..",".0..0.","022220","0zZZz0","0zZZz0","022220",".0000."];
SPR.lan_off=["..00..",".0..0.","022220","0BCCB0","0BCCB0","022220",".0000."];

SPR.silas=[
"................",
"......0000......",
"....00NNNN00....",
"...0NOOOOONN0...",
"..0NNNNNNNNNNN0.",
"...00ihhhh000...",
"....0ihhhhg0....",
"...0hh0hhhg0....",
"..0ihhhhhhg0....",
".d00666666g0....",
".c0c66666650....",
"...056666650....",
"....0566650.....",
"...0NNN55NNN0...",
"..0NOONNNNONN0..",
"..0NOONNNNNNM0..",
"..0NO0NNNNN0M0..",
"..0NO0NNNNN0M0..",
"..0NO0NNNNN0M0..",
"..0hi0NNNNN0M0..",
"...00NNNNNNNM0..",
"....0NNNNNNNM0..",
"....0NNNNNNNNM0.",
"....0MMMMMMMMM0.",
".....0220.0220..",
".....0220.0220..",
".....0220.0220..",
".....0220.0220..",
".....0220.0220..",
"....01110.01110.",
"....00000.00000."];
SPR.uncle=[
"................",
".....00000......",
"....0566650.....",
"...056666650....",
"...055666550....",
"...045555540....",
"....0444440.....",
"....0B3333B0....",
"...0BBCBBBBB0...",
"..0BBBCBBBBBB0..",
"..0BB0CBBBB0BB0.",
"..0BB0BBCBB0BB0.",
"..0BB0BBCBB0BB0.",
"..0BB0BBCBB0BB0.",
"..0BB0BBBCB0BB0.",
"..0qq0BBBCB0qq0.",
"..0q.q0BBBB0q.q.",
"..q..0BBBBB0..q.",
"..q..0BBBBB0..q.",
".....0BBBBB0....",
".....0BBBBBB0...",
".....0BBBBBBB0..",
"....0BBBBBBBBB0.",
"....0BBBBBBBBB0.",
"....0AAAAAAAAA0.",
"....00000000000.",
"....0A0....0A0..",
"....00......00.."];
SPR.ruth=[
"....00000.....",
"...0QQQQQ0....",
"..0QQPPPQQ0...",
"..0QP0PP0Q0...",
"..0QPPPPPQ0...",
"..0QQP00PQQ0..",
"..0QQPPPPQQ0..",
".0QQ0PPPP0QQ0.",
".0Q0PPPPPP0Q0.",
"..0PPPPPPPP0..",
".0PPPPPPPPPP0.",
".0PQPPPPPPQP0.",
"0PPQPPPPPPQPP0",
"0PPQPPPPPPQPP0",
"0PPPQPPPPQPPP0",
".0PPQPPPPQPP0.",
".0PPPPPPPPPP0.",
"..0QPPPPPPQ0..",
"...0QPPPPQ0...",
"....0QQQQ0....",
".....0QQ0.....",
"......00......"];

/* ---------------- inventory icons (16x16) ---------------- */
SPR.i_journal=["................","...0000000000...","..0kllllllll70..","..0klmmmmmml70..","..0klllllllk70..","..0kllzzzllk70..","..0kllzZzllk70..","..0kllzzzllk70..","..0klllllllk70..","..0klllllllk70..","..0kxxxxxxxk70..","..0klllllllk70..","..0klllllllk60..","..0kkkkkkkkk60..","...0000000000..."];
SPR.i_liber=["................","...0000000000...","..0noooooooo60..","..0nopppppoo60..","..0noooqooon60..","..0nooqoqoon60..","..0noooqooon60..","..0nooqqooon60..","..0nooooooon60..","..0noxooooxn60..","..0nooooooon60..","..0noxooooxn50..","..0nnnnnnnnn50..","...0000000000..."];
SPR.i_poker=["................","...........00...","..........0450..","..........040...",".........0340...","........0340....",".......0340.....","......0340......",".....0340.......","....0340........","...0ab0.........","..0bcb0.........","..0ba0..........","...00..........."];
SPR.i_matches=["................","....0.0.0.0.....","....l.l.l.l.....","....e.e.e.e.....","..000000000000..","..0kkkkkkkkkk0..","..0llllllllll0..","..0l77777777l0..","..0l7kk7k7k7l0..","..0l77777777l0..","..0llllllllll0..","..0kkkkkkkkkk0..","..000000000000.."];
SPR.i_frags=[".......0.......","......050......","......050......",".....05650.....","000005565500000","056665qrq566650",".0455qrrrq5540.","..04555q55540..","...045555540...","..04555055540..","..0450...0540..",".0450.....0540.",".040.......040.",".00.........00."];
const KEY=["................","................","..0000..........",".033330.........","0320023000000000","0300003333333330","0300003222222220","0320023000202020",".033330...02..20","..0000....00..00"];
SPR.i_gamekey=recolor(KEY,{'1':'4','2':'5','3':'6'});
SPR.i_bedkey=recolor(KEY,{'1':'2','2':'3','3':'4'});
SPR.i_attickey=recolor(KEY,{'1':'x','2':'y','3':'z'});
SPR.i_cellarkey=recolor(KEY,{'1':'B','2':'C','3':'D'});
const LANI=["................","......0000......",".....0....0.....","......0000......",".....033330.....","....03222230....","....02zZZz20....","....02zZZz20....","....02zzzz20....","....02zzzz20....","....03222230....","...0333333330...","...0222222220...","....00000000...."];
SPR.i_lantern_on=LANI;SPR.i_lantern_off=recolor(LANI,{z:'B',Z:'C'});
SPR.i_crank=["................","..000...........",".0dee0..........",".0cdd0..........","..0c0...........","..040...........","..040...........","..0400000000....","..0444444444000.","..0333333333430.","...000000000340.","............040.","............040.","...........03330","...........00000"];
SPR.i_locket=["................",".......0........","......0y0.......",".....0y.y0......","......0y0.......",".....00000......","....0yzzzy0.....","...0yzZzzzy0....","...0yzzkzzy0....","...0yzkkkzy0....","...0yzzkzzy0....","...0yzzzzzx0....","....0yzzzx0.....",".....00000......"];
SPR.i_letter=["................","................","..000000000000..","..067777777760..","..076666666670..","..077666666770..","..077766667770..","..0777766l7770..","..07777llm7770..","..077777l77770..","..077777777770..","..066666666660..","..000000000000.."];
SPR.i_laudanum=["................","......0000......","......0ee0......","......0aa0......",".....0abba0.....","....0abccba0....","....0abcccb0....","....07777770....","....07k77k70....","....07777770....","....0abccba0....","....0abccba0....","....0abbbba0....",".....000000....."];
SPR.i_whisky=["................",".......00.......",".......0K0......","......0yy0......","......0xy0......",".....0xyyz0.....","....0xyyyzz0....","....07777770....","....07lll770....","....07777770....","....0xyyyyz0....","....0xyyyyz0....","....0xxxxxx0....",".....000000....."];
SPR.i_sheet=["................","..00000000000...","..07777777770...","..07000000070...","..07777777770...","..0700l00l070...","..07777777770...","..0700000l070...","..077l7777770...","..07000000070...","..07777777770...","..00000000000..."];
SPR.i_tidechart=SPR.i_sheet;
function gearSprite(r,teeth,ramp){const s=r*2+5,rows=[];for(let y=0;y<s;y++){let row='';for(let x=0;x<s;x++){const dx=x-s/2+.5,dy=y-s/2+.5,d=Math.hypot(dx,dy),a=Math.atan2(dy,dx),tooth=Math.cos(a*teeth)>0.2;
  let ch='.';if(d<r+ (tooth?2:0)+.5){ch=d>r+(tooth?1:-0.5)?ramp[0]:(d<2.2?'0':d<3.4?ramp[1]:(dx+dy<0?ramp[3]:ramp[2]));if(d>=r-.5&&d<r+.5&&!tooth)ch=ramp[0]}row+=ch}rows.push(row)}return rows}
SPR.i_gearS=gearSprite(4,6,'0xyz');SPR.i_gearM=gearSprite(5,8,'0234');SPR.i_gearL=gearSprite(6,10,'0abd');
SPR.g_s=gearSprite(8,8,'0xyz');SPR.g_m=gearSprite(12,12,'0234');SPR.g_l=gearSprite(16,16,'0bcd');SPR.g_d=gearSprite(10,10,'0123');SPR.g_door=gearSprite(14,14,'0ABC');

/* ---------------- props ---------------- */
SPR.fish=["......00000000..................","....00CCCCCCCC00.......000......","...0CDDDDDDDDDCC0....00CC0......","..0CDD0DD0DD0DDDC0..0CCD0.......",".0CDDD7DD7DD7DDDDC00CCD0........","0CDDDDDDDDDDDDDDDDCCCD0.........","0BCDDDDDDDDDDDDDDCCBBC0.........",".0BCCCDDDDDDDDCCCBB00BC0........","..0BBBCCCCCCCCBBB0....0BB0......","...00BBBBBBBBB00.......000......",".....000000000.................."];
SPR.skull=["..0000..",".066660.","06666660","06006006","06666660",".066660.",".060600.","..0000.."];
SPR.teddy=["..00..00..",".0dd00dd0.",".0dccccd0.","..0cccc0..",".0c0cc0c0.",".0cceecc0.","..0cddc0..",".0dcccd0..","0dcccccd0.","0dcceccd0.",".0cccccc0.",".0dd00dd0.","..00..00.."];
SPR.doll=["..0000..",".0dddd0.","0d6666d0","0d0660d0","0d6666d0",".0d6l60.","..0660..",".0llll0.","0lmlllm0","0llmmll0",".0llll0.","..6006..","..0..0.."];
SPR.vase=["..000...",".0uvv0..","..0u0...",".0uvwu0.","0uuvwvu0","0tuvvuu0","0tuuuuu0",".0tuuu0.","..0000.."];
SPR.candle=["7","7","6","6","6","5"];
SPR.globe=["...0000...","..0uvqv0..",".0uqqvvu0.",".0vqvvqu0.",".0uvvqqu0.","..0uqvu0..","...0000...","....0y0...","...0yyy0..","..0yyyyy0."];
SPR.bottle=[".00.",".00.","0pp0","0qp0","0pp0","0pp0","0000"];
SPR.jar1=["0000","0BC0","0CD0","0CC0","0BC0","0000"];
SPR.jar2=["0000","0SW0","0WW0","0S70","0SW0","0000"];
SPR.horse=[
"..........00......",
".........0dd0.....",
"....00..0deee0....",
"...0ll00deeed0....",
"..0lll0deee0dd0...",
"...0l0deee0..0....",
".....0deeeeddd0...",
"....0deeeeeeeed0..",
"...0deeeeeeeeed0..",
"...0dd0dddd0dd0...",
"...0d0.0dd0.0d0...",
"...0d0..00..0d0...",
"..00000000000000..",
".0yyyyyyyyyyyyyy0.",
"0y0............0y0"];

/* ---------------- room kit ---------------- */
const DAMASK=["........","...m....","..mlm...",".m.l.m..","..mlm...","...m....","........","........"];
const FLEUR=["..........",".....m....","....mlm...","...m.l.m..","....mlm...",".....l....","..........","..........","m.........","l........."];
const STRIPE=["mmd.dmm.","mmd.dmm."];
const STARS=["..........","....l.....","...lml....","....l.....","..........","..........","........m.","..........","..m.......",".........."];
const SUBWAY=["llllllllllllllld","llllllllllllllld","llllllllllllllld","dddddddddddddddd","lllllllldlllllll","lllllllldlllllll","lllllllldlllllll","dddddddddddddddd"];
function wallpaper(x,y,w,h,pat,bgc,m,l,d){R(x,y,w,h,bgc);tile(x,y,w,h,pat,{m,l,d:d||m})}
function crown(y,r){R(0,y,320,5,r[0]);R(0,y+1,320,1,r[3]);R(0,y+2,320,1,r[2]);R(0,y+3,320,1,r[1]);for(let x=2;x<320;x+=6)P(x,y+2,r[4])}
function wainscot(y0,y1,r){R(0,y0,320,y1-y0,r[2]);R(0,y0,320,2,r[3]);R(0,y0+2,320,1,r[1]);R(0,y0,320,1,r[0]);
  for(let x=4;x<316;x+=26){const w=Math.min(20,316-x);R(x,y0+6,w,y1-y0-12,r[0]);inset(x+1,y0+7,w-2,y1-y0-14,r);bevel(x+3,y0+9,w-6,y1-y0-18,r)}
  R(0,y1-4,320,4,r[1]);R(0,y1-4,320,1,r[3]);R(0,y1-1,320,1,r[0])}
function baseboard(y,r){R(0,y-5,320,5,r[1]);R(0,y-5,320,1,r[3]);R(0,y-4,320,1,r[2]);R(0,y-1,320,1,r[0])}
function floorPlanks(y0,r){R(0,y0,320,144-y0,r[2]);const vx=160,vy=y0-120;
  for(let k=-24;k<=24;k++){const xb=160+k*22;L(vx+(xb-vx)*((y0-vy)/(144-vy)),y0,xb,144,r[1])}
  let gap=3;for(let y=y0+2;y<144;y+=gap,gap+=1.2){for(let x=((y*13)|0)%30;x<320;x+=30+((y*7)|0)%20)R(x,Math.round(y),8+((x*3)%9),1,r[1])}
  noise(0,y0,320,144-y0,r[3],.05);noise(0,y0,320,144-y0,r[1],.04);R(0,y0,320,1,r[0])}
function floorCheck(y0,c1,c2,size=16){const vx=160,vy=y0-90,H=144-vy;
  for(let y=y0;y<144;y++){const s=(y-vy)/H,z=1/s,row=Math.floor(z*size*0.9);const tw=size*1.6*s*3;
    for(let x=0;x<320;x++){const col=Math.floor((x-vx)/tw+1000);R(x,y,1,1,(row+col)%2?c1:c2)}}
  R(0,y0,320,1,'0')}
function floorStone(y0,r){R(0,y0,320,144-y0,r[2]);let gap=6;for(let y=y0;y<144;y+=gap,gap+=2){R(0,Math.round(y),320,1,r[0]);const ws=20+gap*3;for(let x=(y*7|0)%ws;x<320;x+=ws){R(x,Math.round(y),1,gap,r[0]);R(x+1,Math.round(y)+1,ws-2,1,r[3])}}noise(0,y0,320,144-y0,r[1],.08);noise(0,y0,320,144-y0,r[3],.03)}
function rug(x,y,w,h,r,b){R(x,y,w,h,r[0]);R(x+1,y+1,w-2,h-2,b[2]);R(x+3,y+2,w-6,h-4,r[2]);dith(x+5,y+4,w-10,h-8,r[2],r[1],.35);
  for(let i=x+6;i<x+w-8;i+=6){P(i,y+1,b[4]);P(i,y+h-2,b[4])}for(let i=x+8;i<x+w-8;i+=10){P(i,y+h/2|0,b[3]);P(i+1,y+(h/2|0)-1,b[3]);P(i+1,y+(h/2|0)+1,b[3]);P(i+2,y+h/2|0,b[3])}
  for(let i=x;i<x+w;i+=2){P(i,y-1,b[3]);P(i,y+h,b[3])}}
function door(x,y,w,h,o={}){const r=o.r||MAHO;box(x-3,y-3,w+6,h+3,'0'+'abd'+'e');
  if(o.open){R(x,y,w,h,'0');dith(x,y,w,h,'0','1',.25);if(o.stairs){for(let i=0;i<5;i++)R(x+2,y+h-6-i*7,w-4,2,'2')}return}
  R(x,y,w,h,r[2]);R(x,y,1,h,r[3]);R(x+w-1,y,1,h,r[1]);
  const ph=Math.floor((h-14)/2);[[x+3,y+4,w-6,ph-2],[x+3,y+8+ph,w-6,h-ph-12]].forEach(([a,b,c,d])=>{R(a-1,b-1,c+2,d+2,r[0]);inset(a,b,c,d,r);bevel(a+2,b+2,c-4,d-4,r)});
  if(o.porthole){E(x+w/2,y+14,5,5,'0');E(x+w/2,y+14,4,4,'t');P(x+w/2-2,y+12,'v')}
  const kx=o.left?x+3:x+w-5;R(kx,y+h/2,3,3,'x');P(kx,y+h/2,'Z');P(kx+1,y+h/2+1,'z');R(kx,y+h/2+5,2,3,'0');
  if(o.lock){R(kx-1,y+h/2+4,5,6,'0');R(kx,y+h/2+5,3,4,'4');P(kx+1,y+h/2+6,'0')}
  if(o.plate){R(x+w/2-5,y+2,10,4,'x');R(x+w/2-4,y+3,8,2,'z')}}
function nightWin(x,y,w,h,o={}){box(x-4,y-4,w+8,h+8,o.frame||'abcde');vgrad(x,y,w,h,'s','t',0,.9);noise(x,y,w,h*.6,'v',.02);
  if(o.moon){E(x+w*.7|0,y+8,3,3,'6');P(x+w*.7-1|0,y+7,'7')}
  if(o.sea){R(x,y+h*.62|0,w,h-(h*.62|0),'A');for(let yy=y+(h*.62|0)+1;yy<y+h;yy+=2)for(let xx=x+(yy%5);xx<x+w;xx+=7)R(xx,yy,3,1,'B');if(o.moon)for(let yy=y+(h*.62|0);yy<y+h;yy+=2)R(x+w*.7-1+(yy%3),yy,2,1,'5')}
  if(o.trees){for(let i=0;i<w;i+=3){const th=4+((i*7)%9);R(x+i,y+h-th,3,th,'0')}}
  const mw=Math.max(1,Math.round(w/30));R(x+w/2-mw/2|0,y,mw+1,h,o.frame?o.frame[1]:'b');R(x,y+h/2|0,w,1,o.frame?o.frame[1]:'b');P(x+w/2|0,y+h/2|0,'d');
  R(x-6,y+h+4,w+12,3,'d');R(x-6,y+h+4,w+12,1,'e');R(x-6,y+h+6,w+12,1,'a');
  if(o.curtain){drape(x-12,y-8,12,h+18,o.curtain);drape(x+w,y-8,12,h+18,o.curtain);R(x-14,y-10,w+28,3,'x');R(x-14,y-10,w+28,1,'z')}
  curRoom&&curRoom.wins.push([x,y,w,h])}
function drape(x,y,w,h,r){const pat=[1,2,3,3,2,1,2,3,4,3,2,1];for(let i=0;i<w;i++){const c=r[pat[(i)%pat.length]];R(x+i,y,1,h-((i*5)%3),c)}R(x,y+h*.55|0,w,2,'x');R(x,y+h*.55|0,w,1,'z')}
function frame(x,y,w,h,r=GOLD){box(x,y,w,h,r);R(x+2,y+2,w-4,h-4,r[1]);R(x+3,y+3,w-6,h-6,'0')}
function portrait(x,y,w,h,face){frame(x,y,w,h);const ix=x+4,iy=y+4,iw=w-8,ih=h-8;vgrad(ix,iy,iw,ih,face.bg||'b','a');const cx=ix+iw/2|0,fy=iy+ih*.28|0;
  E(cx,iy+ih,iw*.42|0,ih*.42|0,face.coat||'2');R(cx-2,iy+ih*.6|0,5,4,'7');E(cx,fy+4,iw*.18|0,ih*.2|0,face.skin||'h');R(cx-(iw*.18|0),fy+4,2,6,'g');
  if(face.hair)E(cx,fy-1,iw*.2|0,ih*.08|0,face.hair);P(cx-2,fy+3,'0');P(cx+2,fy+3,'0');R(cx-1,fy+7,3,1,'f');if(face.beard)E(cx,fy+9,iw*.14|0,ih*.08|0,face.beard)}
function bookshelf(x,y,w,h,shelves,skip){box(x,y,w,h,DWOOD);R(x+3,y+3,w-6,h-6,'0');const sh=Math.floor((h-6)/shelves);const ramps=['0jkl','0nop','0stu','0xyz','0EFG','0123','0abc','0IJK'];
  for(let s=0;s<shelves;s++){const sy=y+3+(s+1)*sh;R(x+3,sy-2,w-6,3,'c');R(x+3,sy-2,w-6,1,'d');let bxp=x+4;
    while(bxp<x+w-6){const bw=2+ri(0,3),bh=sh-4-ri(0,5);if(skip&&skip(s,bxp,bw)){bxp+=bw;continue}const r=ramps[ri(0,7)];
      if(rnd()<.07&&bxp<x+w-12){for(let k=0;k<bw+2;k++)R(bxp+k,sy-2-bh+3+Math.floor(k*0.6),1,bh-3-Math.floor(k*.6),r[2]);bxp+=bw+3;continue}
      R(bxp,sy-2-bh,bw,bh,r[0]);R(bxp,sy-2-bh+1,bw,bh-1,r[2]);R(bxp,sy-2-bh+1,1,bh-1,r[3]);if(bw>2)R(bxp+bw-1,sy-2-bh+1,1,bh-1,r[1]);
      if(rnd()<.6){R(bxp,sy-bh+1,bw,1,'z');R(bxp,sy-6,bw,1,'y')}bxp+=bw+(rnd()<.2?1:0)}}
  R(x,y,w,3,'a');R(x,y,w,1,'d')}
function fireplace(x,y,w,h){box(x-4,y-6,w+8,6,STONE);R(x-5,y-7,w+10,2,'5');R(x-5,y-7,w+10,1,'6');
  R(x,y,w,h,'3');for(let yy=y;yy<y+h;yy+=5){R(x,yy,w,1,'2');for(let xx=x+((yy/5)%2?0:5);xx<x+w;xx+=10){R(xx,yy,1,5,'2');R(xx+1,yy+1,8,1,'4')}}
  const fx=x+8,fw=w-16,fy=y+12,fh=h-12;R(fx,fy,fw,fh,'0');E(fx+fw/2,fy,fw/2,6,'0');R(fx,fy,fw,1,'0');dith(fx+2,fy+fh-10,fw-4,10,'0','1',.4);
  R(fx+3,fy+fh-3,fw-6,2,'2');R(fx+5,fy+fh-6,3,4,'2');R(fx+fw-8,fy+fh-6,3,4,'2');R(fx+6,fy+fh-5,fw-12,2,'b');R(fx+8,fy+fh-7,fw-16,2,'c')}
function fireAnim(x,y,w,base,intensity=1){for(let i=0;i<w;i++){const hgt=Math.max(0,(Math.sin(t*.25+i*1.7)+Math.sin(t*.13+i*.6)+2.2)*2.2*intensity*(1-Math.abs(i-w/2)/(w/2+1)));
  for(let j=0;j<hgt;j++){const f=j/hgt;P(x+i,base-j,f<.25?'Z':f<.5?'z':f<.8?'m':'l')}}}
function desk(x,y,w,h){R(x-2,y,w+4,5,'0');R(x-1,y+1,w+2,3,'d');R(x-1,y+1,w+2,1,'e');R(x,y+5,w,h-5,'0');R(x+1,y+5,w-2,h-6,'c');
  inset(x+3,y+7,w*.3|0,h-10,WOOD);inset(x+w-3-(w*.3|0),y+7,w*.3|0,h-10,WOOD);[0,1,2].forEach(i=>{const dy=y+9+i*((h-12)/3|0);R(x+5+(w*.15|0)-2,dy+2,4,1,'z');R(x+w-5-(w*.15|0)-2,dy+2,4,1,'z');R(x+4,dy+((h-12)/3|0)-1,(w*.3|0)-2,1,'b');R(x+w-2-(w*.3|0),dy+((h-12)/3|0)-1,(w*.3|0)-2,1,'b')});
  dith(x+3+(w*.3|0),y+5,w-6-(w*.6|0),h-6,'0','a',.5)}
function chairSide(x,y,r=MAHO,seat=RED,flip){const f=flip?-1:1,bx=flip?x+12:x;R(bx,y,2,22,r[0]);R(bx,y,1,21,r[3]);
  for(let i=0;i<12;i++)R(x+(flip?12-i:i),y+12,1,4,seat[2]);R(x,y+12,13,1,seat[3]);R(x,y+16,13,1,r[0]);R(x+1,y+17,2,9,r[1]);R(x+10,y+17,2,9,r[1]);R(bx,y+2,2,8,seat[2])}
function armchair(x,y,r=GRN){R(x+2,y,26,20,r[0]);bevel(x+3,y+1,24,18,r);for(let i=0;i<3;i++)for(let j=0;j<2;j++)P(x+8+i*7,y+6+j*6,r[1]);
  R(x,y+12,8,18,r[0]);bevel(x+1,y+13,6,16,r);R(x+22,y+12,8,18,r[0]);bevel(x+23,y+13,6,16,r);R(x+7,y+20,16,8,r[0]);bevel(x+8,y+20,14,7,r);
  R(x+2,y+30,3,4,'a');R(x+25,y+30,3,4,'a')}
function table(x,y,w,h,r=MAHO,cloth){if(cloth){R(x-3,y,w+6,8,cloth[0]);R(x-2,y+1,w+4,6,cloth[2]);R(x-2,y+1,w+4,1,cloth[4]);for(let i=x;i<x+w;i+=4)P(i,y+7,cloth[3])}else{R(x,y,w,4,r[0]);R(x+1,y+1,w-2,2,r[3]);R(x+1,y+1,w-2,1,r[4])}
  const ly=y+(cloth?8:4);[[x+2],[x+w-5]].forEach(([lx])=>{R(lx,ly,3,h-(ly-y),r[0]);R(lx+1,ly,1,h-(ly-y)-1,r[2])})}
function clock(x,y){box(x-2,y,22,8,MAHO);R(x-3,y+1,24,2,'d');box(x,y+8,18,16,MAHO);E(x+9,y+16,6,6,'0');E(x+9,y+16,5,5,'7');E(x+9,y+16,5,5,'6');E(x+9,y+16,4,4,'7');
  for(let k=0;k<12;k++){const a=k/12*6.283;P(x+9+Math.sin(a)*4,y+16-Math.cos(a)*4,'3')}box(x+1,y+24,16,44,MAHO);R(x+4,y+28,10,34,'0');dith(x+4,y+28,10,34,'0','a',.3);
  R(x+8,y+28,2,24,'y');E(x+9,y+55,3,3,'y');P(x+8,y+54,'Z');box(x-2,y+68,22,12,MAHO);R(x-3,y+79,24,2,'a')}
function stairsUp(x0,y0,steps,sw,shh,dirR=true){for(let i=0;i<steps;i++){const sx=dirR?x0+i*sw:x0-i*sw-sw,sy=y0-i*shh;R(sx,sy-shh,dirR?320-sx:sx+sw,shh,'c');R(sx,sy-shh,dirR?320-sx:sx+sw,1,'e');R(sx,sy-1,dirR?320-sx:sx+sw,1,'a');R(sx,sy-shh+1,dirR?320-sx:sx+sw,1,'d')}
  // stringer + banister
  for(let i=0;i<steps*sw;i++){const xx=dirR?x0+i:x0-i,yy=y0-i*shh/sw;R(xx,yy-1,1,4,'a');R(xx,yy-26,1,2,'b');P(xx,yy-26,'d')}
  for(let i=0;i<steps;i++){const xx=dirR?x0+i*sw+2:x0-i*sw-3,yy=y0-i*shh-shh;R(xx,yy-18,1,18,'b');P(xx,yy-18,'d')}
  const nx=dirR?x0-2:x0-2;box(nx,y0-32,5,32,DWOOD);E(nx+2,y0-33,3,2,'d')}
function stairsDown(x,y,w,h){R(x,y,w,h,'0');for(let i=0;i<6;i++){const yy=y+h-6-i*6,c=i<2?'c':i<4?'b':'a';R(x+2,yy,w-4-i*2,3,c);R(x+2,yy,w-4-i*2,1,i<2?'d':'b')}
  R(x+w,y-16,2,h+16,'a');for(let i=0;i<4;i++)R(x+w-10-i*0,y+h-24,1,24,'b');R(x-2,y-20,w+6,3,'c');R(x-2,y-20,w+6,1,'e');for(let i=x;i<x+w;i+=6){R(i,y-17,2,17,'b');P(i,y-17,'d')}}
function bed(x,y,w,h,blanket){box(x,y-24,w,30,DWOOD);for(let i=x+6;i<x+w-6;i+=8)R(i,y-20,2,22,'b');E(x+w/2,y-24,w/2-4,5,'c');E(x+w/2,y-24,w/2-6,3,'d');
  R(x+6,y+2,w-12,8,'5');E(x+w*.3|0,y+4,w*.16|0,4,'7');E(x+w*.7|0,y+4,w*.16|0,4,'7');E(x+w*.3|0,y+5,w*.16|0,3,'6');E(x+w*.7|0,y+5,w*.16|0,3,'6');
  for(let j=0;j<h-10;j++){const inset=Math.max(0,4-j/4);R(x+inset,y+10+j,w-inset*2,1,j===0?blanket[4]:j%7===3?blanket[1]:blanket[2])}
  for(let i=0;i<4;i++)L(x+12+i*(w-24)/3,y+12,x+8+i*(w-16)/3,y+h,blanket[1]);R(x,y+10,2,h-10,blanket[0]);R(x+w-2,y+10,2,h-10,blanket[0]);R(x-2,y+h,w+4,6,'b');R(x-2,y+h,w+4,1,'d');R(x-2,y+h+5,w+4,1,'0')}
function wardrobe(x,y,w,h,r=MAHO){box(x,y,w,h,r);R(x-2,y-3,w+4,4,r[0]);R(x-1,y-2,w+2,2,r[3]);R(x+w/2|0,y+4,1,h-12,r[0]);
  [x+3,x+(w/2|0)+2].forEach(dx=>{R(dx-1,y+5,(w/2|0)-4,h-18,r[0]);inset(dx,y+6,(w/2|0)-6,h-20,r)});R(x+(w/2|0)-3,y+h/2|0,2,4,'z');R(x+(w/2|0)+2,y+h/2|0,2,4,'z');inset(x+3,y+h-10,w-6,6,r);R(x+w/2-2|0,y+h-8,4,1,'z')}
function nightstand(x,y){box(x,y,18,20,MAHO);inset(x+2,y+3,14,7,MAHO);inset(x+2,y+11,14,7,MAHO);R(x+8,y+6,2,1,'z');R(x+8,y+14,2,1,'z')}
function piano(x,y,w,h){box(x,y,w,h,LACQ);R(x+2,y+2,w-4,2,'3');for(let i=x+4;i<x+w-4;i+=9)R(i,y+5,1,h*.4|0,'2');R(x+2,y+h*.45|0,w-4,6,'7');for(let i=x+3;i<x+w-3;i+=3)R(i,y+h*.45|0,1,6,'4');
  for(let i=x+4;i<x+w-4;i+=3)if((i/3|0)%7!==2&&(i/3|0)%7!==6)R(i,y+h*.45|0,2,4,'0');R(x,y+h*.45+6|0,w,4,'1');R(x,y+h*.45+6|0,w,1,'4');inset(x+4,y+h*.6|0,w-8,h*.3|0,LACQ);R(x+4,y+h-3,4,3,'0');R(x+w-8,y+h-3,4,3,'0');
  R(x+w/2-8|0,y+8,16,10,'6');R(x+w/2-7|0,y+9,14,8,'7');for(let i=0;i<4;i++)R(x+w/2-6|0,y+10+i*2,12,1,'4')}
function cabinet(x,y,w,h,r=MAHO,glass){box(x,y,w,h,r);R(x-2,y-3,w+4,4,r[0]);R(x-1,y-2,w+2,2,r[3]);const dh=glass?h*.55|0:h-10;
  [x+3,x+(w/2|0)+1].forEach(dx=>{R(dx-1,y+3,(w/2|0)-3,dh,r[0]);if(glass){R(dx,y+4,(w/2|0)-5,dh-2,'B');for(let k=0;k<3;k++){const bx2=dx+2+k*4;if(bx2<dx+(w/2|0)-6)S_(k%2?'bottle':'jar1',bx2,y+dh-4)}L(dx+1,y+5,dx+5,y+12,'D')}else inset(dx,y+4,(w/2|0)-5,dh-2,r)});
  if(glass){inset(x+3,y+dh+6,w-6,h-dh-10,r);R(x+w/2-3|0,y+dh+9,6,1,'z')}}
function stove(x,y){box(x,y,46,48,IRON);R(x-2,y-2,50,4,'1');R(x-2,y-2,50,1,'4');for(let i=0;i<3;i++)E(x+8+i*15,y-2,5,1,'0');
  inset(x+4,y+6,18,16,IRON);inset(x+24,y+6,18,16,IRON);inset(x+4,y+26,38,16,IRON);R(x+8,y+13,10,1,'z');R(x+28,y+13,10,1,'z');R(x+16,y+32,14,3,'x');R(x+17,y+33,12,1,'z');
  R(x+6,y+28,4,1,'4');R(x+36,y+28,4,1,'4');R(x+18,y-60,8,58,'1');R(x+19,y-60,2,58,'3');R(x+16,y-34,12,3,'2');R(x+2,y+48,4,3,'0');R(x+40,y+48,4,3,'0')}
function sink(x,y,w){R(x,y,w,6,'0');R(x+1,y+1,w-2,4,'6');R(x+1,y+1,w-2,1,'7');R(x+4,y+3,w-8,2,'3');R(x+w/2-3|0,y+6,6,22,'5');R(x+w/2-3|0,y+6,1,22,'6');R(x+w/2+2|0,y+6,1,22,'4');R(x+w/2-6|0,y+27,12,2,'4')}
function tub(x,y,w,water){R(x+4,y+18,4,6,'y');R(x+w-8,y+18,4,6,'y');P(x+3,y+23,'z');P(x+w-4,y+23,'z');
  for(let j=0;j<20;j++){const ins=j<3?3-j:j>15?(j-15):0;R(x+ins,y+j,w-ins*2,1,j<2?'7':j>16?'4':'6')}R(x+2,y+2,w-4,1,'7');R(x+3,y+3,w-6,1,'5');if(water){R(x+5,y+3,w-10,2,water);R(x+8,y+3,6,1,'3')}
  R(x,y,w,1,'0');R(x+w-6,y-14,2,14,'4');R(x+w-10,y-14,8,2,'4');R(x+w-12,y-16,4,3,'z')}
function toilet(x,y){box(x,y-30,18,10,MAHO);R(x+8,y-20,2,16,'4');R(x+16,y-30,1,14,'5');P(x+16,y-16,'z');R(x+2,y-4,14,4,'6');R(x+1,y-4,16,1,'7');R(x+4,y,10,10,'6');R(x+4,y,1,10,'7');R(x+3,y+10,12,1,'4')}
function mirror(x,y,w,h){box(x-2,y-2,w+4,h+4,GOLD);vgrad(x,y,w,h,'t','s');L(x+2,y+h-4,x+w-4,y+2,'u');L(x+4,y+h-3,x+w-3,y+4,'t')}
function billiard(x,y,w){R(x,y,w,6,'0');R(x+2,y+1,w-4,1,'c');for(let j=0;j<12;j++)R(x+2+j/2,y+6+j,w-4-j,1,j%5===0?'q':'p');dith(x+6,y+8,w-12,8,'p','o',.25);
  [[x+3,y+6],[x+w/2-2,y+5],[x+w-6,y+6],[x+8,y+16],[x+w-11,y+16]].forEach(([a,b])=>R(a,b,4,2,'0'));R(x+1,y+18,w-2,8,'b');R(x+1,y+18,w-2,1,'d');R(x+1,y+25,w-2,1,'0');
  for(const lx of[x+4,x+w/2-2,x+w-8])R(lx,y+26,5,12,'a');[[x+20,y+11,'m'],[x+24,y+12,'z'],[x+60,y+10,'7'],[x+70,y+13,'u'],[x+40,y+9,'0']].forEach(([a,b,c])=>{R(a,b,2,2,c);P(a,b,'7')})}
function chessTable(x,y){R(x,y,30,5,'0');for(let i=0;i<8;i++)for(let j=0;j<2;j++)R(x+1+i*3.5,y+1+j*2,3.5,2,(i+j)%2?'6':'1');R(x,y+5,30,2,'c');R(x+13,y+7,4,20,'b');R(x+8,y+26,14,2,'a');S_('skull',x+3,y-7)}
function crib(x,y){for(let i=0;i<9;i++)R(x+i*5,y,2,28,'6');R(x-2,y-2,46,3,'7');R(x-2,y+20,46,3,'5');R(x,y+12,42,8,'Q');R(x-2,y+28,3,4,'5');R(x+41,y+28,3,4,'5')}
function dollhouse(x,y){for(let i=0;i<14;i++)R(x+22-i*1.6,y+i,(i*3.2)+2,1,i%3?'k':'l');box(x,y+14,46,40,'0klmm');
  for(let fy=0;fy<3;fy++)for(let fx=0;fx<3;fx++){const wx=x+5+fx*13,wy=y+18+fy*12;R(wx,wy,8,8,'0');R(wx+1,wy+1,6,6,(fx+fy)%2?'t':'Z');R(wx+4,wy+1,1,6,'0')}R(x-2,y+54,50,2,'c')}
function toychest(x,y,w,h){box(x,y,w,h,'0klmm');R(x,y,w,5,'k');R(x,y,w,1,'m');R(x+4,y+8,w-8,h-12,'l');dith(x+4,y+8,w-8,h-12,'l','k',.3);R(x+w/2-3|0,y+4,6,5,'y');R(x+w/2-2|0,y+5,4,3,'z');
  S_('teddy',x+w+2,y+h-13)}
function telescope(x,y){[[x,y,x-14,y+40],[x,y,x+14,y+40],[x,y,x+2,y+42]].forEach(a=>{L(...a,'a');L(a[0]+1,a[1],a[2]+1,a[3],'c')});
  for(let i=0;i<56;i++){const cx=x-20+i,cy=y+12-i*.75,r=3+(i<10?1:0)-(i>46?1:0);for(let k=-r;k<=r;k++){const c=k<-r+1?'0':k>r-1?'0':k<0?'Z':k<2?'z':'y';P(cx+k*.6,cy+k*.8,c)}}
  E(x-20,y+12,4,5,'x');E(x+36,y-30,3,3,'0');R(x-3,y-2,8,6,'y');R(x-2,y-1,6,2,'z')}
function candelabra(x,y,lit){R(x-1,y,3,18,'y');R(x,y,1,18,'z');R(x-6,y+18,13,3,'y');R(x-5,y+18,11,1,'z');R(x-10,y+4,21,2,'y');R(x-10,y+4,21,1,'z');
  for(let i=0;i<5;i++){const cx=x-10+i*5;R(cx,y-6,2,10,'7');R(cx,y-6,1,10,'6')}}
function headstone(x,y,w,h,kind){if(kind==='obelisk'){for(let j=0;j<h;j++){const ww=Math.round(w*.4+(w*.6)*(j/h));R(x+(w-ww)/2,y+j,ww,1,j<3?'6':'4');P(x+(w-ww)/2,y+j,'5');P(x+(w+ww)/2-1,y+j,'3')}R(x-4,y+h,w+8,5,'3');R(x-4,y+h,w+8,1,'5');return}
  R(x,y+6,w,h-6,'0');R(x+1,y+6,w-2,h-6,'4');E(x+w/2,y+6,w/2-1,6,'4');ER(x+w/2,y+6,w/2,6,'0');R(x+2,y+6,1,h-7,'5');R(x+w-3,y+6,1,h-7,'3');noise(x+1,y+2,w-2,h-2,'S',.12);
  if(kind==='angel'){E(x+w/2,y-2,3,3,'5');R(x+w/2-1,y,3,7,'5');L(x+w/2-6,y-1,x+w/2-1,y+4,'5');L(x+w/2+6,y-1,x+w/2+1,y+4,'5')}
  for(let i=0;i<3;i++)R(x+3,y+10+i*4,w-6,1,'3')}
function well(x,y){R(x,y+14,36,18,'3');for(let yy=y+14;yy<y+32;yy+=4){R(x,yy,36,1,'2');for(let xx=x+((yy/4)%2?0:4);xx<x+36;xx+=8){R(xx,yy,1,4,'2');R(xx+1,yy+1,6,1,'4')}}R(x-2,y+11,40,4,'5');R(x-2,y+11,40,1,'6');
  R(x+2,y-16,3,28,'b');R(x+31,y-16,3,28,'b');P(x+2,y-16,'d');for(let i=0;i<7;i++)R(x-4+i,y-18-i,44-i*2,1,i%2?'a':'b');R(x+5,y-8,26,2,'c');L(x+18,y-6,x+18,y+2,'K');box(x+15,y+2,7,7,WOOD)}
function shed(x,y,open){for(let i=0;i<8;i++)R(x-4+i,y+i,64-i*2,1,i%2?'a':'b');box(x,y+6,56,48,'0abcc');for(let xx=x+4;xx<x+56;xx+=5)R(xx,y+7,1,46,'b');R(x+18,y+20,18,34,'0');dith(x+18,y+20,18,20,'0','1',.3);R(x+36,y+20,3,34,'c');R(x+37,y+22,1,30,'d')}
function houseFacade(x,w){R(x,0,w,108,'3');for(let y=2;y<108;y+=4){R(x,y,w,1,'2');R(x,y+1,w,1,'4')}R(x,0,w,3,'1');R(x+w-3,0,3,108,'2')}
function cliffEdge(x0,y0){for(let y=y0;y<144;y++){const e=x0+Math.round(Math.sin(y*.35)*2+((y*13)%5));R(e,y,320-e,1,'A');R(e-4,y,5,1,y%3?'2':'3');P(e-4,y,'1')}}
function seaBand(y,h){R(0,y,320,h,'A');for(let yy=y+1;yy<y+h;yy+=2)for(let xx=(yy*5)%11;xx<320;xx+=13)R(xx,yy,5,1,'B');for(let yy=y+2;yy<y+h;yy+=3)for(let xx=(yy*7)%17;xx<320;xx+=29)R(xx,yy,3,1,'C')}
function nightSky(h){vgrad(0,0,320,h,'s','t',0,1);noise(0,0,320,h*.7,'5',.005);noise(0,0,320,h*.5,'7',.002)}
function moon(x,y){E(x,y,9,9,'5');E(x-1,y-1,8,8,'6');E(x-2,y-2,6,6,'7');E(x+3,y+2,2,2,'5');E(x-3,y+3,1,1,'5');E(x+1,y-4,1,1,'6')}
function cloud(x,y,w){for(let i=0;i<w;i+=6){E(x+i,y+Math.sin(i)*1.5,7,3,'t');E(x+i,y+1+Math.sin(i)*1.5,6,2,'s')}}
function sigil(cx,cy,rx,ry,c){ER(cx,cy,rx,ry,c);ER(cx,cy,rx-4,ry-2,c);for(let k=0;k<5;k++){const a=k/5*6.283-1.57,b=(k+2)/5*6.283-1.57;L(cx+Math.cos(a)*(rx-4),cy+Math.sin(a)*(ry-2),cx+Math.cos(b)*(rx-4),cy+Math.sin(b)*(ry-2),c)}}
function slopedCeiling(){for(let i=0;i<40;i++){R(0,i,Math.max(0,60-i*1.5),1,'a');R(320-Math.max(0,60-i*1.5),i,Math.max(0,60-i*1.5),1,'a')}for(let k=0;k<6;k++){L(0,k*7,60-k*10,0,'b');L(320,k*7,260+k*10,0,'b')}R(0,0,320,3,'a');R(60,3,200,1,'b')}
function domeCeiling(){R(0,0,320,40,'1');for(let y=0;y<40;y++){const w=Math.round(Math.sqrt(Math.max(0,1-(y-40)**2/1700))*170);R(160-w,y,w*2,1,'2')}for(let k=-6;k<=6;k++)L(160,-30,160+k*30,40,'1');
  R(140,0,40,40,'s');noise(140,0,40,40,'6',.04);noise(140,0,40,40,'7',.015);R(138,0,2,40,'3');R(180,0,2,40,'3')}
function stoneWall(y0,y1){R(0,y0,320,y1-y0,'2');for(let y=y0,r=0;y<y1;y+=9,r++){R(0,y,320,1,'1');for(let x=(r%2)*11;x<320;x+=22){R(x,y,1,9,'1');R(x+1,y+1,20,1,'3');noise(x+1,y+1,20,7,'3',.12)}}}
function tideChart(x,y){R(x,y,32,26,'0');R(x+1,y+1,30,24,'L');dith(x+1,y+1,30,24,'L','K',.15);R(x+3,y+3,26,1,'J');for(let i=0;i<5;i++){R(x+3,y+7+i*4,10,1,'J');R(x+16,y+7+i*4,12,1,'J')}
  for(let i=0;i<26;i++)P(x+3+i,y+18+Math.round(Math.sin(i*.5)*3),'u');P(x+15,y+2,'l')}

/* ---------------- title screen ---------------- */
function buildTitle(){seed=7;vgrad(0,0,320,140,'s','t',0,1);noise(0,0,320,90,'5',.006);noise(0,0,320,70,'7',.002);
  moon(232,108);cloud(190,112,70);cloud(20,30,60);cloud(240,20,70);
  R(0,128,320,72,'A');for(let y=130;y<200;y+=3)for(let x=(y*7)%13;x<320;x+=17)R(x,y,6,1,'B');for(let y=129;y<200;y+=2)R(150+((y*7)%7),y,5,1,'5');
  for(let x=196;x<320;x++){const top=Math.round(110+Math.sin(x*.05)*4+(x<212?(212-x)*1.3:0));R(x,top,1,200-top,'0');if(x%3===0)P(x,top,'2')}
  R(276,66,10,46,'6');R(276,66,2,46,'7');R(284,66,2,46,'4');[76,90,102].forEach(y=>R(276,y,10,4,'l'));R(274,58,14,8,'1');R(276,60,10,4,'Z');R(275,54,12,4,'1');R(279,50,4,4,'1');
  for(let x=0;x<120;x++){const top=Math.round(118+Math.sin(x*.08)*3+(x>96?(x-96)*1.5:0));R(x,top,1,200-top,'0');if(x%4===0)P(x,top,'2')}
  R(12,82,62,36,'1');for(let i=0;i<18;i++)R(12+i*1.5,82-i,62-i*3,1,'1');R(54,60,6,14,'1');R(36,66,4,8,'1');
  [[20,90],[32,90],[44,90],[56,90],[20,104],[44,104],[56,104]].forEach(([x,y])=>{R(x,y,5,7,'0')});R(32,104,5,7,'z');P(33,105,'Z');R(30,74,4,5,'z');
  for(let i=0;i<14;i++){const x=ri(100,190);R(x,ri(132,198),ri(4,10),1,'C')}}
