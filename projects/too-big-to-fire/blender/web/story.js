// Shot & Acting Timeline for "The 11-Day Firing: How One Man Became 'Too Big to Fire'"
// 30 fps · 2552 frames (85.07 s, ends 0.32 s after last word "directors." at 84.74 s)
// 42 compositions (avg ~2.02 s/comp), 0 hard cuts (continuous moving dissolves XF=7),
// 7 stacked motion layers (A story action, B face, C body, D reactors >=35%, E 3D FX, F living env, G parallax).
import { M, clamp, lerp, lerp3, ramp, camFromKeys, idle, blinkAt, walk } from './motion.js';

export const FPS = 30;
export const TOTAL = 2552;
export const XF = 7;

// World X offsets (must match Blender SET_X)
const X = {
  hq: 0, lobby: 80, board: 160, trading: 240, oval: 320,
  stage: 400, gags: 480, marina: 560, playground: 640,
};

// Story events consumed by Blender sets (data/events.json) — locked to Whisper word onsets
export const EVENTS = {
  boot_door: 0,
  scandal: 510,
  steps_boot: 895,
  lockout: 1035,
  vending_in: 1080,
  crash: 1155,
  yacht_swap: 1358,
  phone_ring: 1418,
  phone_answer: 1520,
  potus_call: 1569,
  day5: 1809,
  day11: 1845,
  unlock: 1868,
  vending_out: 1879,
  return_open: 1920,
  rocket: 2128,
  ball_glow: 2265,
  finale: 2412,
};

// 42 shots (~2.02 s each) — every clause gets its own composition & action
export const SHOTS = [
  // HOOK (0..190): Boots CEO out front door, 11 days later strolls right back in
  { id: 'h1_boot',     a: 0,    b: 54,   set: 'hq' },      // 0.0-1.8s  "Nvidia's board boots its CEO"
  { id: 'h2_stairs',   a: 55,   b: 103,  set: 'hq' },      // 1.8-3.4s  "out the front door." (follow tumble + slam)
  { id: 'h3_days11',   a: 104,  b: 141,  set: 'lobby' },   // 3.5-4.7s  "And 11 days later," (quick flash of calendar/doors)
  { id: 'h4_stroll',   a: 142,  b: 190,  set: 'hq' },      // 4.7-6.3s  "he strolls right back in." (snapback!)

  // YOU SEE + JACKET GAG (191..499): Chips + leather jacket everywhere (keynotes, dinners, shower)
  { id: 's1_chip',     a: 191,  b: 254,  set: 'stage' },   // 6.4-8.5s  "You see, Jensen Huang makes the chips" (macro chip -> pull back)
  { id: 's2_keynote',  a: 255,  b: 319,  set: 'stage' },   // 8.5-10.6s "every AI on Earth runs on." (wide stage + cheering crowd)
  { id: 's3_jacket',   a: 320,  b: 399,  set: 'stage' },   // 10.7-13.3s "And he wears one black leather jacket everywhere."
  { id: 's4_keynote2', a: 400,  b: 435,  set: 'stage' },   // 13.3-14.5s "Keynotes." (quick punch-in pose)
  { id: 's5_dinner',   a: 436,  b: 462,  set: 'gags' },    // 14.5-15.4s "Dinners." (candlelit bistro, still in leather jacket)
  { id: 's6_shower',   a: 463,  b: 499,  set: 'gags' },    // 15.4-16.6s "Probably the shower." (under showerhead in jacket!)

  // HEADLINES HIT (500..749): Scandal, affair, staff, suspected Chinese spies
  { id: 'n1_news',     a: 500,  b: 549,  set: 'hq' },      // 16.7-18.3s "Then the headlines hit." (newsstand + raining tabloids)
  { id: 'n2_affair',   a: 550,  b: 622,  set: 'hq' },      // 18.3-20.7s "An affair. Relationships with staff." (stunned staff + Jensen busted)
  { id: 'n3_stamp',    a: 623,  b: 684,  set: 'hq' },      // 20.8-22.8s "And one woman U.S. intelligence suspected" (SUSPECTED SPY? stamp)
  { id: 'n4_spies',    a: 685,  b: 749,  set: 'hq' },      // 22.8-25.0s "of ties to Chinese spies." (panicked crowd)

  // BOARD PANICS + STEPS DOWN (750..990)
  { id: 'b1_panic',    a: 750,  b: 807,  set: 'board' },   // 25.0-26.9s "The board panics." (4 furious/panicked board members)
  { id: 'b2_official', a: 808,  b: 871,  set: 'board' },   // 26.9-29.0s "Officially, he 'steps down.'" (polite corporate handshake gag)
  { id: 'b3_unoffic',  a: 872,  b: 938,  set: 'hq' },      // 29.1-31.3s "Unofficially, he steps down the front stairs..."
  { id: 'b4_shoe',     a: 939,  b: 990,  set: 'hq' },      // 31.3-33.0s "...with a shoe in his back." (slapstick flight!)

  // LOCKOUT BARRICADE (991..1144)
  { id: 'l1_never',    a: 991,  b: 1034, set: 'lobby' },   // 33.0-34.5s "'And never come back!'" (Board Chair yelling at doors)
  { id: 'l2_lock',     a: 1035, b: 1079, set: 'lobby' },   // 34.5-36.0s "They lock the door, chain it," (padlock + chain)
  { id: 'l3_vending',  a: 1080, b: 1144, set: 'lobby' },   // 36.0-38.1s "and shove a vending machine in front."

  // STOCK CATCHES FIRE + YACHTS (1145..1414)
  { id: 't1_drop',     a: 1145, b: 1212, set: 'trading' }, // 38.2-40.4s "Meanwhile, the stock chart drops so fast"
  { id: 't2_fire',     a: 1213, b: 1258, set: 'trading' }, // 40.4-41.9s "it literally catches fire." (3D flames roaring!)
  { id: 't3_4tril',    a: 1259, b: 1314, set: 'trading' }, // 42.0-43.8s "Below 4 trillion." (snapping $4T beam + panicked traders)
  { id: 'm1_yachts',   a: 1315, b: 1364, set: 'marina' },  // 43.8-45.5s "Investors start selling their yachts..." (mega-yacht FOR SALE)
  { id: 'm2_small',    a: 1365, b: 1414, set: 'marina' },  // 45.5-47.1s "...to buy smaller yachts." (S.S. DIP tiny yacht!)

  // GIANT RED PHONE + WAIT? (1415..1566)
  { id: 'p1_phone',    a: 1415, b: 1468, set: 'board' },   // 47.2-48.9s "Then a giant red phone rings" (macro jumping phone!)
  { id: 'p2_boardrm',  a: 1469, b: 1503, set: 'board' },   // 49.0-50.1s "in the boardroom." (pull back to stunned board)
  { id: 'p3_wait',     a: 1504, b: 1566, set: 'board' },   // 50.1-52.2s "Wait, the President calls the board?"

  // TRUMP IN OVAL OFFICE (1567..1782)
  { id: 'o1_dials',    a: 1567, b: 1624, set: 'oval' },    // 52.2-54.1s "Trump dials right into the meeting."
  { id: 'o2_spies',    a: 1625, b: 1689, set: 'oval' },    // 54.2-56.3s "'Spies? National security?'" (close-up shrug + board reaction)
  { id: 'o3_forget',   a: 1690, b: 1742, set: 'oval' },    // 56.3-58.1s "'Forget it. He's a tremendous chip guy.'" (wave off + GPU!)
  { id: 'o4_bring',    a: 1743, b: 1782, set: 'board' },   // 58.1-59.4s "'Bring him back.'" (board gulping in unison!)

  // 11-DAY COUNTDOWN + STROLL BACK (1783..2124)
  { id: 'c1_days',     a: 1783, b: 1875, set: 'lobby' },   // 59.4-62.5s "Day 1... day 5... day 11." (calendar flips!)
  { id: 'c2_vendout',  a: 1876, b: 1935, set: 'lobby' },   // 62.5-64.5s "The vending machine rolls away." (doors swing wide open)
  { id: 'c3_stroll',   a: 1936, b: 2006, set: 'lobby' },   // 64.5-66.9s "Then Jensen strolls through the front doors,"
  { id: 'c4_staff',    a: 2007, b: 2056, set: 'lobby' },   // 66.9-68.5s "waves at the stunned staff..."
  { id: 'c5_mybad',    a: 2057, b: 2124, set: 'lobby' },   // 68.6-70.8s "'My bad.' That's the whole apology." (coffee sip + jaw drops)

  // STOCK ROCKETS +30% THROUGH THE CEILING (2125..2227)
  { id: 'r1_rocket',   a: 2125, b: 2178, set: 'trading' }, // 70.8-72.6s "The stock shoots up 30%" (green line blasts upward!)
  { id: 'r2_ceiling',  a: 2179, b: 2227, set: 'trading' }, // 72.6-74.2s "straight through the ceiling!" (tile explosion + bills)

  // ANALOGY: KID WITH ONLY FOOTBALL (2228..2409)
  { id: 'a1_kid',      a: 2228, b: 2310, set: 'playground' }, // 74.3-77.0s "You see, it's like the kid who owns the only football."
  { id: 'a2_rules',    a: 2311, b: 2409, set: 'playground' }, // 77.0-80.3s "Break any rule you want... nobody plays without his ball."

  // FINALE SPECTACLE: LEATHER JACKET THRONE (2410..2551)
  { id: 'f1_economy',  a: 2410, b: 2468, set: 'board' },   // 80.3-82.3s "Because in the AI economy, one leather jacket"
  { id: 'f2_outranks', a: 2469, b: 2551, set: 'board' },   // 82.3-85.0s "outranks an entire board of directors." (throne + tiny chairs + coin rain!)
];

