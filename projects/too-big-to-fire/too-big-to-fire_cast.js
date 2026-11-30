// ---------- "The 11-Day Firing" cast: new outfits / hair / props in the LOCKED Ricks look (thick FC ink, soft shade, painted detail) ----------
// Everything here is appended to toon.js by tools/build_toon.py (cut before the CAST export at the bottom).

// Jensen: black leather jacket, open over a dark tee, silver zips, shine streaks
OUTFIT.leather = (g, b, o) => {
  const c = o.top ?? "#242128";
  g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  P(g, [[b.cx - 28, b.y0 - 20], [b.cx + 28, b.y0 - 20], [b.cx + 22, b.y1 + 20], [b.cx - 22, b.y1 + 20]]); fillLine(g, o.shirt ?? "#3b3a42", 3);
  line(g, qc([b.cx - 22, b.y0 - 4], [b.cx, b.y0 + 14], [b.cx + 22, b.y0 - 4]), 3.5, "#5a5962");
  for (const s of [-1, 1]) {
    P(g, [[b.cx + s * 22, b.y0 - 16], [b.cx + s * 74, b.y0 - 8], [b.cx + s * 60, b.y0 + 34], [b.cx + s * 30, b.y0 + 70]]); fillLine(g, mulc(c, 1.45), 3);
    line(g, [[b.cx + s * 26, b.y0 + 66], [b.cx + s * 23, b.y1 + 20]], 5, "#c3c6ce");
    g.setLineDash([3, 4]); line(g, [[b.cx + s * 26, b.y0 + 66], [b.cx + s * 23, b.y1 + 20]], 2, "#5d6068"); g.setLineDash([]);
    line(g, [[b.cx + s * 36, b.y0 + 158], [b.cx + s * 62, b.y0 + 126]], 4, "#c3c6ce");
    line(g, qc([b.cx + s * 46, b.y0 + 64], [b.cx + s * 58, b.y0 + 104], [b.cx + s * 50, b.y0 + 146]), 6, "rgba(255,255,255,0.20)");
  }
  g.fillStyle = mulc(c, 0.78); g.fillRect(b.x0 - 20, b.y1 - 28, b.w + 40, 34); line(g, [[b.x0 - 20, b.y1 - 28], [b.x1 + 20, b.y1 - 28]], 3);
};
// President: navy suit, comically long red tie, flag pin
OUTFIT.potus = (g, b, o) => {
  OUTFIT.suit(g, b, { ...o, top: o.top ?? "#1f2b52" });
  const t = o.tie ?? "#d8262e";
  P(g, [[b.cx - 10, b.y0 + 10], [b.cx + 10, b.y0 + 10], [b.cx + 17, b.y1 - 6], [b.cx, b.y1 + 14], [b.cx - 17, b.y1 - 6]]); fillLine(g, t, 3);
  P(g, [[b.cx - 11, b.y0 - 6], [b.cx + 11, b.y0 - 6], [b.cx + 9, b.y0 + 12], [b.cx - 9, b.y0 + 12]]); fillLine(g, mulc(t, 0.82), 2.5);
  P(g, [[b.cx - 52, b.y0 + 36], [b.cx - 36, b.y0 + 36], [b.cx - 36, b.y0 + 47], [b.cx - 52, b.y0 + 47]]); fillLine(g, "#f4f1ea", 2);
  g.fillStyle = "#d8262e"; for (const k of [39, 44]) g.fillRect(b.cx - 51, b.y0 + k, 15, 2); g.fillStyle = "#2a3f8f"; g.fillRect(b.cx - 51, b.y0 + 37, 6, 5);
};
// Nvidia staff: green polo with a lanyard badge
OUTFIT.polo = (g, b, o) => {
  const c = o.top ?? "#76b900"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  for (const s of [-1, 1]) { P(g, [[b.cx, b.y0 + 2], [b.cx + s * 40, b.y0 - 10], [b.cx + s * 30, b.y0 + 22]]); fillLine(g, mulc(c, 1.15), 3); }
  line(g, [[b.cx, b.y0 + 4], [b.cx, b.y0 + 54]], 3); for (const k of [22, 42]) ell(g, b.cx + 6, b.y0 + k, 3.5, 3.5, "#f4f1ea", 1.5);
  for (const s of [-1, 1]) line(g, [[b.cx + s * 34, b.y0 - 6], [b.cx + s * 8, b.y0 + 100]], 4, o.lanyard ?? "#1d1d22");
  P(g, [[b.cx - 18, b.y0 + 98], [b.cx + 18, b.y0 + 98], [b.cx + 18, b.y0 + 140], [b.cx - 18, b.y0 + 140]]); fillLine(g, "#f6f3ee", 3);
  g.fillStyle = "#76b900"; g.fillRect(b.cx - 15, b.y0 + 101, 30, 9); ell(g, b.cx, b.y0 + 123, 8, 8, "#c9c4bd", 2);
  g.fillStyle = o.pants ?? "#3b3f52"; g.fillRect(b.x0 - 20, b.y1 - 46, b.w + 40, 80); line(g, [[b.x0 - 20, b.y1 - 46], [b.x1 + 20, b.y1 - 46]], 3);
};
// Security guard: charcoal shirt, gold badge, SECURITY band
OUTFIT.guard = (g, b, o) => {
  const c = o.top ?? "#2c313d"; g.fillStyle = c; g.fillRect(b.x0 - 20, b.y0 - 20, b.w + 40, b.h + 40);
  for (const s of [-1, 1]) { P(g, [[b.cx, b.y0 + 2], [b.cx + s * 38, b.y0 - 10], [b.cx + s * 28, b.y0 + 22]]); fillLine(g, mulc(c, 1.3), 3); }
  P(g, [[b.cx + 26, b.y0 + 40], [b.cx + 48, b.y0 + 40], [b.cx + 48, b.y0 + 60], [b.cx + 37, b.y0 + 70], [b.cx + 26, b.y0 + 60]]); fillLine(g, "#e5c158", 2.5);
  g.fillStyle = "#f2c230"; g.fillRect(b.x0 - 20, b.y0 + 84, b.w + 40, 22); line(g, [[b.x0 - 20, b.y0 + 84], [b.x1 + 20, b.y0 + 84]], 2.5); line(g, [[b.x0 - 20, b.y0 + 106], [b.x1 + 20, b.y0 + 106]], 2.5);
  g.fillStyle = FC; g.font = "bold 17px sans-serif"; g.textAlign = "center"; g.fillText("SECURITY", b.cx, b.y0 + 101); g.textAlign = "start";
  g.fillStyle = "#1f2129"; g.fillRect(b.x0 - 20, b.y1 - 46, b.w + 40, 80); line(g, [[b.x0 - 20, b.y1 - 46], [b.x1 + 20, b.y1 - 46]], 3);
};
// Investor: yacht-club blazer with crest
OUTFIT.yacht = (g, b, o) => {
  OUTFIT.suit(g, b, { ...o, top: o.top ?? "#f4f1ea", shirt: "#7ec3e8", tie: o.tie ?? "#2a4f9c" });
  P(g, [[b.cx - 54, b.y0 + 40], [b.cx - 30, b.y0 + 40], [b.cx - 30, b.y0 + 64], [b.cx - 42, b.y0 + 72], [b.cx - 54, b.y0 + 64]]); fillLine(g, "#2a4f9c", 2.5);
  line(g, [[b.cx - 42, b.y0 + 46], [b.cx - 42, b.y0 + 64]], 2.5, "#e5c158");
};

