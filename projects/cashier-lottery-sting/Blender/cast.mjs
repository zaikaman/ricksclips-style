// Cast and pose banks for Why Cashiers Keep Winning The Lottery.
export const cast = {
  kyle: {
    acted: true,
    outfit: 'polo',
    top: '#df3229',
    pants: '#28303d',
    tag: 'KYLE',
    hairStyle: 'cowlick',
    hair: '#734523',
  },
  kyleBack: {
    outfit: 'polo',
    top: '#df3229',
    hairStyle: 'cowlick',
    hair: '#734523',
    backView: true,
  },
  kyleSuit: {
    acted: true,
    outfit: 'thriftSuit',
    top: '#7c5127',
    tie: '#f2b930',
    hairStyle: 'cowlick',
    hair: '#734523',
  },
  kyleSuitBack: {
    outfit: 'thriftSuit',
    top: '#7c5127',
    hairStyle: 'cowlick',
    hair: '#734523',
    backView: true,
  },
  kyleCaptain: {
    acted: true,
    outfit: 'suit',
    top: '#f4f2ec',
    shirt: '#ffffff',
    tie: '#1f3e6e',
    trim: '#e5c158',
    hat: 'captainHat',
  },
  agentFish: {
    acted: true,
    outfit: 'raincoat',
    top: '#e5a824',
    hat: 'fishingHat',
    hatCol: '#6e8249',
    band: '#4c5c32',
    moustache: '#6b4428',
  },
  agentFishBack: {
    outfit: 'raincoat',
    top: '#e5a824',
    hat: 'fishingHat',
    hatCol: '#6e8249',
    band: '#4c5c32',
    hair: '#6b4428',
    backView: true,
  },
  agentSuit: {
    acted: true,
    outfit: 'agentSuit',
    top: '#2d446e',
    tie: '#1c2436',
    beltBadge: true,
    hairStyle: 'sidePart',
    hair: '#6b4428',
    moustache: '#6b4428',
  },
  claimLady: {
    acted: true,
    outfit: 'cardigan',
    top: '#228e96',
    hairStyle: 'curlyLady',
    hair: '#9e5225',
    pencil: true,
    glasses: 'chain',
  },
  cop1: {
    outfit: 'police',
    top: '#223354',
    hat: 'policeCap',
    hatCol: '#233354',
  },
  cop2: {
    outfit: 'police',
    top: '#223354',
    hat: 'policeCap',
    hatCol: '#233354',
    moustache: '#3b281c',
  },
  friend1: {
    outfit: 'tee',
    top: '#e85a71',
    pants: '#28303d',
    hairStyle: 'long',
    hair: '#f2c14e',
  },
  friend2: {
    outfit: 'tee',
    top: '#3ea8d8',
    pants: '#28303d',
    hairStyle: 'spiky',
    hair: '#3a2a22',
  },
  friend3: {
    outfit: 'tee',
    top: '#f5a623',
    pants: '#28303d',
    hairStyle: 'bun',
    hair: '#4f3222',
  },
  trainee: {
    acted: true,
    outfit: 'polo',
    top: '#df3229',
    pants: '#28303d',
    tag: 'TRAINEE',
    hairStyle: 'spiky',
    hair: '#4a3525',
  },
};