export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];

// Quantize normalized 0..1 params to 0.02 (RULEBOOK 48b: never coarser than 0.02!) and degrees to 0.5 deg (~0.0087 rad)
const q2 = (x) => Math.round(x * 50) / 50;
const qDeg = (x) => Math.round(x * 2) / 2;

// Helper to build local->world camera keys with gentle drift, roll, and handheld micro-motion
const wpos = (set, p) => [X[set] + p[0], p[1], p[2]];
const K = (set, keys) => keys.map((k) => ({ ...k, pos: wpos(set, k.pos), look: wpos(set, k.look) }));

// Impact shakes locked to big physical hits (boot, door slam, stamp, shoe kick, vending thud, fire, $4T break, phone ring, ceiling smash)
const KICKS = [
  { f: 22, a: 0.06 },   // hook boot
  { f: 77, a: 0.05 },   // hook door slam
  { f: 525, a: 0.045 }, // spy stamp slam
  { f: 650, a: 0.04 },  // suspected spies hit
  { f: 955, a: 0.065 }, // shoe in his back!
  { f: 995, a: 0.05 },  // never come back slam
  { f: 1108, a: 0.055 },// vending machine thud
  { f: 1220, a: 0.06 }, // chart catches fire explosion
  { f: 1265, a: 0.065 },// $4 trillion beam snaps!
  { f: 1445, a: 0.04 }, // giant red phone rings
  { f: 2132, a: 0.05 }, // stock rocket launch
  { f: 2192, a: 0.075 },// smashes through ceiling!
  { f: 2418, a: 0.04 }, // finale throne banner drop
];