// Jensen's salt-and-pepper swept-back hair
HATS.swept = (g, cx, cy, o) => {
  const c = o.hair ?? "#8f8d94";
  // swept-back pompadour: high quiff at the front-left, combed back to the right
  const pts = [...qc([cx - 101, cy - 16], [cx - 126, cy - 120], [cx - 46, cy - 156]), ...qc([cx - 46, cy - 156], [cx + 70, cy - 170], [cx + 108, cy - 70]),
    ...qc([cx + 108, cy - 70], [cx + 108, cy - 38], [cx + 100, cy - 20]), ...qc([cx + 100, cy - 20], [cx + 86, cy - 70], [cx + 40, cy - 80]),
    ...qc([cx + 40, cy - 80], [cx - 30, cy - 84], [cx - 72, cy - 62]), ...qc([cx - 72, cy - 62], [cx - 94, cy - 40], [cx - 101, cy - 16])];
  softShade(g, pts, cx, cy - 96, 118, c, mulc(c, 0.58)); P(g, pts); fillLine(g, null);
  for (const [x0, x1, y0] of [[-84, 20, -70], [-60, 56, -90], [-30, 86, -112], [-10, 98, -136]]) line(g, qc([cx + x0, cy + y0], [cx + (x0 + x1) / 2, cy + y0 - 34], [cx + x1, cy + y0 + 6]), 3.5, mulc(c, 0.5));
  line(g, qc([cx - 70, cy - 120], [cx - 10, cy - 158], [cx + 64, cy - 134]), 5, "#e2e0e6");
  line(g, qc([cx - 40, cy - 98], [cx + 20, cy - 122], [cx + 84, cy - 100]), 3.5, "#d2d0d6");
};
// The President's golden swoop
HATS.swoop = (g, cx, cy, o) => {
  const c = o.hair ?? "#f2c35a";
  const pts = [...qc([cx - 104, cy - 4], [cx - 128, cy - 122], [cx - 20, cy - 142]), ...qc([cx - 20, cy - 142], [cx + 100, cy - 154], [cx + 132, cy - 86]),
    ...qc([cx + 132, cy - 86], [cx + 122, cy - 58], [cx + 94, cy - 70]), ...qc([cx + 94, cy - 70], [cx + 40, cy - 94], [cx - 30, cy - 80]),
    ...qc([cx - 30, cy - 80], [cx - 82, cy - 66], [cx - 94, cy - 30]), ...qc([cx - 94, cy - 30], [cx - 100, cy - 14], [cx - 104, cy - 4])];
  softShade(g, pts, cx, cy - 96, 118, c, mulc(c, [0.86, 0.74, 0.52])); P(g, pts); fillLine(g, null);
  for (let i = 0; i < 4; i++) line(g, qc([cx - 96 + i * 8, cy - 40 - i * 22], [cx - 10 + i * 10, cy - 128 + i * 6], [cx + 112 - i * 10, cy - 86 + i * 2]), 3, mulc(c, 0.72));
  line(g, qc([cx - 50, cy - 124], [cx + 20, cy - 142], [cx + 92, cy - 118]), 5, mulc(c, 1.15));
};
// Yacht captain cap
HATS.captain = (g, cx, cy, o) => {
  g.save(); g.translate(cx, cy - 16); g.rotate(-5 * D2R);
  const top = [[-86, -58], ...qc([-86, -58], [-108, -130], [0, -134]), ...qc([0, -134], [108, -130], [86, -58])];
  softShade(g, top, 0, -100, 100, "#f6f4ee", "#cfcac0"); inkRing(g, top, 9, 0.3, Math.PI * 0.5, FC);
  P(g, [[-86, -70], [86, -70], [86, -54], [-86, -54]]); fillLine(g, "#1f2b52", 3.5);
  ell(g, 0, -92, 14, 12, "#e5c158", 3); line(g, [[0, -100], [0, -84]], 3, FC);
  const vis = [...qc([-74, -56], [0, -62], [80, -56]), ...qc([80, -56], [10, -30], [-74, -56])]; softShade(g, vis, 0, -50, 70, "#1a1f33", "#0c0f1a"); inkRing(g, vis, 8, 0.3, Math.PI * 0.5, FC);
  g.restore();
};

