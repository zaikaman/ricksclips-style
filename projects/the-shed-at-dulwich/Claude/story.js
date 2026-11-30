import {
  T,mix,clamp,ease,group,box,ball,cylinder,sign,star,
  actor,garden,room,table,laptop,plate,phone,microwave,meal,dinerTable
} from './world.js';

const query=new URLSearchParams(location.search);
const W=Number(query.get('w') || 900), H=Math.round(W*16/9);
const canvas=document.querySelector('#picture');
canvas.width=W; canvas.height=H;
const ctx=canvas.getContext('2d',{alpha:false});
const renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});
renderer.setSize(W,H,false);
renderer.toneMapping=T.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.04;
const cameras=[new T.PerspectiveCamera(39,W/H,.08,65),new T.PerspectiveCamera(39,W/H,.08,65)];
const vector=new T.Vector3();
const vignette=ctx.createRadialGradient(W*.50,H*.44,H*.18,W*.50,H*.45,H*.66);
vignette.addColorStop(0,'#16132c00'); vignette.addColorStop(.68,'#211a3208'); vignette.addColorStop(1,'#211a3247');
const phase=(t,a,b)=>ease((t-a)/(b-a));
const gesture=(a,b,t)=>({a,b,t:clamp(t)});
const bounce=t=>Math.sin(Math.PI*clamp(t));
const flicker=(f,t)=>f.scale.y=.09+.014*Math.sin(t*23);
const keys=[];
const add=(set, time, from, to, lens)=>keys.push({set,time,from,to,lens});
const audience=['foodA','foodB','foodC'];

function cloche(p,x,y,z){
  const g=group(p,x,y,z);
  const dome=new T.Mesh(new T.SphereGeometry(.48,32,12,0,Math.PI*2,0,Math.PI/2),
    new T.MeshLambertMaterial({color:'#8296b0'}));
  dome.scale.y=.68; g.add(dome);
  cylinder(g,0,.027,0,.50,.50,.05,'#505b77',28);
  cylinder(g,0,.052,0,.49,.49,.027,'#afbdcb',28,false);
  ball(g,0,.35,0,.061,.046,.061,'#d3c4a3');
  return g;
}

function sparkles(p,n,center){
  const confetti=Array.from({length:n},(_,i)=>i%4===0
    ? star(p,0,0,0,.085,i%8===0?'#fff0a3':'#ffbb6c')
    : box(p,0,0,0,.035+(i%3)*.023,.13,.023,['#f09186','#ffd976','#9de6d4','#c4aeee'][i%4],false));
  return (t,amount)=>{
    confetti.forEach((m,i)=>{
      const a=i*2.39996+t*.48, r=(.58+.051*i)*amount, fall=(t*(.27+i%4*.052)+i*.177)%1;
      m.position.set(center[0]+Math.sin(a)*r,center[1]+1.27-fall*2.10,center[2]+Math.cos(a)*r);
      m.rotation.set(i+t*(1+i%3),t*1.15+i*.47,a*.32);
      m.visible=amount>.02;
    });
  };
}

// Cold open. The award and an empty plate share the same little stage.
{
  const {s,life}=garden(false,false);
  const tr=table(s,0,1.16,2.42,1.98,1.17,'#85515e');
  plate(tr,0,.074,.03,.49);
  const lid=cloche(tr,0,.12,.03);
  const host=actor(s,'host',-.70,0,2.14,1.10);
  const fan=actor(s,'foodA',.88,0,2.21,.96);
  const marquee=sign(s,0,3.31,2.54,2.67,.61,["LONDON’S #1"],{fill:'#743c51',rim:'#ffc672'});
  const stars=Array.from({length:5},(_,i)=>star(s,(i-2)*.48,2.82,2.58,.20));
  const confetti=sparkles(s,31,[0,2.70,2.13]);
  const set={s,update(t,c){
    const lift=phase(t,2.51,3.34);
    life(t);
    marquee.position.y=3.31+.11*Math.exp(-3*t)*Math.sin(t*16);
    stars.forEach((a,i)=>{
      a.rotation.y=.20*Math.sin(4*t+i)+.74*bounce((t-1.32-i*.10)/.47);
      a.position.y=2.83+.046*Math.sin(t*4+i);
    });
    lid.position.set(lift*.63,.12+lift*.76,.03-lift*.28);
    lid.rotation.z=-.57*lift;
    confetti(t,1);
    host.draw(t,c,{expr:t<2.8?'beam':'sly',look:.57,R:gesture('thumb','holdUp',lift),L:'hip',tilt:-.06*lift});
    fan.draw(t,c,{expr:t<2.8?'grin':'shock',look:-.70,L:gesture('hold','mouth',lift)});
  }};
  add(set,0.00,[1.46,3.13,8.0,0,2.10,2.42],[-.85,2.52,6.53,0,2.10,2.49],[54,57]);
  add(set,2.57,[-.85,2.52,6.53,0,2.10,2.50],[.65,2.53,5.83,.03,1.71,2.46],[57,49]);
}

