import { actedBank } from './acting.mjs';

export const cast = {
  adam: {
    acted: true, outfit: 'hoodie', top: '#ad653c', hat: 'beanie',
    hatCol: '#314957', shoes: '#333b45', hair: '#6b594b',
  },
};

const crouchOptions = { pose: 'crouch', detachedArm: 'R', l: 'hip', r: 'holdUp' };
const lookingDown = { at: 0, expr: 'think', look: .63, lookY: .71, turn: .21, headTilt: 8, headDrop: 8 };

export const banks = {
  adam: {
    gather: actedBank([
      lookingDown,
      { at: .35, look: .25, lookY: .95, headTilt: 13, headDrop: 15, closure: .16 },
      { at: .56, closure: .95 },
      { at: .69, closure: 0, look: .66, headTilt: 5 },
      { at: 1, expr: 'grin', look: .74, lookY: .32, headTilt: 1, headDrop: 0 },
    ], crouchOptions),
    search: actedBank([
      lookingDown,
      { at: .28, look: .71, lookY: .95, headTilt: 13, headDrop: 11 },
      { at: .45, closure: .92 },
      { at: .60, closure: 0, look: .48, headTilt: 9, headDrop: 6 },
      { at: .86, expr: 'think', look: .69, headTilt: 8 },
    ], crouchOptions),
    discover: actedBank([
      { at: 0, expr: 'think', look: .69, lookY: .83, headTilt: 8, headDrop: 6 },
      { at: .26, expr: 'shock', look: .88, lookY: .84, brow: .38, headTilt: 2, headDrop: 3 },
      { at: .54, look: .83, lookY: .54, brow: .48, headTilt: -5, headDrop: -5 },
      { at: .76, expr: 'grin', look: .71, lookY: .29, brow: .18, headTilt: -3, headDrop: -3 },
      { at: .90, closure: .76, headTilt: -1 },
      { at: 1, closure: 0, look: .73, lookY: .24, headTilt: 2 },
    ], crouchOptions),
  },
};
