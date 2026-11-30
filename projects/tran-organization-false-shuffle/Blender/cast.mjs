export const cast = {
  van: { hairStyle:'bun', hair:'#252127', outfit:'suit', top:'#472b40', shirt:'#efe1cd', tie:'#bc8051' },
  dealer: { hairStyle:'sweep', hair:'#45332b', outfit:'suit', top:'#574339', shirt:'#f2e5cc', tie:'#b14f4d' },
  bettor: { hairStyle:'curly', hair:'#3e2b24', glasses:'round', outfit:'trench', top:'#876747' },
  watch: { hairStyle:'long', hair:'#28212b', outfit:'suit', top:'#354853', shirt:'#dfcbb0', tie:'#9c7269' },
  tech: { hairStyle:'curly', hair:'#34302a', glasses:'round', outfit:'hoodie', top:'#606d46' },
  agent: { hairStyle:'sweep', hair:'#362e26', outfit:'suit', top:'#343e52', shirt:'#e5d7bb', tie:'#a47d49' }
};

const idle = { expr:'think', stop:'smirk', gaze:.57, L:'hip', l:'hang', R:'hold', r:'hang', tilt:4, blink:true };
const stand = { l:'hip', L:'hip', r:'hold', R:'hold' };
const seated = { seated:true, l:'hold', L:'hold', r:'hold', R:'hold' };

export const banks = {
  van: {
    greet: { ...stand, expr:'think', stop:'smile', gaze:.62, R:'wave' },
    lower: { ...stand, expr:'smile', stop:'smirk', gaze:.62, r:'wave' },
    point: { ...stand, expr:'smirk', stop:'sly', gaze:.8, R:'point' },
    lean_in: { ...stand, expr:'sly', stop:'smirk', gaze:-.46, r:'point', R:'holdUp' },
    finish: { ...stand, expr:'smirk', gaze:.55, r:'holdUp', blink:true },
  },
  dealer: {
    glance: { ...stand, expr:'think', stop:'stern', gaze:-.72, L:'holdUp' },
  },
  bettor: {
    watch: { ...seated, expr:'smirk', stop:'grin', gaze:-.95, R:'thumb' },
    bet: { ...idle, expr:'think', stop:'grin', gaze:-.8, seated:true, detachedArm:'L' },
    jolt: { ...seated, expr:'grin', stop:'shock', gaze:-.42, L:'up', R:'holdUp' },
    doubt: { ...seated, expr:'shock', stop:'nervous', gaze:-1, l:'up', L:'chin', r:'holdUp' },
    sink: { ...seated, expr:'nervous', stop:'think', gaze:.20, l:'chin', R:'holdUp' }
  },
  watch: {
    watch: { ...stand, expr:'think', stop:'stern', gaze:-.72, L:'holdUp' },
    listen: { ...stand, expr:'think', stop:'stern', gaze:.46, L:'ear' },
    signal: { ...stand, expr:'stern', stop:'sly', gaze:-.72, l:'ear', L:'holdUp', R:'point' },
    conceal: { ...stand, expr:'sly', stop:'think', gaze:.26, l:'holdUp', r:'point', blink:true },
  },
  tech: {
    notice: { ...seated, expr:'think', stop:'shock', gaze:.82, R:'point' },
    answer: { ...seated, expr:'shock', stop:'smirk', gaze:-.38, r:'point', R:'holdUp', L:'holdUp' },
    confirm: { ...seated, expr:'smirk', stop:'grin', gaze:.74, r:'holdUp', l:'holdUp', R:'thumb' },
  },
  agent: {
    check: { ...stand, expr:'stern', stop:'think', gaze:.84, R:'holdUp' },
    return: { ...stand, expr:'think', stop:'stern', gaze:-.76, r:'holdUp', L:'holdUp' },
    mask: { ...stand, expr:'stern', gaze:-.46, l:'holdUp', blink:true },
    flash: { ...stand, expr:'stern', stop:'sly', gaze:.49, R:'point' },
    settle: { ...stand, expr:'sly', stop:'smirk', gaze:.55, r:'point', R:'holdUp' },
  },
};
