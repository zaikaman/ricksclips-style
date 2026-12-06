import { actedBank } from './acting.mjs';

export const cast = {
  spectator: { acted: true, outfit: 'suit', top: '#a4432e', shirt: '#f6d099',
    hairStyle: 'hair', hair: '#302b26' },
  prisoner: { acted: true, outfit: 'hoodie', top: '#da6a27', hairStyle: 'hair',
    hair: '#302824', shoes: '#413833' },
  judge: { acted: true, outfit: 'suit', top: '#352b49', shirt: '#fff3db',
    hairStyle: 'bun', hair: '#a8a8af' },
  lawyer: { acted: true, outfit: 'suit', top: '#126376', shirt: '#e6d5bb',
    hairStyle: 'hair', hair: '#493335' },
  guard: { acted: true, outfit: 'suit', top: '#224d7c', shirt: '#9fb5be',
    hat: 'cap', hatCol: '#153454' },
  clerk: { acted: true, outfit: 'suit', top: '#0b7960', shirt: '#ebd3ba',
    hairStyle: 'bun', hair: '#332c38', shoes: '#393338' },
  manager: { acted: true, outfit: 'suit', top: '#893047', shirt: '#eee5ce',
    hairStyle: 'hair', hair: '#736052' },
};

const glance = (look, result, endLook = look) => actedBank([
  { at: 0, expr: 'think', look, lookY: .67 },
  { at: .28, closure: .88, headTilt: 5, lookY: .37 },
  { at: .44, closure: 0, look: endLook, lookY: .12, brow: .39 },
  { at: .68, expr: result, lookY: -.18, headTilt: -4 },
  { at: 1, headTilt: 1, brow: .12 },
]);
const cellLook = (result) => actedBank([
  { at: 0, expr: 'think', look: .38, lookY: .22, R: 'hip' },
  { at: .39, look: .83, lookY: -.5, headTilt: -7, headDrop: -6 },
  { at: .62, closure: .82 },
  { at: .74, closure: 0, expr: result },
  { at: 1, headTilt: -2, lookY: -.26 },
], { seated: true });
const count = (look, result) => actedBank([
  { at: 0, expr: 'think', look: -.6, lookY: .75, R: 'hold' },
  { at: .25, look: -.15, headTilt: 5, R: 'point' },
  { at: .58, look, lookY: .69, R: 'hold' },
  { at: .74, lookY: .15, headTilt: -5, closure: .72 },
  { at: 1, expr: result, closure: 0, headTilt: -2 },
]);

export const banks = {
  spectator: { laugh: actedBank([
    { at: 0, expr: 'think', look: .56 },
    { at: .23, headTilt: 9, headDrop: -8, expr: 'shock' },
    { at: .41, expr: 'grin', headTilt: -10, L: 'mouth', talk: .6 },
    { at: .63, headTilt: 1, headDrop: 6, talk: .2 },
    { at: 1, headTilt: -7, headDrop: -4, talk: .45 },
  ]) },
  prisoner: {
    request: actedBank([
      { at: 0, expr: 'think', look: -.25, lookY: .56, L: 'hold', R: 'hold' },
      { at: .30, look: -.68, headTilt: 6, lookY: .48, R: 'point' },
      { at: .49, brow: .24, lookY: -.35, closure: .48, R: 'hold' },
      { at: .61, closure: 0, talk: .5 }, { at: .75, talk: .12 },
      { at: .86, talk: .6, headTilt: -4 }, { at: 1, expr: 'think', talk: 0 },
    ], { detachedArm: 'R' }),
    ask: actedBank([
      { at: 0, expr: 'think', look: -.49, lookY: .42, L: 'hold' },
      { at: .25, look: -.66, lookY: -.44, headTilt: -6, brow: .5, talk: .51 },
      { at: .47, L: 'holdUp', talk: .11, headDrop: -7 },
      { at: .66, talk: .63, headTilt: 5, lookY: -.34 }, { at: .81, talk: .22 },
      { at: 1, talk: 0, headTilt: -3, brow: .2, L: 'hold' },
    ], { detachedArm: 'R' }),
    walk: { ...glance(-.45, 'think'), walk: true, plantedWalk: 165 },
    courtwait: glance(-.48, 'think', -.63),
    sit: cellLook('grin'),
    morning: cellLook('grin'),
    stopped: glance(.6, 'shock', .85),
    catch: actedBank([
      { at: 0, expr: 'think', look: -.3, lookY: -.38, L: 'hip' },
      { at: .38, look: -.62, lookY: .55, headTilt: 6, headDrop: 4 },
      { at: .64, expr: 'shock', brow: .28, closure: .5 },
      { at: .77, expr: 'grin', closure: 0, lookY: .47 },
      { at: 1, lookY: .22, headTilt: -3 },
    ], { detachedArm: 'L', pose: 'crouch' }),
  },
  judge: {
    strike: actedBank([
      { at: 0, expr: 'think', look: -.42, R: 'holdUp' },
      { at: .34, lookY: .70, headTilt: 8 },
      { at: .68, lookY: -.31, headDrop: 8, brow: .38 },
      { at: 1, look: .34, headDrop: 0 },
    ], { detachedArm: 'R' }),
    considers: glance(.43, 'think'),
    decides: actedBank([
      { at: 0, expr: 'think', look: .63, lookY: .4, R: 'hold' },
      { at: .25, closure: .76, lookY: .75, headTilt: 7 },
      { at: .48, closure: 0, R: 'point', look: -.3 },
      { at: .74, R: 'hip', look: .4, headTilt: -1 },
      { at: 1, lookY: .34, headTilt: 3 },
    ]),
  },
  lawyer: {
    pauses: actedBank([
      { at: 0, expr: 'think', look: .14, lookY: .7, R: 'hold' },
      { at: .37, closure: .87, look: .7, headTilt: 7 },
      { at: .56, closure: 0, expr: 'shock', lookY: -.19, headDrop: -7 },
      { at: 1, expr: 'think', headTilt: -4 },
    ]),
  },
  guard: {
    escort: { ...glance(-.5, 'think'), walk: true, plantedWalk: 165 },
    search: actedBank([
      { at: 0, expr: 'shock', look: -.72, R: 'holdUp' },
      { at: .26, L: 'point', lookY: .51, R: 'hold', headDrop: 7 },
      { at: .58, look: -.92, lookY: .87, expr: 'think', headTilt: 10, R: 'point' },
      { at: 1, look: -.50, headTilt: 6, R: 'hold', L: 'hip' },
    ]),
    listens: actedBank([
      { at: 0, expr: 'think', look: -.3, R: 'hold' },
      { at: .21, look: -.63, lookY: .2, headTilt: 8 },
      { at: .47, expr: 'shock', headTilt: -5, brow: .4, R: 'holdUp' },
      { at: .71, expr: 'think', lookY: .87, L: 'point' },
      { at: 1, look: -.86, headTilt: 7, R: 'hold' },
    ]),
  },
  clerk: {
    count: count(.53, 'shock'),
    call: actedBank([
      { at: 0, expr: 'think', lookY: .76, look: .6, L: 'hold' },
      { at: .38, closure: .85, headTilt: 4 },
      { at: .60, closure: 0, headTilt: -7, expr: 'shock', talk: .35 },
      { at: 1, expr: 'think', talk: .3, headTilt: -4 },
    ], { detachedArm: 'R' }),
  },
  manager: { enter: { ...glance(-.53, 'think'), walk: true, plantedWalk: 165 }, recount: count(.31, 'shock') },
};