// The listing takes shape on a desk beside the actual shed.
{
  const {s,life}=garden();
  const tr=table(s,-.18,1.04,2.11,1.76,1.04,'#ae8268');
  const screen=laptop(tr,.10,.075,.12,['TripAdvisor','LISTING']);
  screen.rotation.y=Math.PI-.39;
  const tag=sign(tr,-.60,.210,.43,.48,.27,['2017'],{face:'Arial',fill:'#67536f',rim:'#dcbb91'});
  tag.rotation.y=.12;
  const o=actor(s,'oobah',-.63,0,1.55,1.15);
  const friend=actor(s,'foodB',.71,0,1.51,.94);
  const set={s,update(t,c){
    life(t);
    screen.rotation.y=Math.PI-.39+.17*phase(t,6.62,7.62);
    o.draw(t,c,{expr:t<6.55?'think':'sly',look:.67,R:gesture('hold','point',phase(t,6.15,7.02)),L:'hip',tilt:.04});
    friend.draw(t,c,{expr:t<6.8?'bored':'shock',look:-.60,L:gesture('cross','chin',phase(t,6.49,7.37))});
  }};
  add(set,4.30,[-1.70,2.92,6.64,0,1.86,1.42],[-.38,2.35,5.74,-.09,1.76,1.75],[49,53]);
  add(set,6.38,[-.38,2.35,5.74,-.09,1.76,1.75],[.76,2.13,5.12,-.04,1.56,1.92],[53,50]);
}

// A ridiculous tasting menu, presented with complete confidence.
{
  const {s,life}=room();
  const tr=table(s,0,1.14,1.25,2.18,1.11,'#ab6d67');
  const card=sign(tr,.09,.36,.23,1.25,.60,['THE MENU','LUST   •   EMPATHY'],
    {fill:'#f0c9a2',rim:'#c18668',fg:'#684253'});
  const bottle=group(tr,.64,.074,.41);
  cylinder(bottle,0,.20,0,.108,.116,.40,'#b94b50',12);
  cylinder(bottle,0,.426,0,.063,.107,.053,'#b94b50',12);
  cylinder(bottle,0,.485,0,.037,.072,.074,'#e8cb9c',12);
  const heart=star(tr,-.52,.17,.38,.122,'#e8869a');
  const o=actor(s,'host',-.83,0,.96,1.18);
  const g=actor(s,'foodA',.82,0,.96,1.18);
  const set={s,update(t,c){
    life(t);
    card.rotation.y=.16-.23*phase(t,9.4,10.65);
    bottle.position.y=.074+.17*bounce((t-11.57)/.68);
    bottle.rotation.z=-.36*bounce((t-11.57)/.68);
    heart.rotation.y=t*.95;
    o.draw(t,c,{expr:t<11.64?'grin':'smirk',look:.64,R:gesture('point','hip',phase(t,11.48,12.08)),L:'hip'});
    g.draw(t,c,{expr:t<11.64?'think':'angry',look:-.75,L:gesture('chin','point',phase(t,11.5,12.18)),tilt:-.08});
  }};
  add(set,8.58,[-.88,2.26,5.86,0,1.72,1.14],[.57,2.48,4.93,.04,1.67,1.43],[53,55]);
  add(set,10.89,[.57,2.48,4.93,.04,1.67,1.43],[-.60,2.33,4.86,.15,1.69,1.43],[55,48]);
}