// Camera paths per shot — fast eased burst into each composition (0.3-0.5s), then continuous drift + ±1.5-3° roll!
// All keys strictly clamped inside each set's walls and ceiling (RULEBOOK 51).
const CAMS = {
  // HOOK
  h1_boot: K('hq', [
    { f: 0,  pos: [0.8, 2.0, 4.4],  look: [0.1, 1.85, -1.2], fov: 46, roll: -2.2 },
    { f: 18, pos: [0.4, 1.9, 4.2],  look: [0.15, 1.75, -0.6], fov: 46, roll: 1.8, ease: 'easeOut' },
    { f: 54, pos: [-0.6, 1.8, 4.9], look: [0.25, 1.50, 0.2],  fov: 48, roll: -1.5 },
  ]),
  h2_stairs: K('hq', [
    { f: 55,  pos: [-1.4, 1.5, 4.2], look: [0.2, 1.1, 1.0],  fov: 46, roll: -2.5 },
    { f: 74,  pos: [0.2, 2.0, 6.2],  look: [0.0, 2.2, -2.0], fov: 48, roll: 2.0, ease: 'easeOut' },
    { f: 103, pos: [1.2, 2.2, 5.2],  look: [0.0, 2.1, -2.0], fov: 44, roll: 0.6 },
  ]),
  h3_days11: K('lobby', [
    { f: 104, pos: [1.4, 2.2, -1.8], look: [2.2, 2.1, -4.5], fov: 40, roll: -2.0 },
    { f: 120, pos: [0.4, 1.9, 0.2],  look: [0.4, 1.8, -4.4], fov: 46, roll: 1.5, ease: 'easeOut' },
    { f: 141, pos: [-0.3, 1.8, 1.2], look: [0.0, 1.7, -4.4], fov: 48, roll: 2.2 },
  ]),
  h4_stroll: K('hq', [
    { f: 142, pos: [1.6, 1.7, 5.6],  look: [0.0, 1.5, 1.2],  fov: 44, roll: 2.0 },
    { f: 162, pos: [0.4, 1.75, 4.4], look: [0.0, 1.55, 0.2], fov: 42, roll: -1.4, ease: 'easeOut' },
    { f: 190, pos: [-0.7, 1.8, 3.2], look: [0.0, 1.65, -0.8],fov: 38, roll: -2.2 },
  ]),

  // YOU SEE + JACKET GAG
  s1_chip: K('stage', [
    { f: 191, pos: [0.65, 2.15, 0.15], look: [0.0, 1.85, -1.6], fov: 34, roll: -2.5 }, // macro AI chip!
    { f: 215, pos: [0.35, 2.00, 3.2],  look: [0.0, 1.80, -0.8], fov: 44, roll: 1.5, ease: 'easeOut' },
    { f: 254, pos: [-0.8, 1.90, 4.3],  look: [0.0, 1.75, -0.6], fov: 48, roll: 2.2 },
  ]),
  s2_keynote: K('stage', [
    { f: 255, pos: [-1.8, 1.9, 4.5], look: [0.0, 1.85, -0.8], fov: 48, roll: 2.0 },
    { f: 278, pos: [0.5, 2.0, 5.1],  look: [0.0, 1.95, -1.2], fov: 48, roll: -1.8, ease: 'easeOut' },
    { f: 319, pos: [1.9, 1.9, 4.4],  look: [0.0, 1.80, -0.6], fov: 45, roll: -2.4 },
  ]),
  s3_jacket: K('stage', [
    { f: 320, pos: [1.4, 1.85, 3.7],  look: [0.0, 1.75, -0.4], fov: 44, roll: -2.0 },
    { f: 345, pos: [0.2, 1.80, 3.4],  look: [0.0, 1.70, -0.4], fov: 42, roll: 1.8, ease: 'easeOut' },
    { f: 399, pos: [-1.1, 1.85, 3.6], look: [0.0, 1.75, -0.4], fov: 42, roll: 2.4 },
  ]),
  s4_keynote2: K('stage', [
    { f: 400, pos: [-0.8, 1.8, 3.5], look: [0.0, 1.70, -0.3], fov: 42, roll: 2.5 },
    { f: 416, pos: [0.2, 1.82, 3.1], look: [0.0, 1.70, -0.3], fov: 40, roll: -2.0, ease: 'easeOut' },
    { f: 435, pos: [0.9, 1.85, 3.4], look: [0.0, 1.70, -0.3], fov: 42, roll: -2.8 },
  ]),
  s5_dinner: K('gags', [
    { f: 436, pos: [-3.9, 1.55, 2.3], look: [-4.5, 1.40, -1.0], fov: 44, roll: -2.4 },
    { f: 448, pos: [-4.4, 1.52, 1.8], look: [-4.5, 1.42, -1.0], fov: 40, roll: 1.8, ease: 'easeOut' },
    { f: 462, pos: [-5.1, 1.58, 2.1], look: [-4.5, 1.42, -1.0], fov: 42, roll: 2.5 },
  ]),
  s6_shower: K('gags', [
    { f: 463, pos: [4.2, 1.65, 2.4], look: [4.5, 1.65, -1.2], fov: 46, roll: 2.5 },
    { f: 477, pos: [4.7, 1.62, 1.9], look: [4.5, 1.60, -1.2], fov: 42, roll: -2.2, ease: 'easeOut' },
    { f: 499, pos: [5.2, 1.72, 2.3], look: [4.5, 1.70, -1.2], fov: 46, roll: -1.5 },
  ]),

  // HEADLINES HIT
  n1_news: K('hq', [
    { f: 500, pos: [-1.2, 1.85, 6.2], look: [-1.8, 1.55, 1.2], fov: 48, roll: -2.2 },
    { f: 520, pos: [-1.7, 1.75, 5.6], look: [-1.6, 1.55, 1.3], fov: 46, roll: 2.0, ease: 'easeOut' },
    { f: 549, pos: [-2.4, 1.85, 5.9], look: [-1.5, 1.55, 1.3], fov: 46, roll: 1.2 },
  ]),
  n2_affair: K('hq', [
    { f: 550, pos: [-2.6, 1.75, 5.2], look: [-1.2, 1.55, 1.3], fov: 46, roll: 1.8 },
    { f: 575, pos: [-1.0, 1.70, 4.8], look: [-0.8, 1.55, 1.3], fov: 44, roll: -2.0, ease: 'easeOut' },
    { f: 622, pos: [0.4, 1.75, 5.1],  look: [-0.7, 1.55, 1.3], fov: 46, roll: -1.2 },
  ]),
  n3_stamp: K('hq', [
    { f: 623, pos: [-0.8, 1.85, 5.4], look: [-1.5, 1.70, 0.8], fov: 46, roll: -2.5 },
    { f: 644, pos: [-1.4, 1.85, 5.0], look: [-1.5, 1.75, 0.8], fov: 44, roll: 2.2, ease: 'easeOut' },
    { f: 684, pos: [-2.1, 1.85, 5.3], look: [-1.5, 1.70, 0.8], fov: 46, roll: 1.0 },
  ]),
  n4_spies: K('hq', [
    { f: 685, pos: [2.2, 1.85, 5.2],  look: [-0.4, 1.60, 1.0], fov: 46, roll: 2.2 },
    { f: 710, pos: [0.8, 1.80, 4.4],  look: [-0.6, 1.55, 1.1], fov: 44, roll: -1.8, ease: 'easeOut' },
    { f: 749, pos: [-0.4, 1.75, 4.6], look: [-0.6, 1.55, 1.1], fov: 42, roll: -2.4 },
  ]),

  // BOARD PANICS + STEPS DOWN
  b1_panic: K('board', [
    { f: 750, pos: [-1.8, 1.85, 3.2], look: [0.0, 1.50, -1.6], fov: 48, roll: -2.4 },
    { f: 772, pos: [0.4, 1.75, 2.8],  look: [0.0, 1.45, -1.6], fov: 46, roll: 2.2, ease: 'easeOut' },
    { f: 807, pos: [2.0, 1.80, 2.9],  look: [-0.2, 1.45, -1.6],fov: 45, roll: 1.5 },
  ]),
  b2_official: K('board', [
    { f: 808, pos: [1.3, 1.75, 4.1],  look: [0.0, 1.50, 0.3], fov: 46, roll: 1.8 },
    { f: 832, pos: [0.2, 1.70, 3.8],  look: [0.0, 1.50, 0.3], fov: 44, roll: -1.6, ease: 'easeOut' },
    { f: 871, pos: [-1.0, 1.75, 4.0], look: [0.0, 1.50, 0.3], fov: 46, roll: -2.2 },
  ]),
  b3_unoffic: K('hq', [
    { f: 872, pos: [1.4, 2.1, 4.8],   look: [0.1, 1.80, -1.0], fov: 46, roll: -2.5 },
    { f: 898, pos: [0.5, 1.95, 4.5],  look: [0.1, 1.70, -0.4], fov: 46, roll: 2.2, ease: 'easeOut' },
    { f: 938, pos: [-0.8, 1.75, 5.0], look: [0.2, 1.45, 0.5],  fov: 48, roll: 1.5 },
  ]),
  b4_shoe: K('hq', [
    { f: 939, pos: [-1.6, 1.6, 4.2],  look: [0.2, 1.35, 0.8],  fov: 44, roll: 2.6 },
    { f: 958, pos: [0.2, 1.55, 4.6],  look: [0.2, 1.25, 1.2],  fov: 42, roll: -2.8, ease: 'easeOut' },
    { f: 990, pos: [1.8, 1.80, 5.2],  look: [0.0, 1.45, 0.6],  fov: 46, roll: -1.2 },
  ]),

  // LOCKOUT BARRICADE
  l1_never: K('lobby', [
    { f: 991,  pos: [1.2, 1.70, -0.8], look: [0.0, 1.55, -3.6], fov: 44, roll: -2.2 },
    { f: 1008, pos: [0.1, 1.65, -1.2], look: [0.0, 1.55, -3.6], fov: 40, roll: 2.0, ease: 'easeOut' },
    { f: 1034, pos: [-0.9, 1.72, -0.6],look: [0.0, 1.55, -3.8], fov: 42, roll: 1.4 },
  ]),
  l2_lock: K('lobby', [
    { f: 1035, pos: [-1.2, 1.70, 0.2],  look: [0.0, 1.55, -4.4], fov: 46, roll: 2.0 },
    { f: 1054, pos: [-0.2, 1.65, -0.3], look: [0.0, 1.55, -4.5], fov: 44, roll: -1.8, ease: 'easeOut' },
    { f: 1079, pos: [0.9, 1.75, 0.2],   look: [0.0, 1.60, -4.5], fov: 46, roll: -2.4 },
  ]),
  l3_vending: K('lobby', [
    { f: 1080, pos: [1.8, 1.85, 0.8],  look: [-0.4, 1.55, -4.2], fov: 48, roll: -2.0 },
    { f: 1106, pos: [0.2, 1.80, 1.4],  look: [0.0, 1.60, -4.3],  fov: 48, roll: 2.2, ease: 'easeOut' },
    { f: 1144, pos: [-1.2, 1.90, 2.0], look: [0.0, 1.65, -4.3],  fov: 46, roll: 1.0 },
  ]),

  // STOCK CATCHES FIRE + YACHTS
  t1_drop: K('trading', [
    { f: 1145, pos: [-1.8, 2.25, 3.6], look: [0.0, 2.55, -3.6], fov: 48, roll: -2.0 },
    { f: 1172, pos: [0.2, 2.15, 2.8],  look: [0.0, 2.40, -3.6], fov: 46, roll: 2.2, ease: 'easeOut' },
    { f: 1212, pos: [1.8, 2.00, 3.2],  look: [0.2, 2.15, -3.6], fov: 44, roll: 2.8 },
  ]),
  t2_fire: K('trading', [
    { f: 1213, pos: [1.4, 1.95, 1.8],  look: [0.4, 2.05, -3.6], fov: 42, roll: 2.8 },
    { f: 1230, pos: [-0.3, 1.90, 1.4], look: [0.3, 2.00, -3.6], fov: 40, roll: -2.5, ease: 'easeOut' },
    { f: 1258, pos: [-1.6, 2.05, 2.4], look: [0.1, 2.05, -3.6], fov: 46, roll: -1.4 },
  ]),
  t3_4tril: K('trading', [
    { f: 1259, pos: [-1.4, 2.0, 2.8],  look: [0.0, 2.05, -3.5], fov: 46, roll: -2.2 },
    { f: 1280, pos: [0.4, 1.85, 3.2],  look: [0.0, 1.85, -2.5], fov: 48, roll: 2.0, ease: 'easeOut' },
    { f: 1314, pos: [2.0, 1.95, 3.5],  look: [-0.2, 1.75, -1.8],fov: 46, roll: 1.2 },
  ]),
  m1_yachts: K('marina', [
    { f: 1315, pos: [1.3, 1.85, 4.7],  look: [-0.3, 1.35, -2.5], fov: 48, roll: -2.0 },
    { f: 1338, pos: [0.3, 1.75, 4.3],  look: [-0.4, 1.35, -2.5], fov: 46, roll: 1.8, ease: 'easeOut' },
    { f: 1364, pos: [-0.6, 1.75, 4.5], look: [-0.1, 1.30, -2.2], fov: 48, roll: 2.2 },
  ]),
  m2_small: K('marina', [
    { f: 1365, pos: [-0.9, 1.75, 4.3], look: [0.1, 1.25, -1.8], fov: 46, roll: 2.2 },
    { f: 1388, pos: [0.3, 1.70, 3.9],  look: [0.0, 1.25, -1.6], fov: 46, roll: -2.0, ease: 'easeOut' },
    { f: 1414, pos: [1.4, 1.80, 4.2],  look: [0.0, 1.25, -1.6], fov: 46, roll: -1.4 },
  ]),

  // GIANT RED PHONE + WAIT?
  p1_phone: K('board', [
    { f: 1415, pos: [1.45, 1.48, 1.25], look: [0.0, 1.08, -0.82], fov: 36, roll: -2.8 }, // hero macro red phone!
    { f: 1442, pos: [0.35, 1.45, 1.05], look: [0.0, 1.10, -0.82], fov: 34, roll: 2.5, ease: 'easeOut' },
    { f: 1468, pos: [-1.1, 1.55, 1.45], look: [0.0, 1.15, -0.82], fov: 38, roll: 1.8 },
  ]),
  p2_boardrm: K('board', [
    { f: 1469, pos: [-1.2, 1.70, 1.8], look: [0.0, 1.45, -1.6], fov: 44, roll: 1.8 },
    { f: 1486, pos: [0.2, 1.85, 3.3],  look: [0.0, 1.55, -1.8], fov: 48, roll: -1.8, ease: 'easeOut' },
    { f: 1503, pos: [1.4, 1.80, 3.1],  look: [0.0, 1.55, -1.8], fov: 46, roll: -2.2 },
  ]),
  p3_wait: K('board', [
    { f: 1504, pos: [1.6, 1.75, 2.2],  look: [-0.2, 1.50, -1.8], fov: 42, roll: -2.4 },
    { f: 1528, pos: [0.0, 1.65, 1.8],  look: [0.0, 1.48, -1.8],  fov: 40, roll: 2.0, ease: 'easeOut' },
    { f: 1566, pos: [-1.4, 1.72, 2.2], look: [0.2, 1.48, -1.8],  fov: 42, roll: 2.5 },
  ]),

  // TRUMP IN OVAL OFFICE
  o1_dials: K('oval', [
    { f: 1567, pos: [1.5, 1.75, 3.2],  look: [0.0, 1.40, -1.5], fov: 46, roll: -2.0 },
    { f: 1592, pos: [0.3, 1.62, 2.1],  look: [0.0, 1.38, -1.5], fov: 42, roll: 1.8, ease: 'easeOut' },
    { f: 1624, pos: [-1.1, 1.68, 2.4], look: [0.1, 1.38, -1.5], fov: 43, roll: 2.2 },
  ]),
  o2_spies: K('oval', [
    { f: 1625, pos: [-1.3, 1.58, 1.6], look: [0.0, 1.35, -1.5], fov: 38, roll: 2.4 },
    { f: 1650, pos: [0.2, 1.52, 1.3],  look: [0.0, 1.35, -1.5], fov: 36, roll: -2.2, ease: 'easeOut' },
    { f: 1689, pos: [1.2, 1.60, 1.7],  look: [0.0, 1.30, -1.3], fov: 38, roll: -1.4 },
  ]),
  o3_forget: K('oval', [
    { f: 1690, pos: [1.1, 1.55, 1.3],  look: [0.0, 1.28, -1.3], fov: 38, roll: -2.0 },
    { f: 1712, pos: [-0.2, 1.62, 1.9], look: [0.0, 1.38, -1.5], fov: 42, roll: 2.2, ease: 'easeOut' },
    { f: 1742, pos: [-1.5, 1.75, 2.8], look: [0.0, 1.42, -1.5], fov: 46, roll: 1.5 },
  ]),
  o4_bring: K('board', [
    { f: 1743, pos: [-1.6, 1.75, 2.5], look: [0.0, 1.45, -1.6], fov: 46, roll: 2.2 },
    { f: 1762, pos: [0.2, 1.68, 2.1],  look: [0.0, 1.45, -1.6], fov: 42, roll: -2.0, ease: 'easeOut' },
    { f: 1782, pos: [1.4, 1.72, 2.4],  look: [0.0, 1.45, -1.6], fov: 44, roll: -2.5 },
  ]),

  // 11-DAY COUNTDOWN + STROLL BACK
  c1_days: K('lobby', [
    { f: 1783, pos: [1.2, 2.15, -1.4], look: [2.25, 2.15, -4.5], fov: 38, roll: -2.2 }, // tight on DAY 1 -> DAY 5 -> DAY 11!
    { f: 1815, pos: [2.0, 2.15, -1.6], look: [2.25, 2.15, -4.5], fov: 36, roll: 2.0, ease: 'easeOut' },
    { f: 1848, pos: [2.6, 2.10, -1.4], look: [2.25, 2.15, -4.5], fov: 35, roll: -2.4, ease: 'easeOut' },
    { f: 1875, pos: [1.6, 2.00, -0.5], look: [1.2, 1.90, -4.4],  fov: 44, roll: -1.0 },
  ]),
  c2_vendout: K('lobby', [
    { f: 1876, pos: [1.4, 1.85, 2.0],  look: [-0.2, 1.60, -4.4], fov: 48, roll: -1.8 },
    { f: 1902, pos: [-0.2, 1.80, 2.4], look: [-0.2, 1.60, -4.5], fov: 48, roll: 2.0, ease: 'easeOut' },
    { f: 1935, pos: [-1.3, 1.85, 2.6], look: [0.0, 1.60, -4.4],  fov: 48, roll: 1.5 },
  ]),
  c3_stroll: K('lobby', [
    { f: 1936, pos: [-1.2, 1.75, 2.6], look: [0.0, 1.55, -2.5], fov: 44, roll: 2.0 },
    { f: 1966, pos: [0.3, 1.70, 2.8],  look: [0.0, 1.52, -1.2], fov: 42, roll: -1.8, ease: 'easeOut' },
    { f: 2006, pos: [1.5, 1.75, 3.2],  look: [0.0, 1.52, -0.2], fov: 44, roll: -2.2 },
  ]),
  c4_staff: K('lobby', [
    { f: 2007, pos: [2.2, 1.70, 3.6],  look: [-0.6, 1.50, 0.6], fov: 46, roll: -2.0 },
    { f: 2030, pos: [0.4, 1.65, 3.8],  look: [0.0, 1.50, 0.4],  fov: 46, roll: 1.8, ease: 'easeOut' },
    { f: 2056, pos: [-1.6, 1.70, 3.6], look: [0.4, 1.50, 0.4],  fov: 45, roll: 2.2 },
  ]),
  c5_mybad: K('lobby', [
    { f: 2057, pos: [-1.0, 1.65, 2.6], look: [0.0, 1.50, 0.2], fov: 38, roll: 2.2 },
    { f: 2080, pos: [0.2, 1.62, 2.4],  look: [0.0, 1.50, 0.2], fov: 36, roll: -2.0, ease: 'easeOut' },
    { f: 2124, pos: [1.4, 1.70, 3.4],  look: [0.0, 1.50, 0.3], fov: 44, roll: -1.4 },
  ]),

  // STOCK ROCKETS +30% THROUGH THE CEILING
  r1_rocket: K('trading', [
    { f: 2125, pos: [-1.5, 1.95, 4.3], look: [0.0, 2.15, -3.2], fov: 50, roll: -2.2 },
    { f: 2150, pos: [0.2, 2.05, 4.1],  look: [0.0, 2.45, -3.2], fov: 52, roll: 2.2, ease: 'easeOut' },
    { f: 2178, pos: [1.5, 2.15, 4.3],  look: [0.1, 2.65, -3.2], fov: 52, roll: 2.8 },
  ]),
  r2_ceiling: K('trading', [
    { f: 2179, pos: [1.3, 2.05, 4.2],  look: [0.1, 2.65, -3.2], fov: 52, roll: 2.8 },
    { f: 2198, pos: [-0.3, 1.95, 4.5], look: [0.0, 2.55, -3.2], fov: 54, roll: -2.6, ease: 'easeOut' },
    { f: 2227, pos: [-1.6, 2.00, 4.6], look: [0.0, 2.45, -3.0], fov: 52, roll: -1.4 },
  ]),

  // ANALOGY: KID WHO OWNS THE ONLY FOOTBALL
  a1_kid: K('playground', [
    { f: 2228, pos: [0.8, 1.35, 2.2],  look: [0.0, 1.00, -0.5], fov: 42, roll: -2.2 }, // close on football + Kid Jensen!
    { f: 2262, pos: [-0.2, 1.45, 3.2], look: [0.0, 1.15, -0.4], fov: 46, roll: 1.8, ease: 'easeOut' },
    { f: 2310, pos: [-1.6, 1.65, 4.0], look: [0.0, 1.25, -0.4], fov: 48, roll: 2.4 },
  ]),
  a2_rules: K('playground', [
    { f: 2311, pos: [-1.8, 1.60, 3.8], look: [0.2, 1.20, -0.2], fov: 48, roll: 2.2 },
    { f: 2350, pos: [0.4, 1.55, 3.6],  look: [0.0, 1.20, -0.2], fov: 46, roll: -2.0, ease: 'easeOut' },
    { f: 2409, pos: [1.9, 1.65, 3.9],  look: [-0.2, 1.20, -0.3],fov: 48, roll: -2.4 },
  ]),

  // FINALE SPECTACLE: ONE LEATHER JACKET OUTRANKS AN ENTIRE BOARD OF DIRECTORS
  f1_economy: K('board', [
    { f: 2410, pos: [1.5, 1.75, 2.6],  look: [0.0, 1.65, -2.3], fov: 46, roll: -2.2 },
    { f: 2436, pos: [0.0, 1.70, 1.4],  look: [0.0, 1.55, -2.3], fov: 42, roll: 1.8, ease: 'easeOut' },
    { f: 2468, pos: [-1.2, 1.65, 1.8], look: [0.0, 1.55, -2.3], fov: 40, roll: 2.4 },
  ]),
  f2_outranks: K('board', [
    { f: 2469, pos: [-1.5, 1.85, 3.4], look: [0.0, 1.65, -2.2], fov: 48, roll: 2.2 },
    { f: 2505, pos: [0.0, 1.95, 4.3],  look: [0.0, 1.72, -2.4], fov: 50, roll: -1.6, ease: 'easeOut' }, // grand pullback: jacket throne + CHAIRMAN banner + tiny board!
    { f: 2551, pos: [1.1, 2.00, 4.2],  look: [0.0, 1.75, -2.4], fov: 49, roll: -2.2 },
  ]),
};