// props
PROPS.redphone = (g, x, y) => { // handset
  const h = [...qc([x - 30, y - 8], [x, y - 34], [x + 30, y - 8]), [x + 34, y + 6], [x + 20, y + 10], ...qc([x + 16, y], [x, y - 12], [x - 16, y]), [x - 20, y + 10], [x - 34, y + 6]];
  P(g, h); fillLine(g, "#e3262f", 4, FC); ell(g, x - 26, y + 6, 11, 7, "#b81c24", 3); ell(g, x + 26, y + 6, 11, 7, "#b81c24", 3);
  line(g, qc([x - 4, y - 20], [x + 6, y - 26], [x + 16, y - 20]), 3, "#ff8a8f");
};
PROPS.paper = (g, x, y) => { // tabloid
  P(g, [[x - 44, y - 50], [x + 44, y - 54], [x + 46, y + 44], [x - 42, y + 48]]); fillLine(g, "#f4efe2", 4, FC);
  g.fillStyle = "#d8262e"; g.fillRect(x - 38, y - 44, 78, 20); g.fillStyle = "#fff"; g.font = "bold 15px sans-serif"; g.textAlign = "center"; g.fillText("SCANDAL!", x + 1, y - 29);
  g.textAlign = "start"; P(g, [[x - 36, y - 16], [x - 4, y - 16], [x - 4, y + 14], [x - 36, y + 14]]); fillLine(g, "#9aa3ad", 2, FC);
  for (let i = 0; i < 5; i++) line(g, [[x + 2, y - 14 + i * 7], [x + 36, y - 14 + i * 7]], 2, "#8a8a9a");
  for (let i = 0; i < 3; i++) line(g, [[x - 36, y + 24 + i * 7], [x + 36, y + 24 + i * 7]], 2, "#8a8a9a");
};
PROPS.forsale = (g, x, y) => {
  line(g, [[x, y + 60], [x, y - 70]], 9); line(g, [[x, y + 60], [x, y - 70]], 5, "#a8743f");
  const sx = x + 46;
  P(g, [[sx - 56, y - 124], [sx + 56, y - 124], [sx + 56, y - 66], [sx - 56, y - 66]]); fillLine(g, "#f6f3ee", 4, FC);
  g.fillStyle = "#d8262e"; g.font = "bold 22px sans-serif"; g.textAlign = "center"; g.fillText("FOR SALE", sx, y - 87); g.textAlign = "start";
  line(g, [[x, y - 70], [x, y - 66]], 9);
};
PROPS.key = (g, x, y) => {
  ell(g, x, y - 34, 20, 20, "#e5b93a", 4); ell(g, x, y - 34, 8, 8, "#c99a2a", 3);
  line(g, [[x, y - 14], [x, y + 50]], 12); line(g, [[x, y - 14], [x, y + 50]], 7, "#e5b93a");
  for (const k of [36, 48]) { line(g, [[x, y + k], [x + 16, y + k]], 10); line(g, [[x, y + k], [x + 16, y + k]], 5, "#e5b93a"); }
};
PROPS.football = (g, x, y) => {
  g.save(); g.translate(x, y); g.rotate(-0.35);
  ell(g, 0, 0, 44, 26, "#8c4a24", 4.5);
  line(g, [[-26, -18], [-26, 18]], 5, "#f6f3ee"); line(g, [[26, -18], [26, 18]], 5, "#f6f3ee");
  line(g, [[-14, -4], [14, -4]], 4, "#f6f3ee");
  for (const lx of [-10, -3, 4, 11]) line(g, [[lx, -10], [lx, 3]], 3.5, "#f6f3ee");
  g.restore();
};

