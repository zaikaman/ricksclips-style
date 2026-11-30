export const cast = {
  impostor: {
    hat: 'cap', hatCol: '#5a4e49', glasses: 'dark',
    outfit: 'trench', top: '#6b5647', pants: '#383c3c', shoes: '#272628'
  },
  teller: {
    hairStyle: 'hair', hair: '#493436',
    outfit: 'suit', top: '#42696c', shirt: '#f2e2c3', pants: '#374344'
  },
  manager: {
    hairStyle: 'bun', hair: '#29252e',
    outfit: 'suit', top: '#785260', shirt: '#e9d7c3', tie: '#b88d59', pants: '#373238'
  },
  holder: {
    hairStyle: 'curly', hair: '#a79a88', moustache: '#827267',
    outfit: 'hoodie', top: '#556985', pants: '#3d444c', shoes: '#32383c'
  }
};

export const banks = {
  impostor: {
    wait: { expr: 'neutral', l: 'hold', L: 'hold', gaze: .12, tilt: 2 },
    take: { expr: 'neutral', l: 'hold', L: 'hold', detachedArm: 'R', gaze: .12, tilt: 2 },
    walk: { expr: 'neutral', l: 'hold', L: 'hold', r: 'hold', R: 'hold', walk: true, plantedWalk: 56, steps: 25 },
    depart: { expr: 'neutral', l: 'hold', L: 'hold', r: 'hold', R: 'hold', detachedArm: 'R', walk: true, plantedWalk: 56, steps: 25 }
  },
  teller: {
    review: { expr: 'neutral', stop: 'think', r: 'hang', R: 'hold', gaze: -.6, tilt: 5, blink: true },
    hesitate: { expr: 'think', stop: 'nervous', r: 'hold', R: 'hold', gaze: -.8, tilt: 5, blink: true },
    pass: { expr: 'nervous', detachedArm: 'R', gaze: -.6, tilt: 5 }
  },
  manager: {
    explain: { expr: 'think', r: 'hold', R: 'point', l: 'hip', L: 'hip', gaze: -.6, tilt: -5, talk: true }
  },
  holder: {
    call: { expr: 'think', stop: 'stern', l: 'hang', L: 'hold', detachedArm: 'R', tilt: 5 },
    deny: { expr: 'stern', stop: 'think', l: 'hold', L: 'hold', detachedArm: 'R', tilt: -4, talk: true }
  }
};