// Food-photography gag. The camera backs out from fake food to its maker.
{
  const {s,life}=room('kitchen');
  const tr=table(s,0,1.09,1.49,2.47,1.42,'#7aa79b');
  const o=actor(s,'oobah',-.56,0,.92,1.20);
  const helper=actor(s,'foodC',.94,0,.91,1.02);
  const fake=group(tr,-.36,.09,.20);
  plate(fake,0,0,0,.42);
  box(fake,-.02,.102,.003,.27,.15,.21,'#f0b27a');
  for(let i=0;i<13;i++) {
    const a=i*2.399, r=.15+.07*Math.sin(i*3);
    ball(fake,Math.cos(a)*r,.10+Math.abs(Math.sin(i))*.06,Math.sin(a)*r,.061,.058,.059,i%3===0?'#e1dce8':'#f3eee1');
  }
  const can=group(tr,-.82,.08,.04);
  cylinder(can,0,.243,0,.093,.093,.486,'#7475a1',16);
  cylinder(can,0,.46,0,.094,.094,.10,'#c5d1c6',16);
  sign(can,0,.25,.01,.16,.22,['FOAM'],{fill:'#c7c0dd',rim:'#b2cdbd',fg:'#403b69',face:'Arial'});
  const gag=group(tr,.46,.083,.15);
  plate(gag,0,0,0,.47);
  const foot=group(gag,0,.13,0); foot.rotation.y=-.26;
  ball(foot,-.06,.02,-.07,.17,.09,.30,'#e5a690');
  for(let i=0;i<5;i++) ball(foot,(i-2)*.067,.06,.17+Math.cos(i*.62)*.039,.052-i*.004,.060-i*.006,.092-i*.011,'#e3a491');
  ball(foot,-.039,.108,-.024,.179,.101,.147,'#f6e4cc');
  ball(foot,-.048,.191,-.018,.075,.037,.068,'#efae5a');
  const cam=group(tr,.82,.11,.52);
  box(cam,0,.15,0,.51,.28,.21,'#4b4962');
  const lens=cylinder(cam,0,.16,.18,.109,.14,.19,'#676f8b',20);
  lens.rotation.x=Math.PI/2;
  const glass=ball(cam,0,.16,.282,.088,.088,.018,'#9bbfbf');
  const spark=star(cam,.14,.37,.11,.16,'#fff0a4');
  const set={s,update(t,c){
    life(t);
    const turn=phase(t,15.71,16.26);
    gag.rotation.y=.60*(1-turn)+.08*Math.sin(t*2);
    gag.position.z=.09+turn*.24;
    spark.scale.setScalar(.145*(bounce((t-14.29)/.32)+bounce((t-16.47)/.32)));
    glass.scale.z=.018+.011*bounce((t-16.47)/.32);
    o.draw(t,c,{expr:t<16.0?'sly':'beam',look:.65,R:gesture('holdUp','point',turn),L:'hip'});
    helper.draw(t,c,{expr:t<16.0?'think':'nervous',look:-.70,L:gesture('hold','mouth',turn),tilt:.10*turn});
  }};
  add(set,13.18,[-1.05,2.28,4.68,-.25,1.34,1.63],[.16,2.83,4.77,-.14,1.40,1.62]);
  add(set,15.65,[.16,2.83,4.77,-.14,1.40,1.62],[1.22,2.56,4.11,.45,1.41,1.81]);
}

