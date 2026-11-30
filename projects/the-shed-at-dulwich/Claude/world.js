import * as T from '../../../engine/web/lib/three.module.js';
import { rick } from '../../../characters/rick.js';

export { T };
export const color = {
  ink: '#302638', cream: '#fff1d3', gold: '#ffce60', red: '#ef665a',
  green: '#63aa79', blue: '#436f92', pink: '#d782a0', navy: '#263957'
};
const materials = new Map();
const geometries = new Map();
const edged = new WeakMap();
const line = new T.LineBasicMaterial({ color: color.ink, transparent: true, opacity: .62 });
const random = k => {
  const x = Math.sin(k * 127.1 + 42.13) * 43758.5453;
  return x - Math.floor(x);
};
export const mix = T.MathUtils.lerp;
export const clamp = x => Math.max(0, Math.min(1, x));
export const ease = x => (x = clamp(x), x * x * (3 - 2 * x));

function material(hex, lit) {
  const key = hex + lit;
  if (!materials.has(key)) materials.set(key, lit
    ? new T.MeshLambertMaterial({ color: hex })
    : new T.MeshBasicMaterial({ color: hex }));
  return materials.get(key);
}

function geometry(key, create) {
  if (!geometries.has(key)) geometries.set(key, create());
  return geometries.get(key);
}

export function group(p, x=0, y=0, z=0) {
  const g = new T.Group();
  g.position.set(x,y,z);
  p.add(g);
  return g;
}

function mesh(p, g, x,y,z, hex, ink=true, lit=true) {
  const m = new T.Mesh(g, material(hex,lit));
  m.position.set(x,y,z);
  p.add(m);
  if (ink) {
    if (!edged.has(g)) edged.set(g,new T.EdgesGeometry(g,35));
    m.add(new T.LineSegments(edged.get(g),line));
  }
  return m;
}

export function box(p,x,y,z,w,h,d,hex,ink=true,lit=true) {
  const m=mesh(p,geometry('box',()=>new T.BoxGeometry(1,1,1)),x,y,z,hex,ink,lit);
  m.scale.set(w,h,d);
  return m;
}

export function ball(p,x,y,z,w,h,d,hex,lit=true) {
  const m = mesh(p,geometry('ball',()=>new T.IcosahedronGeometry(1,1)),x,y,z,hex,false,lit);
  m.scale.set(w,h,d);
  return m;
}

export function cylinder(p,x,y,z,r,r2,h,hex,n=16,ink=true,lit=true) {
  return mesh(p,geometry(`c/${r}/${r2}/${h}/${n}`,()=>new T.CylinderGeometry(r,r2,h,n)),x,y,z,hex,ink,lit);
}

export function beam(p, a, b, r, hex, ink=true) {
  const A = new T.Vector3(...a), B = new T.Vector3(...b);
  const m = cylinder(p,...A.clone().lerp(B,.5).toArray(),r,r,A.distanceTo(B),hex,8,ink);
  m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0), B.sub(A).normalize());
  return m;
}

export function fontMap(w,h,draw) {
  const c = document.createElement('canvas');
  c.width=w; c.height=h;
  draw(c.getContext('2d'),w,h);
  const t = new T.CanvasTexture(c);
  t.colorSpace=T.SRGBColorSpace;
  t.anisotropy=4;
  return t;
}

export function print(p,x,y,z,w,h,draw) {
  const m = new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({
    map:fontMap(Math.round(w*220),Math.round(h*220),draw),transparent:true, polygonOffset:true,polygonOffsetFactor:-2
  }));
  m.position.set(x,y,z);
  p.add(m);
  return m;
}

