'use strict';
/* =====================================================================
   ROOMS, ITEMS, STORY
   ===================================================================== */
function H(id,name,x,y,w,h,o={}){return Object.assign({id,name,x,y,w,h},o)}
function flame(x,y,big){const f=(t>>2)+x*7;P(x,y,'Z');P(x,y-1,f%3?'z':'Z');if(f%5)P(x,y-2,'m');if(big){P(x-1,y,'z');P(x+1,y,'m');if(f%4<2)P(x,y-3,'l')}}
function sconce(x,y){R(x-1,y+2,3,6,'y');R(x-4,y+7,9,2,'y');R(x-4,y+7,9,1,'z');R(x-1,y-4,2,6,'7');R(x-1,y-4,1,6,'6')}
function lockedMsg(n){return pick([`The ${n} is locked.`,`Locked. The ${n} won't open.`])}
function addFrag(name){F.frags=(F.frags||0)+1;give('frags');say(`You have found a fragment of the Elder Sign: the ${name}. (${F.frags} of 5)`)}

/* ---------------- items ---------------- */
ITEMS={
  journal:{n:"uncle's journal",look(){say("Your uncle's journal. Later entries are frantic. You flip to the back, where you've been keeping your own notes:",hints().join('\n'))}},
  liber:{n:'Liber Ignotum',look(){if(F.pz_cipher)say('You know the Words now, in their order: VORR, NGA, ULTHA, ZEB. You hear them even when you are not reading.');else say('Page after page of letters in no language you know. Too regular to be gibberish. Some kind of substitution cipher.','A pencilled note in your uncle\'s hand: "Josiah\'s wheel. Observatory."')}},
  poker:{n:'fire poker',look:'A heavy iron fire poker with a hooked end. Good for prying.'},
  matches:{n:'matches',look:'A box of matches. About half full.'},
  frags:{n:()=>`Elder Sign (${F.frags||0}/5)`,look(){say(`Fragments of a five-pointed soapstone star. You have ${F.frags||0} of 5.`+(F.frags>=5?' Fitted together, they would make the whole Sign. They are warm, and they hum faintly.':' Each is warm to the touch.'))}},
  gamekey:{n:'silver key',look:'A small silver key with a chess knight for a bow.'},
  bedkey:{n:'iron key',look:'An iron key. A paper tag reads "E.M. bedroom".'},
  attickey:{n:'brass key',look:'An ornate brass key engraved with a crescent moon. "Attic stair."'},
  cellarkey:{n:'cellar key',look:'A heavy iron key, green with sea-salt.'},
  lantern:{n:()=>F.lit?'lit lantern':'oil lantern',icon:()=>F.lit?'i_lantern_on':'i_lantern_off',look:()=>say(F.lit?'The lantern burns steady and warm.':'An oil lantern with oil still in it. It is not lit.')},
  crank:{n:'crank handle',look:'A small iron crank with a square socket. It might wind something.'},
  gearL:{n:'large gear',look:'A large brass-and-iron gear with sixteen teeth.'},
  gearM:{n:'medium gear',look:'A medium steel gear with twelve teeth.'},
  gearS:{n:'small gear',look:'A small brass gear with eight teeth.'},
  locket:{n:'locket',look(){say('A gold locket, cold from the black water. Inside: a portrait of a woman and a little girl.','Engraved opposite: "Abigail & Ruth. The sea keeps count."')}},
  letter:{n:"Elias's letter",look(){say('"To whoever comes after me, and I pray it is you:',
    'The Liber is written in Josiah\'s cipher. His wheel is in the observatory. The key is the number of stars in the Drowned Lamp. Find it with the telescope. Follow the Serpent\'s tail.',
    'The Words bind. The Sign protects the one who speaks them. I tried to speak them without the whole Sign. Do not make my mistake.',
    'The cellar door is the last of Josiah\'s locks. Silas will open it only for one who holds all five pieces. - E."')}},
  laudanum:{n:'laudanum',useSelf:1,look:'A brown bottle of laudanum. A spoonful would steady your nerves. (Use it to restore your mind.)',use(){take('laudanum');heal(25);say('You take a spoonful. The edges of the world soften. Your hands stop shaking.')}},
  whisky:{n:'whisky',useSelf:1,look:'Half a bottle of good Scotch whisky. (Use it to steady your nerves.)',use(){take('whisky');heal(10);say('You take a long pull. It burns all the way down. The shadows retreat, a little.')}},
};
function combine(a,b){const k=[a,b].sort().join('+');
  if(k==='lantern+matches'){if(F.lit)return say('The lantern is already burning.');F.lit=1;beep(220,.2,'triangle');save();return say('You strike a match and light the wick. Warm yellow light pushes the dark back a few feet.')}
  if(k==='letter+liber')return say('The letter says the cipher wheel is in the observatory.');
  say(pick(["Those don't go together.","That makes no sense.","You can't combine those."]))}

function hints(){const h=[];const add=(c,s)=>{if(c&&h.length<3)h.push('• '+s)};
  add(!F.journalTaken,"Read the journal on uncle's desk.");
  add(!F.pz_box,"The puzzle box on the study desk. Its little drawer spoke of light through the front door. The fanlight in the foyer?");
  add(!F.pz_clock,"The foyer clock wants the hour the tide turns tonight. There is a tide chart in the den.");
  add(!F.lanternTaken&&F.v_garden,"A lantern hangs in the garden shed.");
  add(F.lanternTaken&&!F.lit,"Light the lantern. Matches were in the puzzle box.");
  add(!F.pz_lock,"The den liquor cabinet has a letter lock. Read the riddle on its plaque.");
  add(!F.pz_candles,"The candle-tree in the dining room. Every candle must burn at once.");
  add(has('gamekey'),"The silver key opens the game room upstairs.");
  add(has('bedkey'),"The iron key opens the master bedroom upstairs.");
  add(F.gameOpen&&!F.pz_queens,"The game-room chessboard: eight queens, and none may threaten another.");
  add(F.v_guest&&!F.pz_rings,"The guest-room jewelry box: line up the three eyes at the top.");
  add(F.v_bath2&&!F.tileOff,"A loose tile in the upstairs bathroom. Something to pry it with?");
  add(F.tileOff&&!F.pz_pipes,"Reroute the pipes behind the bathroom tile so the black tub can drain.");
  add(F.masterOpen&&!F.pz_safe,"The master-bedroom safe: the ages of those the sea took, mother then child. The family plot is past the garden.");
  add(has('attickey'),"The brass key opens the attic stair on the upper hall.");
  add(F.atticOpen&&!has('crank')&&!F.pz_music,"The nursery music box has no crank. Silas mentioned the bucket in the well.");
  add(has('crank')&&!F.pz_music,"Fit the crank into the nursery music box.");
  add(F.pz_music&&!F.pz_piano,"Play Ruth's lullaby on the den piano.");
  add(F.atticOpen&&!F.pz_slide,"The nursery toy chest: restore the picture on its lid.");
  add(F.atticOpen&&!F.pz_scope,"Use the observatory telescope to find the Drowned Lamp. Count its stars.");
  add(F.pz_scope&&!F.pz_cipher,"Decode the Liber on the observatory cipher wheel.");
  add(!F.pz_jugs&&F.v_kitchen,"The kitchen dumbwaiter is stuck. Its counterweight bucket needs exactly four pints.");
  add(F.frags>=5&&!has('cellarkey')&&!F.cellarOpen,"You hold the whole Sign. Show Silas.");
  add(has('cellarkey'),"Unlock the cellar door in the kitchen.");
  add(F.cellarOpen&&!F.pz_gears,"The cellar's iron door needs three gears in its gear train.");
  add(F.pz_gears,"The sea cave. Finish what your uncle started.");
  if(!h.length)h.push('• Keep exploring. The house is not finished with you.');
  return h}

/* ---------------- dialogs ---------------- */
const silasDialog={opts:()=>{const o=[];
  if(!F.sil_who)o.push({t:'Who are you?',f(){F.sil_who=1;say('"Silas Pell. Kept the grounds for your uncle twenty years, and for his father before. Kept my mouth shut longer."')}});
  if(!F.sil_where)o.push({t:'Where is my uncle?',f(){F.sil_where=1;F.askedUncle=1;say('"Down," he says. "Where the water goes."','"He was digging under the house, nights. I heard him chanting through the floor. Three nights back, it stopped."')}});
  if(!F.sil_josiah)o.push({t:'Tell me about Josiah Marsh.',f(){F.sil_josiah=1;say('"Built this house. Clockmaker by trade, and worse things by night. Filled the place with his puzzles and locks."','"Folk say he struck a bargain with something in the water. Then the sea took his wife and his little girl, and he spent the rest of his life trying to take it back."')}});
  if(F.journalTaken&&!F.sil_sign)o.push({t:'What is the Elder Sign?',f(){F.sil_sign=1;say('"A star of grey stone. Josiah broke it in five and hid the pieces in his contraptions, so no fool could use it lightly."','"Your uncle was putting it back together. Find all five, and you\'ll have done what he couldn\'t."')}});
  if(!has('cellarkey')&&!F.cellarOpen)o.push({t:'Can I have the cellar key?',f(){if((F.frags||0)>=5){give('cellarkey');S.dialog=null;say('You show him the five fragments. Silas goes very still.','"The whole Sign," he whispers. He presses a heavy iron key into your hand.','"Cellar door\'s in the kitchen. If he asks you to stay down there with him... don\'t."')}else say('"Not till you hold the whole Sign. All five pieces."',`"You've ${F.frags||0}. The house has the rest."`)}});
  if(!F.sil_light)o.push({t:'Where can I find a light?',f(){F.sil_light=1;say('"Lantern in the shed. Still has oil."','"Matches you\'ll have to find. The Professor kept his locked in that puzzle box of his."')}});
  if(!F.sil_well)o.push({t:'What about the well?',f(){F.sil_well=1;say('"Bucket\'s been down there since Tuesday. Your uncle dropped something in it and told me not to fish it out."','"Wouldn\'t drink from it either. The water sings."')}});
  o.push({t:'Goodbye.',f(){S.dialog=null;say('Silas nods at the sea.')}});
  const bye=o.pop();return o.slice(0,5).concat([bye])}};