// Reviews become fuel for an absurd mechanical ranking counter.
{
  const {s,life}=room();
  const tr=table(s,0,1.03,1.15,2.87,1.0,'#8a676a');
  const people=[actor(s,'foodA',-.93,0,.88,1.20),actor(s,'foodB',0,0,.83,1.23),actor(s,'foodC',.94,0,.88,1.20)];
  const cards=people.map((p,i)=>{
    const computer=laptop(tr,(i-1)*.90,.069,.11,['REVIEW']);
    computer.scale.setScalar(.72);
    computer.rotation.y=(i-1)*-.23;
    const g=group(tr,(i-1)*.86,1.05,.24);
    box(g,0,0,0,.72,.33,.07,i%2?'#e5b5a4':'#edd2a9');
    for(let j=0;j<5;j++) star(g,(j-2)*.12,.043,.046,.060,'#e5a34a');
    box(g,0,-.074,.048,.46,.025,.018,'#8a6d79',false);
    return g;
  });
  const counter=group(s,0,2.85,1.89);
  const ranks=['#18,149','#1,456','#156','#30'].map((value,i)=>{
    const g=group(counter,0,0,0);
    sign(g,0,0,0,1.64,.52,[value],{fill:'#2d716a',face:'Arial'});
    return g;
  });
  const set={s,update(t,c){
    life(t);
    people.forEach((p,i)=>{
      const k=bounce(((t*1.9+i*.23)%1));
      p.draw(t+i*.2,c,{expr:t<19.13?'sly':'beam',look:(i-1)*-.28,L:gesture('hold','holdUp',k),R:'hold'});
      cards[i].position.y=.48+i*.037+.23*bounce((t-17.86-i*.21)/.52)+.045*Math.sin(t*5+i);
      cards[i].rotation.set(.1*Math.sin(t*2+i),(i-1)*-.24,.09*Math.sin(t*3+i));
    });
    counter.position.y=2.95+.099*Math.sin(t*2);
    const q=Math.min(3,Math.floor(Math.max(0,t-19.68)*2.70));
    ranks.forEach((r,i)=>{r.visible=t>19.20&&i===q;});
  }};
  add(set,17.43,[-1.06,2.39,6.02,0,1.80,1.16],[.96,2.43,5.35,0,1.73,1.28]);
  add(set,19.33,[.96,2.43,5.35,0,1.73,1.28],[-.60,2.96,5.34,0,2.16,1.55]);
}

// The phone rings. Appointment-only becomes a punchline.
{
  const {s,life}=garden();
  const tr=table(s,.14,1.08,2.45,1.44,.96,'#9f7268');
  const o=actor(s,'oobah',-.57,0,2.10,1.10);
  const telephone=phone(s,.35,1.2,2.65);
  const placard=sign(s,.43,1.90,2.26,1.10,.43,['FULLY BOOKED'],{fill:'#a95061',face:'Arial'});
  const people=audience.map((a,i)=>actor(s,a,[-.99,.84,1.56][i],0,[2.04,2.63,1.70][i],1.05-i*.046));
  const set={s,update(t,c){
    life(t);
    const lift=phase(t,22.40,22.83), drop=phase(t,23.93,24.10), crowd=phase(t,24.42,25.19);
    telephone.position.set(mix(.35,-.64,lift*(1-drop)),1.23+lift*(1-drop)*.71,2.68);
    telephone.rotation.z=.34*lift-.31*drop+.13*Math.sin(t*58)*(1-lift);
    placard.position.y=1.62+.59*phase(t,23.32,23.83)+.06*Math.sin(t*7);
    placard.scale.setScalar(phase(t,23.30,23.58));
    placard.visible=t>=23.30;
    o.draw(t,c,{expr:t<22.8?'shock':t<24.16?'nervous':'sly',look:.63,R:gesture('hang','mouth',lift*(1-drop)),L:'hip',dx:-.20*crowd});
    people.forEach((p,i)=>{
      p.root.visible=crowd>0;
      p.draw(t,c,{expr:i===1?'shock':'grin',L:i===1?'up':'point',R:i===2?'up':'hold',look:(i%2?-.55:.55),dx:(1-crowd)*(i===0?-2:2),walk:t<25.50?t*2.1:0});
    });
  }};
  add(set,21.60,[.69,2.73,5.55,.03,1.57,2.46],[-.75,2.33,5.71,-.14,1.58,2.38]);
  add(set,23.47,[-.75,2.33,5.71,-.14,1.58,2.38],[.86,2.64,6.74,.08,1.65,2.08]);
  add(set,25.05,[.86,2.64,6.74,.08,1.65,2.08],[-.43,2.27,6.27,.03,1.76,2.18]);
}