export function sign(p,x,y,z,w,h,lines,options={}) {
  const { fill=color.navy, rim=color.gold, fg=color.cream, face='Georgia', flat=false }=options;
  const g=group(p,x,y,z);
  if (!flat) {
    box(g,0,0,0,w,h,.13,color.ink);
    box(g,0,0,.067,w*.97,h*.94,.02,rim,false);
    box(g,0,0,.083,w*.947,h*.887,.02,fill,false);
  }
  print(g,0,0,.100,w,h,(c,W,H)=>{
    c.fillStyle=fg; c.textAlign='center'; c.textBaseline='middle';
    lines.forEach((line,i)=>{
      let size = Math.min(H*(lines.length===1?.58:.39),W*.29);
      c.font=`900 ${size}px ${face}`;
      size *= Math.min(1, W*.87/c.measureText(line).width);
      c.font=`900 ${size}px ${face}`;
      c.fillText(line,W/2,H*(i+1)/(lines.length+1)+H*.018);
    });
  });
  return g;
}

export function star(p,x,y,z,r,hex=color.gold) {
  const g = geometry('star',()=>{
    const points = new T.Shape();
    for(let i=0;i<10;i++){
      const a=Math.PI/2+i*Math.PI/5, r=i%2?.47:1;
      points[i?'lineTo':'moveTo'](r*Math.cos(a),r*Math.sin(a));
    }
    points.closePath();
    return new T.ExtrudeGeometry(points,{depth:.19,bevelEnabled:false});
  });
  const m=mesh(p,g,x,y,z,hex,true);
  m.scale.setScalar(r);
  return m;
}

export function scene(sky,fogNear,fogFar) {
  const s=new T.Scene();
  s.background=new T.Color(sky);
  s.fog=new T.Fog(sky,fogNear,fogFar);
  s.add(new T.HemisphereLight('#fff0da','#8191c2',2.0));
  const light=new T.DirectionalLight('#fff0ce',2.1);
  light.position.set(-4,9,6); s.add(light);
  return s;
}

export function shadow(p,x,z,rx,rz) {
  const c = geometry('shadow',()=>new T.CircleGeometry(1,24));
  const m = new T.Mesh(c,new T.MeshBasicMaterial({color:'#262437',transparent:true,opacity:.22,depthWrite:false}));
  p.add(m); m.position.set(x,.014,z); m.rotation.x=-Math.PI/2; m.scale.set(rx,rz,1);
  return m;
}

export const cast = {
  oobah:{hairStyle:'curly',hair:'#685044',outfit:'hoodie',top:'#e36b55',print:'#f9ca78'},
  host:{hairStyle:'curly',hair:'#685044',outfit:'suit',top:'#842a4d',shirt:'#faf0dc',tie:'#f4b75b'},
  foodA:{hairStyle:'long',hair:'#48304e',glasses:'round',outfit:'trench',top:'#d39d50'},
  foodB:{hat:'beanie',hatCol:'#418c89',outfit:'hoodie',top:'#5583b6'},
  foodC:{hairStyle:'bun',hair:'#483044',outfit:'suit',top:'#9b6388',shirt:'#fcc8b6'},
  cook:{hat:'cap',hatCol:'#e6dad4',outfit:'lab',shirt:'#42858c'},
  dj:{hat:'cap',hatCol:'#e7af51',outfit:'hoodie',top:'#6c66b3',print:'#e887ac'}
};

export function actor(p, who, x,y,z, s=1, sitting=false) {
  const root=group(p,x,y,z);
  const c=document.createElement('canvas');
  c.width=256; c.height=448;
  const g=c.getContext('2d');
  const tex=new T.CanvasTexture(c); tex.colorSpace=T.SRGBColorSpace;
  tex.generateMipmaps=false; tex.minFilter=T.LinearFilter;
  const card=new T.Mesh(new T.PlaneGeometry(1.48,2.59),
    new T.MeshBasicMaterial({map:tex,transparent:true,alphaTest:.20,depthWrite:true}));
  card.position.y=sitting?.69:1.24;
  root.add(card); root.scale.setScalar(s);
  const blot=sitting?null:shadow(p,x,z,.31*s,.16*s);
  let previous='';
  return {
    root,
    draw(t,camera, opts={}) {
      root.rotation.y=camera.rotation.y*.78;
      const {dx=0, dz=0, tilt=0, ...face}=opts;
      root.position.set(x+dx,y,z+dz);
      if (blot) blot.position.set(x+dx,.014,z+dz);
      card.rotation.z=tilt;
      const blink=(t+Math.abs(x)*.627)%2.71 < .105;
      const state = {...face, blink, pose:sitting?'sit':'stand', weight:1.32};
      const key=JSON.stringify(state);
      if(previous===key) return;
      previous=key;
      g.clearRect(0,0,c.width,c.height);
      g.save();
      g.translate(128,sitting?342:438); g.scale(.49,.49);
      rick(g,cast[who],state);
      g.restore();
      tex.needsUpdate=true;
    }
  };
}

