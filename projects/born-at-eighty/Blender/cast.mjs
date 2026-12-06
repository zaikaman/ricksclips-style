import { actedBank } from './acting.mjs';

const green = '#18765d';
export const cast = {
  undertaker: { acted: true, outfit: 'suit', top: '#53396c', shirt: '#f6e5d1',
    tie: '#bd6b4a', hairStyle: 'sidePart', hair: '#2a2021' },
  elder: { acted: true, outfit: 'polo', top: green, hairStyle: 'bald',
    hair: '#d4d0ca', moustache: '#b7a99e' },
  retired: { acted: true, outfit: 'polo', top: green, hairStyle: 'sidePart',
    hair: '#968274', moustache: '#aa8d78' },
  driver: { acted: true, outfit: 'suit', top: green, shirt: '#ecdebc',
    hat: 'cap', hatCol: '#1b5449', hair: '#52372c' },
  student: { acted: true, outfit: 'hoodie', top: green, hairStyle: 'sidePart',
    hair: '#553629', backpack: '#c87d35' },
  kid: { acted: true, kid: true, outfit: 'hoodie', top: green, hairStyle: 'cowlick', hair: '#553629' },
  baby: { acted: true, kid: true, outfit: 'tee', top: '#459982', hairStyle: 'cowlick', hair: '#68483b' },
  aide: { acted: true, outfit: 'tee', top: '#355dae', hairStyle: 'bun', hair: '#3b2a33' },
  nurse: { acted: true, outfit: 'tee', top: '#bf4f53', hairStyle: 'curly', hair: '#55352b' },
  instructor: { acted: true, outfit: 'suit', top: '#a85530', shirt: '#f4ce8d',
    hairStyle: 'bun', hair: '#2c252a', glasses: true },
};

const reach = (look, arm = 'R') => actedBank([
  { at: 0, expr: 'think', look: -.20, headDrop: 4, [arm]: 'hold' },
  { at: .35, look, lookY: .56, turn: look*.42, headTilt: 6, [arm]: 'point' },
  { at: .62, expr: 'smile', headDrop: -5, lookY: .14, [arm]: 'holdUp' },
  { at: 1, expr: 'grin', headTilt: 3, [arm]: 'holdUp' },
]);