export const camAt = (f, sid) => {
  const S = sid ? SHOTS.find((x) => x.id === sid) : shotAt(f);
  const c = camFromKeys(CAMS[S.id], f, { creep: 0.001, kicks: KICKS });
  // Subtle organic handheld micro-drift (never parks, never looks jittery)
  c.look = [
    c.look[0] + 0.014 * Math.sin(f * 0.13),
    c.look[1] + 0.011 * Math.cos(f * 0.17),
    c.look[2],
  ];
  c.roll = (c.roll || 0) + 0.45 * Math.sin(f * 0.09 + 0.7);
  return c;
};

export const dofAt = (f, sid) => {
  const S = sid ? SHOTS.find((x) => x.id === sid) : shotAt(f);
  const C = camAt(f, S.id);
  const d = Math.hypot(C.pos[0] - C.look[0], C.pos[1] - C.look[1], C.pos[2] - C.look[2]);
  return { focus: Math.max(1.2, d), cinf: 6, fstop: d < 3.2 ? 3.2 : 4.5 };
};

// ---------- Character card helper (pure white face, locked Ricks style, scale 0.92 -> 1.83m adult) ----------
const charCard = (T, set, who, seed, f, pos, opts = {}, extra = {}) => {
  const idl = idle(f, seed);
  const o = {
    pose: opts.pose || 'stand',
    expr: opts.expr || 'neutral',
    look: q2(opts.look ?? 0),
    L: opts.L || 'hang',
    R: opts.R || 'hang',
    propL: opts.propL || null,
    propR: opts.propR || null,
    headTilt: qDeg(opts.headTilt || 0),
    blink: opts.noBlink ? 0 : blinkAt(f, seed),
    talk: opts.talk ? q2(opts.talk) : 0,
    walk: opts.walk != null ? q2(opts.walk) : null,
    squash: opts.squash ? q2(opts.squash) : 0,
  };
  const key = JSON.stringify([who, o]);
  return {
    key,
    draw: ({ g }) => {
      g.save();
      g.translate(300, 975);
      g.scale(0.92, 0.92);
      if (opts.flip) g.scale(-1, 1);
      T.rick(g, T.CHAR[who], o);
      g.restore();
    },
    x: X[set] + pos[0],
    y: pos[1] + (opts.noBob ? 0 : idl.bob),
    z: pos[2],
    s: extra.s || 1,
    r: (extra.r || 0) + idl.tilt * 0.75 + idl.headTilt * 0.35,
  };
};