function tree(p,x,z,h,index,autumn=false) {
  const tree=group(p,x,0,z);
  beam(tree,[0,0,0],[.12,h*.74,0],h*.043,'#765345');
  beam(tree,[.03,h*.33,0],[-h*.18,h*.76,0],h*.025,'#765345');
  const leaf=autumn ? ['#b66663','#d88b54','#dbad61'] : ['#477762','#578a67','#74a677'];
  for(let i=0;i<8;i++){
    const k=index*37+i*5;
    ball(tree,(random(k)-.5)*h*.81,h*(.68+random(k+1)*.37),(random(k+2)-.5)*h*.48,h*.26,h*.28,h*.24,leaf[i%3]);
  }
  return tree;
}

function house(p,x,z,w,h,hex) {
  const b=group(p,x,0,z);
  box(b,0,h/2,0,w,h,1.3,hex);
  const roof=mesh(b,geometry('roof',()=>new T.CylinderGeometry(1,1,1,3)),0,h+.45,0,'#945365',true);
  roof.rotation.set(Math.PI/2,0,0);
  roof.scale.set(w*.62,1.55,.93);
  for(let i=-1;i<=1;i++) for (let f=1;f<=2;f++){
    const xx=i*w*.28, yy=f*h*.30;
    box(b,xx,yy,.686,.56,.70,.07,'#e5ba94');
    box(b,xx,yy,.73,.43,.57,.025,'#536480');
    box(b,xx,yy,.75,.037,.56,.03,'#dbb897',false);
    box(b,xx,yy,.75,.43,.041,.03,'#dbb897',false);
  }
  box(b,w*.29,h+.93,-.10,.36,1.23,.43,hex);
  box(b,w*.29,h+1.51,-.10,.50,.13,.54,'#68475a');
  return b;
}

export function plant(p,x,z,s=1,hex='#ab635c') {
  const g=group(p,x,0,z); g.scale.setScalar(s);
  cylinder(g,0,.16,0,.21,.16,.32,hex,10);
  cylinder(g,0,.32,0,.23,.23,.07,hex,10);
  cylinder(g,0,.36,0,.19,.19,.01,'#4b373e',10,false);
  for(let i=0;i<8;i++){
    const a=i*2.399;
    const leaf=ball(g,Math.sin(a)*.15,.46+i*.03,Math.cos(a)*.15,.09,.18,.065,i%2?'#5f9b64':'#91b966');
    leaf.rotation.set(.28*Math.cos(a),a,.75*Math.sin(a));
    if(i%3===0) ball(g,Math.sin(a)*.20,.59+i*.025,Math.cos(a)*.2,.055,.05,.055,'#f4aeae');
  }
  return g;
}

function shingles(p,x1,x2,z,y,rot) {
  const g=group(p,0,y,z);
  g.rotation.z=rot;
  box(g,(x1+x2)/2,0,0,x2-x1,.17,3.36,'#535775');
  for(let i=0;i<6;i++) for(let j=0;j<5;j++){
    const bx = mix(x1,x2,(i+.5)/6), bz = (j-2)*.64;
    box(g,bx,.102,bz,(x2-x1)/6*.97,.046,.62,['#62657e','#545a74','#60637c','#536075'][(i+j*3)%4],false);
  }
  box(g,(x1+x2)/2,-.015,1.71,x2-x1,.19,.11,'#d4bb96');
  return g;
}

