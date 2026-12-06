import { actedBank } from './acting.mjs';

export const cast = {
  merchant: { hairStyle: 'hair', hair: '#342822', outfit: 'suit', top: '#137653', shirt: '#fff1ce', tie: '#c99327' },
  worker: { hairStyle: 'hair', hair: '#49352c', outfit: 'tee', top: '#ad6534' },
  baker: { hairStyle: 'bun', hair: '#38232d', outfit: 'tee', top: '#723c63' },
  mason: { hairStyle: 'hair', hair: '#4a3024', outfit: 'hoodie', top: '#ad594a' },
  keeper: { hairStyle: 'bun', hair: '#2c2924', outfit: 'tee', top: '#247b66' },
  cooper: { hairStyle: 'hair', hair: '#5a352e', outfit: 'hoodie', top: '#b94a3c' },
  miller: { hairStyle: 'hair', hair: '#352f2a', outfit: 'tee', top: '#46788a' },
  partner: { hairStyle: 'bun', hair: '#442a32', outfit: 'suit', top: '#9f4166', shirt: '#fff5df' },
  runner: { hairStyle: 'hair', hair: '#382c25', outfit: 'tee', top: '#4387a0' },
};
for (const person of Object.values(cast)) person.acted = true;

const still = (expr, look = 0) => actedBank([
  { at: 0, expr, look },
  { at: .35, closure: .8, headTilt: 2 },
  { at: .53, closure: 0, headTilt: -1.5, look: look + .22 },
  { at: 1, headTilt: 0, look },
], { steps: 12 });

const gesture = (first, last, arm, angle = .65) => actedBank([
  { at: 0, expr: first, look: -.16, R: 'hang' },
  { at: .33, look: angle, R: 'holdUp', headTilt: -3 },
  { at: .66, expr: last, R: arm, headTilt: 3, lookY: .3 },
  { at: 1, expr: last, R: arm, headTilt: 1 },
], { steps: 16 });

const hold = actedBank([
  { at: 0, expr: 'neutral', lookY: .4, R: 'hold', L: 'hold' },
  { at: .31, expr: 'shock', lookY: .76, headTilt: -4 },
  { at: .62, expr: 'smile', lookY: .38, headDrop: 6, headTilt: 2 },
  { at: 1, expr: 'smile', lookY: .47, headDrop: 2, headTilt: 1 },
], { steps: 18 });

const eat = actedBank([
  { at: 0, expr: 'neutral', R: 'hold', lookY: .45 },
  { at: .43, expr: 'shock', R: 'mouth', headTilt: -3 },
  { at: .70, expr: 'smile', R: 'mouth', closure: .7, headTilt: -6 },
  { at: 1, expr: 'smile', R: 'hold', closure: 0, headTilt: 0 },
], { steps: 18 });

const walk = actedBank([
  { at: 0, expr: 'neutral', look: .6 },
  { at: 1, look: .6 },
], { steps: 25, walk: true, plantedWalk: 102 });

const pass = (arm, look) => actedBank([
  { at: 0, expr: 'neutral', look, lookY: .15 },
  { at: .44, expr: 'think', lookY: .64, headTilt: look*5 },
  { at: 1, expr: 'smile', lookY: .30, headTilt: look*2 },
], { steps: 16, detachedArm: arm });

const banksByRole = {
  merchant: { smile: still('smile'), idea: gesture('think', 'smile', 'up'), offer: gesture('neutral', 'smile', 'hold'), give: pass('L', -.66), receive: hold, walk },
  worker: { worry: still('think', .1), coin: gesture('think', 'shock', 'holdUp'), eat, empty: gesture('neutral', 'think', 'wave', .2), receive: hold, catch: pass('R', .3), take: pass('R', .62) },
  baker: { worry: still('frown', -.35), receive: hold, empty: gesture('frown', 'angry', 'wave') },
  mason: { worry: still('think', .2), receive: hold, empty: gesture('frown', 'angry', 'hold') },
  keeper: { receive: hold, smile: still('smile'), inspect: gesture('think', 'smile', 'hold'), take: pass('R', .66) },
  cooper: { receive: hold, smile: still('smile'), inspect: gesture('think', 'smile', 'hold') },
  miller: { receive: hold, smile: still('smile'), inspect: gesture('think', 'smile', 'hold') },
  partner: { receive: hold, smile: still('smile'), ask: gesture('think', 'smile', 'point'), walk },
  runner: { receive: hold, smile: still('smile'), ask: gesture('think', 'smile', 'hold'), walk },
};

const muted = { worker: '#74777a', baker: '#8e8588', mason: '#6f767b',
  keeper: '#6a7c80', cooper: '#8b7f77', miller: '#6b757a', partner: '#837780',
  runner: '#68767c', merchant: '#74817b' };
for (const [person, top] of Object.entries(muted)) {
  cast[person + 'Gray'] = { ...cast[person], top, hair: '#3c3a3d', shirt: '#dfdcd1' };
  const bank = banksByRole[person];
  banksByRole[person + 'Gray'] = Object.fromEntries(
    ['worry', 'receive', 'catch', 'empty', 'take'].filter(key => bank[key]).map(key => [key, bank[key]])
  );
}

export const banks = banksByRole;
