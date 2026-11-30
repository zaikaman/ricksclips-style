export const cast = {
  barkeep: {hairStyle:'curly',hair:'#664638',moustache:'#594037',outfit:'suit',top:'#7f3747',shirt:'#e6d2ac',tie:'#b78247'},
  diner: {hat:'cap',hatCol:'#4c655e',moustache:'#513a31',outfit:'trench',top:'#b7894f',shirt:'#f4e0bd',tie:'#455752'},
  regular: {hat:'fedora',hatCol:'#976b42',outfit:'suit',top:'#4c7571',shirt:'#e2d4af',tie:'#973d37'},
  runner: {kid:true,hat:'cap',hatCol:'#824940',outfit:'suit',top:'#9e6b44',shirt:'#f2dfb9',tie:'#44685f'},
  officer: {hat:'cap',hatCol:'#304b71',moustache:'#443330',outfit:'suit',top:'#3e567c',shirt:'#e1d7b8',tie:'#4e4e51',patch:'#d8a759'},
  partner: {hat:'cap',hatCol:'#304b71',outfit:'suit',top:'#415773',shirt:'#dfd2b8',tie:'#4e4e51',patch:'#d8a759'}
};

export const banks = {
  barkeep: {
    service: {expr:'sly',stop:'grin',gaze:.55,L:'hip',l:'hip',R:'hold',detachedArm:'R',blink:true},
    seize: {expr:'shock',stop:'stern',gaze:.95,L:'cross',l:'hold',R:'hold',detachedArm:'R',tilt:8},
    pose: {expr:'grin',stop:'sly',gaze:.63,L:'hip',l:'hip',R:'thumb',r:'hold',tilt:5,blink:true},
    show: {expr:'stern',stop:'beam',gaze:.70,L:'hip',l:'hip',R:'point',r:'hip',tilt:-6},
    marvel: {expr:'shock',stop:'smile',gaze:.9,L:'up',l:'hip',R:'up',r:'hip',tilt:-5}
  },
  diner: {
    wait: {expr:'think',stop:'smile',L:'hip',l:'hip',R:'hold',r:'hang',gaze:-.86,blink:true},
    bite: {expr:'grin',stop:'shock',gaze:-1,L:'hold',detachedArm:'L',R:'hip',r:'hip',tilt:-11},
    tug: {expr:'nervous',stop:'stern',gaze:-1,L:'hold',detachedArm:'L',R:'hold',r:'hip',tilt:11},
    recoil: {expr:'shock',stop:'nervous',gaze:-.84,L:'up',l:'hold',R:'up',r:'hold',tilt:9},
    watch: {expr:'stern',stop:'think',gaze:-.80,L:'chin',l:'hip',R:'hip',r:'hip',blink:true}
  },
  regular: {
    watch: {expr:'smile',stop:'grin',gaze:.94,L:'hip',l:'hip',R:'hold',r:'hang',blink:true},
    flinch: {expr:'shock',stop:'grin',gaze:.85,L:'mouth',l:'hang',R:'hip',r:'hip',tilt:8},
    marvel: {expr:'shock',stop:'nervous',gaze:.72,L:'up',l:'hold',R:'up',r:'hold',tilt:6}
  },
  runner: {
    dash: {expr:'nervous',stop:'shock',gaze:.97,L:'hold',l:'wave',R:'wave',r:'hold',walk:true,tilt:-7},
    report: {expr:'shock',stop:'nervous',gaze:.95,L:'hip',l:'hold',R:'point',r:'up',talk:true,tilt:-8}
  },
  officer: {
    approach: {expr:'stern',gaze:.9,L:'hold',l:'hang',R:'hang',r:'hold',walk:true},
    inspect: {expr:'stern',stop:'think',gaze:.86,L:'hip',l:'hip',R:'hold',detachedArm:'R'},
    award: {expr:'stern',stop:'smirk',gaze:-.85,L:'hip',l:'hip',R:'hold',detachedArm:'R',blink:true},
    pose: {expr:'stern',stop:'smile',gaze:.81,L:'hip',l:'hip',R:'thumb',r:'hold',blink:true}
  },
  partner: {
    approach: {expr:'stern',gaze:-.91,L:'hold',l:'hang',R:'hang',r:'hold',walk:true},
    halt: {expr:'stern',stop:'think',gaze:-.87,L:'up',l:'hold',R:'hip',r:'hip',tilt:4},
    watch: {expr:'think',stop:'stern',gaze:-.97,L:'hip',l:'hip',R:'hip',r:'hip',blink:true}
  }
};