export function garden(night=false, withSign=true) {
  const s=scene(night?'#6d78a4':'#a4d3d8',night?12:15,night?31:40);
  if(night){
    s.children[0].color.set('#abb9f9');
    s.children[0].intensity=1.47;
    s.children[1].color.set('#ffdad0');
    s.children[1].intensity=1.46;
  }
  box(s,0,-.16,-3,37,.30,40,night?'#567659':'#83a664',false);
  for(let i=0;i<7;i++) house(s,(i-3)*4.7,-8.6-(i%3)*1.2,3.6,3.5+(i%3)*.58,
    ['#c07d6b','#d0a580','#d2988b','#c48773'][i%4]);
  for(let i=0;i<7;i++) tree(s,(i-3)*3.7,-5.7-(i%3)*.6,3.6+(i%4)*.42,i,i%3===0);
  for(let i=0;i<44;i++){
    const x=(i-21.5)*.34;
    box(s,x,.80,-2.94,.317,1.60+(i%4)*.026,.11,['#9b7770','#ab8376','#b38c7b','#a17d73'][i%4],false);
    if(i%6===0) box(s,x,.86,-2.85,.13,1.73,.19,'#836768');
  }
  for(const y of [.48,1.29]) box(s,0,y,-2.85,14.85,.11,.083,'#8e6c63',false);
  const shed=group(s,-.13,0,-.65);
  box(shed,0,.11,0,3.72,.23,2.96,'#656879');
  box(shed,0,1.44,-.04,3.58,2.61,2.81,'#977448');
  for(let i=0;i<18;i++) {
    const hex=['#b27a51','#a46c48','#b48059','#b9855b'][i%4];
    const x=(i-8.5)*.195;
    box(shed,x,1.41,1.40,.182,2.52,.055,hex,false);
    if(i%3===0) box(shed,x+.032,1.2+.22*(i%4),1.43,.014,1.18,.009,'#a27557',false);
    const z=(i-8.5)*.153;
    for(const side of [-1,1]) box(shed,side*1.81,1.41,z,.055,2.51,.143,hex,false);
  }
  for (const x of [-1.81,1.81]) box(shed,x,1.43,1.44,.13,2.58,.1,'#e0b996');
  const apex=geometry('shed gable',()=>{
    const sh=new T.Shape(); sh.moveTo(-1.83,0); sh.lineTo(0,.97); sh.lineTo(1.83,0); sh.closePath();
    return new T.ExtrudeGeometry(sh,{depth:2.91,bevelEnabled:false});
  });
  mesh(shed,apex,0,2.72,-1.46,'#ba8359');
  const l=shingles(shed,-2.17,0,0,2.79,.48); l.position.set(0,3.79,0);
  const r=shingles(shed,0,2.17,0,2.79,-.48); r.position.set(0,3.79,0);
  beam(shed,[0,3.91,-1.69],[0,3.91,1.74],.068,'#60607a');
  box(shed,-.79,1.19,1.49,1.05,2.00,.12,'#685a57');
  box(shed,-.79,1.15,1.57,.88,1.91,.09,'#567e76');
  for(let i=-2;i<=2;i++) box(shed,-.79+i*.155,1.15,1.62,.023,1.81,.01,'#48726c',false);
  for(const y of [.67,1.55]) box(shed,-.79,y,1.65,.82,.082,.057,'#6a9992',false);
  ball(shed,-.46,1.15,1.68,.068,.068,.050,'#dca950');
  box(shed,.71,1.58,1.48,1.12,.91,.115,'#f0d1a0');
  box(shed,.71,1.58,1.55,.92,.72,.06,night?'#eaa857':'#608b9b',false);
  box(shed,.71,1.58,1.593,.055,.77,.03,'#f0d1a0',false);
  box(shed,.71,1.58,1.593,.96,.055,.03,'#f0d1a0',false);
  box(shed,.71,1.10,1.58,1.28,.09,.27,'#e3bd96');
  if(withSign) sign(shed,0,2.52,1.51,2.42,.55,['THE SHED','AT DULWICH']);
  for(let i=0;i<42;i++){
    const x=(random(i*6)-.5)*13, z=random(i*6+1)*12-.6;
    if(Math.abs(x)<1.9 && z<2.0) continue;
    if(i%4===0) ball(s,x,.04,z,.13+random(i)*.16,.036,.105, i%2?'#aeb576':'#6b936d');
    else {
      const patch=group(s,x,0,z);
      for(let j=0;j<3;j++) ball(patch,(j-1)*.04,.047,random(i+j)*.04,.022,.085+j*.011,.017,i%2?'#77a25f':'#99af6c');
    }
  }
  for(let i=0;i<17;i++) {
    const p=box(s,-.79+.35*Math.sin(i*.39),.023,1.01+i*.42,.68+i*.02,.042,.36,['#ada69c','#b5ae9b','#c8b49c'][i%3],false);
    p.rotation.y=.12*Math.sin(i*5);
  }
  for(const [x,z,k] of [[-2.10,1.0,1.55],[2.04,1.4,1.25],[2.46,1.65,.9],[-2.73,2.0,.9],[-3.41,3.5,2.2],[3.33,4.0,2.0]]) plant(s,x,z,k);
  for(const x of [-3.18,3.0]) {
    const z=1.95;
    cylinder(s,x,1.55,z,.042,.058,3.1,'#58535c',10);
    cylinder(s,x,3.13,z,.13,.14,.11,'#8b6956',8);
  }
  let previous;
  const bulbs=[];
  for(let i=0;i<=16;i++){
    const u=i/16, x=mix(-3.18,3.0,u), y=3.18-.49*Math.sin(u*Math.PI), z=1.95+.14*Math.sin(u*Math.PI);
    if(previous) beam(s,previous,[x,y,z],.013,'#4e4b59',false);
    previous=[x,y,z];
    cylinder(s,x,y-.035,z,.032,.036,.09,'#5b4955',8,false);
    bulbs.push(ball(s,x,y-.112,z,.057,.073,.055,i%3===0?'#ffb87b':'#fff1a2',false));
  }
  const motes=Array.from({length:14},(_,i)=>ball(s,0,0,0,.026,.026,.026,night?'#fbdf7b':'#e7e6a7',false));
  const life=t=>{
    motes.forEach((m,i)=>m.position.set((random(i+5)-.5)*8+.22*Math.sin(t*1.2+i),.30+random(i+42)*3+.15*Math.sin(t*2.1+i),random(i+83)*5));
    bulbs.forEach((b,i)=>b.scale.y=.073*(.96+.055*Math.sin(t*6+i*1.5)));
  };
  return {s,shed,life};
}

