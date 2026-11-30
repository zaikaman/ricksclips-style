const ink = {acted:true,hairStyle:'hair',outfit:'suit'};
export const cast = {
  worker: {...ink,headScale:.94,hair:'#312632',top:'#216b86',shirt:'#f5e7cf',tie:'#dd8a45',
           lanyard:'#314866',shoes:'#362631'},
  manager: {...ink,headScale:.92,hair:'#aaa1a5',top:'#6c374c',shirt:'#f1e3cc',tie:'#203753',
            glasses:'office',trim:'#a97070',pin:true,shoes:'#37232b'},
  neighbor: {...ink,headScale:.92,hair:'#493432',hat:'beanie',hatCol:'#c8873e',hatLift:14,outfit:'hoodie',
             top:'#23806e',pants:'#3e515e',print:'#deb168',shoes:'#694132'},
  replacement: {...ink,headScale:.89,hairStyle:'bun',hair:'#583552',outfit:'trench',top:'#ad7a3e',shirt:'#eee6d3'},
  colleague: {...ink,headScale:.91,hairStyle:'spiky',hair:'#4b342c',top:'#6d5e8e',shirt:'#e2dbcb',tie:'#99a260'},
};

const key = (at,expr,channels={}) => ({at,expr,...channels});
const bank = (acting,options={}) => ({steps:25,acting,...options});
const seat = acting => bank(acting,{seated:true});