const ruthDialog={opts:()=>{const o=[
  {t:'Who are you?',f(){say('"Ruth," she says. Her voice comes from the walls, not her mouth. "I live here. I\'ve always lived here."')}},
  {t:'What happened to you?',f(){say('"The water came up the stairs. Mama held me. Papa was singing words in the cellar."','"Then it was cold for a very long time."');hurt(4,'ruthstory')}},
  {t:'Do you know where the Sign is?',f(){say('"Papa hid pieces where the games are, and where Mama kept her rings, and in my toy chest."','"The last piece is where the music lives. Play my song for it."')}},
  {t:'How do I stop the thing below?',f(){say('"It listens. Say the Words in their right order, holding the whole star, and it has to go back to sleep."','"Say them wrong and it will learn your name instead."')}}];
  if(has('locket'))o.push({t:'[Give her the locket]',f(){take('locket');F.gaveLocket=1;S.dialog=null;heal(20);say('She takes the locket. For a moment she is solid: a real girl, in a real nightgown, smiling.','"Mama," she says, and kisses the picture. "Thank you."','A warmth spreads through you, like a hand on your forehead. You feel clearer.')}});
  o.push({t:'Goodbye.',f(){S.dialog=null;say('Ruth hums a few notes and fades into the wallpaper.')}});return o}};
const uncleDialog={opts:()=>[
  {t:'Uncle, come home with me.',f(){say('"Home." He laughs, and the laugh is wet. "Look at my hands."','You look. You wish you hadn\'t. The fingers are far too long, and they move on their own.');hurt(6,'hands')}},
  {t:'What is that thing?',f(){say('"It has a name, but your throat could not shape it. It sleeps under Greywater. It dreams the town."','"Josiah woke it. I tried to put it back. I spoke the Words holding only part of the Sign, and it took me instead."')}},
  {t:'How do I stop it?',f(){say('"Set the Sign whole in the stone by the water. Then speak the Words in their order."','"Be quick. It already knows your name."')}},
  {t:'Goodbye.',f(){S.dialog=null}}]};

/* ---------------- intro ---------------- */
function intro(){say('Greywater, Massachusetts. The night of October 14th, 1924.',
  'A telegram arrived from your uncle, Professor Elias Marsh, three days ago: COME AT ONCE STOP THE HOUSE STOP TELL NO ONE.',
  'You reached the house tonight in the storm. The door was unlocked, the power dead, and your uncle nowhere to be found.',
  'Pick a verb below, then click things in the room. Right-click looks. Use your journal (Look at it) whenever you are stuck.')}

/* ---------------- common parts ---------------- */
const bb=(y=104)=>baseboard(y,MAHO);
function chandelier(x,cy){R(x,0,1,cy-6,'y');for(let i=-12;i<=12;i++){const yy=cy+Math.round((i*i)/16);P(x+i,yy,'y');P(x+i,yy+1,'x')}R(x-2,cy-6,5,6,'y');[-12,-6,0,6,12].forEach(i=>{const yy=cy+Math.round(i*i/16);R(x+i,yy-5,1,5,'6')})}

/* ================= GROUND FLOOR ================= */
ROOMS.study={name:'The Study',floor:'Ground Floor',amb:.3,storm:1,seed:11,walk:[14,304,112,140],
  slights:[{x:38,y:46,r:85,i:.35},{x:205,y:72,r:26,i:.2,warm:.6}],
  lights:()=>[{x:100,y:96,r:72+Math.sin(t*.3)*3,i:.65,warm:1}],
  draw(){wallpaper(0,5,320,65,DAMASK,'T','U','H');crown(0,MAHO);wainscot(70,104,MAHO);floorPlanks(104,WOOD);rug(80,114,160,24,RED,GOLD);
    nightWin(16,16,44,52,{moon:1,sea:1,curtain:RED});
    fireplace(74,62,52,42);S_('candle',118,50);frame(86,47,16,10);R(89,50,10,4,'L');P(92,51,'f');P(96,51,'f');S_('skull',106,48);
    R(129,78,6,2,'2');R(131,80,1,24,'2');R(128,102,8,2,'2');if(!F.pokerTaken){L(130,78,128,100,'3');P(128,100,'4')}L(133,78,135,100,'3');
    bookshelf(226,10,60,94,5,(s,x)=>s===1&&x>=256&&x<268);if(!F.liberTaken){box(258,31,8,14,'0nopq');R(260,35,4,1,'r');R(261,37,2,3,'q')}
    desk(136,82,82,24);R(200,79,8,3,'y');R(203,72,2,7,'y');R(196,66,16,6,'o');R(196,66,16,1,'q');R(197,71,14,1,'n');
    if(!F.journalTaken){R(148,79,14,3,'k');R(149,78,12,1,'7');P(155,78,'k')}R(160,80,10,2,'6');L(188,79,192,74,'7');R(185,79,3,3,'0');
    box(170,73,18,9,F.pz_box?'0fgcd':MAHO);R(172,76,14,1,'y');P(179,75,'z');if(F.pz_box){R(170,70,18,3,'b');R(171,70,16,1,'d')}
    door(292,30,24,74,{left:true});},
  over(){flame(118,49,1);fireAnim(84,100,32,99,1)},
  hs:[
    H('journal',"uncle's journal",146,76,18,6,{vis:()=>!F.journalTaken,walk:[156,116],look:'A leather journal lies open on the desk.',take(){F.journalTaken=1;give('journal');say('You take the journal. The last pages are a frantic mess. You read what you can.',
      '"Oct 3rd. Josiah broke the Elder Sign into five pieces and hid them in his contraptions throughout this house. I have found where some of them must be."',
      '"Oct 9th. My own puzzle box holds the first piece. I keep forgetting the order of its dials, but Josiah\'s door remembers: the colours above it, read left to right."',
      '"Oct 12th. The tide-voices call louder each night. The cellar door is Josiah\'s last lock. Silas will not open it until all five pieces are found."',
      '"Oct 13th. It is calling me by name. If anyone reads this, find the Sign. Find the Words. Bind it."','(You can Look at the journal anytime to read your own notes on what to do next.)')}}),
    H('pbox','puzzle box',168,70,22,13,{walk:[178,116],zoom:'box',look:'An intricate puzzle box of dark wood and brass, the size of a cigar case. Your uncle\'s handiwork, or Josiah\'s.'}),
    H('lamp','desk lamp',194,64,18,18,{walk:[204,116],look:"A green banker's lamp. Dead, like every light in the house.",use(){say('Click. Nothing. The storm took the lines down.')}}),
    H('liber','strange book',256,29,12,18,{vis:()=>!F.liberTaken,walk:[260,116],look:'One spine is unlike the others: green-black, unlabeled, damp to the eye.',take(){F.liberTaken=1;give('liber');say('You pull the book free. It is cold, and faintly damp, like something fished from the sea.','LIBER IGNOTVM, says the cover. Inside: page after page of letters arranged in no language you know.')}}),
    H('shelf','bookshelf',226,10,60,94,{walk:[256,116],look:"Folklore, coastal histories, tide tables, and three different books titled 'On the Binding of Deep Things'.",take(){say('There are hundreds. One spine stands out, on the second shelf.')}}),
    H('poker','fire poker',126,76,10,28,{vis:()=>!F.pokerTaken,walk:[132,116],look:'A stand of fire irons. The poker has a stout hooked end.',take(){F.pokerTaken=1;give('poker');say('You take the poker. It is reassuringly heavy.')}}),
    H('photo','photograph',86,46,16,11,{walk:[96,116],look:'A photograph of your uncle and a man in an oilskin coat, holding up a fish with too many eyes. "With Silas, 1919."'}),
    H('skull','skull',105,47,9,9,{walk:[108,116],look:'A human skull, used as a paperweight. Very Elias. You hope it was purchased.'}),
    H('fire','fireplace',70,56,60,48,{walk:[100,116],look:'The fire is still burning. Someone fed it not long ago.',use(){say('You warm your hands. It helps, a little.')}}),
    H('window','window',12,10,52,62,{walk:[40,116],look(){flash=12;setTimeout(thunder,250);say('Lightning splits the sky. For an instant you see the rocks below the cliff.','A figure stands on them, far too tall, facing the house. Then darkness.');hurt(5,'window')},use(){say('Rusted shut. Just as well.')}}),
    H('desk','desk',136,82,82,24,{walk:[176,116],look:"Your uncle's desk. Tide tables, maps of the coast, and a dozen sketches of a five-pointed star."}),
    H('door','door to foyer',292,30,24,74,{walk:[302,118],arrow:'up',exit:['foyer',21,116,1],look:'It leads to the foyer.'}),
  ]};