export function room(type='study') {
  const kitchen=type==='kitchen';
  const wall=kitchen?'#76a9a5':'#c88b72';
  const s=scene(kitchen?'#94b1b8':'#c5a196',12,34);
  for(let i=0;i<20;i++) {
    const xx=(i-9.5)*.59;
    box(s,xx,-.09,3,.578,.16,17,['#a98c83','#b19589','#b79a89','#bc9c8b'][i%4],false);
    for(let j=0;j<4;j++) box(s,xx,.002,(j-1)*3+(i%2)*1.4,.57,.009,.012,'#796673',false);
  }
  box(s,0,2.52,-2.2,11,5.2,.18,wall,false);
  box(s,-5.49,2.52,1.7,.17,5.2,8.0,kitchen?'#719998':'#ae7868',false);
  box(s,0,.14,-2.08,11,.24,.12,kitchen?'#467b7c':'#985954');
  box(s,0,1.14,-2.075,11,.09,.115,kitchen?'#c3d0b9':'#e6b698',false);
  const window=group(s,-1.23,2.86,-2.04);
  box(window,0,0,0,2.85,1.78,.15,'#f3d5a3');
  box(window,0,0,.083,2.65,1.58,.03,kitchen?'#5a7398':'#789cad',false,false);
  for(let i=0;i<9;i++) box(window,(i-4)*.30,-.46,.102,.23,.35+(i%3)*.18,.025,kitchen?'#516484':'#648995',false,false);
  for(let i=0;i<9;i++) for(let j=0;j<2;j++) box(window,(i-4)*.30,-.40+j*.14,.119,.048,.059,.013,'#e5cba2',false,false);
  for(const x of [-.88,0,.88]) box(window,x,0,.133,.051,1.62,.035,'#efd4a9',false);
  box(window,0,.03,.134,2.69,.055,.035,'#efd4a9',false);
  box(window,0,-.925,.114,2.98,.09,.35,'#f0c49d');
  for(const side of [-1,1]){
    for(let i=0;i<6;i++) box(window,side*(1.36+i*.075),.015,.20,.092,1.79+(i%3)*.04,.08,
      kitchen?['#d1c7a4','#dbcfab'][i%2]:['#8e535f','#a76770'][i%2],false);
  }
  for(const x of [1.96,3.25,-3.35]){
    const g=group(s,x,0,-1.96);
    box(g,0,1.89,.03,1.03,3.61,.26,kitchen?'#578987':'#785a61');
    for(let i=1;i<=5;i++){
      const y=i*.60;
      box(g,0,y,.28,1.07,.075,.40,kitchen?'#aed0b4':'#b78c78');
      for(let j=0;j<6;j++){
        const col=['#e09b72','#b96870','#79a8a0','#8179a3','#e7bd7e'][(i*7+j)%5];
        if(kitchen) cylinder(g,(j-2.5)*.15,y+.14,.29,.059,.066,.20+(j%3)*.081,col,10,false);
        else {
          box(g,(j-2.5)*.148,y+.16,.29,.13,.24+(j%4)*.061,.17,col,false);
          box(g,(j-2.5)*.148,y+.14,.379,.085,.028,.015,'#e9caa8',false);
        }
      }
    }
  }
  for(const x of [-2.67,2.24]) {
    beam(s,[x,4.55,0],[x,3.61,0],.026,'#624b57');
    cylinder(s,x,3.52,0,.14,.265,.23,kitchen?'#e7ac6e':'#64868d',12);
    ball(s,x,3.408,.0,.12,.062,.12,'#ffdd94',false);
  }
  for(const [x,z,k] of [[-2.58,.73,1.4],[2.89,.40,1.8],[-3.55,2.31,2.1]]) plant(s,x,z,k);
  const dust=Array.from({length:10},(_,i)=>ball(s,0,0,0,.015,.016,.015,'#f2d9a2',false));
  const life=t=>dust.forEach((p,i)=>p.position.set((random(i+20)-.5)*6+.28*Math.sin(t*.9+i),.4+random(i+46)*3+.17*Math.sin(t*2+i),random(i+83)*3-.8));
  return {s,life};
}