// Expressive blend helper for smooth non-quantized arm motion (step 0.02!)
const armBlend = (a, b, t) => ({ a, b, t: q2(clamp(t)) });
const talkFlap = (f, a, b) => (f >= a && f <= b ? (Math.sin(f * 0.85) > 0 ? 0.8 : 0.25) : 0);

// ---------- Actors per shot (Layer A story action + Layer B expressions + Layer C body + Layer D reactors >= 35%) ----------
export const actorsAt = (f, T, sid) => {
  const S = sid ? SHOTS.find((x) => x.id === sid) : shotAt(f);
  const set = S.set;
  const out = [];
  const add = (who, seed, pos, opts = {}, extra = {}) => out.push(charCard(T, set, who, seed, f, pos, opts, extra));

  switch (S.id) {
    // ---- HOOK ----
    case 'h1_boot': {
      // Frame 0: Board Chair boots Jensen out the HQ front door!
      const t = M.easeOut(ramp(f, 12, 54));
      const jx = lerp(0.0, 0.35, t);
      const jy = 0.9 + Math.sin(t * Math.PI) * 1.15 - t * 0.7;
      const jz = lerp(-1.7, 0.8, t);
      const jrot = -t * 55;
      add('jensen', 1, [jx, jy, jz], {
        expr: f < 16 ? 'shock' : 'nervous', L: 'up', R: 'up', headTilt: -12, noBob: true, noBlink: true,
      }, { r: jrot });
      add('chair', 2, [-0.55, 0.9, -1.9], {
        expr: 'angry', L: 'hip', R: armBlend('point', 'up', ramp(f, 0, 20)), look: 0.4,
      });
      add('boardB', 3, [0.75, 0.9, -2.0], { expr: 'stern', L: 'cross', R: 'point', look: -0.3 });
      add('staffA', 4, [-1.9, 0, 1.6], { expr: 'shock', L: 'mouth', R: 'hang', look: 0.6 });
      add('staffB', 5, [1.8, 0, 1.8], { expr: 'shock', L: 'up', R: 'hang', look: -0.6 });
      break;
    }
    case 'h2_stairs': {
      const t = M.easeOut(ramp(f, 55, 82));
      const jy = lerp(0.8, 0.0, t) + Math.abs(Math.sin(t * Math.PI * 2)) * (1 - t) * 0.25;
      add('jensen', 1, [lerp(0.35, 0.5, t), jy, lerp(0.8, 1.7, t)], {
        expr: f < 78 ? 'shock' : 'nervous', L: f < 78 ? 'up' : 'hip', R: 'hang',
        squash: f >= 74 && f < 82 ? 0.14 * Math.sin((f - 74) / 8 * Math.PI) : 0,
      }, { r: lerp(-35, 0, t) });
      add('chair', 2, [0.0, 0.9, -1.85], { expr: 'angry', L: 'cross', R: 'point', look: 0 });
      add('guard', 6, [-1.0, 0.9, -1.85], { expr: 'stern', L: 'cross', R: 'cross', look: 0.2 });
      add('staffA', 4, [-1.8, 0, 1.9], { expr: 'shock', L: 'mouth', R: 'point', look: 0.5 });
      add('staffC', 7, [1.9, 0, 2.0], { expr: 'nervous', L: 'hold', R: 'hang', propL: 'phone', look: -0.5 });
      break;
    }
    case 'h3_days11': {
      // Quick flash inside lobby: calendar + guard nervously checking watch
      add('guard', 6, [-0.9, 0, -2.6], { expr: 'think', L: 'chin', R: 'hip', look: 0.6 });
      add('boardC', 8, [0.8, 0, -2.8], { expr: 'nervous', L: 'hang', R: 'hold', propR: 'key', look: -0.4 });
      add('staffB', 5, [-2.2, 0, -0.8], { expr: 'bored', L: 'hip', R: 'hang', look: 0.5 });
      break;
    }
    case 'h4_stroll': {
      // Snapback: Jensen casually strolls right back up the front stairs toward the HQ doors with coffee!
      const w = walk(f, 142, 0.85, 0.75);
      const jz = lerp(2.6, 0.25, ramp(f, 142, 190));
      const jy = jz < 0.65 ? clamp((0.65 - jz) / 2.05, 0, 1) * 0.92 : 0;
      add('jensen', 1, [0.0, jy, jz], {
        expr: f < 165 ? 'smugsmile' : 'wink', L: 'wave', R: 'hold', propR: 'coffee', walk: w.phase,
      });
      add('staffA', 4, [-1.8, 0, 1.5], { expr: 'shock', L: 'up', R: 'up', look: 0.7 });
      add('staffB', 5, [1.8, 0, 1.4], { expr: 'shock', L: 'mouth', R: 'hang', look: -0.7 });
      add('guard', 6, [1.1, 0.9, -1.7], { expr: 'shock', L: 'up', R: 'hang', look: -0.4 });
      break;
    }

    // ---- YOU SEE + JACKET GAG ----
    case 's1_chip': {
      // Macro AI chip pulls back to Jensen proud on keynote stage (z=0.35 clear of orbiting chip rings!)
      add('jensen', 1, [0.0, 0.45, 0.35], {
        expr: f < 225 ? 'smile' : 'grin', L: 'hip', R: armBlend('holdUp', 'point', ramp(f, 210, 245)), look: 0.2,
      });
      add('staffA', 4, [-1.80, 0.46, 2.38], { pose: 'sit', expr: 'beam', L: 'up', R: 'hold', propR: 'phone' });
      add('staffB', 5, [1.80, 0.46, 2.38], { pose: 'sit', expr: 'laugh', L: 'wave', R: 'hang' });
      break;
    }
    case 's2_keynote': {
      const w = walk(f, 255, 0.4, 0.8);
      add('jensen', 1, [Math.sin((f - 255) * 0.04) * 0.45, 0.45, 0.35], {
        expr: f < 285 ? 'beam' : 'smugsmile', L: armBlend('wave', 'up', ramp(f, 260, 295)), R: 'point', walk: w.phase,
      });
      add('staffA', 4, [-1.80, 0.46, 2.38], { pose: 'sit', expr: 'beam', L: 'up', R: 'up' });
      add('staffB', 5, [0.0, 0.46, 2.36], { pose: 'sit', expr: 'grin', L: 'holdUp', R: 'wave', propL: 'phone' });
      add('staffC', 7, [1.80, 0.46, 2.38], { pose: 'sit', expr: 'beam', L: 'up', R: 'hang' });
      break;
    }
    case 's3_jacket': {
      // Showing off the iconic black leather jacket
      add('jensen', 1, [0.0, 0.45, 0.35], {
        expr: f < 355 ? 'smirk' : 'wink', L: 'hip', R: armBlend('thumb', 'wave', ramp(f, 350, 385)), headTilt: 5 * Math.sin(f * 0.08),
      });
      add('staffB', 5, [-1.80, 0.46, 2.38], { pose: 'sit', expr: 'smile', L: 'hold', R: 'point', propL: 'phone', look: 0.5 });
      add('staffC', 7, [1.80, 0.46, 2.38], { pose: 'sit', expr: 'grin', L: 'thumb', R: 'hang', look: -0.5 });
      break;
    }
    case 's4_keynote2': {
      add('jensen', 1, [0.0, 0.45, 0.35], { expr: 'beam', L: 'up', R: 'up', squash: 0.06 * Math.sin((f - 400) * 0.25) });
      add('staffA', 4, [-1.80, 0.46, 2.38], { pose: 'sit', expr: 'laugh', L: 'wave', R: 'wave' });
      break;
    }
    case 's5_dinner': {
      // Candlelit upscale bistro — seated cleanly behind table (table z[-1.08, 0.68]) in leather jacket!
      add('jensen', 1, [-4.5, 0.48, -1.32], {
        pose: 'sit', expr: 'smugsmile', L: 'holdUp', R: 'hip', propL: 'coffee', look: 0.1,
      });
      add('staffB', 5, [-2.78, 0.48, -1.16], {
        pose: 'sit', expr: 'think', L: 'chin', R: 'hang', look: -0.7,
      });
      break;
    }
    case 's6_shower': {
      // Directly under the showerhead — STILL wearing the black leather jacket!
      add('jensen', 1, [4.5, 0.02, -1.1], {
        expr: f < 480 ? 'beam' : 'wink', L: 'wave', R: 'thumb',
        headTilt: 8 * Math.sin(f * 0.25),
      });
      break;
    }

    // ---- HEADLINES HIT ----
    case 'n1_news': {
      add('jensen', 1, [-1.5, 0, 1.45], {
        expr: f < 520 ? 'shock' : 'nervous', L: 'hold', R: 'up', propL: 'paper', look: -0.4,
      });
      add('staffA', 4, [-2.65, 0, 2.05], { expr: 'shock', L: 'hold', R: 'point', propL: 'paper', look: 0.7 });
      add('staffB', 5, [0.2, 0, 1.9], { expr: 'shock', L: 'mouth', R: 'hold', propR: 'phone', look: -0.6 });
      add('staffC', 7, [1.5, 0, 2.2], { expr: 'nervous', L: 'up', R: 'hang', look: -0.7 });
      break;
    }
    case 'n2_affair': {
      add('jensen', 1, [-0.8, 0, 1.3], {
        expr: 'nervous', L: 'hold', R: 'chin', propL: 'paper', headTilt: -6, look: Math.sin(f * 0.18) * 0.7,
      });
      add('staffA', 4, [-2.2, 0, 1.6], { expr: 'shock', L: 'mouth', R: 'point', look: 0.7 });
      add('staffB', 5, [0.8, 0, 1.5], { expr: 'angry', L: 'hip', R: 'point', look: -0.7 });
      add('chair', 2, [2.1, 0, 1.8], { expr: 'angry', L: 'cross', R: 'cross', look: -0.8 });
      break;
    }
    case 'n3_stamp': {
      // Giant SUSPECTED SPY? stamp slams right behind Jensen!
      add('jensen', 1, [-1.5, 0, 1.5], {
        expr: 'shock', L: 'up', R: 'up', squash: f >= 640 && f < 652 ? 0.15 * Math.sin((f - 640) / 12 * Math.PI) : 0,
      });
      add('guard', 6, [-2.7, 0, 1.8], { expr: 'stern', L: 'point', R: 'hip', look: 0.7 });
      add('boardB', 3, [-0.2, 0, 1.9], { expr: 'shock', L: 'mouth', R: 'hang', look: -0.6 });
      break;
    }
    case 'n4_spies': {
      add('jensen', 1, [-0.7, 0, 1.2], { expr: 'nervous', L: 'hold', R: 'hang', propL: 'paper', look: 0.5 });
      add('chair', 2, [0.9, 0, 1.3], { expr: 'angry', L: 'hip', R: 'point', look: -0.7 });
      add('boardC', 8, [-2.0, 0, 1.4], { expr: 'shock', L: 'up', R: 'up', look: 0.7 });
      add('boardD', 9, [2.1, 0, 1.5], { expr: 'shock', L: 'mouth', R: 'hang', look: -0.7 });
      break;
    }

    // ---- BOARD PANICS + STEPS DOWN ----
    case 'b1_panic': {
      // Cleanly seated on the actual boardroom chairs (behind table z[-1.73, 0.13])!
      add('chair', 2, [0.0, 0.62, -2.28], { pose: 'sit', expr: 'angry', L: 'up', R: 'up', headTilt: 7 * Math.sin(f * 0.35) });
      add('boardB', 3, [-2.52, 0.50, -1.62], { pose: 'sit', expr: 'shock', L: 'up', R: 'mouth', look: 0.5 });
      add('boardC', 8, [1.15, 0.50, -2.22], { pose: 'sit', expr: 'nervous', L: 'up', R: 'up', look: -0.5 });
      add('boardD', 9, [-1.15, 0.50, -2.22], { pose: 'sit', expr: 'shock', L: 'mouth', R: 'up', look: 0.3 });
      break;
    }
    case 'b2_official': {
      // Fake-polite corporate "steps down" press photo IN FRONT of the mahogany table (z=+0.55, zero clipping!)
      add('chair', 2, [-0.55, 0, 0.55], { expr: f < 840 ? 'smile' : 'stern', L: 'hip', R: 'hold', propR: 'clipboard', look: 0.5 });
      add('jensen', 1, [0.55, 0, 0.55], { expr: f < 845 ? 'smile' : 'nervous', L: 'wave', R: 'hang', look: -0.5 });
      add('boardB', 3, [-1.15, 0.50, -2.22], { pose: 'sit', expr: 'smirk', L: 'cross', R: 'cross', look: 0.4 });
      add('boardC', 8, [1.15, 0.50, -2.22], { pose: 'sit', expr: 'nervous', L: 'chin', R: 'hang', look: -0.4 });
      break;
    }
    case 'b3_unoffic': {
      // Unofficially: kicked down the front stairs!
      const t = M.easeOut(ramp(f, 895, 938));
      add('jensen', 1, [lerp(0.0, 0.25, t), 0.9 - t * 0.7 + Math.sin(t * Math.PI) * 0.7, lerp(-1.6, 0.6, t)], {
        expr: 'shock', L: 'up', R: 'up', noBob: true, noBlink: true,
      }, { r: -t * 48 });
      add('chair', 2, [-0.45, 0.9, -1.9], { expr: 'angry', L: 'hip', R: 'point', look: 0.3 });
      add('boardB', 3, [0.65, 0.9, -1.95], { expr: 'angry', L: 'up', R: 'point', look: -0.3 });
      add('staffA', 4, [-1.9, 0, 1.4], { expr: 'shock', L: 'mouth', R: 'hang', look: 0.7 });
      break;
    }
    case 'b4_shoe': {
      const t = M.easeOut(ramp(f, 939, 968));
      add('jensen', 1, [lerp(0.25, 0.45, t), lerp(0.5, 0.0, t) + Math.abs(Math.sin(t * Math.PI)) * 0.3, lerp(0.6, 1.8, t)], {
        expr: f < 964 ? 'shock' : 'nervous', L: 'up', R: 'up',
        squash: f >= 956 && f < 968 ? 0.16 * Math.sin((f - 956) / 12 * Math.PI) : 0,
      }, { r: lerp(-45, 0, t) });
      add('chair', 2, [0.0, 0.9, -1.8], { expr: 'angry', L: 'up', R: 'point', look: 0 });
      add('staffA', 4, [-1.8, 0, 1.7], { expr: 'shock', L: 'up', R: 'mouth', look: 0.6 });
      add('staffB', 5, [1.8, 0, 1.8], { expr: 'laugh', L: 'point', R: 'hip', look: -0.6 });
      break;
    }

    // ---- LOCKOUT BARRICADE ----
    case 'l1_never': {
      // Quoted line: "And never come back!" -> mouth flaps + furious pointing!
      add('chair', 2, [0.0, 0, -3.4], {
        expr: 'angry', L: 'hip', R: 'point', talk: talkFlap(f, 992, 1022), headTilt: 6 * Math.sin(f * 0.35),
      });
      add('boardB', 3, [-1.1, 0, -3.5], { expr: 'angry', L: 'cross', R: 'up', look: 0.4 });
      add('boardD', 9, [1.1, 0, -3.5], { expr: 'stern', L: 'point', R: 'hip', look: -0.4 });
      break;
    }
    case 'l2_lock': {
      // Board locks the door & chains it
      add('boardC', 8, [-0.42, 0, -3.8], {
        expr: 'stern', L: 'hold', R: armBlend('hold', 'holdUp', ramp(f, 1035, 1068)), propR: 'key', look: 0.3,
      });
      add('chair', 2, [0.58, 0, -3.7], { expr: 'smugsmile', L: 'cross', R: 'cross', look: -0.4 });
      add('guard', 6, [1.35, 0, -3.5], { expr: 'stern', L: 'hip', R: 'point', look: -0.5 });
      break;
    }
    case 'l3_vending': {
      // Shoving the vending machine from the left side (cleanly outside vm_body x[-3.86,-2.54] -> [-0.66,0.66])!
      const pt = M.easeOut(ramp(f, 1080, 1104));
      add('boardB', 3, [lerp(-4.20, -1.05, pt), 0, -4.25], {
        expr: pt < 0.9 ? 'angry' : 'beam', L: 'point', R: 'point', walk: pt < 0.9 ? walk(f, 1080, 1.4, 0.7).phase : null,
      });
      add('chair', 2, [1.1, 0, -3.6], { expr: 'smugsmile', L: 'hip', R: 'thumb', look: -0.5 });
      add('boardD', 9, [1.9, 0, -3.2], { expr: 'grin', L: 'wave', R: 'hang', look: -0.6 });
      break;
    }

    // ---- STOCK CATCHES FIRE + YACHTS ----
    case 't1_drop': {
      add('investor', 10, [-1.6, 0, -0.2], { expr: 'shock', L: 'up', R: 'up', look: 0.4 });
      add('staffA', 4, [0.4, 0, 0.2], { expr: 'nervous', L: 'mouth', R: 'hold', propR: 'phone', look: -0.3 });
      add('staffC', 7, [2.1, 0, -0.3], { expr: 'shock', L: 'up', R: 'hang', look: -0.6 });
      break;
    }
    case 't2_fire': {
      // Stock chart roaring with 3D flames! Traders panicking!
      add('investor', 10, [-1.9, 0, -0.1], { expr: 'shock', L: 'up', R: 'up', headTilt: 8 * Math.sin(f * 0.4), look: 0.5 });
      add('boardC', 8, [1.7, 0, -0.2], { expr: 'nervous', L: 'mouth', R: 'up', look: -0.5 });
      break;
    }
    case 't3_4tril': {
      // $4 TRILLION beam snapped in half!
      add('investor', 10, [-1.5, 0, 0.2], { expr: 'nervous', L: 'mouth', R: 'hang', look: 0.4 });
      add('boardB', 3, [0.3, 0, 0.4], { expr: 'shock', L: 'up', R: 'up', look: -0.2 });
      add('staffC', 7, [1.8, 0, 0.1], { expr: 'shock', L: 'hold', R: 'up', propL: 'phone', look: -0.6 });
      break;
    }
    case 'm1_yachts': {
      // Marina: Investor holding FOR SALE sign beside giant luxury yacht
      add('investor', 10, [0.18, 0.25, 0.85], {
        expr: 'nervous', L: 'mouth', R: 'staff', propR: 'forsale', look: -0.4,
      });
      add('boardC', 8, [-1.05, 0.25, 1.05], { expr: 'think', L: 'chin', R: 'hold', propR: 'cash', look: 0.6 });
      break;
    }
    case 'm2_small': {
      // Mega-yacht leaves, tiny S.S. DIP bobs in! Investor shrugs awkwardly
      add('investor', 10, [0.22, 0.25, 0.90], {
        expr: f < 1390 ? 'nervous' : 'bored', L: 'hip', R: 'point', look: -0.3,
      });
      add('boardC', 8, [-0.95, 0.25, 1.1], { expr: 'laugh', L: 'point', R: 'hip', look: 0.6 });
      break;
    }

    // ---- GIANT RED PHONE + WAIT? ----
    case 'p1_phone': {
      // Macro jumping red phone — board members seated cleanly behind the table (z=-2.22)!
      add('chair', 2, [0.0, 0.62, -2.28], { pose: 'sit', expr: 'shock', L: 'up', R: 'up' });
      add('boardB', 3, [-1.15, 0.50, -2.22], { pose: 'sit', expr: 'shock', L: 'mouth', R: 'hang', look: 0.6 });
      add('boardD', 9, [1.15, 0.50, -2.22], { pose: 'sit', expr: 'nervous', L: 'hang', R: 'up', look: -0.6 });
      break;
    }
    case 'p2_boardrm': {
      add('chair', 2, [0.0, 0.62, -2.28], { pose: 'sit', expr: 'shock', L: 'mouth', R: 'hang' });
      add('boardB', 3, [-2.52, 0.50, -1.62], { pose: 'sit', expr: 'nervous', L: 'up', R: 'hang', look: 0.6 });
      add('boardC', 8, [1.15, 0.50, -2.22], { pose: 'sit', expr: 'shock', L: 'hang', R: 'up', look: -0.6 });
      add('boardD', 9, [-1.15, 0.50, -2.22], { pose: 'sit', expr: 'shock', L: 'mouth', R: 'mouth', look: 0.3 });
      break;
    }
    case 'p3_wait': {
      // Chair picks up the giant red phone! "Wait, the President calls the board?"
      const ans = f >= 1520;
      add('chair', 2, [0.0, 0.62, -2.28], {
        pose: 'sit', expr: ans ? 'shock' : 'nervous', L: 'hip',
        R: ans ? 'mouth' : armBlend('hang', 'mouth', ramp(f, 1508, 1522)),
        propR: ans ? 'redphone' : null, headTilt: ans ? -8 : 0,
      });
      add('boardB', 3, [-1.15, 0.50, -2.22], { pose: 'sit', expr: 'shock', L: 'chin', R: 'point', look: 0.7 });
      add('boardC', 8, [1.15, 0.50, -2.22], { pose: 'sit', expr: 'shock', L: 'mouth', R: 'hang', look: -0.7 });
      break;
    }

    // ---- TRUMP IN OVAL OFFICE ----
    case 'o1_dials': {
      // Seated cleanly in Oval leather chair (z=-1.92, behind Resolute Desk z[-1.62,-0.38])!
      add('potus', 11, [0.0, 0.50, -1.92], {
        pose: 'sit', expr: f < 1595 ? 'smirk' : 'grin', L: 'mouth', propL: 'redphone',
        R: armBlend('hang', 'point', ramp(f, 1580, 1615)), talk: talkFlap(f, 1569, 1615),
      });
      add('guard', 6, [-2.2, 0, -1.2], { expr: 'stern', L: 'cross', R: 'cross', look: 0.5 });
      break;
    }
    case 'o2_spies': {
      // Quoted: "Spies? National security?"
      add('potus', 11, [0.0, 0.50, -1.92], {
        pose: 'sit', expr: f < 1650 ? 'think' : 'sly', L: 'mouth', propL: 'redphone',
        R: f < 1650 ? 'up' : 'wave', talk: talkFlap(f, 1626, 1670), headTilt: 7 * Math.sin(f * 0.2),
      });
      break;
    }
    case 'o3_forget': {
      // Quoted: "Forget it. He's a tremendous chip guy."
      add('potus', 11, [0.0, 0.50, -1.92], {
        pose: 'sit', expr: f < 1710 ? 'smirk' : 'beam', L: 'mouth', propL: 'redphone',
        R: f < 1710 ? 'wave' : 'thumb', talk: talkFlap(f, 1690, 1742),
      });
      add('guard', 6, [2.1, 0, -1.2], { expr: 'smile', L: 'thumb', R: 'hang', look: -0.6 });
      break;
    }
    case 'o4_bring': {
      // Back in boardroom: board gulping nervously in unison!
      add('chair', 2, [0.0, 0.62, -2.28], { pose: 'sit', expr: 'nervous', L: 'hang', R: 'mouth', propR: 'redphone' });
      add('boardB', 3, [-2.52, 0.50, -1.62], { pose: 'sit', expr: 'nervous', L: 'chin', R: 'hang', look: 0.5 });
      add('boardC', 8, [1.15, 0.50, -2.22], { pose: 'sit', expr: 'nervous', L: 'mouth', R: 'hang', look: -0.5 });
      add('boardD', 9, [-1.15, 0.50, -2.22], { pose: 'sit', expr: 'shock', L: 'up', R: 'hang', look: 0.3 });
      break;
    }

    // ---- 11-DAY COUNTDOWN + STROLL BACK ----
    case 'c1_days': {
      // Calendar flipping Day 1 -> Day 5 -> Day 11!
      add('staffA', 4, [0.9, 0, -3.2], { expr: f < 1845 ? 'bored' : 'shock', L: 'chin', R: 'point', look: 0.6 });
      add('guard', 6, [-0.8, 0, -3.5], { expr: f < 1845 ? 'sleepy' : 'shock', L: 'hip', R: 'hang', look: 0.5 });
      break;
    }
    case 'c2_vendout': {
      // Vending machine rolls away, doors glide open!
      add('boardC', 8, [-0.95, 0, -3.5], { expr: 'nervous', L: 'up', R: 'hip', look: 0.6 });
      add('chair', 2, [0.95, 0, -3.4], { expr: 'nervous', L: 'mouth', R: 'hang', look: -0.5 });
      add('staffB', 5, [1.8, 0, -0.8], { expr: 'shock', L: 'point', R: 'hang', look: -0.7 });
      break;
    }
    case 'c3_stroll': {
      // Jensen strolls casually right back through the front doors with coffee!
      const w = walk(f, 1936, 0.9, 0.75);
      const jz = lerp(-4.4, -0.3, ramp(f, 1936, 2006));
      add('jensen', 1, [0.0, 0, jz], {
        expr: 'smugsmile', L: 'wave', R: 'hold', propR: 'coffee', walk: w.phase,
      });
      add('staffA', 4, [-2.1, 0, 0.2], { expr: 'shock', L: 'mouth', R: 'up', look: 0.7 });
      add('staffB', 5, [1.8, 0, 0.5], { expr: 'shock', L: 'up', R: 'mouth', look: -0.7 });
      add('staffC', 7, [-1.3, 0, 1.3], { expr: 'shock', L: 'hold', R: 'hang', propL: 'phone', look: 0.5 });
      break;
    }
    case 'c4_staff': {
      add('jensen', 1, [0.0, 0, 0.0], { expr: 'grin', L: 'wave', R: 'hold', propR: 'coffee', look: Math.sin(f * 0.15) * 0.6 });
      add('staffA', 4, [-1.7, 0, 0.6], { expr: 'shock', L: 'mouth', R: 'up', look: 0.7 });
      add('staffB', 5, [1.6, 0, 0.7], { expr: 'shock', L: 'up', R: 'up', look: -0.7 }, { r: f > 2032 ? lerp(0, 28, ramp(f, 2032, 2056)) : 0 }); // fainting staff!
      add('staffC', 7, [-0.9, 0, 1.2], { expr: 'shock', L: 'hold', R: 'mouth', propL: 'phone', look: 0.5 });
      break;
    }
    case 'c5_mybad': {
      // Quoted: "My bad." — quick wave + casual grin!
      add('jensen', 1, [0.0, 0, 0.2], {
        expr: f < 2085 ? 'grin' : 'wink', L: armBlend('wave', 'hip', ramp(f, 2082, 2105)),
        R: 'hold', propR: 'coffee', talk: talkFlap(f, 2059, 2075), headTilt: -7,
      });
      add('staffA', 4, [-1.5, 0, 0.8], { expr: 'shock', L: 'mouth', R: 'hang', look: 0.7 });
      add('chair', 2, [1.5, 0, 0.6], { expr: 'bored', L: 'cross', R: 'cross', look: -0.7 });
      break;
    }

    // ---- STOCK ROCKETS +30% THROUGH THE CEILING ----
    case 'r1_rocket': {
      add('investor', 10, [-1.7, 0, -0.1], { expr: 'beam', L: 'up', R: 'up', look: 0.4 });
      add('staffA', 4, [0.2, 0, 0.3], { expr: 'laugh', L: 'up', R: 'wave' });
      add('staffB', 5, [1.8, 0, 0.0], { expr: 'beam', L: 'wave', R: 'up', look: -0.4 });
      break;
    }
    case 'r2_ceiling': {
      const hop = Math.abs(Math.sin((f - 2179) * 0.35)) * 0.16;
      add('investor', 10, [-1.8, hop, 0.2], { expr: 'laugh', L: 'up', R: 'up', propR: 'cash' });
      add('staffB', 5, [1.7, hop * 0.8, 0.1], { expr: 'beam', L: 'up', R: 'up', propL: 'cash' });
      add('boardC', 8, [0.0, 0, 0.6], { expr: 'shock', L: 'mouth', R: 'up' });
      break;
    }

    // ---- ANALOGY: KID WITH ONLY FOOTBALL ----
    case 'a1_kid': {
      // Kid Jensen stands cleanly BESIDE/BEHIND the glowing 3D hero football (x[-0.38,0.38], z[-0.60,0.00])!
      add('kidJensen', 12, [-0.68, 0, -0.82], {
        expr: 'smugsmile', L: 'hip', R: 'point', headTilt: 5 * Math.sin(f * 0.08), look: 0.4,
      });
      add('kidA', 13, [-1.75, 0, 0.3], { expr: 'nervous', L: 'hang', R: 'point', look: 0.7 });
      add('kidB', 14, [1.45, 0, 0.4], { expr: 'think', L: 'chin', R: 'hang', look: -0.7 });
      add('kidC', 15, [-0.95, 0, 0.95], { expr: 'bored', L: 'cross', R: 'cross', look: 0.5 });
      break;
    }
    case 'a2_rules': {
      const w = walk(f, 2311, 0.35, 0.6);
      add('kidJensen', 12, [-0.72 + Math.sin((f - 2311) * 0.05) * 0.2, 0, -0.85], {
        expr: f < 2360 ? 'wink' : 'grin', L: 'wave', R: 'point', walk: w.phase, look: 0.4,
      });
      add('kidA', 13, [-1.8, 0, 0.3], { expr: 'angry', L: 'up', R: 'point', look: 0.7 });
      add('kidB', 14, [1.55, 0, 0.4], { expr: 'nervous', L: 'mouth', R: 'hang', look: -0.7 });
      add('kidC', 15, [0.95, 0, 0.95], { expr: 'bored', L: 'hip', R: 'hang', look: -0.5 });
      break;
    }

    // ---- FINALE SPECTACLE: LEATHER JACKET THRONE ----
    case 'f1_economy': {
      // Board members shrunk onto the actual tiny kiddie chairs BEHIND the table (z=-2.28, zero table clipping!)
      add('chair', 2, [-1.15, 0.24, -2.28], { pose: 'sit', expr: 'shock', L: 'mouth', R: 'hang', look: 0.7 }, { s: 0.72 });
      add('boardB', 3, [1.15, 0.24, -2.28], { pose: 'sit', expr: 'nervous', L: 'hang', R: 'up', look: -0.7 }, { s: 0.72 });
      break;
    }
    case 'f2_outranks': {
      // Grand pullback: 3D Leather Jacket Throne + CHAIRMAN OF THE BOARD banner + coin rain + proud Jensen + tiny board seated cleanly on kiddie chairs OUTSIDE the table!
      add('jensen', 1, [0.82, 0, -2.05], {
        expr: 'wink', L: 'point', R: 'hold', propR: 'coffee', look: -0.5,
      });
      add('chair', 2, [-1.15, 0.24, -2.28], { pose: 'sit', expr: 'shock', L: 'up', R: 'up', look: 0.7 }, { s: 0.72 });
      add('boardB', 3, [-1.55, 0.24, 0.54], { pose: 'sit', expr: 'nervous', L: 'mouth', R: 'hang', look: 0.5 }, { s: 0.72 });
      add('boardC', 8, [1.55, 0.24, 0.54], { pose: 'sit', expr: 'shock', L: 'mouth', R: 'up', look: -0.6 }, { s: 0.72 });
      add('boardD', 9, [-2.35, 0.24, -1.62], { pose: 'sit', expr: 'nervous', L: 'chin', R: 'hang', look: 0.6 }, { s: 0.72 });
      break;
    }
  }
  return out;
};