// The ranking rises above the shed. The gag lands on the opening night.
{
  const {s,shed,life}=garden(true);
  const signLayer=group(s,0,3.02,1.38);
  const date=sign(signLayer,0,.57,0,1.78,.35,['NOVEMBER 2017'],{fill:'#424c78',face:'Arial'});
  const trophy=sign(signLayer,0,-.05,.05,1.84,.91,['#1 IN LONDON'],{fill:'#753b56'});
  const confetti=sparkles(s,46,[0,3.2,1.91]);
  const o=actor(s,'host',-.08,0,1.35,1.17);
  const people=audience.map((a,i)=>actor(s,a,[-.92,.79,1.38][i],0,[1.32,1.44,.84][i],.93));
  const open=sign(shed,-.81,2.02,1.84,.80,.30,['OPEN'],{fill:'#367c5d',rim:'#ebc884',face:'Arial'});
  const set={s,update(t,c){
    life(t);
    const show=phase(t,27.95,28.56), dinner=phase(t,32.30,32.86);
    date.position.y=.39+.45*show-.24*dinner;
    trophy.scale.setScalar(show*(1-dinner));
    trophy.visible=show>0&&dinner<1;
    date.scale.setScalar((1-dinner)*(1-.65*phase(t,29.36,29.84)));
    confetti(t,show*(1-dinner));
    open.scale.setScalar(phase(t,32.40,32.77));
    open.rotation.z=.19*Math.sin((t-32.28)*14)*Math.exp(-8*Math.max(t-32.63,0));
    open.visible=t>32.40;
    o.draw(t,c,{expr:t<29.64?'beam':t<32.45?'think':'grin',look:.71,L:t<29.64?'up':'hip',R:gesture('chin','wave',dinner),dx:-.68*dinner});
    people.forEach((p,i)=>{
      p.draw(t,c,{expr:i%2?'grin':'shock',L:gesture('hold','wave',dinner),R:gesture('up','hold',dinner),dx:.27*(i-1)*dinner,dz:.31*dinner,look:-.42});
    });
  }};
  add(set,26.23,[-1.25,3.70,7.44,0,2.34,1.2],[.75,2.93,6.68,0,2.25,1.18]);
  add(set,28.11,[.75,2.93,6.68,0,2.25,1.18],[-.67,3.52,6.85,0,2.49,1.38]);
  add(set,29.72,[-.67,3.52,6.85,0,2.49,1.38],[.62,2.22,5.87,-.20,1.75,1.37]);
  add(set,31.68,[.62,2.22,5.87,-.20,1.75,1.37],[-.34,2.31,5.18,-.42,1.57,1.27]);
}

// The kitchen's two competing sound sources.
{
  const {s,life}=room('kitchen');
  const tr=table(s,.14,1.04,1.09,2.89,1.24,'#90b3a4');
  const dj=actor(s,'dj',-.64,0,.66,1.13);
  const chef=actor(s,'cook',.96,0,.77,1.31);
  const desk=group(tr,-.76,.11,.26);
  box(desk,0,0,0,1.04,.15,.67,'#544966');
  for(const x of [-.29,.29]){
    cylinder(desk,x,.090,0,.22,.22,.035,'#746889',24);
  }
  const record=cylinder(desk,-.29,.114,0,.182,.182,.020,'#353851',24);
  box(record,.101,.012,0,.10,.009,.014,'#dea2b4',false);
  const record2=cylinder(desk,.29,.11,0,.182,.182,.020,'#3f4360',24);
  box(record2,0,.013,.077,.026,.009,.11,'#99c5b9',false);
  for(let i=0;i<5;i++) cylinder(desk,-.103+i*.052,.11,.218,.016,.018,.047,'#eca585',10,false);
  const speaker=group(s,-1.32,0,1.24);
  box(speaker,0,.48,0,.43,.94,.40,'#484762');
  for (const [y,r] of [[.38,.137],[.72,.092]]){
    const cone=cylinder(speaker,0,y,.212,r,r,.042,'#88728e',24);
    cone.rotation.x=Math.PI/2;
    ball(speaker,0,y,.235,r*.64,r*.64,.018,'#30344f');
  }
  const m=microwave(tr,.39,.071,.15);
  m.g.scale.setScalar(.91);
  const ring=Array.from({length:3},(_,i)=>{
    const g=new T.Mesh(new T.TorusGeometry(.16+i*.052,.012,8,21,Math.PI*.72),new T.MeshBasicMaterial({color:'#ffd483'}));
    s.add(g); g.rotation.z=-.64; return g;
  });
  const set={s,update(t,c){
    life(t);
    const push=phase(t,35.68,36.35);
    dj.draw(t,c,{expr:'beam',look:.7,R:gesture('hold','up',bounce((t*2.3)%1)),L:'hold',tilt:.06*Math.sin(t*7)});
    chef.draw(t,c,{expr:t<35.6?'think':'nervous',look:.72,R:gesture('hold','point',push),L:'hip'});
    m.door.rotation.y=1.1*phase(t,36.31,36.92);
    record.rotation.y=-t*4.4; record2.rotation.y=t*3.9;
    ring.forEach((p,i)=>{
      p.visible=t>34.13;
      p.position.set(mix(-1.07,1.02,push)+i*.075,1.52+i*.126,.99+i*.035);
      p.scale.setScalar(.91+.19*Math.sin(t*16-i*.8));
    });
  }};
  add(set,33.39,[-1.05,2.51,5.46,-.37,1.71,1.21],[.22,2.46,4.65,-.31,1.56,1.20]);
  add(set,35.39,[.22,2.46,4.65,-.31,1.56,1.20],[1.24,2.41,4.01,.45,1.60,1.32]);
}

