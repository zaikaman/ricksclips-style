import { actedBank } from './acting.mjs';

export const cast = {
  stan: { acted: true, hairStyle: 'hair', hair: '#3b2f28', outfit: 'tee', top: '#b85c32', trim: '#f4d89a' },
  producer: { acted: true, hairStyle: 'bun', hair: '#4c3028', outfit: 'tee', top: '#007a73' },
  photographer: { acted: true, hairStyle: 'curly', hair: '#714933', outfit: 'trench', top: '#bc934e', shirt: '#243849' },
  reporter: { acted: true, hairStyle: 'hair', hair: '#392b36', outfit: 'suit', top: '#467272', shirt: '#f3d9bc', tie: '#79513b' },
  stringer: { acted: true, hairStyle: 'pigtails', hair: '#61382f', outfit: 'trench', top: '#934b53', shirt: '#d6e4d5' },
  controller: { acted: true, hairStyle: 'hair', hair: '#5b4735', outfit: 'suit', top: '#44536d', shirt: '#dce7ed' },
  finder: { acted: true, hairStyle: 'hair', hair: '#624330', hat: 'cap', hatCol: '#785845', outfit: 'tee', top: '#52747a' },
  mayor: { acted: true, hairStyle: 'bun', hair: '#5c4239', outfit: 'suit', top: '#567985', shirt: '#f1d9bc' },
  editor: { acted: true, hairStyle: 'bald', hair: '#514b44', outfit: 'suit', top: '#44364e', shirt: '#f6e3c5', tie: '#a04d30' },
  technician: { acted: true, hairStyle: 'hair', hair: '#242737', outfit: 'lab', shirt: '#50659d' },
};

const stand = (expr, look) => actedBank([
  { at: 0, expr, look },
  { at: .36, closure: .92 },
  { at: .44, closure: 0 },
  { at: 1, headTilt: 3 },
]);

export const banks = {
  stan: {
    pour: actedBank([
      { at: 0, expr: 'think', look: .35, lookY: .62, headTilt: 5 },
      { at: .35, headDrop: 6, lookY: .82 },
      { at: .64, expr: 'shock', headDrop: 1, headTilt: 2 },
      { at: 1, expr: 'smile', look: .71, lookY: .13, headTilt: -2 },
    ], { detachedArm: 'R' }),
    pick: actedBank([
      { at: 0, expr: 'think', look: .64, lookY: .8, headTilt: 8 },
      { at: .4, closure: .83, headDrop: 5 },
      { at: .52, closure: 0, expr: 'think' },
      { at: .79, expr: 'shock', lookY: .7 },
      { at: 1, expr: 'smile', headTilt: -4, lookY: .25, headDrop: -3 },
    ], { pose: 'crouch', detachedArm: 'L' }),
    bag: actedBank([
      { at: 0, expr: 'think', L: 'hold', look: .55, lookY: .47 },
      { at: .35, headTilt: 7, lookY: .83 },
      { at: .65, closure: .94, headDrop: 3 },
      { at: .76, closure: 0, expr: 'smile', lookY: .53 },
      { at: 1, headTilt: -3, look: .75, lookY: .07 },
    ], { detachedArm: 'R' }),
    carry: actedBank([
      { at: 0, expr: 'think', look: .55, R: 'hold' },
      { at: .35, closure: .8, headDrop: 5 },
      { at: .47, closure: 0, headDrop: 0 },
      { at: 1, look: .8, R: 'hold', headTilt: 1 },
    ], { walk: true, plantedWalk: 149.7 }),
    raise: actedBank([
      { at: 0, expr: 'think', L: 'hold', look: -.48, lookY: .63 },
      { at: .44, expr: 'smile', L: 'holdUp', headTilt: -4, lookY: .18 },
      { at: .72, closure: .83, headTilt: -1 },
      { at: 1, closure: 0, look: -.30 },
    ]),
    crowd: actedBank([
      { at: 0, expr: 'think', R: 'hold', look: .65 },
      { at: .22, expr: 'shock', R: 'holdUp', headTilt: -7, headDrop: -5 },
      { at: .50, closure: .99, headDrop: 2 },
      { at: .71, closure: 0, look: -.32, headTilt: 3 },
      { at: 1, expr: 'nervous', look: .3, headTilt: 0 },
    ]),
    win: actedBank([
      { at: 0, expr: 'think', look: .75, lookY: .38, R: 'hold' },
      { at: .33, expr: 'shock', headDrop: -7, headTilt: 3 },
      { at: .62, expr: 'smile', closure: .91, lookY: .52 },
      { at: .74, closure: 0, expr: 'grin', lookY: .6 },
      { at: 1, look: .47, headTilt: -3 },
    ], { detachedArm: 'R' }),
  },
  editor: {
    study: actedBank([
      { at: 0, expr: 'think', L: 'chin', look: -.65, lookY: .37 },
      { at: .28, headTilt: -6, lookY: .83 },
      { at: .51, expr: 'shock', L: 'hold', headDrop: -6 },
      { at: .82, closure: .82 },
      { at: 1, closure: 0, expr: 'think', look: -.7, lookY: .55 },
    ]),
    receive: actedBank([
      { at: 0, expr: 'think', look: -.52, lookY: .55 },
      { at: .38, headTilt: -5, lookY: .82 },
      { at: .68, closure: .9 },
      { at: 1, closure: 0, expr: 'smile', lookY: .31 },
    ], { detachedArm: 'L' }),
    award: actedBank([
      { at: 0, expr: 'smile', look: -.5, lookY: .17 },
      { at: .32, headTilt: -5, lookY: .38 },
      { at: .69, closure: .87 },
      { at: 1, closure: 0, expr: 'grin', look: -.72 },
    ], { detachedArm: 'L' }),
  },
  producer: {
    phone: actedBank([
      { at: 0, expr: 'think', look: .43, lookY: .51 },
      { at: .34, expr: 'shock', headTilt: 6, lookY: .7 },
      { at: .71, look: -.4, headTilt: -4 },
      { at: 1, expr: 'smile', lookY: .08 },
    ], { detachedArm: 'R' }),
  },
  photographer: {
    shot: actedBank([
      { at: 0, expr: 'think', R: 'hold', look: -.65 },
      { at: .38, R: 'holdUp', headTilt: -4, lookY: -.39 },
      { at: .55, closure: .92 },
      { at: .68, closure: 0, R: 'holdUp' },
      { at: 1, expr: 'smirk', R: 'hold', look: -.52 },
    ]),
    press: stand('smirk', -.65),
  },
  technician: {
    examine: actedBank([
      { at: 0, expr: 'think', lookY: .78, headTilt: 5 },
      { at: .26, headDrop: 6, look: .35 },
      { at: .48, closure: .8, headTilt: 2 },
      { at: .60, closure: 0, expr: 'shock', lookY: .38 },
      { at: 1, expr: 'smile', headDrop: -3, headTilt: -4 },
    ], { detachedArm: 'R' }),
  },
};

banks.reporter = banks.photographer;
banks.stringer = banks.photographer;
banks.controller = { phone: banks.producer.phone };
banks.finder = { study: banks.editor.study };
banks.mayor = { award: banks.editor.award };
banks.editor.carry = banks.stan.carry;