ROOMS.foyer={name:'Grand Foyer',floor:'Ground Floor',amb:.27,storm:1,seed:21,walk:[10,236,108,140],
  slights:[{x:145,y:22,r:70,i:.35}],lights:()=>[{x:228,y:44,r:46,i:.45+Math.sin(t*.2)*.04,warm:1},{x:104,y:58,r:28,i:.25,warm:1}],
  draw(){wallpaper(0,5,320,63,STRIPE,'o','p','n');crown(0,MAHO);wainscot(68,104,MAHO);floorCheck(104,'5','1',14);
    door(8,30,26,74,{left:false});door(44,30,26,74);clock(82,24);
    box(116,10,58,24,MAHO);E(145,32,26,20,'0');for(let y=13;y<32;y++){const w=Math.round(Math.sqrt(Math.max(0,1-((y-32)/19)**2))*24);
      for(let x=145-w;x<=145+w;x++){const a=Math.atan2(32-y,x-145),seg=Math.min(3,Math.floor((Math.PI-a)/(Math.PI/4)));R(x,y,1,1,['t','l','o','x'][seg])}}
    [[132,22,'v'],[141,18,'m'],[150,18,'q'],[159,22,'z']].forEach(([x,y,c])=>R(x,y,3,3,c));for(let k=0;k<=4;k++){const a=Math.PI*k/4;L(145,32,145+Math.cos(a)*24,32-Math.sin(a)*19,'0')}
    SPR.fan_moon=["..00.",".0w0.","0w0..","0w0..",".0w0.","..00."];
    R(116,32,58,2,'a');door(120,34,24,70,{left:false});door(146,34,24,70,{left:true});
    R(178,28,2,76,'a');R(174,102,10,2,'a');R(174,32,10,26,'S');R(174,32,2,26,'R');R(176,26,6,4,'1');
    door(196,30,26,74);S_('vase',224,92);
    sconce(228,44);stairsUp(238,104,10,8,7,true);chandelier(145,12);},
  over(){flame(228,40);flame(104,56);[[132,24],[141,19],[150,19],[159,24]].forEach(([x,y],k)=>SYMH(BOXSYM[k],x+1,y+1,9,BOXHEX[k]))},
  hs:[
    H('clock','grandfather clock',80,22,24,82,{walk:[92,112],zoom:'clock',look:()=>say(F.pz_clock?'The pendulum case hangs open. The clock is silent.':'A towering grandfather clock with a moon-phase dial. It stopped at a few minutes to midnight. A small brass plate reads: "I open at the turning of the tide."')}),
    H('fan','fanlight',116,10,58,24,{walk:[145,112],zoom:'fanlight',look(){F.sawFan=1;say('Stained glass above the front door, in four colours. Left to right: a blue crescent MOON, a red STAR, a green WAVE, and a gold EYE.')}}),
    H('front','front door',118,34,54,70,{walk:[145,112],arrow:'up',exit:['garden',28,116,1],look:'The great front doors. The storm pushes at them.'}),
    H('coat','coat stand',172,26,14,78,{walk:[180,112],look:"Your uncle's overcoat. The pockets are full of wet sand and small white shells.",take(){say('It reeks of the sea. You leave it.')}}),
    H('sdoor','study door',8,30,26,74,{walk:[21,112],arrow:'up',exit:['study',300,122,-1],look:'The study, where you came in.'}),
    H('ddoor','den door',44,30,26,74,{walk:[57,112],arrow:'up',exit:['den',21,118,1],look:'A door to the den.'}),
    H('dining','dining-room door',196,30,26,74,{walk:[209,112],arrow:'up',exit:['dining',21,118,1],look:'The dining room.'}),
    H('stairs','staircase',238,24,82,80,{walk:[234,110],arrow:'up',exit:['landing2',26,120,1],look:'A broad staircase climbs to the upper floor.'}),
    H('chand','chandelier',130,0,30,20,{walk:[145,112],look:'An iron chandelier, its candles unlit. It sways slightly, though there is no draught.'}),
  ]};
function BM_star(x,y){SPR.fan_star=[".0.",".l.","lml",".l.","l.l"];S_('fan_star',x,y)}
function BM_wave(x,y){SPR.fan_wave=[".....","0q0q.","q.q.q","....."];S_('fan_wave',x,y)}
function BM_eye(x,y){SPR.fan_eye=[".zzz.","z.0.z",".zzz."];S_('fan_eye',x-1,y)}

ROOMS.den={name:'The Den',floor:'Ground Floor',amb:.26,seed:31,walk:[12,300,112,140],
  lights:()=>[{x:73,y:96,r:72+Math.sin(t*.27)*3,i:.65,warm:1},{x:207,y:30,r:28,i:F.pz_piano&&!F.frag5?.4:0,warm:.3}],
  draw(){wallpaper(0,5,320,65,STRIPE,'k','l','j');crown(0,MAHO);wainscot(70,104,DWOOD);floorPlanks(104,MAHO);rug(70,114,180,24,GRN,GOLD);
    door(8,30,26,74);fireplace(46,62,54,42);box(50,40,46,16,MAHO);S_('fish',57,42);R(64,54,18,2,'y');
    armchair(104,68,GRN);tideChart(138,24);
    if(F.pz_piano){R(186,12,40,32,'0');inset(187,13,38,30,'0abcd');R(190,16,32,24,'0');if(!F.frag5){S_('i_frags',199,21)}}else{R(186,12,40,32,'a');bevel(187,13,38,30,DWOOD);inset(191,17,30,22,DWOOD)}
    piano(176,48,62,56);R(178,44,2,6,'7');R(234,44,2,6,'7');
    cabinet(248,42,42,62,MAHO,true);box(262,78,14,8,GOLD);for(let i=0;i<4;i++)R(264+i*3,80,2,4,'0');
    R(296,60,20,44,'a');bevel(297,61,18,42,MAHO);S_('globe',300,50)},
  over(){fireAnim(56,100,32,99,1);flame(179,43);flame(235,43)},
  hs:[
    H('door','door to foyer',8,30,26,74,{walk:[21,116],arrow:'up',exit:['foyer',57,112,1],look:'Back to the foyer.'}),
    H('fish','mounted fish',50,38,46,18,{walk:[73,116],look(){say('A mounted fish on a plaque: "Caught off Devil Reef, 1871." It has three eyes in a row, and teeth like a man\'s.','The middle eye follows you.');hurt(4,'fish')}}),
    H('fire','fireplace',42,56,62,48,{walk:[73,116],look:'A cheerful fire. Too cheerful. Nobody lit it that you know of.'}),
    H('chair','armchair',102,66,32,36,{walk:[118,116],look:'A cracked green leather armchair, shaped by years of your uncle.',use(){say('You sit for a moment. The leather is still warm, as if someone just stood up.')}}),
    H('tide','tide chart',136,22,36,30,{walk:[154,116],look(){F.sawTide=1;say('A tide chart for Greywater Harbor, October 1924. One line is circled in red ink:','"OCT 14 — HIGH 9:47 PM — LOW 3:33 AM — TIDE TURNS"','Beneath it, in your uncle\'s hand: "Josiah\'s hour."')}}),
    H('panel','secret niche',186,12,40,32,{vis:()=>F.pz_piano&&!F.frag5,walk:[207,116],look:'A hidden niche above the piano. Something grey glints inside.',take(){F.frag5=1;addFrag('Right Foot');dirty=true;save()}}),
    H('piano','upright piano',176,44,62,60,{walk:[207,116],zoom:'piano',look:'An upright piano, black lacquer gone cloudy with salt air. A carved panel above it has no visible purpose.'}),
    H('cab','liquor cabinet',246,38,46,66,{walk:[269,116],zoom:'lock',look:()=>say(F.pz_lock?'The cabinet stands open.':'A glass-fronted liquor cabinet. The doors are held shut by a brass letter lock with four wheels. A plaque above it bears a riddle.')}),
    H('globe','globe',296,48,20,56,{walk:[300,116],look:'A terrestrial globe. Someone has circled a spot off the coast of Greywater in red ink and written "HERE IT SLEEPS".'}),
  ]};

ROOMS.dining={name:'Dining Room',floor:'Ground Floor',amb:.24,storm:1,seed:41,walk:[12,300,112,140],
  slights:[{x:114,y:40,r:70,i:.3}],
  lights:()=>{const n=F.pz_candles?25:(F.cgrid?F.cgrid.filter(Boolean).length:9);return[{x:185,y:62,r:40+n*1.6,i:.2+n*.018,warm:1}]},
  draw(){wallpaper(0,5,320,65,DAMASK,'t','u','v');crown(0,MAHO);wainscot(70,104,MAHO);floorPlanks(104,WOOD);
    door(8,30,26,74);portrait(44,14,34,46,{bg:'o',skin:'h',hair:'4',beard:'5',coat:'1'});R(52,62,18,3,'y');
    nightWin(96,18,36,46,{moon:0,trees:1,curtain:GRN});chandelier(185,10);
    chairSide(110,74,MAHO,RED);table(122,84,116,20,MAHO,PORC);chairSide(242,74,MAHO,RED,true);
    for(let i=0;i<4;i++){R(138+i*24,82,8,2,'6');P(141+i*24,82,'7')}
    R(183,66,4,18,'y');R(184,66,1,18,'z');R(172,82,26,2,'y');R(173,82,24,1,'z');R(170,50,30,2,'y');for(let gx=0;gx<5;gx++)R(173+gx*6,50,1,16,'x');
    for(let gy=0;gy<5;gy++)for(let gx=0;gx<5;gx++)R(172+gx*6,51+gy*3,2,2,'7');
    box(244,66,44,38,MAHO);R(242,64,48,3,'a');R(242,64,48,1,'e');inset(247,70,38,8,MAHO);R(264,73,4,1,'z');inset(247,82,18,18,MAHO);inset(267,82,18,18,MAHO);
    if(F.pz_candles){R(247,70,38,8,'0');R(248,71,36,2,'a')}S_('vase',262,55);
    door(294,30,22,74,{porthole:1,left:true})},
  over(){const gr=F.pz_candles?Array(25).fill(1):(F.cgrid||[]);for(let gy=0;gy<5;gy++)for(let gx=0;gx<5;gx++)if(gr[gy*5+gx])flame(172+gx*6,50+gy*3)},
  hs:[
    H('door','door to foyer',8,30,26,74,{walk:[21,116],arrow:'up',exit:['foyer',209,112,1],look:'Back to the foyer.'}),
    H('portrait','portrait',44,14,34,52,{walk:[61,116],look(){say('A grim man with a grey beard and pale, wet-looking eyes. The plaque: "JOSIAH MARSH, 1802–1871. BUILDER. CLOCKMAKER."','Beneath, carved smaller: "ALL THINGS IN THEIR ORDER."')}}),
    H('window','window',92,14,44,54,{walk:[114,116],look:'Rain streams down the glass. Beyond: black pines, and the sound of the sea.'}),
    H('cand','candle-tree',168,46,36,40,{walk:[185,116],zoom:'candles',look:'A brass candle-tree with twenty-five candles set in a square grid of five by five. A Josiah Marsh oddity. Some candles are lit.'}),
    H('table','dining table',112,80,140,24,{walk:[160,116],look:'The table is laid for six, but dust lies thick on the plates. One setting is clean. Recently used.'}),
    H('side','sideboard',244,62,44,42,{walk:[266,116],look:()=>say(F.pz_candles?'The sideboard\'s secret drawer stands open, and empty.':'A heavy mahogany sideboard. The top drawer has no handle and no keyhole. It must open some other way.'),use(){say(F.pz_candles?'Empty now.':'It will not open. There\'s no handle, no keyhole.')}}),
    H('kdoor','kitchen door',294,30,22,74,{walk:[304,118],arrow:'up',exit:['kitchen',22,118,1],look:'A swinging door with a porthole window. The kitchen.'}),
  ]};

