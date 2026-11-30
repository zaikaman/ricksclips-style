const shoji = {hat:'cap',hatCol:'#24384f',outfit:'outdoor',top:'#386a70',shirt:'#ede4d2',pants:'#2b405a',shoes:'#a6987f'};
const passenger = {hairStyle:'bob',hair:'#442f36',outfit:'trench',top:'#d28c45',shirt:'#f3e4ce',pants:'#394a53',shoes:'#522e32'};
const publisher = {hairStyle:'hair',hair:'#3f3643',outfit:'suit',top:'#64516a',shirt:'#ebe7db',tie:'#b76953',glasses:'round'};
const student = {hairStyle:'bun',hair:'#563744',outfit:'hoodie',top:'#a64d54',pants:'#465164',shoes:'#45363d'};
const diner = {hairStyle:'hair',hair:'#3a3432',outfit:'sweater',top:'#b9853c',pants:'#363c50'};

export const cast = {shoji, passenger, publisher, student, diner};
export const banks = {
  shoji: {
    wait:{expr:'neutral',stop:'smile',gaze:.62,R:'hold',r:'hang',L:'hip',l:'hip',blink:true},
    wave:{expr:'smile',stop:'smile',gaze:.93,R:'wave',r:'hang',L:'hip',l:'hip',tilt:-4},
    hold:{expr:'smile',gaze:.85,R:'wave',r:'wave',L:'hip',l:'hip',blink:true},
    declined:{expr:'think',stop:'stern',gaze:.72,R:'hold',r:'hold',L:'hip',l:'hip',tilt:5},
  },
  passenger: {
    notice:{expr:'think',stop:'smile',gaze:-.85,L:'hold',l:'hang',R:'hip',r:'hip',tilt:-6},
    reply:{expr:'smile',stop:'grin',gaze:-.92,L:'wave',l:'hold',R:'hip',r:'hip',blink:true},
  },
  publisher: {point:{expr:'stern',stop:'stern',R:'point',r:'hip',L:'hip',l:'hip',gaze:.8}},
  student: {camera:{expr:'think',stop:'smile',R:'up',r:'hold',L:'hold',l:'hold',gaze:.8}},
  diner: {eat:{expr:'think',stop:'smile',R:'hold',r:'hip',L:'hold',l:'hold',gaze:-.6}},
};