export const banks = {
  undertaker: {
    knock: actedBank([
      { at: 0, expr: 'think', look: -.86, lookY: .65, turn: -.63, R: 'hold' },
      { at: .15, expr: 'shock', look: -.94, headShift: -12, headDrop: -13, headTilt: 11, R: 'mouth' },
      { at: .29, expr: 'shock', look: 0, lookY: 0, turn: 0, headShift: 0, headTilt: -6, brow: 6 },
      { at: .45, expr: 'awkwardSmile', brow: 3, headDrop: -5, R: 'mouth' },
      { at: .57, closure: .92, headTilt: 4 },
      { at: .68, closure: 0, expr: 'think', look: -.85, lookY: .70, turn: -.55, headDrop: 7, R: 'hold' },
      { at: 1, headTilt: 9, headShift: -7 },
    ]),
    lift: actedBank([
      { at: 0, expr: 'think', look: -.94, lookY: .72, turn: -.52, headTilt: 8 },
      { at: .31, expr: 'stern', headDrop: 4, headShift: -7, brow: 4 },
      { at: .51, expr: 'shock', headTilt: -16, headDrop: -15, lookY: .19, R: 'holdUp' },
      { at: .74, look: 0, lookY: 0, turn: 0, brow: 8, headShift: 5 },
      { at: 1, expr: 'awkwardSmile', headTilt: -6, headDrop: -4, brow: 4 },
    ], { detachedArm: 'L' }),
  },
  elder: {
    awake: actedBank([
      { at: 0, expr: 'sleepy', closure: 1, headDrop: 4, R: 'hold' },
      { at: .20, closure: .9, headTilt: 5 },
      { at: .35, expr: 'think', closure: .10, look: -.9, lookY: -.40, turn: -.55, headShift: -6 },
      { at: .46, closure: .96, headDrop: 7 },
      { at: .56, closure: 0, expr: 'shock', look: 0, lookY: 0, turn: 0, headShift: 0, headDrop: -7, headTilt: -8, brow: 7 },
      { at: .75, expr: 'shock', headDrop: -2, brow: 4 },
      { at: .88, expr: 'grin', headTilt: 5, R: 'holdUp' },
      { at: 1, expr: 'smile', headTilt: 2 },
    ]),
    birthday: actedBank([
      { at: 0, expr: 'think', look: .8, lookY: .74, turn: .52, R: 'hold' },
      { at: .29, expr: 'shock', headDrop: -8, headTilt: -7, R: 'holdUp', brow: 7 },
      { at: .58, expr: 'grin', look: 0, lookY: 0, turn: 0, headTilt: 5, headDrop: -3 },
      { at: .80, expr: 'beam', headDrop: -6 },
      { at: 1, expr: 'smile', headTilt: 3, headDrop: 0 },
    ], { seated: true }),
    recover: actedBank([
      { at: 0, expr: 'think', headDrop: 7, R: 'hold', L: 'hold', look: -.65, lookY: .5, turn: -.4 },
      { at: .23, expr: 'stern', headTilt: 10, headDrop: 16, closure: .62, look: .61, turn: .47 },
      { at: .44, expr: 'shock', closure: 0, headTilt: -10, headDrop: -5, lookY: .4, brow: 6 },
      { at: .62, expr: 'smile', look: 0, lookY: 0, turn: 0, headTilt: -4, R: 'holdUp' },
      { at: .79, expr: 'beam', headDrop: -9, headTilt: 5 },
      { at: 1, expr: 'grin', headDrop: 0, headTilt: 2 },
    ], { seated: true }),
  },
  retired: {
    push: actedBank([
      { at: 0, expr: 'smile', look: 0, R: 'hold', L: 'hold' },
      { at: .28, expr: 'grin', headDrop: -4, headTilt: -5 },
      { at: .52, expr: 'smile', headDrop: 1, headTilt: 2 },
      { at: .74, expr: 'smile', headDrop: -2, headTilt: 5 },
      { at: 1, headDrop: 0, headTilt: 0 },
    ], { walk: true, plantedWalk: 170, detachedArm: 'R' }),
    check: actedBank([
      { at: 0, expr: 'think', look: .43, lookY: .61, turn: .32, R: 'hold' },
      { at: .25, expr: 'think', look: 0, lookY: 0, turn: 0, brow: 6, headTilt: 12, R: 'holdUp' },
      { at: .47, expr: 'smirk', headTilt: 6, brow: 3 },
      { at: .58, expr: 'shock', look: .38, lookY: .7, headTilt: -9, headDrop: 0, brow: 7 },
      { at: .75, expr: 'shock', look: 0, lookY: 0, turn: 0, headDrop: -11, R: 'up' },
      { at: .89, expr: 'grin', headDrop: -3, headTilt: 5, brow: 5 },
      { at: 1, expr: 'grin', R: 'holdUp', brow: 2, headDrop: 0 },
    ]),
  },
  driver: {
    control: actedBank([
      { at: 0, expr: 'smile', look: 0, headTilt: -4, brow: 3 },
      { at: .27, expr: 'grin', headDrop: -7, headTilt: 4 },
      { at: .46, expr: 'think', look: .86, lookY: .67, turn: .51, headShift: 6 },
      { at: .70, expr: 'stern', headDrop: 6, headTilt: 5 },
      { at: .88, expr: 'smile', look: 0, lookY: 0, turn: 0, headDrop: -2, headShift: 0 },
      { at: 1, headTilt: -2 },
    ], { detachedArm: 'R' }),
    stop: actedBank([
      { at: 0, expr: 'smile', look: -.74, turn: -.58, headShift: -4, R: 'hold' },
      { at: .20, expr: 'think', brow: 7, headTilt: 9, R: 'point' },
      { at: .39, expr: 'grin', look: 0, turn: 0, headShift: 0, headDrop: -6, headTilt: -5, R: 'holdUp' },
      { at: .68, expr: 'wink', headTilt: -10 },
      { at: .83, expr: 'grin', headTilt: 2 },
      { at: 1, expr: 'smile', headDrop: 0, R: 'hold' },
    ]),
    handoff: { ...reach(-.42,'L'), detachedArm: 'L' },
  },
  student: {
    learn: actedBank([
      { at: 0, expr: 'smile', look: 0, headTilt: -4, R: 'hold' },
      { at: .25, expr: 'think', look: -.81, lookY: .74, turn: -.55, headTilt: 6, headShift: -9 },
      { at: .44, expr: 'shock', headDrop: -10, headTilt: -13, brow: 7, R: 'mouth' },
      { at: .66, expr: 'shock', look: 0, lookY: 0, turn: 0, headShift: 0 },
      { at: .81, expr: 'awkwardSmile', headTilt: 8, headDrop: -5, brow: 3 },
      { at: 1, expr: 'smile', headTilt: 4, R: 'holdUp' },
    ]),
  },
  kid: {
    count: actedBank([
      { at: 0, expr: 'think', lookY: .76, turn: -.35, L: 'hold', R: 'hold' },
      { at: .25, L: 'holdUp', look: -.78, headTilt: 10, headDrop: 6 },
      { at: .48, R: 'holdUp', look: .85, turn: .55, headTilt: -12, headShift: 8 },
      { at: .65, expr: 'shock', look: 0, lookY: 0, turn: 0, headShift: 0, headDrop: -9, brow: 7 },
      { at: .81, expr: 'grin', L: 'up', R: 'up', headTilt: 7, headDrop: -13 },
      { at: .91, expr: 'beam', headDrop: -5 },
      { at: 1, expr: 'smile', L: 'holdUp', R: 'holdUp', headTilt: 2 },
    ]),
    switch: actedBank([
      { at: 0, expr: 'think', look: .82, lookY: -.70, turn: .54, headTilt: 9, L: 'hang' },
      { at: .29, expr: 'stern', headDrop: 7, headTilt: 11, L: 'hold' },
      { at: .58, expr: 'grin', headDrop: -8, headTilt: -6, L: 'holdUp' },
      { at: .81, expr: 'shock', look: 0, lookY: 0, turn: 0, brow: 5, headDrop: -3 },
      { at: 1, expr: 'sly', headTilt: 5, L: 'hold' },
    ], { detachedArm: 'R' }),
  },
  baby: {
    reach: actedBank([
      { at: 0, expr: 'think', lookY: -.38, look: .73, turn: .47, R: 'hold' },
      { at: .15, expr: 'shock', look: 0, lookY: 0, turn: 0, headDrop: -9, headTilt: 6, brow: 6 },
      { at: .28, expr: 'think', headDrop: 7, headTilt: 11 },
      { at: .49, expr: 'think', look: .88, lookY: .48, turn: .54, headShift: 5, R: 'holdUp' },
      { at: .70, expr: 'shock', headDrop: -6, headTilt: -7, brow: 5 },
      { at: .86, expr: 'smile', look: 0, lookY: 0, turn: 0, headShift: 0 },
      { at: 1, expr: 'smile', headTilt: -4, headDrop: -4 },
    ], { seated: true, detachedArm: 'R' }),
    sleep: actedBank([
      { at: 0, expr: 'smile', look: 0, lookY: 0, R: 'holdUp', headTilt: -4, headDrop: -4 },
      { at: .27, closure: .24, headDrop: 1 },
      { at: .55, expr: 'sleepy', closure: .64, headTilt: 5, headDrop: 8 },
      { at: .80, closure: 1, headTilt: 10, headDrop: 13 },
      { at: 1, headTilt: 12, headDrop: 14 },
    ], { seated: true, detachedArm: 'R' }),
  },
  aide: { help: reach(.67), lift: { ...reach(.67), detachedArm: 'R' } },
  nurse: { help: reach(-.64, 'L'), lift: { ...reach(-.64,'L'), detachedArm: 'L' }, ride: actedBank([
    { at: 0, expr: 'think', L: 'hold', R: 'hold', look: -.4 },
    { at: .39, look: .57, headDrop: -5, closure: .12 },
    { at: .70, expr: 'grin', look: 0, headTilt: -6 }, { at: 1, expr: 'smile', headTilt: 1 },
  ], { seated: true }) },
  instructor: {
    teach: reach(-.52),
    comfort: actedBank([
      { at: 0, expr: 'think', look: -.45, lookY: .74, L: 'hold' },
      { at: .36, look: -.78, lookY: .66, headTilt: 7 },
      { at: .79, expr: 'smile', brow: 3 }, { at: 1, headTilt: 5 },
    ], { detachedArm: 'L' }),
  },
};