// A cheap ready meal gets a fine-dining treatment.
{
  const {s,life}=room('kitchen');
  const tr=table(s,.01,1.09,1.17,2.36,1.32,'#a48477');
  const chef=actor(s,'cook',-.67,0,.65,1.18);
  const host=actor(s,'host',.61,0,.80,1.08);
  const dish=meal(tr,.31,.085,.26,1.2);
  const cover=cloche(tr,.31,.141,.27);
  const pack=group(tr,-.50,.18,.31);
  box(pack,0,0,0,.60,.27,.39,'#cbd4a7');
  sign(pack,0,.037,.20,.53,.20,['£1 READY MEAL'],{fill:'#446f62',rim:'#dfca94',face:'Arial'});
  const glitter=Array.from({length:6},(_,i)=>star(tr,0,0,0,.119,i%2?'#fbe4a9':'#f8cd80'));
  const set={s,update(t,c){
    life(t);
    const lift=phase(t,39.36,40.07);
    cover.position.set(.31+lift*.67,.131+lift*.70,.27-lift*.33);
    cover.rotation.z=-lift*.55;
    pack.rotation.set(.13*Math.sin((t-38.1)*6),-.36+.46*phase(t,38.43,39.10),.04);
    pack.position.y=.21+.20*bounce((t-38.38)/.60);
    dish.rotation.y=.21*Math.sin(t*4);
    glitter.forEach((p,i)=>{
      p.visible=t>39.56;
      const a=i*Math.PI/3+t*1.12, r=.43+.06*Math.sin(t*4+i);
      p.position.set(.31+Math.cos(a)*r,.31+.10*Math.sin(t*6+i),.26+Math.sin(a)*r);
      p.rotation.z=t*1.22+i; p.scale.setScalar(.08+.038*Math.sin(t*9+i));
    });
    chef.draw(t,c,{expr:t<39.40?'smirk':'beam',look:.72,R:gesture('hold','thumb',lift),L:'hip',tilt:.06});
    host.draw(t,c,{expr:t<39.54?'think':'grin',look:-.62,L:gesture('chin','holdUp',lift),R:'hip'});
  }};
  add(set,37.04,[1.03,2.59,5.25,.04,1.61,1.30],[-.62,2.82,4.31,-.27,1.31,1.50]);
  add(set,39.32,[-.62,2.82,4.31,-.27,1.31,1.50],[1.14,2.46,4.39,.28,1.55,1.46]);
}