export const banks = {
  kyle: {
    scan: {
      steps: 18,
      detachedArm: 'R',
      acting: [
        { at: 0, expr: 'unimpressed', look: 0.1, lookY: 0.55, L: 'hang', R: 'hang', headDrop: 4 },
        { at: 0.45, expr: 'unimpressed', look: 0.25, lookY: 0.65, headTilt: -3 },
        { at: 0.72, expr: 'unimpressed', closure: 0.88 },
        { at: 1, expr: 'unimpressed', look: 0.0, lookY: 0.50, closure: 0, headTilt: 0 },
      ],
    },
    shock_lie: {
      steps: 32,
      detachedArm: 'R',
      acting: [
        { at: 0, expr: 'sweatShock', look: -0.25, lookY: 0.25, L: 'hang', R: 'hang', headDrop: -4 },
        { at: 0.24, expr: 'sweatShock', closure: 0.92, headDrop: 2 },
        { at: 0.42, expr: 'bored', look: 0.05, lookY: 0, closure: 0, headDrop: 0, turn: 0.1 },
        { at: 0.56, expr: 'bored', talk: 0.78, L: 'hip' },
        { at: 0.70, expr: 'bored', talk: 0.15, headTilt: -4 },
        { at: 0.84, expr: 'smugsmile', talk: 0.68, L: 'hang' },
        { at: 1, expr: 'smirk', talk: 0, headTilt: 0, turn: 0 },
      ],
    },
    trash_legs: {
      steps: 16,
      expr: 'shock',
      l: 'up',
      L: 'wave',
      r: 'wave',
      R: 'up',
      tilt: 6,
    },
    trash_peek: {
      steps: 24,
      propR: 'ticket',
      acting: [
        { at: 0, expr: 'bored', look: -0.2, lookY: 0.3, L: 'hang', R: 'holdUp' },
        { at: 0.42, expr: 'sly', look: 0.15, lookY: 0.1, headTilt: 4 },
        { at: 0.75, expr: 'grin', look: 0.35, lookY: -0.1, R: 'holdUp', headTilt: -3 },
        { at: 1, expr: 'grin', look: 0.1, lookY: 0, R: 'holdUp', headTilt: 0 },
      ],
    },
    wallet_smug: {
      steps: 20,
      detachedArm: 'R',
      acting: [
        { at: 0, expr: 'smugsmile', look: 0, lookY: 0.35, L: 'hold', R: 'hang', headDrop: 3 },
        { at: 0.5, expr: 'grin', look: 0.1, lookY: 0.1, closure: 0.2, headTilt: 3 },
        { at: 1, expr: 'grin', look: 0, lookY: 0.2, closure: 0, headTilt: 0 },
      ],
    },
  },
  kyleBack: {
    idle: { steps: 6, backView: true, l: 'hang', L: 'hang', r: 'hang', R: 'hang' },
  },
  kyleSuit: {
    drive: {
      steps: 20,
      seated: true,
      acting: [
        { at: 0, expr: 'grin', look: 0.15, L: 'hold', R: 'hold', headTilt: -2 },
        { at: 0.5, expr: 'beam', look: -0.1, closure: 0.15, headTilt: 4 },
        { at: 1, expr: 'grin', look: 0.1, closure: 0, headTilt: -2 },
      ],
    },
    wait_cycle: {
      steps: 30,
      seated: true,
      acting: [
        { at: 0, expr: 'bored', look: -0.2, L: 'chin', R: 'hip', headTilt: -4 },
        { at: 0.32, expr: 'sleepy', look: 0.2, closure: 0.85, headDrop: 8, L: 'cross', R: 'cross' },
        { at: 0.55, expr: 'neutral', look: 0, closure: 0, headDrop: 2, L: 'hang', R: 'hang' },
        { at: 0.78, expr: 'teethGrin', look: 0.1, L: 'up', R: 'up', headDrop: -6, squash: -0.04 },
        { at: 1, expr: 'teethGrin', look: 0, L: 'up', R: 'up', headDrop: -4, squash: 0 },
      ],
    },
    busted: {
      steps: 30,
      seated: true,
      acting: [
        { at: 0, expr: 'teethGrin', look: 0.05, L: 'up', R: 'up', headDrop: -4 },
        { at: 0.35, expr: 'awkwardSmile', look: -0.35, turn: -0.25, L: 'wave', R: 'wave' },
        { at: 0.62, expr: 'shock', look: -0.45, turn: -0.35, L: 'hang', R: 'hang', headDrop: 3 },
        { at: 0.84, expr: 'horrified', look: -0.1, turn: -0.1, L: 'hang', R: 'hang', headDrop: 6, squash: 0.05 },
        { at: 1, expr: 'horrified', look: 0, turn: 0, headDrop: 5, squash: 0 },
      ],
    },
  },
  kyleSuitBack: {
    idle: { steps: 6, backView: true, l: 'hang', L: 'hang', r: 'hang', R: 'hang' },
  },
  kyleCaptain: {
    steer: {
      steps: 18,
      acting: [
        { at: 0, expr: 'grin', look: -0.1, L: 'hold', R: 'hold', headTilt: 3 },
        { at: 0.5, expr: 'beam', look: 0.15, L: 'hold', R: 'wave', headTilt: -3 },
        { at: 1, expr: 'grin', look: 0, L: 'hold', R: 'hold', headTilt: 2 },
      ],
    },
  },
  agentFish: {
    shrug_leave: {
      steps: 26,
      acting: [
        { at: 0, expr: 'neutral', look: -0.2, L: 'hang', R: 'hang' },
        { at: 0.25, expr: 'think', look: 0, L: 'hip', R: 'hip', headTilt: 5, brow: 3 },
        { at: 0.50, expr: 'bored', talk: 0.72, L: 'wave', R: 'wave', headTilt: -5 },
        { at: 0.78, expr: 'sleepy', talk: 0.35, L: 'hang', R: 'hang', headDrop: 4 },
        { at: 1, expr: 'bored', talk: 0, L: 'hang', R: 'hang', headTilt: 0 },
      ],
    },
  },
  agentFishBack: {
    walk_out: { steps: 14, backView: true, walk: true, plantedWalk: 90, l: 'hang', L: 'hang', r: 'hang', R: 'hang' },
    walk_in: { steps: 14, backView: true, walk: true, plantedWalk: 90, l: 'hang', L: 'hang', r: 'hang', R: 'hang', propR: 'briefcase' },
  },
  agentSuit: {
    enter_bust: {
      steps: 20,
      walk: true,
      plantedWalk: 80,
      propL: 'fishingHat',
      acting: [
        { at: 0, expr: 'stern', look: 0.25, L: 'hold', R: 'hang' },
        { at: 0.5, expr: 'stern', look: 0.15, L: 'hold', R: 'hip', headTilt: -2 },
        { at: 1, expr: 'angry', look: 0.20, L: 'hold', R: 'hip', headTilt: 0 },
      ],
    },
  },
  claimLady: {
    inspect_alarm: {
      steps: 32,
      detachedArm: 'R',
      propL: 'ticket',
      acting: [
        { at: 0, expr: 'think', look: 0, lookY: 0.45, L: 'hold', R: 'hang', headDrop: 5 },
        { at: 0.26, expr: 'shock', look: 0, lookY: 0.15, L: 'holdUp', headDrop: -3 },
        { at: 0.48, expr: 'awkwardSmile', talk: 0.7, look: 0.1, L: 'holdUp', headTilt: 4 },
        { at: 0.74, expr: 'teethGrin', talk: 0.4, look: 0.15, L: 'holdUp', headTilt: -2 },
        { at: 1, expr: 'awkwardSmile', talk: 0, look: 0.25, lookY: 0.25, L: 'holdUp', headTilt: 0 },
      ],
    },
  },
  cop1: {
    step_in: { steps: 14, walk: true, plantedWalk: 75, expr: 'stern', l: 'hang', L: 'hip', r: 'hang', R: 'hang', gaze: 0.2 },
  },
  cop2: {
    step_in: { steps: 14, walk: true, plantedWalk: 75, expr: 'stern', l: 'hang', L: 'hang', r: 'hang', R: 'hip', gaze: -0.2 },
  },
  friend1: {
    party: { steps: 10, seated: true, expr: 'laugh', l: 'up', L: 'wave', r: 'wave', R: 'up', tilt: 5 },
  },
  friend2: {
    party: { steps: 10, seated: true, expr: 'grin', l: 'wave', L: 'up', r: 'up', R: 'wave', tilt: -5 },
  },
  friend3: {
    party: { steps: 10, seated: true, expr: 'beam', l: 'up', L: 'up', r: 'wave', R: 'up', tilt: 4 },
  },
  trainee: {
    scan_loop: {
      steps: 18,
      detachedArm: 'R',
      acting: [
        { at: 0, expr: 'neutral', look: -0.15, lookY: 0.45, L: 'hang', R: 'hang', headDrop: 3 },
        { at: 0.5, expr: 'shock', look: -0.1, lookY: 0.3, headDrop: -2 },
        { at: 1, expr: 'neutral', look: -0.15, lookY: 0.45, headDrop: 3 },
      ],
    },
  },
};
