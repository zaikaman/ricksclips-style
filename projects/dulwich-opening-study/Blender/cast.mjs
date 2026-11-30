export const cast = {
  host: { hairStyle:'curly', hair:'#463029', outfit:'suit', top:'#895448', shirt:'#e9d2aa', tie:'#b88945' },
  guest: { hairStyle:'long', hair:'#45322c', glasses:'round', outfit:'trench', top:'#457369' },
  writer: { hairStyle:'curly', hair:'#463029', outfit:'hoodie', top:'#ad6e51', print:'#ddb56d' }
};

export const banks = {
  host: {
    proud: { expr:'grin', stop:'sly', L:'hip', gaze:.46, tilt:4, detachedArm:'R' },
    glance: { expr:'sly', stop:'think', L:'hip', gaze:.81, tilt:-3, blink:true, detachedArm:'R' },
    reveal: { expr:'sly', stop:'beam', L:'hip', gaze:.68, tilt:-6, detachedArm:'R' },
  },
  guest: {
    watch: { expr:'smile', stop:'think', r:'hip', R:'chin', L:'hang', gaze:-.78, tilt:-4 },
    nod: { expr:'think', R:'chin', r:'chin', L:'hang', gaze:-.79, tilt:5, blink:true },
    react: { expr:'think', stop:'shock', r:'chin', R:'mouth', l:'hang', L:'holdUp', gaze:-.84, tilt:8 },
  },
  writer: {
    street: { expr:'think', stop:'sly', r:'hip', R:'point', L:'hang', gaze:.83, tilt:-4 },
    work: { expr:'think', L:'hip', gaze:.80, detachedArm:'R' },
    click: { expr:'think', stop:'sly', L:'hip', gaze:.94, tilt:5, detachedArm:'R' },
  }
};