ROOMS.kitchen={name:'Kitchen',floor:'Ground Floor',amb:.3,storm:1,seed:51,walk:[12,300,112,140],
  slights:[{x:283,y:50,r:60,i:.3}],lights:()=>[{x:63,y:96,r:30,i:.3+Math.sin(t*.2)*.05,warm:1}],
  draw(){R(0,5,320,65,'7');tile(0,5,320,65,SUBWAY,{l:'6',d:'4'});crown(0,'0345'+'6');wainscot(70,104,OLIVE);floorCheck(104,'6','2',12);
    door(8,30,24,74,{porthole:1});stove(40,56);
    box(92,70,58,34,OLIVE);R(90,68,62,3,'5');R(90,68,62,1,'6');inset(96,76,22,24,OLIVE);inset(122,76,24,24,OLIVE);
    R(104,52,4,16,'1');R(105,52,1,16,'3');R(100,50,10,4,'1');R(108,56,8,2,'2');L(102,50,96,40,'2');L(103,50,97,40,'3');R(95,38,3,3,'2');
    R(122,62,9,7,'0');R(123,63,7,5,'C');R(124,63,2,5,'D');R(134,60,12,9,'0');R(135,61,10,7,'B');R(136,61,2,7,'C');
    R(128,36,16,12,'0');R(129,37,14,10,'7');for(let i=0;i<4;i++)R(131,39+i*2,9,1,'4');P(136,36,'l');
    box(156,42,28,38,MAHO);R(159,46,22,30,F.pz_jugs?'0':'a');if(!F.pz_jugs){for(let i=0;i<5;i++)R(159,48+i*6,22,1,'b')}else if(!F.gearSTaken)S_('i_gearS',162,56);
    L(187,10,187,F.pz_jugs?68:46,'K');box(183,F.pz_jugs?68:46,9,10,IRON);
    R(196,18,48,3,'c');R(196,18,48,1,'d');S_('jar1',198,10);S_('jar2',205,10);S_('jar1',212,10);S_('bottle',224,11);S_('jar2',232,10);
    door(206,30,24,74,{lock:!F.cellarOpen});R(196,12,60,2,'0');
    for(let i=0;i<5;i++){R(98+i*10,2,1,8,'2');E(98+i*10,12,3,3,'1');E(98+i*10,11,3,2,'3')}R(94,2,52,2,'2');
    door(268,30,28,74,{left:true});R(272,36,20,22,'0');R(273,37,18,20,'s');R(282,37,1,20,'0');R(273,47,18,1,'0');curRoom.wins.push([273,37,18,20])},
  over(){if(t%40<20)P(60,98,'m');P(64,98,'l')},
  hs:[
    H('door','door to dining room',8,30,24,74,{walk:[20,116],arrow:'up',exit:['dining',304,118,-1],look:'Back to the dining room.'}),
    H('stove','stove',38,54,50,50,{walk:[63,116],look:'A cast-iron range. The firebox still holds a few red embers.',use(){say('A pot of something has dried to black glue on the hob. You leave it.')}}),
    H('recipe','recipe card',126,34,20,16,{walk:[136,116],look(){say('A card in a woman\'s hand, pinned above the sink: "Abigail\'s chowder. EXACTLY FOUR PINTS of water, no more, no less. Josiah\'s jugs only: they hold three and five."','A later note in a man\'s hand: "And the lift shall rise."')}}),
    H('jugs','pump and jugs',90,36,62,34,{walk:[120,116],zoom:'jugs',look:'A hand pump over a soapstone sink. Beside it: two tin jugs, marked III and V.'}),
    H('dumb','dumbwaiter',154,40,32,42,{walk:[170,116],look:()=>say(F.pz_jugs?(F.gearSTaken?'The dumbwaiter is empty.':'The dumbwaiter has risen. On its shelf sits a small brass gear.'):'A dumbwaiter hatch. The car is stuck below. Its rope runs to a counterweight bucket that hangs empty.'),
      take(){if(F.pz_jugs&&!F.gearSTaken){F.gearSTaken=1;give('gearS');dirty=true;say('You take the small brass gear.')}else say('Nothing to take.')}}),
    H('bucket','counterweight bucket',182,44,12,36,{walk:[188,116],zoom:'jugs',look:'An iron bucket on the dumbwaiter rope. Scratched inside: a line, and the number IV.'}),
    H('shelf','shelf',196,8,48,14,{walk:[220,116],look:'Jars of pickled things. One jar holds something that is definitely not a vegetable.'}),
    H('cellar','cellar door',206,30,24,74,{walk:[218,116],arrow:'down',look:()=>say(F.cellarOpen?'Stone steps lead down into utter darkness.':'A heavy door with an iron padlock. The cellar.'),
      exit(){if(!F.cellarOpen)return say(lockedMsg('cellar door'));if(!F.lit)return say('It is pitch black down there. You need a lit lantern.');go('cellar',40,124,1)},
      useItem(i){if(i==='cellarkey'){F.cellarOpen=1;take('cellarkey');dirty=true;clunk();save();return say('The key grinds. The padlock falls away. Cold air breathes up from below, smelling of salt and rot.')}return false}}),
    H('back','back door',268,30,28,74,{walk:[282,118],arrow:'up',exit:['garden',81,114,1],look:'The back door, out to the garden.'}),
  ]};

/* ================= GROUNDS ================= */
function grassGround(y0){R(0,y0,320,144-y0,'n');dith(0,y0,320,144-y0,'n','o',.35);noise(0,y0+2,320,144-y0,'p',.04);for(let i=0;i<120;i++){const x=ri(0,319),y=ri(y0+2,143);R(x,y-2,1,2,'o');P(x,y-2,'p')}}
ROOMS.garden={name:'The Garden',floor:'Grounds',amb:.42,storm:1,seed:61,walk:[16,312,106,140],
  slights:[{x:52,y:28,r:22,i:.4,warm:1}],
  enter(){if(!F.v2_garden){F.v2_garden=1;say('Rain lashes the cliff top. An old man stands near the garden wall, smoking a pipe in the downpour as if it were a summer evening.')}},
  draw(){nightSky(60);moon(250,22);cloud(190,26,100);cloud(150,12,60);seaBand(56,36);for(let y=57;y<92;y+=2)R(247+((y*7)%5),y,4,1,'5');
    houseFacade(0,104);R(0,0,108,4,'1');for(let i=0;i<8;i++)R(0,i,108-i*2,1,'1');
    door(14,48,26,58);R(44,18,16,22,'0');R(45,19,14,20,'z');dith(45,19,14,20,'z','y',.4);R(52,19,1,20,'0');R(45,29,14,1,'0');R(70,18,16,22,'0');R(71,19,14,20,'s');R(78,19,1,20,'0');
    door(72,56,22,50,{left:true});R(75,60,16,12,'0');R(76,61,14,10,'s');curRoom.wins.push([71,19,14,20],[76,61,14,10]);
    grassGround(92);for(let i=0;i<9;i++)E(48+i*30,120+Math.round(Math.sin(i)*4),7,2,'3');
    well(120,76);if(!F.crankTaken){R(137,80,3,3,'2')}
    shed(170,42);if(!F.lanternTaken){R(201,72,5,1,'2');R(201,73,5,7,'J');R(202,74,3,4,'B');P(203,71,'4')}
    R(300,92,20,52,'n');for(let y=88;y<106;y+=2)R(296,y,24,1,'3')},
  over(){S_('silas',254,93);for(let i=0;i<3;i++)P(250+Math.sin(t/25+i)*2,89-i*3-((t/10)%3),'4')},
  front(){for(let i=0;i<80;i++){const x=((i*53-t*1.5)%340+340)%340-10,y=(i*37+t*5)%150;R(x,y,1,3,'u');P(x-1,y+3,'t')}},
  hs:[
    H('silas','Silas',252,88,18,36,{walk:[238,124],look:'An old man in a yellow oilskin, pipe clenched in his teeth. He watches the sea, not you.',
      talk(){S.dialog=silasDialog;if(!F.metSilas){F.metSilas=1;say('"Evening," the old man says, without turning. "You\'ll be the Professor\'s kin. Took your time."')}},
      useItem(i){if(i==='frags'){if(F.frags>=5){S.dialog=silasDialog;return say('"Ask me for the key, then."')}return say(`"That's ${F.frags} of five. Josiah hid the rest well."`)}if(i==='whisky')return say('"Not while I\'m working," Silas says, and looks at the bottle longer than he needs to.');return say('"Don\'t want it."')}}),
    H('fdoor','front door',14,48,26,58,{walk:[27,112],arrow:'up',exit:['foyer',145,112,1],look:'The front door of the house.'}),
    H('kdoor','kitchen door',72,56,22,50,{walk:[83,112],arrow:'up',exit:['kitchen',282,118,-1],look:'A side door into the kitchen.'}),
    H('lwin','lit window',44,18,16,22,{walk:[52,112],look(){say('A candle burns in a window on the third floor, high above. A small pale face is pressed against the glass.','You blink, and the window is empty.');hurt(4,'litwin')}}),
    H('well','well',116,56,44,52,{walk:[138,114],look(){say('An old stone well. A rope runs down into the dark. You lean over the rim.','Far below, under the slap of water, something like many voices singing.');hurt(5,'well')},
      use(){if(F.crankTaken)return say('The bucket is empty now. You let it drop back down.');F.crankTaken=1;give('crank');creak();say('You haul on the rope. It comes up slowly, heavy and wet.','In the bucket, wrapped in oilcloth: a small iron crank handle. Something has gnawed the cloth.')},
      take(){ROOMS.garden.hs.find(h=>h.id==='well').use()}}),
    H('lantern','oil lantern',198,68,12,14,{vis:()=>!F.lanternTaken,walk:[205,112],look:'An oil lantern hangs from a hook inside the shed. It sloshes. There is oil in it.',take(){F.lanternTaken=1;give('lantern');dirty=true;say('You take the lantern.')}}),
    H('shed','shed',170,38,60,62,{walk:[205,112],look:'A tool shed. The door hangs open on one hinge.',use(){say(F.lanternTaken?'Rusted tools, nets, a coil of rope.':'Among the rusted tools hangs an oil lantern.')}}),
    H('sea','the sea',110,52,190,40,{walk:[220,110],look:'The Atlantic churns black. Out past the point, the water lies strangely calm, in a perfect circle.'}),
    H('path','path to the cliff',296,86,24,58,{walk:[312,124],arrow:'right',exit:['graves',26,124,1],look:'A muddy path leads along the cliff to the family plot.'}),
  ]};
