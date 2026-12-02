/** Bank construction and a look, recoil, settle example for a new production cast. */
export const ACTING_STEPS = 25;

export function actedBank(acting, options = {}) {
  return { steps: ACTING_STEPS, ...options, acting };
}

export const notice = actedBank([
  { at: 0, expr: 'think', look: -.55, R: 'hold' },
  { at: .28, lookY: .7, closure: .8, headTilt: 5 },
  { at: .50, expr: 'shock', closure: 0, headDrop: -10, headTilt: -6, R: 'mouth' },
  { at: .77, look: -.75, headTilt: -3 },
  { at: 1, expr: 'think', lookY: .2, headDrop: 3, R: 'hold' },
]);
