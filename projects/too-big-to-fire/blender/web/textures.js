// Canvas textures the 3D world uses (signs, screens, labels...). Each entry returns a canvas; Blender loads them from data/tex/<name>.png.
// Each set builder owns one tex_*.js file; they are merged here (a broken file is skipped and logged, not fatal). Font 'Lilita' is preloaded.
export const C = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };
const mods = await Promise.allSettled(['./tex_a.js', './tex_b.js', './tex_c.js', './tex_story.js'].map((p) => import(p)));
mods.forEach((m, i) => { if (m.status === 'rejected') console.error('texture module failed', i, String(m.reason)); });
export const TEXTURES = {
  coin: () => C(256, 256, (g, w, h) => { g.fillStyle = '#e0ac3a'; g.beginPath(); g.arc(w / 2, h / 2, w / 2, 0, 7); g.fill();
    g.fillStyle = '#a8731c'; g.font = 'bold 150px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('$', w / 2, h / 2 + 8); }),
  bill: () => C(256, 120, (g, w, h) => { g.fillStyle = '#9fcf7a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#4f7a35'; g.lineWidth = 8; g.strokeRect(6, 6, w - 12, h - 12);
    g.fillStyle = '#4f7a35'; g.beginPath(); g.ellipse(w / 2, h / 2, 30, 38, 0, 0, 7); g.fill(); g.font = 'bold 40px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('100', 50, 34); g.fillText('100', w - 50, h - 30); }),
  ...Object.assign({}, ...mods.filter((m) => m.status === 'fulfilled').map((m) => m.value.TEX || {})),
};