ROOMS.graves={name:'Family Plot',floor:'Grounds',amb:.42,storm:1,seed:71,walk:[12,262,108,140],
  draw(){nightSky(64);moon(70,20);cloud(40,30,80);cloud(200,18,90);seaBand(60,32);grassGround(92);cliffEdge(270,92);
    R(24,36,7,62,'4');R(24,36,2,62,'5');R(30,36,1,62,'3');L(27,48,8,28,'4');L(28,46,48,22,'4');L(10,32,3,24,'4');L(46,24,54,16,'4');L(28,62,42,52,'4');L(8,28,2,30,'4');R(20,96,16,3,'3');
    headstone(96,52,22,46,'obelisk');headstone(146,66,24,32,'plain');headstone(192,76,18,22,'angel');headstone(230,80,14,18,'plain');headstone(66,82,14,16,'plain');
    R(50,96,210,1,'1');for(let x=52;x<260;x+=6){R(x,82,1,15,'1');P(x,81,'3')}R(50,86,210,1,'1')},
  front(){for(let i=0;i<80;i++){const x=((i*53-t*1.5)%340+340)%340-10,y=(i*37+t*5)%150;R(x,y,1,3,'u')}},
  hs:[
    H('josiah','obelisk',94,48,28,52,{walk:[108,112],look:'A granite obelisk: "JOSIAH MARSH. 1802 – 1871. ALL THINGS IN THEIR ORDER." The ground before it is sunken, as if the coffin below were empty.'}),
    H('abigail','headstone',144,62,28,38,{walk:[158,112],look:'"ABIGAIL MARSH. BELOVED WIFE. BORN 1811 – DIED 1840. TAKEN BY THE SEA."'}),
    H('ruth','small headstone',188,66,24,34,{walk:[200,112],look(){say('A small stone with a weeping angel: "RUTH MARSH. BORN 1836 – DIED 1844. SHE SINGS STILL."','Fresh flowers lie on it. Wildflowers, bound with a child\'s ribbon.');hurt(3,'ruthgrave')}}),
    H('old','old stones',62,78,20,22,{walk:[72,112],look:'Older stones, too weathered to read. One shows a carved star with an eye.'}),
    H('old2','weathered stone',228,76,18,24,{walk:[236,112],look:'"E.M." is scratched into this blank stone, recently. Your uncle\'s initials. Waiting.'}),
    H('cliff','cliff edge',266,88,54,56,{walk:[262,128],look:'A sheer drop to the rocks.',use(){say('You step back from the edge. Your legs are shaking.')}}),
    H('sea','the sea',0,54,320,36,{walk:[200,110],look(){say('From here you can see it clearly: a circle of calm water off the point, a hundred yards wide. Something pale turns over beneath it.');hurt(4,'seacircle')}}),
    H('back','path back',0,90,14,54,{walk:[14,124],arrow:'left',exit:['garden',300,122,-1],look:'Back to the garden.'}),
  ]};

/* ================= SECOND FLOOR ================= */
ROOMS.landing2={name:'Upper Hall',floor:'Second Floor',amb:.24,seed:81,walk:[30,304,112,140],
  lights:()=>[{x:88,y:52,r:42,i:.45+Math.sin(t*.21)*.04,warm:1},{x:214,y:52,r:42,i:.45+Math.sin(t*.17)*.04,warm:1}],
  draw(){wallpaper(0,5,320,65,FLEUR,'R','S','W');crown(0,MAHO);wainscot(70,104,DWOOD);floorPlanks(104,WOOD);rug(40,116,260,14,RED,GOLD);
    stairsDown(4,66,32,38);door(52,30,24,74,{lock:!F.masterOpen});door(96,30,24,74);frame(132,22,40,30);vgrad(136,26,32,22,'t','A');R(136,40,32,8,'B');for(let i=0;i<32;i+=4)R(136+i,40+((i*3)%3),3,1,'C');E(152,43,3,1,'z');
    door(182,30,24,74);door(222,30,24,74,{lock:!F.gameOpen});door(270,30,24,74,{lock:!F.atticOpen,plate:1});sconce(88,52);sconce(214,52);S_('vase',254,92);R(250,100,14,4,'b')},
  over(){flame(88,48);flame(214,48)},
  hs:[
    H('down','stairs down',2,46,40,64,{walk:[30,118],arrow:'down',exit:['foyer',232,112,-1],look:'The staircase down to the foyer.'}),
    H('master','master bedroom door',52,30,24,74,{walk:[64,114],arrow:'up',look:'Your uncle\'s bedroom. A brass plate: "E.M."',exit(){if(!F.masterOpen)return say(lockedMsg('door'));go('master',22,118,1)},useItem(i){if(i==='bedkey'){F.masterOpen=1;take('bedkey');dirty=true;clunk();save();return say('The iron key turns stiffly. The master bedroom is unlocked.')}return false}}),
    H('guest','guest bedroom door',96,30,24,74,{walk:[108,114],arrow:'up',exit:['guest',22,118,1],look:'The guest bedroom.'}),
    H('paint','seascape',132,22,40,30,{walk:[152,114],look(){say('A painting of the sea at night. In the waves, if you look long enough, there is an eye. Each time you look, it is closer to the surface.');hurt(3,'seascape')}}),
    H('bath','bathroom door',182,30,24,74,{walk:[194,114],arrow:'up',exit:['bath2',22,118,1],look:'The upstairs bathroom.'}),
    H('game','game room door',222,30,24,74,{walk:[234,114],arrow:'up',look:'The game room. A chess knight is carved into the door.',exit(){if(!F.gameOpen)return say(lockedMsg('game room door'));go('gameroom',22,118,1)},useItem(i){if(i==='gamekey'){F.gameOpen=1;take('gamekey');dirty=true;clunk();save();return say('The silver key slides in like it was waiting. The game room is unlocked.')}return false}}),
    H('attic','attic door',270,30,24,74,{walk:[282,114],arrow:'up',look:'A narrow door with a brass plate: "ATTIC". Beyond it, a steep stair climbs to the third floor.',exit(){if(!F.atticOpen)return say(lockedMsg('attic door'));go('landing3',30,122,1)},useItem(i){if(i==='attickey'){F.atticOpen=1;take('attickey');dirty=true;clunk();save();return say('The brass key turns. Above, something small runs across the floorboards.')}return false}}),
  ]};

ROOMS.master={name:"Elias's Bedroom",floor:'Second Floor',amb:.27,storm:1,seed:91,walk:[12,300,112,140],
  slights:[{x:292,y:46,r:70,i:.3}],lights:()=>[{x:222,y:76,r:36,i:.4+Math.sin(t*.22)*.04,warm:1}],
  draw(){wallpaper(0,5,320,65,STRIPE,'t','u','s');crown(0,MAHO);wainscot(70,104,MAHO);floorPlanks(104,WOOD);rug(90,116,150,22,BLU,GOLD);
    door(8,30,24,74);wardrobe(40,28,38,76);nightstand(92,84);bed(114,72,94,30,BLU);nightstand(212,84);R(221,78,2,6,'7');R(214,82,6,2,'6');R(226,82,4,1,'4');R(230,82,4,1,'4');P(229,82,'5');
    if(F.paintOpen){box(234,22,32,32,IRON);E(250,38,9,9,'0');E(250,38,8,8,'2');E(250,38,6,6,'3');R(249,30,2,4,'6');R(262,34,2,8,'z');if(F.pz_safe){R(236,24,28,28,'0');R(238,26,24,24,'1')}R(266,20,4,36,'y');}
    else{frame(232,20,36,36);vgrad(236,24,28,28,'C','A');for(let i=0;i<28;i+=3)R(236+i,40+(i%4),3,1,'D');R(248,30,6,8,'6');R(246,38,10,2,'4')}
    nightWin(280,24,26,44,{moon:1,curtain:BLU})},
  over(){flame(221,77)},
  hs:[
    H('door','door to hall',8,30,24,74,{walk:[20,116],arrow:'up',exit:['landing2',64,114,1],look:'Back to the upper hall.'}),
    H('ward','wardrobe',40,26,38,78,{walk:[59,116],look:"Your uncle's tweed suits, all smelling of brine. In one pocket: a ticket stub for the Greywater ferry, dated the day he vanished. One way."}),
    H('bed','bed',112,46,98,60,{walk:[160,116],look(){say('The bed has not been slept in. The pillow is soaked through with seawater. There is sand between the sheets.');hurt(3,'bed')}}),
    H('note','note on nightstand',212,78,22,8,{walk:[222,116],look(){F.sawSafeNote=1;say('A note in your uncle\'s handwriting, under his spectacles:','"Safe: I kept Josiah\'s combination. The ages of those the sea took, mother first, then child. Two digits each."')}}),
    H('stand','nightstand',90,82,22,22,{walk:[100,116],look:'A nightstand. The drawer holds aspirin, a rosary, and a revolver with no bullets.'}),
    H('paint','painting',232,18,38,40,{vis:()=>!F.paintOpen,walk:[250,116],look:'A small seascape in a gilt frame. It hangs slightly crooked.',use(){F.paintOpen=1;dirty=true;creak();say('The painting swings out on hidden hinges. Behind it: a small iron safe with a dial.')},take(){ROOMS.master.hs.find(h=>h.id==='paint').use()}}),
    H('safe','wall safe',232,20,38,36,{vis:()=>F.paintOpen,walk:[250,116],zoom:'safe',look:()=>say(F.pz_safe?'The safe is open and empty.':'A small iron safe with four number wheels.')}),
    H('window','window',276,20,34,52,{walk:[290,116],look:'From here you can see the family plot on the cliff. A small figure in white stands among the stones.'}),
  ]};