export function table(p,x,y,z,w,d,hex='#a26d64') {
  const g=group(p,x,y,z);
  for(const dx of [-1,1]) for(const dz of [-1,1]){
    const leg=box(g,dx*w*.414,-y*.51,dz*d*.39,.11,y,.11,'#775460');
    leg.rotation.z=dx*.045;
  }
  box(g,0,-.095,0,w*.93,.18,d*.9,'#754d59');
  box(g,0,0,0,w,.12,d,hex);
  for(let i=1;i<4;i++) box(g,0,.061,(i-2)*d*.24,w*.97,.005,.014,'#8e6f69',false);
  return g;
}

export function laptop(p,x,y,z, screenLines) {
  const g=group(p,x,y,z);
  box(g,0,.02,0,.98,.048,.65,'#777b94');
  box(g,0,.049,-.07,.82,.013,.33,'#535977');
  for(let i=0;i<4;i++) for(let j=0;j<9;j++) box(g,(j-4)*.079,.06,i*.067-.18,.057,.008,.046,'#9ba2ae',false);
  const lid=group(g,0,.04,-.30);
  lid.rotation.x=-.20;
  box(lid,0,.28,0,.98,.57,.044,'#677487');
  sign(lid,0,.28,-.083,.82,.45,screenLines,{fill:'#28695e',rim:'#becfb8',face:'Arial'}).rotation.y=Math.PI;
  return g;
}

export function plate(p,x,y,z,r=.44) {
  cylinder(p,x,y,z,r,r*.75,.063,'#eee1c6',24,true);
  cylinder(p,x,y+.027,z,r*.83,r*.80,.020,'#fff4d8',24,false);
  cylinder(p,x,y+.035,z,r*.69,r*.69,.010,'#ddd1bd',24,false);
}

