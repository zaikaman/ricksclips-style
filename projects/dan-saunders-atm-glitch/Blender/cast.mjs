export const cast = {
  dan: {hairStyle:'hair', hair:'#40342c', outfit:'tee', top:'#a3583e', trim:'#434b54', pants:'#322f3a', goatee:true},
  friend: {hat:'beanie', hatCol:'#8d563e', outfit:'hoodie', top:'#347a77', print:'#ebb66f'},
  guest: {hairStyle:'long', hair:'#493044', outfit:'trench', top:'#b38455', glasses:'round'},
  guard: {hat:'cap', hatCol:'#293448', outfit:'suit', top:'#333f55', shirt:'#4c5d70'},
  porter: {hairStyle:'bun', hair:'#332f37', outfit:'suit', top:'#703b59', shirt:'#e6d8ba'},
  anchor: {hairStyle:'curly', hair:'#573e37', outfit:'suit', top:'#325575', shirt:'#f0ddd0', tie:'#c98063'}
};

export const banks = {
  dan: {
    reach: {expr:'think', stop:'shock', gaze:1, R:'hold', L:'hip', tilt:-5, detachedArm:'R'},
    rich: {expr:'shock', stop:'beam', gaze:.64, R:'holdUp', L:'mouth', l:'wave', tilt:3},
    shift: {expr:'think', stop:'sly', gaze:-.64, R:'hold', r:'hip', L:'holdUp', l:'point', tilt:2, blink:true},
    walk: {expr:'smirk', stop:'smile', gaze:.6, R:'hold', r:'hang', L:'hang', l:'hold', tilt:-4, walk:true},
    toast: {expr:'smirk', stop:'beam', gaze:-.66, R:'thumb', r:'hold', L:'wave', l:'hip', tilt:-6, seated:true},
    pay: {expr:'smile', stop:'grin', gaze:.75, R:'hold', r:'point', L:'hold', l:'holdUp', tilt:4, seated:true},
    doze: {expr:'sleepy', R:'hang', r:'hang', L:'hang', l:'hang', tilt:-15, seated:true},
    wake: {expr:'sleepy', stop:'shock', gaze:.91, R:'mouth', r:'hang', L:'holdUp', l:'hang', tilt:8, seated:true},
    listen: {expr:'nervous', stop:'shock', gaze:1, R:'chin', r:'hang', L:'cross', l:'hang', tilt:-11, blink:true},
    admit: {expr:'nervous', stop:'stern', gaze:-.39, R:'ear', r:'hold', L:'hip', tilt:5},
    speak: {expr:'think', stop:'stern', gaze:.43, R:'holdUp', r:'hold', L:'hold', l:'holdUp', tilt:4, talk:true, seated:true},
    cell: {expr:'nervous', stop:'think', gaze:-.7, R:'cross', r:'hang', L:'cross', l:'hang', tilt:7, blink:true}
  },
  friend: {
    cheer: {expr:'grin', stop:'beam', gaze:.62, R:'wave', r:'up', L:'thumb', l:'hold', tilt:-7},
    fly: {expr:'shock', stop:'beam', gaze:.85, R:'thumb', r:'hold', L:'holdUp', l:'hold', tilt:-5, seated:true}
  },
  guest: {react:{expr:'think', stop:'grin', gaze:-.78, R:'mouth', r:'hang', L:'wave', l:'hold', tilt:8, blink:true}},
  guard: {wait:{expr:'stern', stop:'think', gaze:.55, R:'hip', r:'cross', L:'hold', l:'cross', tilt:5}},
  porter: {
    knock:{expr:'think', stop:'smile', gaze:-.86, R:'hold', L:'point', l:'hold', tilt:3, detachedArm:'L'},
    offer:{expr:'smile', stop:'grin', gaze:-.52, R:'hold', r:'holdUp', L:'hold', l:'holdUp', tilt:-2}
  },
  anchor: {read:{expr:'think', stop:'stern', gaze:-.9, R:'hold', r:'point', L:'holdUp', l:'hold', tilt:-3, seated:true}}
};