ROOMS.guest={name:'Guest Bedroom',floor:'Second Floor',amb:.25,storm:1,seed:101,walk:[12,300,112,140],
  slights:[{x:300,y:46,r:60,i:.3}],lights:()=>[{x:172,y:58,r:34,i:.35,warm:1}],
  draw(){wallpaper(0,5,320,65,FLEUR,'T','U','H');crown(0,MAHO);wainscot(70,104,DWOOD);floorPlanks(104,WOOD);rug(40,118,120,18,PURP,GOLD);
    door(8,30,24,74);R(44,8,3,96,'b');R(117,8,3,96,'b');R(42,6,80,4,'c');R(42,6,80,1,'e');drape(47,10,10,60,PURP);drape(107,10,10,60,PURP);bed(52,72,62,30,PURP);
    mirror(158,22,28,34);table(150,74,44,30,MAHO);R(146,70,52,4,'c');R(146,70,52,1,'e');box(162,64,16,7,'0fgcd');R(164,66,12,1,'z');P(170,65,'Z');R(186,64,2,6,'7');S_('vase',150,61);
    wardrobe(206,28,36,76,MAHO);nightWin(290,24,22,42,{moon:0,curtain:PURP})},
  over(){flame(186,63);const a=Math.sin(t*.05)*2;const x=258,y=104;L(x+a,y-30,x+a+2,y-6,'b');L(x+a+1,y-30,x+a+3,y-6,'c');R(x+a+2,y-14,18,3,'c');R(x+a+2,y-14,18,1,'d');L(x+a+18,y-14,x+a+19,y-4,'b');
    for(let i=0;i<24;i++){const yy=y-2+Math.round(a*(i-12)/24*1.5);P(x-2+i,yy+Math.round(((i-12)**2)/40),'a')}},
  hs:[
    H('door','door to hall',8,30,24,74,{walk:[20,116],arrow:'up',exit:['landing2',108,114,1],look:'Back to the upper hall.'}),
    H('bed','canopy bed',42,6,80,98,{walk:[82,116],look:'A canopy bed in faded purple. The coverlet is turned down for a guest. There is a small damp handprint on the pillow.'}),
    H('mirror','mirror',156,20,32,40,{walk:[172,116],look(){say('You see yourself in the mirror, pale and soaked. Behind you, a woman in a grey dress stands by the window.','You turn. No one. When you look back, your reflection is the only one.');hurt(5,'guestmirror')}}),
    H('jbox','jewelry box',160,62,20,10,{walk:[172,116],zoom:'rings',look:'A jewelry box with three concentric brass rings set into its lid. Each ring bears eight engraved symbols.'}),
    H('ward','wardrobe',206,26,36,78,{walk:[224,116],look(){say('Women\'s clothes from another century. A grey dress, still damp at the hem.','In its pocket, a folded note: "Josiah, if you love me, you will never wake it again. Let our daughter\'s song be the only music in this house. - A."')}}),
    H('rock','rocking chair',252,70,26,36,{walk:[262,116],look(){say('A rocking chair. It is rocking, gently, steadily, though no one is in it.');hurt(4,'rocker')},use(){say('You put out a hand and stop it. The moment you let go, it begins again.')}}),
    H('window','window',284,18,34,54,{walk:[300,116],look:'Rain. The pines bow in the wind.'}),
  ]};

ROOMS.bath2={name:'Bathroom',floor:'Second Floor',amb:.28,storm:1,seed:111,walk:[12,300,112,140],
  slights:[{x:288,y:28,r:50,i:.3}],
  draw(){R(0,5,320,59,'7');tile(0,5,320,59,SUBWAY,{l:'6',d:'5'});crown(0,'0345'+'6');R(0,64,320,40,'p');tile(0,64,320,40,["qqqqqqqo","qpppppqo","qpppppqo","qpppppqo","qpppppqo","qqqqqqqo","oooooooo","oooooooo"],{q:'q',p:'p',o:'o'});R(0,64,320,2,'0');floorCheck(104,'7','4',8);
    door(8,30,24,74);mirror(46,28,24,30);sink(42,70,32);R(56,64,4,6,'4');toilet(86,94);
    tub(126,84,100,F.pz_pipes?null:'0');
    if(F.tileOff){R(242,60,22,22,'0');for(let i=0;i<3;i++)R(244,63+i*6,18,2,'4');R(250,60,2,22,'3')}else{bevel(242,60,22,22,'0pq'+'rr');R(242,60,22,1,'0');P(244,80,'0');P(262,62,'0')}
    R(270,54,30,2,'y');R(272,56,10,20,'7');R(272,56,10,2,'6');nightWin(278,14,20,24,{frame:'0567'+'7'})},
  hs:[
    H('door','door to hall',8,30,24,74,{walk:[20,116],arrow:'up',exit:['landing2',194,114,1],look:'Back to the upper hall.'}),
    H('mirror','mirror',44,26,28,34,{walk:[58,116],look(){say('Your reflection blinks a half-second after you do.');hurt(3,'bathmirror')}}),
    H('sink','sink',42,68,32,32,{walk:[58,116],look:'A pedestal sink. The tap gives a dry cough.'}),
    H('toilet','toilet',84,62,20,44,{walk:[94,116],look:'A pull-chain water closet.',use(){creak();say('You pull the chain. The pipes groan, and from somewhere deep in the walls, something knocks back. Three times.');hurt(3,'flush')}}),
    H('tub','bathtub',124,68,104,40,{walk:[176,116],look(){if(F.pz_pipes)say(F.locketTaken?'The tub is empty, ringed with black scum.':'The tub has drained. At the bottom, in the scum, something gold glints.');else{say('The tub is full to the brim with black water. It does not reflect the light. Something drifts just beneath the surface, like hair.','The drain must be blocked somewhere in the pipes.');hurt(5,'blacktub')}},
      take(){if(F.pz_pipes&&!F.locketTaken){F.locketTaken=1;give('locket');say('You fish a gold locket out of the scum.')}else if(!F.pz_pipes)say('You are not putting your hand into that water.');else say('Nothing else is in there.')},use(){say(F.pz_pipes?'Empty.':'You are not putting your hand into that water.')}}),
    H('tile','loose tile',240,58,26,26,{walk:[252,116],zoom:'pipes',look:()=>say(F.tileOff?'Behind the tile: a tangle of valve pipes, with a little brass diagram plate.':'One green tile sits slightly proud of the wall. It rattles when you tap it.'),
      use(){if(!F.tileOff)return say('Your fingers can\'t get purchase. You need something to pry it with.');openPuz('pipes')},
      useItem(i){if(i==='poker'&&!F.tileOff){F.tileOff=1;dirty=true;clunk();save();return say('You work the hooked end of the poker behind the tile. It pops free.','Behind it: a panel of pipes and valves, labelled in tiny engraved letters: "TUB" at one end, "DRAIN" at the other.')}return false}}),
    H('towel','towel rail',268,52,34,26,{walk:[284,116],look:'A towel, damp. Nobody has bathed here in months.'}),
  ]};

ROOMS.gameroom={name:'Game Room',floor:'Second Floor',amb:.25,storm:1,seed:121,walk:[12,300,112,140],
  slights:[{x:296,y:44,r:60,i:.3}],lights:()=>[{x:124,y:20,r:60,i:.25,warm:.8}],
  draw(){R(0,5,320,65,'n');for(let x=6;x<320;x+=12)R(x,5,1,65,'x');crown(0,MAHO);wainscot(70,104,MAHO);floorPlanks(104,WOOD);
    door(8,30,24,74);R(40,28,16,44,'a');bevel(41,29,14,42,MAHO);for(let i=0;i<4;i++){R(43+i*3,32,1,36,'d');P(43+i*3,32,'0')}
    R(123,0,1,14,'2');for(let i=-14;i<=14;i++)R(124+i,14+Math.abs(i)/3,1,2,'o');R(110,18,28,1,'y');
    billiard(62,82,124);R(196,28,22,22,'a');E(207,39,9,9,'7');E(207,39,7,7,'0');for(let k=0;k<16;k++){const a=k/16*6.283;L(207,39,207+Math.cos(a)*7,39+Math.sin(a)*7,k%2?'l':'q')}E(207,39,2,2,'l');P(207,39,'z');
    chairSide(212,72,MAHO,GRN);chessTable(228,76);chairSide(260,72,MAHO,GRN,true);nightWin(282,22,28,44,{curtain:GRN})},
  hs:[
    H('door','door to hall',8,30,24,74,{walk:[20,116],arrow:'up',exit:['landing2',234,114,1],look:'Back to the upper hall.'}),
    H('cues','cue rack',40,28,16,44,{walk:[48,116],look:'Four billiard cues. One is snapped in half.'}),
    H('pocket','corner pocket',178,84,10,8,{walk:[182,116],look:()=>say(F.gearMTaken?'An empty pocket.':'Something heavier than a ball sits in the far corner pocket.'),take(){if(F.gearMTaken)return say('Empty.');F.gearMTaken=1;give('gearM');say('You reach into the pocket and pull out a medium steel gear, slick with oil.')}}),
    H('table','billiard table',62,80,124,40,{walk:[124,116],look:'A billiard table, the balls scattered mid-game. The eight-ball has been carved with a tiny star.'}),
    H('dart','dartboard',196,28,22,22,{walk:[207,116],look:'A dartboard. Three darts, all buried in the bull\'s-eye. Someone very good, or very patient.'}),
    H('chess','chessboard',226,68,34,36,{walk:[243,116],zoom:'queens',look:'A chess table with no pieces but eight white queens. A card propped against the board: "EIGHT QUEENS, AND PEACE AMONG THEM."'}),
    H('window','window',278,18,36,52,{walk:[296,116],look:'Through the rain, the lighthouse beam sweeps the water, and does not cross the circle of calm.'}),
  ]};