// Happy guests ask for a second booking. End on the microwave as a trophy.
{
  const {s,life}=garden(true);
  const {g,flame}=dinerTable(s,0,2.52);
  const back=dinerTable(s,1.57,1.69);
  const a=actor(s,'foodA',-.76,.53,2.38,1.10,true);
  const b=actor(s,'foodB',.73,.55,2.36,1.10,true);
  const o=actor(s,'host',.08,0,1.71,1.19);
  const extra=actor(s,'foodC',1.79,.51,1.70,1.02,true);
  for(const x of [-.78,.76,1.89]) {
    const z=x>1?1.66:2.34;
    box(s,x,.49,z,.35,.08,.37,'#876977');
    for(const xx of [-.14,.14]) for(const zz of [-.14,.14])
      box(s,x+xx,.26,z+zz,.055,.49,.066,'#756875');
  }
  meal(g,.33,1.065,.115,.42);
  meal(g,-.33,1.065,.12,.42);
  const book=sign(s,-.29,2.07,2.58,1.00,.37,['BOOK AGAIN?'],{fill:'#7d628c',face:'Arial'});
  const reveal=group(s,0,1.02,2.80);
  const microw=microwave(reveal,0,.11,0);
  const plinth=cylinder(reveal,0,.06,0,.91,.93,.10,'#e0b26c',24);
  const crown=star(reveal,0,1.24,0,.27,'#ffd074');
  const ending=sparkles(s,52,[0,2.32,2.65]);
  const set={s,update(t,c){
    life(t); flicker(flame,t); flicker(back.flame,t+.5);
    const request=phase(t,42.58,43.46);
    const end=phase(t,46.07,46.76);
    book.visible=t>42.50&&t<44.76;
    book.scale.setScalar(request*(1-phase(t,44.32,44.68)));
    book.position.y=2.05+request*.34+.03*Math.sin(t*7);
    a.draw(t,c,{expr:t<42.62?'smile':'grin',look:.63,R:gesture('hold','up',request),L:'hold',tilt:.04});
    b.draw(t,c,{expr:t<43.40?'smile':'beam',look:-.62,L:gesture('hold','thumb',request),R:'hold',tilt:-.06});
    extra.draw(t,c,{expr:'grin',look:-.4,L:'hold',R:gesture('hold','thumb',request)});
    o.draw(t,c,{expr:t<42.75?'think':t<45.23?'shock':'beam',look:-.47,L:gesture('hip','up',end),R:gesture('hang','up',end),dx:-.43*end});
    reveal.visible=end>.02;
    reveal.scale.setScalar(end*(1+.07*bounce((t-46.55)/.38)));
    reveal.position.set(.35*end,.74+.29*end,2.68-.07*end);
    reveal.rotation.y=-.16+.11*Math.sin(t*2.1);
    crown.rotation.y=t*1.6;
    microw.door.rotation.y=phase(t,47.06,47.60)*.26;
    plinth.rotation.y=t*.85;
    ending(t,end);
  }};
  add(set,41.15,[-.81,2.56,6.15,-.08,1.71,2.18],[.67,2.17,5.45,-.10,1.60,2.29]);
  add(set,42.93,[.67,2.17,5.45,-.10,1.60,2.29],[-.72,2.46,5.70,.05,1.58,2.27]);
  add(set,44.79,[-.72,2.46,5.70,.05,1.58,2.27],[.42,3.14,6.13,.03,2.07,2.27]);
  add(set,46.11,[.42,3.14,6.13,.03,2.07,2.27],[-.60,2.72,5.93,0,1.79,2.6],[51,52]);
}

const END=47.97;

