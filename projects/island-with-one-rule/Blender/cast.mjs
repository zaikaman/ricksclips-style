import { actedBank, notice } from './acting.mjs';

export const cast = {
  owner: { acted: true, hairStyle: 'sidePart', hair: '#664439', glasses: true,
    outfit: 'trench', top: '#ad4d39', shirt: '#f3d8a8' },
  guest: { acted: true, hairStyle: 'curly', hair: '#3d2629',
    outfit: 'hoodie', top: '#e8a13b', shoes: '#523825' },
  deckhand: { acted: true, hairStyle: 'bun', hair: '#322d34',
    outfit: 'overalls', top: '#39787a', shirt: '#f2c16d' },
  technician: { acted: true, hat: 'cap', hatCol: '#2a526d', hair: '#584339',
    outfit: 'hoodie', top: '#3c538b', beard: '#584339' },
  lilac: { acted: true, hairStyle: 'bun', hair: '#322937', outfit: 'tee', top: '#8968a7' },
  green: { acted: true, hairStyle: 'sidePart', hair: '#834b2e', outfit: 'polo', top: '#467c65' },
  blue: { acted: true, hairStyle: 'curly', hair: '#513d36', outfit: 'hoodie', top: '#518cad' },
  rose: { acted: true, hairStyle: 'bun', hair: '#27242b', outfit: 'tee', top: '#b3516a' },
  mint: { acted: true, hairStyle: 'sidePart', hair: '#4b3532', outfit: 'polo', top: '#6caf9a' },
  amber: { acted: true, hairStyle: 'bun', hair: '#785036', outfit: 'hoodie', top: '#c17935' },
  plum: { acted: true, hairStyle: 'curly', hair: '#342f36', outfit: 'tee', top: '#79597f' },
};

const yoga = actedBank([
  { at: 0, expr: 'smile', look: -.28, L: 'hang', R: 'hang' },
  { at: .44, expr: 'grin', L: 'point', R: 'point', headTilt: 4 },
  { at: .70, look: .25, L: 'holdUp', R: 'holdUp', headTilt: -3 },
  { at: 1, expr: 'smile', closure: .23, L: 'holdUp', R: 'holdUp', headTilt: 2 },
]);
const wait = actedBank([
  { at: 0, expr: 'think', look: .56, L: 'hold', R: 'hang' },
  { at: .41, expr: 'surprise', look: -.32, lookY: -.28, headTilt: -6 },
  { at: .73, expr: 'smile', look: .50, L: 'holdUp', headTilt: 4 },
  { at: 1, look: .62, L: 'hold', headTilt: 1 },
]);
const sit = actedBank([
  { at: 0, expr: 'think', look: -.31, L: 'hold' },
  { at: .43, expr: 'smile', look: .46, headTilt: 4 },
  { at: .75, expr: 'grin', lookY: -.20, headTilt: -5, L: 'holdUp' },
  { at: 1, expr: 'smile', look: .65, headTilt: 1, L: 'hold' },
], { seated: true });
const walking = { steps: 25, walk: true, plantedWalk: 1.14, expr: 'think' };
const heat = actedBank([
  { at: 0, expr: 'sleepy', closure: .67, lookY: .30, L: 'hold' },
  { at: .32, expr: 'stern', closure: .14, headDrop: 3, headTilt: -6 },
  { at: .63, expr: 'shock', closure: 0, look: .42, headDrop: -4 },
  { at: 1, expr: 'think', look: .68, headTilt: 8, L: 'holdUp' },
], { detachedArm: 'R' });
const grip = actedBank([
  { at: 0, expr: 'think', look: -.24, lookY: .67, headDrop: 4 },
  { at: .37, expr: 'stern', lookY: .56, headDrop: 6, headTilt: -6 },
  { at: .64, expr: 'shock', lookY: .09, headDrop: -4, headTilt: 1 },
  { at: 1, expr: 'think', look: .68, lookY: -.15, headTilt: 5 },
], { detachedArm: 'R' });

export const banks = {
  owner: {
    wait, grip,
    hesitate: actedBank([
      { at: 0, expr: 'stern', look: -.68, lookY: .20, R: 'hold' },
      { at: .30, lookY: .65, headDrop: 7, headTilt: 5, R: 'point' },
      { at: .59, expr: 'think', look: .72, lookY: -.15, headDrop: 0, headTilt: -8, R: 'hold' },
      { at: 1, look: .91, headTilt: -5, brow: 3 },
    ]),
  },
  guest: {
    yoga, wait, sit, walking, heat, grip,
    signal: actedBank([
      { at: 0, expr: 'stern', look: .81, turn: .30, headTilt: 7, L: 'hold' },
      { at: .30, expr: 'shock', lookY: -.16, headDrop: -8, headTilt: -8, L: 'holdUp' },
      { at: .68, look: .97, headDrop: -2, headTilt: 4, L: 'hold' },
      { at: 1, expr: 'think', lookY: .15, headDrop: 4, headTilt: 9 },
    ], { detachedArm: 'R' }),
    handoff: actedBank([
      { at: 0, expr: 'think', look: .66, lookY: .69, L: 'hold' },
      { at: .48, expr: 'stern', headDrop: 9, headShift: 5, headTilt: 10 },
      { at: 1, expr: 'smile', lookY: .08, headDrop: 0, headTilt: 3 },
    ], { detachedArm: 'R' }),
  },
  deckhand: { notice, wait, grip, walking },
  technician: {
    wait, sit, grip,
    receive: actedBank([
      { at: 0, expr: 'shock', look: -.72, headShift: -5, R: 'hold' },
      { at: .36, expr: 'think', lookY: .67, headDrop: 8, headTilt: -11 },
      { at: .71, expr: 'stern', lookY: .80, headDrop: 5, headTilt: -3 },
      { at: 1, expr: 'smile', lookY: .51, headDrop: 1 },
    ], { detachedArm: 'L' }),
  },
  lilac: { yoga, wait, sit },
  green: { yoga, wait, sit },
  blue: { yoga, wait, sit },
  rose: { sit, wait },
  mint: { sit, wait },
  amber: { sit, wait },
  plum: { sit, wait },
};