/* ================= THIRD FLOOR ================= */
ROOMS.landing3={name:'Attic Hall',floor:'Third Floor',amb:.14,storm:1,seed:131,walk:[30,300,112,140],
  slights:[{x:280,y:38,r:45,i:.3}],
  enter(){if(!F.ruthScare){F.ruthScare=1;F.ruthT=110;hurt(6,'ruthhall');say('At the far end of the hall, a little girl in a white nightgown stands watching you.','You blink. The hall is empty. But you heard her giggle.')}},
  draw(){wallpaper(0,5,320,99,STARS,'V','W','S');noise(0,5,320,99,'R',.06);for(let i=0;i<10;i++){const x=ri(20,300),y=ri(10,60);R(x,y,ri(4,10),ri(6,20),'R')}slopedCeiling();baseboard(104,DWOOD);floorPlanks(104,DWOOD);
    stairsDown(4,66,32,38);door(70,30,24,74);portrait(106,30,22,28,{bg:'u',skin:'i',hair:'e',coat:'7'});door(142,30,24,74);
    door(214,30,24,74,{plate:1});nightWin(272,30,16,16,{});L(0,4,24,28,'5');L(320,4,296,28,'5');L(2,10,14,4,'4')},
  over(){if(F.ruthT>0){F.ruthT--;S_('ruth',258,74,false,.5+Math.sin(t*.3)*.15)}},
  hs:[
    H('down','stairs down',2,46,40,64,{walk:[30,120],arrow:'down',exit:['landing2',282,114,-1],look:'The steep stair back down to the second floor.'}),
    H('nursery','nursery door',70,30,24,74,{walk:[82,114],arrow:'up',exit:['nursery',22,118,1],look:'A door painted with faded daisies.'}),
    H('ruthp','small portrait',106,30,22,28,{walk:[117,114],look(){say('A portrait of a girl of seven or eight in a white dress. "RUTH, 1843." The varnish has been worn away at her face, as if by a hand stroking it, over and over.')}}),
    H('bath','bathroom door',142,30,24,74,{walk:[154,114],arrow:'up',exit:['bath3',22,118,1],look:'An old bathroom.'}),
    H('obs','observatory stair',214,30,24,74,{walk:[226,114],arrow:'up',exit:['observatory',26,120,1],look:'A plate reads "OBSERVATORY". Beyond, a ladder-stair to the roof dome.'}),
    H('win','round window',268,26,24,24,{walk:[280,114],look:'A small round window. The rain sounds like fingers.'}),
  ]};

ROOMS.nursery={name:'Nursery',floor:'Third Floor',amb:.2,storm:1,seed:141,walk:[12,300,112,140],
  slights:[{x:292,y:48,r:55,i:.3}],lights:()=>F.pz_music?[{x:150,y:100,r:50,i:.25+Math.sin(t*.07)*.08}]:[],
  draw(){wallpaper(0,5,320,65,STARS,'t','u','v');slopedCeiling();wainscot(70,104,'3456'+'7');floorPlanks(104,WOOD);rug(60,118,140,16,BLU,PORC);
    door(8,30,24,74);crib(38,76);R(126,44,40,3,'c');R(126,44,40,1,'e');R(128,47,2,6,'b');R(162,47,2,6,'b');
    box(132,34,18,10,'0fgcd');R(134,36,14,1,'z');if(F.crankIn)R(150,37,4,2,'3');S_('doll',152,31);S_('teddy',112,34);R(108,47,16,2,'c');
    dollhouse(170,50);toychest(226,82,36,22);nightWin(282,34,22,26,{curtain:BLU})},
  over(){const a=Math.sin(t*.06)*2;g.save();g.translate(92,88);S_('horse',0,a>0?-1:0);g.restore();
    if(F.pz_music){S_('ruth',143,80+Math.round(Math.sin(t*.05)*2),false,.55+Math.sin(t*.2)*.12)}},
  hs:[
    H('door','door to hall',8,30,24,74,{walk:[20,116],arrow:'up',exit:['landing3',82,114,1],look:'Back to the attic hall.'}),
    H('ruth','Ruth',140,78,18,26,{vis:()=>F.pz_music,walk:[130,124],look:'The girl from the portrait. She is translucent, and her nightgown drifts as if underwater.',talk(){S.dialog=ruthDialog;if(!F.metRuth){F.metRuth=1;say('"You played my song," she says. "Nobody\'s played it in so long."')}},useItem(i){if(i==='locket'){S.dialog=ruthDialog;return}return say('She tilts her head, curious, but doesn\'t take it.')}}),
    H('crib','crib',36,72,48,36,{walk:[60,116],look(){say('An empty crib. The mattress holds the shape of a small body. It is warm.');hurt(4,'crib')}}),
    H('horse','rocking horse',90,74,20,22,{walk:[100,116],look:'A painted rocking horse with a red saddle. It rocks a little whenever you look away.'}),
    H('mbox','music box',130,32,22,14,{walk:[146,116],zoom:'music',look:()=>say(F.pz_music?'Ruth\'s music box. It plays her lullaby.':'A music box of rosewood and brass. There is a square socket in its side for a crank, but the crank is missing.')}),
    H('toys','doll and bear',108,28,56,16,{walk:[138,116],look:'A porcelain doll with a cracked cheek and a balding teddy bear. They are both facing the door.'}),
    H('dollh','dollhouse',168,48,50,56,{walk:[192,116],look(){F.sawDollhouse=1;say('A dollhouse: a perfect model of this house, three floors and a cellar.','In the tiny cellar, a tiny figure stands before a tiny iron door. Three gears are painted beside it, with tiny numbers on them: 16, 8, 12.')}}),
    H('chest','toy chest',224,80,40,26,{walk:[244,116],zoom:'slide',look:()=>say(F.pz_slide?'The toy chest stands open.':'A red toy chest. Its lid is a sliding-tile picture, scrambled. The latch won\'t open until it is put right.')}),
    H('window','round window',278,30,30,34,{walk:[292,116],look:'Through the rain you can see the lighthouse, and beyond it, the circle of calm water.'}),
  ]};

ROOMS.bath3={name:'Old Bathroom',floor:'Third Floor',amb:.18,storm:0,seed:151,walk:[12,300,112,140],lights:()=>[{x:62,y:40,r:30,i:F.fogged?.2:0}],
  draw(){R(0,5,320,99,'W');noise(0,5,320,99,'V',.15);noise(0,5,320,99,'S',.06);for(let i=0;i<6;i++){const x=ri(20,300);L(x,5,x+ri(-6,6),ri(40,100),'V')}slopedCeiling();
    R(0,70,320,34,'4');tile(0,70,320,34,["66666665","65555565","65555565","66666665","55555555"],{6:'5',5:'4'});R(0,70,320,1,'2');floorCheck(104,'5','2',8);
    door(8,30,24,74);mirror(50,26,26,30);if(F.fogged){dith(50,26,26,30,'t','5',.55)}sink(46,72,34);box(88,30,20,24,'0fgcd');if(F.laudTaken)R(90,32,16,20,'0');else{inset(90,32,16,20,'0fgcd');P(104,42,'z')}
    tub(150,86,92,'k');R(160,96,40,1,'c');R(176,100,30,1,'c');toilet(262,94);for(let i=0;i<8;i++)P(170+i*8,104,'k')},
  over(){if(t%90<3)P(188,80+((t%90)),'C');if(F.fogged){/*text in hi-res*/}},
  hs:[
    H('door','door to hall',8,30,24,74,{walk:[20,116],arrow:'up',exit:['landing3',154,114,1],look:'Back to the attic hall.'}),
    H('mirror','mirror',48,24,30,34,{walk:[62,116],look(){if(F.fogged){say('Letters have appeared in the fog on the mirror, written from the other side by a small finger:','"FIRST THE ONE THAT ROARS. LAST THE ONE THAT BUZZES."')}else say('A spotted, silvery mirror. Your face looks older in it.')}}),
    H('sink','sink',46,66,34,36,{walk:[62,116],look:'An old basin. The taps are marked HOT and COLD.',use(){if(F.fogged)return say('Steam still clouds the mirror.');F.fogged=1;dirty=true;creak();say('You open the hot tap. The pipes bang, then scalding water gushes out. Steam fogs the mirror.','In the fog, letters begin to appear, one stroke at a time.');hurt(4,'fog')}}),
    H('cab','medicine cabinet',88,30,20,24,{walk:[98,116],look:()=>say(F.laudTaken?'Empty shelves and an old shaving brush.':'A medicine cabinet. Inside: a brown bottle of laudanum.'),take(){if(F.laudTaken)return say('Nothing else useful.');F.laudTaken=1;give('laudanum');dirty=true;say('You take the laudanum. Use it when your nerves fail you.')},use(){ROOMS.bath3.hs.find(h=>h.id==='cab').take()}}),
    H('tub','clawfoot tub',148,70,96,40,{walk:[196,116],look(){say('A clawfoot tub, half full of rust-red water. A long strand of dark hair trails over the rim, into the drain, and out of sight.');hurt(3,'rusttub')}}),
    H('toilet','toilet',258,62,22,44,{walk:[268,116],look:'The bowl is dry and stained. The chain is gone.'}),
  ]};