// At some angle changes the camera travels behind a prop from the current beat.
// These foreground passes also cover the quickest changes in camera direction.
const passes = [
  [2.57,'rim','#777e9b'],[6.38,'screen','#37666e'],[10.89,'menu','#c6927a'],
  [15.65,'lens','#42475d'],[19.33,'review','#a65c55'],[23.47,'phone','#45587b'],
  [25.05,'fence','#b88973'],[28.11,'award','#c47756'],[29.72,'ribbon','#463854'],
  [31.68,'fence','#497d72'],[35.39,'record','#484360'],[39.32,'pack','#7a9a78'],
  [42.93,'menus','#a45566'],[44.79,'lantern','#8c5e79'],[46.11,'tray','#ac7751']
];
passes.forEach(([at,kind,hex],index)=>{
  const shot=keys.find(k=>k.time===at);
  const p=group(shot.set.s);
  const discs=['rim','lens','record','tray'].includes(kind);
  if(discs){
    const front=cylinder(p,0,0,0,1.11,.98,.25,hex,32,true);
    front.rotation.x=Math.PI/2;
    const detail=cylinder(p,0,0,.14,.85,.85,.07,kind==='record'?'#393950':'#9b9bb1',32);
    detail.rotation.x=Math.PI/2;
    const center=cylinder(p,0,0,.19,.30,.30,.058,kind==='record'?'#d48b9a':'#5d6881',24);
    center.rotation.x=Math.PI/2;
  } else {
    box(p,0,0,0,1.83,2.22,.16,hex);
    box(p,0,0,.091,1.67,2.07,.04,hex,true);
    const accent=index%2?'#d1a695':'#e3b481';
    box(p,0,.87,.122,1.51,.073,.031,accent,false);
    box(p,0,-.87,.122,1.51,.073,.031,accent,false);
    if(kind==='fence') {
      for(let i=-3;i<=3;i++) box(p,i*.234,0,.13,.021,2.09,.031,'#677667',false);
    } else {
      for(let i=0;i<3;i++) box(p,-.18,-.39+i*.25,.131,1.11-i*.20,.062,.042,accent,false);
      if(['review','award','ribbon'].includes(kind))
        for(let i=-2;i<=2;i++) star(p,i*.29,.38,.15,.12);
    }
  }
  p.visible=false;
  shot.set.passes ??= [];
  shot.set.passes.push({at,p,index});
});

function drawShot(i,time,camera,whip=0) {
  const k=keys[i];
  const end=keys[i+1]?.time ?? END;
  const t=clamp((time-k.time)/(end-k.time));
  const p=t*.29+(1-Math.pow(1-t,2.72))*.71;
  const v=k.from.map((v,j)=>mix(v,k.to[j],p));
  const ripple=Math.sin(Math.PI*t);
  camera.position.set(v[0]+whip*1.18+.11*ripple, v[1]+.052*ripple, v[2]-.09*ripple);
  vector.set(v[3]-.29*whip,v[4],v[5]);
  const [f0,f1]=k.lens ?? [51,51];
  camera.fov=mix(f0,f1,p);
  camera.updateProjectionMatrix();
  camera.lookAt(vector);
  camera.rotateZ(.032*Math.sin(time*2.03)+.093*whip);
  k.set.update(time,camera);
  for(const {at,p,index} of k.set.passes??[]){
    const d=(time-at)/.22;
    p.visible=Math.abs(d)<1;
    if(p.visible){
      const dir=index%2?-1:1;
      vector.set(d*1.69*dir,index%3===0?.56*d:0,-1.08+Math.abs(d)*.47);
      p.position.copy(vector.applyQuaternion(camera.quaternion).add(camera.position));
      p.quaternion.copy(camera.quaternion);
      p.rotateY(.54*d+dir*.38);
      p.rotateZ(dir*(.32+d*.62));
      p.scale.setScalar(.68);
    }
  }
  renderer.render(k.set.s,camera);
}

window.renderFrame=time=>{
  let i=keys.findLastIndex(k=>k.time<=time);
  if(i<0) i=0;
  const next=keys[i+1];
  const duration=.33;
  if(next && keys[i].set!==next.set && next.time-time<duration){
    const blend=ease(1-(next.time-time)/duration);
    drawShot(i,time,cameras[0],blend*(i%2===0?-1:1));
    ctx.drawImage(renderer.domElement,0,0);
    drawShot(i+1,time,cameras[1],(1-blend)*(i%2===0?1:-1));
    ctx.globalAlpha=blend;
    ctx.drawImage(renderer.domElement,0,0);
    ctx.globalAlpha=1;
  } else {
    drawShot(i,time,cameras[0]);
    ctx.drawImage(renderer.domElement,0,0);
  }
  ctx.fillStyle=vignette; ctx.fillRect(0,0,W,H);
};
window.shotMids=keys.map((k,i)=>(k.time+(keys[i+1]?.time??END))/2);
window.movieDuration=END;
window.renderFrame(0);
window.ready=true;