// the cast (used by story.js through toon.js)
export const CHAR = {
  jensen:    { outfit: "leather", hairStyle: "swept", hair: "#8f8d94" },
  potus:     { outfit: "potus", hairStyle: "swoop" },
  chair:     { outfit: "suit", top: "#7b2d3f", shirt: "#f6f3ee", hairStyle: "bun", hair: "#b8b2ab", glasses: "round" },
  boardB:    { outfit: "suit", top: "#4a4f5c", tie: "#2f6fc0", hairStyle: "bald", hair: "#cfcac2", glasses: "round", moustache: "#8e8a84" },
  boardC:    { outfit: "suit", top: "#2b2f3d", tie: "#e0a526", hair: "#4a3426" },
  boardD:    { outfit: "suit", top: "#2f6f73", shirt: "#f2d0d8", hairStyle: "curly", hair: "#1e1714" },
  staffA:    { outfit: "polo", hair: "#5a3b2a", pants: "#3b3f52" },
  staffB:    { outfit: "polo", top: "#5e9a10", hairStyle: "pigtails", hair: "#2b211c", pants: "#2c4a7a", lanyard: "#d8262e" },
  staffC:    { outfit: "hoodie", top: "#3a3f4a", print: "#76b900", hairStyle: "spiky", hair: "#3a2a22" },
  guard:     { outfit: "guard", hat: "cap", hatCol: "#22252e" },
  investor:  { outfit: "yacht", hat: "captain", moustache: "#cfcac2" },
  kidJensen: { kid: true, outfit: "leather", hairStyle: "swept", hair: "#5c5a62" },
  kidA:      { kid: true, outfit: "tee", top: "#e05246", hat: "cap", hatCol: "#2c6ec4" },
  kidB:      { kid: true, outfit: "hoodie", top: "#f0b429", hairStyle: "pigtails", hair: "#4a2c1d" },
  kidC:      { kid: true, outfit: "tee", top: "#3fa37a", hairStyle: "curly", hair: "#221a16" },
};

export const CAST = Object.keys(CHAR);
