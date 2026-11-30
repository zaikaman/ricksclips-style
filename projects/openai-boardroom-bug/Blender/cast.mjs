// Stylized characters for the reenactment.
export const cast = {
  engineer: { hairStyle:'hair', hair:'#352c2b', glasses:'round', outfit:'hoodie', top:'#896746' },
  security: { hairStyle:'bun', hair:'#49342c', outfit:'trench', top:'#2e535d', shirt:'#dbc7a6' },
  counsel: { hairStyle:'curly', hair:'#654737', outfit:'suit', top:'#573f55', shirt:'#dfcebc', tie:'#ae7452' },
  executive: { hairStyle:'long', hair:'#573e40', outfit:'suit', top:'#5c596c', shirt:'#d9cabb' }
};

export const banks = {
  engineer: {
    typing: { expr:'think', gaze:.72, l:'hold', L:'holdUp', blink:true, detachedArm:'R' },
    glance: { expr:'think', stop:'nervous', gaze:-.8, l:'hip', L:'hold', tilt:-7, blink:true },
    reach: { expr:'think', gaze:.72, L:'hip', tilt:5, detachedArm:'R' }
  },
  security: {
    inspect: { expr:'stern', stop:'think', gaze:-.8, r:'hip', R:'chin', tilt:8 },
    recover: { expr:'think', stop:'shock', gaze:-.7, R:'hip', tilt:-6, detachedArm:'L' }
  },
  counsel: {
    read: { expr:'think', stop:'stern', gaze:.64, l:'hip', L:'hold', r:'hold', R:'point', tilt:-5 },
    listen: { expr:'think', gaze:-.74, l:'hold', L:'hold', r:'hold', R:'chin', seated:true, blink:true }
  },
  executive: {
    speak: { expr:'think', stop:'stern', gaze:.64, l:'hold', L:'hold', r:'hold', R:'point', seated:true, talk:true }
  }
};