export function candle(p,x,y,z) {
  cylinder(p,x,y,z,.079,.12,.07,'#bc834e',12);
  cylinder(p,x,y+.14,z,.051,.055,.26,'#edd29b',12);
  const flame=ball(p,x,y+.32,z,.047,.10,.048,'#ffce68',false);
  ball(p,x,y+.305,z+.014,.027,.063,.027,'#ffe8a0',false);
  return flame;
}

export function dinerTable(p,x,z) {
  const y=.91, g=group(p,x,0,z);
  cylinder(g,0,.42,0,.070,.095,.82,'#665264',12);
  cylinder(g,0,.08,0,.39,.34,.09,'#816268',16);
  cylinder(g,0,y,0,.76,.76,.16,'#ca6d69',24);
  cylinder(g,0,y+.086,0,.75,.75,.033,'#f5cea9',24);
  for(let i=0;i<16;i++) {
    const a=i*Math.PI/8;
    ball(g,Math.sin(a)*.75,y-.080,Math.cos(a)*.75,.034,.046,.034,'#f5ccad');
  }
  plate(g,-.33,1.04,.12,.23); plate(g,.33,1.04,.12,.23);
  return {g,flame:candle(g,0,1.04,-.22)};
}

export function phone(p,x,y,z) {
  const g=group(p,x,y,z);
  box(g,0,0,0,.45,.75,.065,'#3e3e57');
  box(g,0,.022,.039,.381,.61,.02,'#82d2b4',false,false);
  sign(g,0,.070,-.044,.338,.25,['CALLING'],{flat:true,fg:'#214f55',face:'Arial'});
  box(g,0,.324,.054,.12,.028,.017,'#3b4b66',false);
  ball(g,0,-.30,.052,.043,.043,.01,'#c8e1cf',false);
  return g;
}

export function microwave(p,x,y,z) {
  const g=group(p,x,y,z);
  box(g,0,.40,0,1.46,.81,.66,'#b9ac9f');
  box(g,-.15,.43,.335,.98,.62,.025,'#69627e');
  box(g,-.15,.43,.353,.85,.52,.023,'#3c3b54');
  box(g,-.15,.222,.371,.72,.056,.045,'#837580');
  box(g,-.15,.221,.394,.54,.017,.035,'#a39a92',false);
  const door=group(g,-.69,.42,.357);
  box(door,.525,0,0,1.05,.67,.08,'#494e69');
  box(door,.525,0,.05,.80,.47,.025,'#7b7894',false);
  box(door,.525,0,.068,.68,.34,.022,'#4b4d65',false);
  for(let i=0;i<7;i++) box(door,.28+i*.08,0,.084,.009,.32,.004,'#7c7187',false);
  box(door,.96,0,.11,.056,.37,.092,'#c5beb4');
  const display=sign(g,.555,.591,.330,.245,.115,['00:01'],{fg:'#c3f9a6',fill:'#364f53',rim:'#9cae91',face:'Arial'});
  for(let i=0;i<4;i++) ball(g,.49+(i%2)*.12,.38-Math.floor(i/2)*.112,.373,.034,.026,.017,'#d9cdc9');
  return {g,door,display};
}

export function meal(p,x,y,z,r=1) {
  const g=group(p,x,y,z); g.scale.setScalar(r);
  plate(g,0,0,0,.48);
  for(let i=0;i<30;i++) {
    const a=i*2.4, d=.30*Math.sqrt(random(i+7));
    const m=cylinder(g,Math.cos(a)*d,.073+random(i)*.075,Math.sin(a)*d,.026,.029,.086,
      ['#f3bc68','#edaa4e','#ffd188','#e49853'][i%4],7,false);
    m.rotation.x=1.33; m.rotation.z=i*.51;
  }
  for(let i=0;i<5;i++){
    const leaf=ball(g,(i-2)*.052,.15,Math.sin(i)*.066,.059,.023,.031,'#64965c');
    leaf.rotation.y=i*1.20;
  }
  return g;
}