export const banks = {
  worker: {
    notice:bank([
      key(0,'think',{look:-.82,turn:-.47,L:'hold',headTilt:-5,headShift:-5}),
      key(.21,'think',{look:-.17,lookY:.84,turn:-.21,headTilt:6,closure:.84}),
      key(.42,'shock',{look:.17,turn:.08,closure:0,headTilt:-9,headDrop:-14,R:'mouth',brow:4}),
      key(.70,'shock',{look:-.81,turn:-.38,headTilt:-6,headShift:4}),
      key(1,'nervous',{look:-.62,headTilt:-4,headDrop:-4}),
    ]),
    walk:bank([
      key(0,'think',{look:.72,turn:.32,L:'hold',R:'hang',headTilt:-5}),
      key(.23,'think',{R:'hip',L:'hang',headTilt:-1}),
      key(.52,'think',{R:'hold',L:'hang',headTilt:3}),
      key(.79,'think',{R:'hip',L:'hold',headTilt:0}),
      key(1,'think',{R:'hang',L:'hold',headTilt:-5}),
    ],{walk:true,plantedWalk:172}),
    ask:bank([
      key(0,'think',{look:.74,turn:.48,headTilt:8}),
      key(.31,'think',{look:.91,turn:.55,R:'holdUp',talk:.54,headShift:9}),
      key(.58,'nervous',{R:'staff',talk:0,headTilt:3,brow:7}),
      key(1,'nervous',{lookY:.70,headDrop:12,R:'hang',headTilt:9}),
    ]),
    threshold:bank([
      key(0,'think',{look:.95,R:'hold',headTilt:4,turn:.6}),
      key(.28,'think',{lookY:.70,headShift:11,headTilt:9}),
      key(.57,'shock',{look:.68,lookY:-.2,R:'mouth',headDrop:-7,headTilt:-4}),
      key(1,'think',{look:.9,R:'hold',headTilt:5}),
    ]),
    sit:seat([
      key(0,'think',{look:.83,turn:.48,headTilt:4,L:'hold',R:'hold'}),
      key(.35,'think',{lookY:-.88,look:.57,headTilt:-5,headDrop:-5}),
      key(.68,'smile',{lookY:.11,look:.85,turn:.43,headTilt:4}),
      key(1,'smile',{lookY:.36,headTilt:5}),
    ]),
    relax:seat([
      key(0,'smile',{look:.5,turn:.3,headTilt:4,R:'hold',L:'hold'}),
      key(.27,'grin',{look:.82,headTilt:-5,R:'holdUp',headDrop:-5,talk:.22}),
      key(.57,'beam',{look:.91,headTilt:-9,R:'thumb',talk:0,closure:.5}),
      key(1,'grin',{look:.62,closure:0,headTilt:1,R:'holdUp',headDrop:0}),
    ]),
    wait:seat([
      key(0,'smile',{look:.57,turn:.33,headTilt:2,R:'hold',L:'hold'}),
      key(.40,'think',{look:-.78,turn:-.42,headTilt:-9,R:'chin',headShift:-7}),
      key(.61,'think',{look:-.48,lookY:-.82,turn:-.28,brow:5}),
      key(1,'nervous',{look:-.34,lookY:.15,headTilt:-7,headDrop:6}),
    ]),
    missing:seat([
      key(0,'think',{look:.80,turn:.55,R:'staff',L:'hold',headTilt:7}),
      key(.29,'shock',{look:.99,lookY:.43,headTilt:1,R:'mouth',headShift:9,headDrop:-10}),
      key(.64,'nervous',{look:.81,lookY:.82,R:'hold',headTilt:8,headDrop:3}),
      key(1,'think',{look:.79,lookY:.65,headTilt:12,headDrop:9}),
    ]),
    empty:seat([
      key(0,'think',{look:.79,lookY:.65,turn:.43,headTilt:12,headDrop:9,R:'hold',L:'hold'}),
      key(.23,'nervous',{look:-.67,lookY:.39,turn:-.38,R:'chin',headTilt:-4}),
      key(.52,'bored',{look:-.24,lookY:1,turn:-.17,headTilt:5,headDrop:15,closure:.85}),
      key(.78,'stern',{look:-.15,lookY:.73,turn:-.15,closure:0,headTilt:8,R:'hold'}),
      key(1,'stern',{lookY:.9,headTilt:11,headDrop:17,L:'cross'}),
    ]),
    clock:seat([
      key(0,'stern',{look:.82,lookY:.76,turn:.48,headTilt:10,headDrop:15,L:'cross',R:'hold'}),
      key(.30,'think',{look:.91,lookY:-.95,headTilt:-9,headDrop:-7,R:'chin',brow:7}),
      key(.59,'sly',{look:.91,lookY:-.59,headTilt:-6,headDrop:-4}),
      key(1,'think',{look:.20,lookY:.65,turn:.2,headTilt:6,headDrop:12,R:'hold'}),
    ]),
  },
  manager: {
    lead:bank([
      key(0,'smirk',{look:-.73,turn:-.43,L:'hang',R:'hold',headTilt:2}),
      key(.32,'smirk',{R:'hang',L:'hold',headTilt:-2}),
      key(.56,'smirk',{R:'hang',L:'hold',headTilt:-1}),
      key(.78,'smirk',{R:'hold',L:'hang',headTilt:1}),
      key(1,'smirk',{R:'hold',L:'hang',headTilt:2}),
    ],{walk:true,plantedWalk:171}),
    invite:bank([
      key(0,'smile',{look:-.54,turn:-.25,L:'hip',headTilt:2}),
      key(.34,'sly',{look:-.86,turn:-.43,L:'hold',headTilt:-5,brow:6}),
      key(.66,'smugsmile',{look:-.91,L:'holdUp',headTilt:3,closure:.25}),
      key(1,'smirk',{look:-.65,turn:-.34,L:'hold',headTilt:4,closure:0}),
    ],{detachedArm:'R'}),
    check:bank([
      key(0,'smirk',{look:-.63,turn:-.41,headTilt:-3}),
      key(.26,'smile',{look:-.82,R:'point',L:'hold',talk:.62,headDrop:-6}),
      key(.45,'grin',{look:-.87,R:'point',L:'hold',talk:0,headTilt:7}),
      key(.68,'smile',{look:-.88,R:'holdUp',L:'hip',talk:.60,headTilt:0,closure:.54}),
      key(1,'smirk',{look:-.75,R:'hip',L:'hip',talk:0,headTilt:-5,closure:0}),
    ]),
  },
  neighbor: {
    phone:seat([
      key(0,'bored',{look:-.32,lookY:.9,turn:.25,R:'hold',L:'hold',headTilt:10,headDrop:8}),
      key(.25,'think',{look:.58,lookY:.9,R:'holdUp',L:'chin',headTilt:4}),
      key(.51,'think',{look:-.78,lookY:.43,turn:-.34,L:'hold',closure:.7,headTilt:-7}),
      key(.77,'smirk',{look:-.78,lookY:.06,closure:0,headTilt:-9}),
      key(1,'smile',{look:-.7,turn:-.34,headDrop:0,R:'holdUp'}),
    ]),
    proud:seat([
      key(0,'smile',{look:-.7,turn:-.34,headTilt:-9,R:'holdUp',L:'hold'}),
      key(.25,'sly',{look:-.91,L:'staff',headTilt:1,brow:6}),
      key(.54,'grin',{look:-.79,L:'point',talk:.33,headTilt:-6,headDrop:-7}),
      key(.78,'laugh',{look:-.85,L:'thumb',talk:0,headTilt:-10,closure:.48}),
      key(1,'smirk',{look:-.75,L:'hold',closure:0,headDrop:1}),
    ]),
  },
  replacement: {
    work:bank([
      key(0,'bored',{look:.43,lookY:.72,L:'hold',R:'hold',headTilt:4}),
      key(.32,'think',{look:-.66,turn:-.46,L:'holdUp',headTilt:-4}),
      key(.61,'think',{lookY:.82,L:'hold',R:'staff',headTilt:3}),
      key(1,'smile',{lookY:.12,look:-.42,R:'hold',headTilt:-5}),
    ]),
  },
  colleague: {
    shrug:bank([
      key(0,'think',{look:-.73,turn:-.45,headTilt:-6,L:'hold',R:'hold'}),
      key(.21,'shock',{look:-.72,headDrop:-8,L:'holdUp',R:'holdUp',brow:5}),
      key(.47,'nervous',{look:.87,turn:.47,headTilt:6,L:'staff',closure:.84}),
      key(.75,'nervous',{look:.86,lookY:.7,closure:0,headTilt:9,R:'chin'}),
      key(1,'bored',{look:.82,lookY:.8,R:'hang',L:'hang',headDrop:12}),
    ]),
  },
};