ROOMS.observatory={name:'Observatory',floor:'Roof Dome',amb:.34,storm:0,seed:161,walk:[30,300,112,140],
  slights:[{x:160,y:10,r:110,i:.25}],lights:()=>[{x:250,y:76,r:30,i:.35,warm:1}],
  draw(){R(0,0,320,104,'2');stoneWall(40,104);domeCeiling();floorPlanks(104,DWOOD);stairsDown(4,66,32,38);
    for(let i=0;i<3;i++){R(46+i*20,52,18,24,'L');dith(46+i*20,52,18,24,'L','K',.2);noise(48+i*20,54,14,20,'0',.12);P(54+i*20,52,'l')}
    table(98,84,28,20,MAHO);E(112,76,7,2,'y');R(111,70,2,8,'y');E(112,70,2,2,'z');P(104,74,'m');P(120,72,'u');P(116,68,'q');
    telescope(160,58);table(224,84,60,20,MAHO);E(246,80,10,4,'y');E(246,80,8,3,'z');E(246,80,4,1,'x');R(262,78,10,6,'7');R(272,76,2,8,'7')},
  over(){flame(273,75)},
  hs:[
    H('down','ladder down',2,46,40,64,{walk:[30,120],arrow:'down',exit:['landing3',226,114,-1],look:'Back down to the attic hall.'}),
    H('charts','star charts',44,50,62,28,{walk:[76,116],look(){F.sawCharts=1;say('Josiah\'s star charts, pinned to the stone. One is titled "THE FISHERMEN\'S SKY":','"THE SERPENT coils across the north. Follow its tail to THE DROWNED LAMP, which the old Greywater folk prayed to. THE TRIDENT stands apart, to the west."')}}),
    H('orrery','orrery',96,62,32,42,{walk:[112,116],look:'A brass orrery. The planets are locked in a line, every one of them pointing toward the sea.'}),
    H('scope','telescope',130,6,70,98,{walk:[164,116],zoom:'scope',look:'A great brass telescope aimed through the dome\'s slit. Two dials control it.'}),
    H('wheel','cipher wheel',226,72,40,16,{walk:[248,116],zoom:'cipher',look:'A brass cipher wheel on the desk: two concentric rings of letters. A notch is marked "KEY".'}),
  ]};

/* ================= BELOW ================= */
ROOMS.cellar={name:'Cellar',floor:'Below',amb:.04,storm:0,seed:171,walk:[34,300,110,140],
  lights:()=>[{x:142,y:70,r:22,i:.3,warm:.5},{x:178,y:70,r:22,i:.3,warm:.5},{x:268,y:60,r:40,i:F.pz_gears?.4:.1}],
  enter(){if(!F.v2_cellar){F.v2_cellar=1;say('You descend. The steps are slick, and there are more of them than the house is tall.')}},
  draw(){stoneWall(0,104);floorStone(104,'0123'+'4');for(let i=0;i<7;i++){R(i*6,24+i*11,34,3,'W');R(i*6,27+i*11,34,8,'V')}
    R(56,58,48,2,'b');R(56,80,48,2,'b');R(56,40,2,58,'a');R(102,40,2,58,'a');[60,70,80,90].forEach((x,i)=>{S_(i%2?'jar2':'jar1',x,52);S_(i%2?'jar1':'jar2',x+3,74)});
    R(132,76,56,5,'1');R(132,76,56,1,'3');R(136,81,48,25,'0');sigil(160,92,8,6,'C');R(150,74,12,2,'6');sigil(160,124,44,11,'k');
    R(140,70,2,6,'6');R(176,70,2,6,'6');
    box(222,48,20,32,IRON);E(232,56,4,4,'0');E(232,72,5,5,'0');
    if(F.pz_gears){R(248,30,46,74,'0');dith(248,30,46,74,'0','B',.2)}else{box(246,28,50,76,'01234');for(let y=36;y<100;y+=10)for(let x=250;x<292;x+=10)P(x,y,'5');E(271,64,8,8,'1');E(271,64,6,6,'C');E(271,64,3,3,'0')}},
  over(){flame(141,69);flame(177,69)},
  hs:[
    H('stairs','stairs up',0,20,46,86,{walk:[40,120],arrow:'up',exit:['kitchen',218,116,1],look:'The stairs back up to the kitchen.'}),
    H('jars','jars',54,38,52,60,{walk:[80,116],look(){say('Jars of cloudy brine. Fish, mostly. Something with fingers.','Something in the end jar opens its eye and follows you.');hurt(6,'jars')},take(){say('You are not putting your hand anywhere near those.')}}),
    H('page','torn page',148,72,16,5,{walk:[160,116],look(){say("A page in your uncle's hand:",'"The ritual stone is in the cave, by the water. Set the five pieces of the Sign so every point faces outward. Then speak the Words in order."','"If I fail, I will be waiting by the water. Do not listen to me."')}}),
    H('altar','altar',132,74,56,32,{walk:[160,116],look:'A slab of black stone, older than the house. Older than the town.'}),
    H('sigil','sigil',114,112,92,24,{walk:[110,128],look(){say("A sigil painted on the floor in something dark and flaking. It isn't paint.");hurt(5,'sigil')}}),
    H('mech','gear mechanism',220,46,24,36,{walk:[232,116],zoom:'gears',look:'An iron plate with a crank and a row of empty axle pegs. It must drive the iron door.'}),
    H('idoor','iron door',246,28,50,76,{walk:[270,116],arrow:'up',look:()=>say(F.pz_gears?'The iron door stands open. Salt wind breathes from a passage beyond.':'A round-headed iron door. No handle. A gear train must open it.'),exit(){if(!F.pz_gears)return say('It will not budge. The mechanism beside it must open it.');go('cave',24,124,1)}}),
  ]};

ROOMS.cave={name:'The Sea Cave',floor:'Below',amb:.08,storm:0,seed:181,walk:[20,176,110,140],
  lights:()=>[{x:252,y:124,r:110,i:F.won?0:.55},{x:163,y:108,r:24,i:.3}],
  enter(){if(!F.v2_cave){F.v2_cave=1;say('The passage opens into a vast sea cave. Your lantern light does not reach the ceiling.','A figure stands at the edge of a glowing pool. You know the shape of those shoulders.','Beneath the surface, something opens an eye.');hurt(10,'cave')}},
  draw(){dith(0,0,320,104,'A','1',.5);noise(0,0,320,104,'B',.05);for(let k=0;k<16;k++){const x=ri(0,319),len=ri(8,36);for(let i=0;i<len;i++)R(x-(len-i)/5,i,(len-i)/2.5+1,1,i%3?'B':'1')}
    R(18,34,58,58,'A');for(let i=0;i<5;i++)BM2(24+i*10,72);R(0,48,24,58,'0');
    R(0,104,320,40,'1');dith(0,104,320,40,'1','A',.4);noise(0,104,320,40,'B',.08);
    E(252,124,68,17,'A');E(252,124,60,14,'B');dith(196,114,112,20,'B','C',.3);
    R(150,106,28,8,'3');R(150,106,28,1,'5');R(152,108,24,4,'2');sigil(164,110,10,3,'D')},
  over(){for(let i=0;i<8;i++){const x=200+((i*29+t/3)%100),y=114+(i*5)%20;R(x,y,6,1,'D')}
    if(!F.won){const bl=(t%240)<8;E(252,124,14,bl?1:4,'z');if(!bl){R(251,121,2,7,'0');P(246,123,'Z')}
      F.awake=Math.min(1,(F.awake||0)+.0015);[[214,0],[286,2],[300,4]].forEach(([bxp,k])=>{for(let s=0;s<22*F.awake;s++){const x=bxp+Math.sin(t*.03+s*.28+k)*s*.9,y=128-s*3.4,w=Math.max(1,6-s*.25);R(x-w/2,y,w,4,s%3?'o':'p');if(s%4===0)P(x,y+1,'r')}});
      S_('uncle',196+Math.round(Math.sin(t/50)),92)}},
  hs:[
    H('tunnel','passage',0,46,26,62,{walk:[24,122],arrow:'left',exit:['cellar',270,116,-1],look:'The passage back to the cellar.'}),
    H('carv','carvings',18,34,58,58,{walk:[46,116],look(){say('Carvings: figures bowing to a shape rising from the sea. The newest figure is freshly cut. It wears spectacles, like your uncle.');hurt(4,'carvings')}}),
    H('stone','ritual stone',148,102,32,14,{walk:[164,124],zoom:'ritual',look:'A flat stone at the water\'s edge, carved with a star-shaped recess in five parts.'}),
    H('uncle','Uncle Elias',194,90,20,32,{walk:[176,122],look:"Uncle Elias stands at the edge of the pool with his back to you. Water drips steadily from his coat.",talk(){S.dialog=uncleDialog;if(!F.metUncle){F.metUncle=1;say('"Elias?" you whisper.','"I knew you would come," he says, without turning. His voice bubbles, as if spoken from underwater.');hurt(6,'uncle')}}}),
    H('pool','glowing pool',184,104,136,40,{walk:[176,128],look(){say('An eye the size of a church door regards you from the deep.');hurt(5,'pool')},use(){say('You will not touch that water.')}}),
  ]};
function BM2(x,y){R(x+1,y,1,1,'D');R(x,y+1,3,1,'D');R(x+1,y+2,1,2,'D');P(x,y+4,'D');P(x+2,y+4,'D')}

function win(){F.won=1;S.puz=null;say('You raise your voice and speak the Words of binding: VORR. NGA. ULTHA. ZEB.','The syllables tear at your throat. The lantern gutters. The Sign blazes white in its stone.',
  'The pool boils. Something enormous recoils into the deep, and the great eye closes.','Elias turns. For a moment his face is his own again. "Thank you," he says. Then he walks into the water and is gone.');
  later(()=>{S.ending='win';mode='end';success()})}

Object.keys(ROOMS).forEach(k=>{const r=ROOMS[k];r.id=k});
boot();
