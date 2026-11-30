// Builder B textures (board + trading + oval). Each entry: name: () => canvas.  Use T(w, h, (g, w, h) => {...}).
export const T = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };

const rng = (seed) => { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); };

function drawCartoonPortrait(g, w, h, opts) {
  const { bg1, bg2, suit, tie, skin, hair, beard, glasses, prop } = opts;
  const gr = g.createRadialGradient(w * 0.5, h * 0.38, 30, w * 0.5, h * 0.5, w * 0.72);
  gr.addColorStop(0, bg1); gr.addColorStop(1, bg2);
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
  // canvas brush grain
  const r = rng(w + h + suit.charCodeAt(1));
  g.fillStyle = 'rgba(255,245,220,0.05)';
  for (let i = 0; i < 140; i++) g.fillRect(r() * w, r() * h, 18 + r() * 40, 3);
  // shoulders & suit
  g.fillStyle = suit; g.strokeStyle = '#1c1410'; g.lineWidth = 7;
  g.beginPath(); g.ellipse(w * 0.5, h * 0.96, w * 0.42, h * 0.34, 0, Math.PI, Math.PI * 2); g.fill(); g.stroke();
  // white shirt V + tie
  g.fillStyle = '#f8f5ee';
  g.beginPath(); g.moveTo(w * 0.38, h * 0.65); g.lineTo(w * 0.5, h * 0.88); g.lineTo(w * 0.62, h * 0.65); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = tie;
  g.beginPath(); g.moveTo(w * 0.47, h * 0.68); g.lineTo(w * 0.53, h * 0.68); g.lineTo(w * 0.55, h * 0.92); g.lineTo(w * 0.5, h * 0.98); g.lineTo(w * 0.45, h * 0.92); g.closePath(); g.fill(); g.stroke();
  // neck & head
  g.fillStyle = skin;
  g.fillRect(w * 0.43, h * 0.54, w * 0.14, h * 0.14);
  g.beginPath(); g.ellipse(w * 0.5, h * 0.42, w * 0.21, h * 0.2, 0, 0, Math.PI * 2); g.fill(); g.stroke();
  // hair
  g.fillStyle = hair;
  g.beginPath(); g.ellipse(w * 0.5, h * 0.27, w * 0.23, h * 0.11, 0, Math.PI, Math.PI * 2); g.fill(); g.stroke();
  if (opts.wig) {
    g.beginPath(); g.ellipse(w * 0.29, h * 0.4, w * 0.08, h * 0.14, 0.15, 0, Math.PI * 2); g.fill(); g.stroke();
    g.beginPath(); g.ellipse(w * 0.71, h * 0.4, w * 0.08, h * 0.14, -0.15, 0, Math.PI * 2); g.fill(); g.stroke();
  }
  // eyes & brows
  g.fillStyle = '#1c1410';
  g.beginPath(); g.arc(w * 0.42, h * 0.41, 10, 0, 7); g.arc(w * 0.58, h * 0.41, 10, 0, 7); g.fill();
  g.lineWidth = 6; g.beginPath(); g.moveTo(w * 0.35, h * 0.35); g.lineTo(w * 0.47, h * 0.36); g.moveTo(w * 0.53, h * 0.36); g.lineTo(w * 0.65, h * 0.35); g.stroke();
  if (glasses) {
    g.strokeStyle = '#e5bc4b'; g.lineWidth = 5;
    g.beginPath(); g.arc(w * 0.58, h * 0.41, 28, 0, 7); g.stroke();
    g.beginPath(); g.moveTo(w * 0.64, h * 0.45); g.quadraticCurveTo(w * 0.7, h * 0.6, w * 0.63, h * 0.72); g.stroke();
  }
  // beard or smirk
  if (beard) {
    g.fillStyle = hair; g.strokeStyle = '#1c1410'; g.lineWidth = 6;
    g.beginPath(); g.arc(w * 0.5, h * 0.49, w * 0.17, 0.1, Math.PI - 0.1); g.closePath(); g.fill(); g.stroke();
  }
  g.strokeStyle = '#1c1410'; g.lineWidth = 6;
  g.beginPath(); g.moveTo(w * 0.43, h * 0.51); g.quadraticCurveTo(w * 0.5, h * 0.54, w * 0.57, h * 0.49); g.stroke();
  if (prop === 'gpu') {
    g.fillStyle = '#5bd82c'; g.strokeStyle = '#1c1410'; g.lineWidth = 5;
    g.fillRect(w * 0.62, h * 0.68, w * 0.26, h * 0.14); g.strokeRect(w * 0.62, h * 0.68, w * 0.26, h * 0.14);
    g.fillStyle = '#24292e'; g.beginPath(); g.arc(w * 0.7, h * 0.75, 16, 0, 7); g.arc(w * 0.81, h * 0.75, 16, 0, 7); g.fill();
  }
  // warm vignette
  const vg = g.createRadialGradient(w / 2, h / 2, w * 0.25, w / 2, h / 2, w * 0.72);
  vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(30,16,8,0.42)');
  g.fillStyle = vg; g.fillRect(0, 0, w, h);
}

export const TEX = {
  // ======================= SET 3: BOARDROOM =======================
  board_floor: () => T(512, 512, (g, w, h) => {
    g.fillStyle = '#a86b38'; g.fillRect(0, 0, w, h);
    const cols = ['#b8763e', '#9c5f2e', '#c68449', '#8e5427', '#ad6f38'];
    const r = rng(301);
    const pw = 64, ph = 32;
    for (let y = 0; y < h; y += ph) {
      for (let x = 0; x < w; x += pw) {
        const idx = ((x / pw) + (y / ph)) % cols.length;
        const off = ((y / ph) % 2) * (pw / 2);
        const px = (x + off) % w;
        g.fillStyle = cols[Math.floor(r() * cols.length)];
        g.fillRect(px, y, pw - 2, ph - 2);
        // subtle grain
        g.fillStyle = 'rgba(55,28,10,0.14)';
        for (let k = 0; k < 4; k++) g.fillRect(px + 2, y + 4 + k * 7, pw - 6, 2);
        g.strokeStyle = '#5a3216'; g.lineWidth = 2;
        g.strokeRect(px + 0.5, y + 0.5, pw - 1, ph - 1);
      }
    }
  }),

  board_rug: () => T(1024, 768, (g, w, h) => {
    g.fillStyle = '#7c1d24'; g.fillRect(0, 0, w, h);
    // subtle woven weave
    g.fillStyle = 'rgba(255,210,160,0.05)';
    for (let y = 0; y < h; y += 6) g.fillRect(0, y, w, 2);
    for (let x = 0; x < w; x += 6) g.fillRect(x, 0, 2, h);
    // outer gold & navy borders
    g.strokeStyle = '#e5b84b'; g.lineWidth = 22; g.strokeRect(24, 24, w - 48, h - 48);
    g.strokeStyle = '#24324a'; g.lineWidth = 34; g.strokeRect(60, 60, w - 120, h - 120);
    g.strokeStyle = '#f2ce6b'; g.lineWidth = 8; g.strokeRect(86, 86, w - 172, h - 172);
    // decorative gold diamonds along border
    g.fillStyle = '#f2ce6b';
    for (let x = 80; x <= w - 80; x += 48) {
      for (const y of [60, h - 60]) {
        g.beginPath(); g.moveTo(x, y - 10); g.lineTo(x + 12, y); g.lineTo(x, y + 10); g.lineTo(x - 12, y); g.closePath(); g.fill();
      }
    }
    for (let y = 90; y <= h - 90; y += 48) {
      for (const x of [60, w - 60]) {
        g.beginPath(); g.moveTo(x, y - 10); g.lineTo(x + 12, y); g.lineTo(x, y + 10); g.lineTo(x - 12, y); g.closePath(); g.fill();
      }
    }
    // inner crimson field with subtle medallion
    g.fillStyle = '#92242c'; g.fillRect(102, 102, w - 204, h - 204);
    g.strokeStyle = '#e5b84b'; g.lineWidth = 6;
    g.beginPath(); g.ellipse(w / 2, h / 2, w * 0.25, h * 0.24, 0, 0, Math.PI * 2); g.stroke();
    g.fillStyle = '#5e141b';
    g.beginPath(); g.ellipse(w / 2, h / 2, w * 0.22, h * 0.21, 0, 0, Math.PI * 2); g.fill();
    g.strokeStyle = '#f2ce6b'; g.lineWidth = 4;
    g.beginPath(); g.ellipse(w / 2, h / 2, w * 0.16, h * 0.15, 0, 0, Math.PI * 2); g.stroke();
  }),

  board_wall_wood: () => T(512, 512, (g, w, h) => {
    g.fillStyle = '#6c3e22'; g.fillRect(0, 0, w, h);
    const r = rng(302);
    for (let i = 0; i < 60; i++) {
      g.fillStyle = i % 2 ? 'rgba(40,18,8,0.14)' : 'rgba(170,110,60,0.08)';
      g.fillRect(r() * w, 0, 4 + r() * 14, h);
    }
    // 2x2 recessed wainscot panels
    for (let cx = 0; cx < 2; cx++) {
      for (let cy = 0; cy < 2; cy++) {
        const px = cx * 256 + 22, py = cy * 256 + 22, pw = 212, ph = 212;
        g.fillStyle = '#593018'; g.fillRect(px, py, pw, ph);
        g.strokeStyle = '#8b5530'; g.lineWidth = 8; g.strokeRect(px + 6, py + 6, pw - 12, ph - 12);
        g.strokeStyle = '#3b1e0d'; g.lineWidth = 4; g.strokeRect(px, py, pw, ph);
      }
    }
  }),

  board_plaque: () => T(1024, 256, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, w, h);
    gr.addColorStop(0, '#c8962e'); gr.addColorStop(0.35, '#f6d876'); gr.addColorStop(0.65, '#cfa036'); gr.addColorStop(1, '#9c6e1b');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#4a2f08'; g.lineWidth = 14; g.strokeRect(10, 10, w - 20, h - 20);
    g.strokeStyle = '#fff0b2'; g.lineWidth = 4; g.strokeRect(24, 24, w - 48, h - 48);
    // brass corner screws
    for (const sx of [46, w - 46]) for (const sy of [46, h - 46]) {
      g.fillStyle = '#6c4910'; g.beginPath(); g.arc(sx, sy, 12, 0, 7); g.fill();
      g.strokeStyle = '#ffe99a'; g.lineWidth = 3; g.beginPath(); g.moveTo(sx - 7, sy - 5); g.lineTo(sx + 7, sy + 5); g.stroke();
    }
    g.fillStyle = '#2d1a07'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '86px Lilita'; g.fillText('BOARD OF DIRECTORS', w / 2, h * 0.47);
    g.fillStyle = '#5c380e'; g.font = 'bold 26px sans-serif'; g.fillText('EXECUTIVE SUITE  ·  CONFIDENTIAL', w / 2, h * 0.78);
  }),

  board_portrait_1: () => T(384, 512, (g, w, h) => drawCartoonPortrait(g, w, h, {
    bg1: '#496780', bg2: '#1f2d3a', suit: '#262b36', tie: '#d43535', skin: '#f5c79e', hair: '#d8d2c8', beard: true, glasses: true
  })),
  board_portrait_2: () => T(384, 512, (g, w, h) => drawCartoonPortrait(g, w, h, {
    bg1: '#2f6a54', bg2: '#143126', suit: '#1b1d22', tie: '#65d630', skin: '#f2c196', hair: '#2a221e', beard: false, glasses: false, prop: 'gpu'
  })),
  board_portrait_3: () => T(384, 512, (g, w, h) => drawCartoonPortrait(g, w, h, {
    bg1: '#7d3a32', bg2: '#381512', suit: '#2e3b55', tie: '#f0be42', skin: '#e8b384', hair: '#6b472c', beard: false, glasses: true
  })),

  board_chart: () => T(512, 384, (g, w, h) => {
    g.fillStyle = '#f8f3e6'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#3c2a1d'; g.lineWidth = 10; g.strokeRect(8, 8, w - 16, h - 16);
    g.fillStyle = '#1e3556'; g.font = '44px Lilita'; g.textAlign = 'center'; g.fillText('Q4 SYNERGY & AI', w / 2, 58);
    // grid
    g.strokeStyle = '#d8d0c0'; g.lineWidth = 2;
    for (let y = 100; y < 320; y += 44) { g.beginPath(); g.moveTo(50, y); g.lineTo(460, y); g.stroke(); }
    // bars
    const bars = [90, 130, 115, 175, 225];
    const bcols = ['#3b82c4', '#4aa3df', '#e5a832', '#2fb864', '#56d938'];
    bars.forEach((bh, i) => {
      g.fillStyle = bcols[i]; g.strokeStyle = '#1c1410'; g.lineWidth = 4;
      g.fillRect(72 + i * 76, 326 - bh, 50, bh); g.strokeRect(72 + i * 76, 326 - bh, 50, bh);
    });
    // trend arrow
    g.strokeStyle = '#d9322c'; g.lineWidth = 7;
    g.beginPath(); g.moveTo(75, 250); g.lineTo(175, 200); g.lineTo(255, 212); g.lineTo(340, 145); g.lineTo(420, 88); g.stroke();
  }),

  board_finale_sign: () => T(1024, 384, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#9c1922'); gr.addColorStop(0.5, '#c4242f'); gr.addColorStop(1, '#781119');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    // sunburst rays
    g.save(); g.translate(w / 2, h / 2);
    g.fillStyle = 'rgba(255,220,100,0.14)';
    for (let i = 0; i < 16; i++) {
      g.rotate(Math.PI / 8); g.beginPath(); g.moveTo(0, 0); g.lineTo(-40, -600); g.lineTo(40, -600); g.closePath(); g.fill();
    }
    g.restore();
    // gold border
    g.strokeStyle = '#f5ca4c'; g.lineWidth = 22; g.strokeRect(14, 14, w - 28, h - 28);
    g.strokeStyle = '#fff2b0'; g.lineWidth = 5; g.strokeRect(32, 32, w - 64, h - 64);
    // stars
    g.fillStyle = '#ffe169'; g.font = '46px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('★   ★   ★   ★   ★', w / 2, 74);
    g.font = '106px Lilita';
    g.lineWidth = 14; g.strokeStyle = '#2d1208'; g.strokeText('CHAIRMAN OF', w / 2, 178);
    g.fillStyle = '#ffe578'; g.fillText('CHAIRMAN OF', w / 2, 178);
    g.font = '112px Lilita';
    g.strokeText('THE BOARD', w / 2, 294);
    g.fillStyle = '#ffffff'; g.fillText('THE BOARD', w / 2, 294);
  }),

  board_nameplate: () => T(768, 224, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, w, h);
    gr.addColorStop(0, '#d8a634'); gr.addColorStop(0.45, '#ffea94'); gr.addColorStop(1, '#a9771d');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#3a2208'; g.lineWidth = 14; g.strokeRect(8, 8, w - 16, h - 16);
    g.fillStyle = '#241406'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '86px Lilita'; g.fillText('CEO: ONE JACKET', w / 2, h * 0.52);
  }),

  board_sky: () => T(1024, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#52a7f0'); gr.addColorStop(0.55, '#9ed5ff'); gr.addColorStop(1, '#fff0cc');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    // distant hazy skyline silhouette
    g.fillStyle = 'rgba(130,175,215,0.55)';
    const hs = [140, 210, 165, 255, 190, 150, 230, 180, 260, 170, 210, 145];
    hs.forEach((bh, i) => g.fillRect(i * (w / hs.length), h - bh, w / hs.length + 4, bh));
  }),

  // ======================= SET 4: TRADING FLOOR =======================
  trading_floor: () => T(512, 512, (g, w, h) => {
    const ts = 128;
    const r = rng(401);
    for (let y = 0; y < h; y += ts) {
      for (let x = 0; x < w; x += ts) {
        const alt = ((x / ts) + (y / ts)) % 2;
        g.fillStyle = alt ? '#d7dee6' : '#c2ccd8';
        g.fillRect(x, y, ts, ts);
        // terrazzo speckles
        for (let k = 0; k < 28; k++) {
          g.fillStyle = k % 3 ? 'rgba(90,108,128,0.22)' : 'rgba(255,255,255,0.35)';
          g.fillRect(x + r() * ts, y + r() * ts, 4 + r() * 5, 4 + r() * 5);
        }
        g.strokeStyle = '#8b99a8'; g.lineWidth = 3; g.strokeRect(x + 1, y + 1, ts - 2, ts - 2);
      }
    }
  }),

  trading_grid: () => T(1024, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#0a1628'); gr.addColorStop(1, '#11243e');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    // subtle volume bars at bottom
    const r = rng(402);
    for (let x = 110; x < w - 24; x += 22) {
      const bh = 18 + r() * 75;
      g.fillStyle = r() > 0.45 ? 'rgba(42,215,120,0.22)' : 'rgba(255,75,75,0.22)';
      g.fillRect(x, h - 54 - bh, 14, bh);
    }
    // grid lines
    g.strokeStyle = 'rgba(70,190,235,0.26)'; g.lineWidth = 2;
    for (let y = 52; y <= h - 52; y += 68) { g.beginPath(); g.moveTo(106, y); g.lineTo(w - 22, y); g.stroke(); }
    for (let x = 110; x <= w - 22; x += 90) { g.beginPath(); g.moveTo(x, 30); g.lineTo(x, h - 52); g.stroke(); }
    // highlighted $4T dashed guide
    g.strokeStyle = 'rgba(255,212,72,0.55)'; g.lineWidth = 4; g.setLineDash([14, 10]);
    g.beginPath(); g.moveTo(106, h * 0.56); g.lineTo(w - 22, h * 0.56); g.stroke(); g.setLineDash([]);
    // axis labels
    g.fillStyle = '#7adfff'; g.font = 'bold 26px sans-serif'; g.textAlign = 'right'; g.textBaseline = 'middle';
    const labels = ['$5.5T', '$5.0T', '$4.5T', '$4.0T', '$3.5T', '$3.0T'];
    labels.forEach((lb, i) => {
      g.fillStyle = lb === '$4.0T' ? '#ffd954' : '#7adfff';
      g.fillText(lb, 96, 52 + i * 76);
    });
    g.fillStyle = '#8ec8e8'; g.font = 'bold 22px sans-serif'; g.textAlign = 'center';
    ['DAY 1', 'DAY 3', 'DAY 5', 'DAY 7', 'DAY 9', 'DAY 11'].forEach((d, i) => g.fillText(d, 165 + i * 155, h - 24));
  }),

  trading_header: () => T(1024, 160, (g, w, h) => {
    g.fillStyle = '#0c1a2e'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#5ee632'; g.fillRect(0, 0, 26, h); g.fillRect(w - 26, 0, 26, h);
    g.strokeStyle = '#37b4e8'; g.lineWidth = 6; g.strokeRect(4, 4, w - 8, h - 8);
    g.fillStyle = '#6dff3d'; g.font = '94px Lilita'; g.textAlign = 'left'; g.textBaseline = 'middle';
    g.fillText('NVDA', 56, h * 0.54);
    g.fillStyle = '#ffffff'; g.fillText('MARKET CAP', 318, h * 0.54);
    // live dot
    g.fillStyle = '#ff3838'; g.beginPath(); g.arc(w - 135, h * 0.5, 16, 0, 7); g.fill();
    g.fillStyle = '#ffd54a'; g.font = 'bold 34px sans-serif'; g.fillText('LIVE', w - 106, h * 0.52);
  }),

  trading_4t: () => T(1024, 160, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#ffe066'); gr.addColorStop(0.5, '#f2b724'); gr.addColorStop(1, '#b87d10');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    // diagonal caution stripes on ends
    g.fillStyle = '#2d1e0a';
    for (let x = -40; x < 180; x += 36) {
      g.beginPath(); g.moveTo(x, h); g.lineTo(x + 20, h); g.lineTo(x + 56, 0); g.lineTo(x + 36, 0); g.closePath(); g.fill();
      const rx = w - 180 + x;
      g.beginPath(); g.moveTo(rx, h); g.lineTo(rx + 20, h); g.lineTo(rx + 56, 0); g.lineTo(rx + 36, 0); g.closePath(); g.fill();
    }
    g.strokeStyle = '#2d1e0a'; g.lineWidth = 10; g.strokeRect(6, 6, w - 12, h - 12);
    g.fillStyle = '#1d1206'; g.font = '106px Lilita'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('$4 TRILLION', w / 2, h * 0.55);
  }),

  trading_plus30: () => T(768, 384, (g, w, h) => {
    g.clearRect(0, 0, w, h);
    // spiky neon green comic starburst
    g.save(); g.translate(w / 2, h / 2);
    g.beginPath();
    const pts = 20;
    for (let i = 0; i < pts * 2; i++) {
      const a = (i / (pts * 2)) * Math.PI * 2;
      const rx = i % 2 === 0 ? w * 0.48 : w * 0.37;
      const ry = i % 2 === 0 ? h * 0.46 : h * 0.33;
      const px = Math.cos(a) * rx, py = Math.sin(a) * ry;
      i === 0 ? g.moveTo(px, py) : g.lineTo(px, py);
    }
    g.closePath();
    const gr = g.createRadialGradient(0, 0, 20, 0, 0, w * 0.48);
    gr.addColorStop(0, '#c8ff4a'); gr.addColorStop(0.55, '#2ae85a'); gr.addColorStop(1, '#0e9e3c');
    g.fillStyle = gr; g.fill();
    g.lineWidth = 16; g.strokeStyle = '#122918'; g.stroke();
    g.restore();
    g.font = '190px Lilita'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.lineWidth = 20; g.strokeStyle = '#0e2814'; g.strokeText('+30%', w / 2, h * 0.54);
    g.fillStyle = '#fffc96'; g.fillText('+30%', w / 2, h * 0.54);
  }),

  trading_ticker: () => T(2048, 128, (g, w, h) => {
    g.fillStyle = '#090e18'; g.fillRect(0, 0, w, h);
    // LED dot matrix subtle grid
    g.fillStyle = 'rgba(255,255,255,0.06)';
    for (let y = 8; y < h; y += 12) for (let x = 8; x < w; x += 16) g.fillRect(x, y, 4, 4);
    g.font = '64px Lilita'; g.textBaseline = 'middle';
    const items = [
      ['NVDA ▲ +30.4%', '#3cff72'], ['  ·  ', '#557799'],
      ['AI CHIPS SOLD OUT', '#ffd84a'], ['  ·  ', '#557799'],
      ['$4T SUPPORT TEST', '#ff4d4d'], ['  ·  ', '#557799'],
      ['WALL ST FRENZY ▲', '#4ee4ff'], ['  ·  ', '#557799'],
      ['BUY! BUY! BUY!', '#3cff72'], ['  ·  ', '#557799'],
    ];
    let x = 24;
    for (let rep = 0; rep < 2; rep++) {
      for (const [txt, col] of items) {
        g.fillStyle = col; g.fillText(txt, x, h * 0.54);
        x += g.measureText(txt).width + 6;
      }
    }
    g.fillStyle = '#ffd84a'; g.fillRect(0, 0, w, 6); g.fillRect(0, h - 6, w, 6);
  }),

  trading_screen_1: () => T(512, 320, (g, w, h) => {
    g.fillStyle = '#0c1728'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#182b47'; g.fillRect(0, 0, w, 44);
    g.fillStyle = '#48ff78'; g.font = '28px Lilita'; g.fillText('NVDA  LIVE CHART', 16, 31);
    g.strokeStyle = 'rgba(80,200,255,0.22)'; g.lineWidth = 2;
    for (let y = 76; y < h; y += 46) { g.beginPath(); g.moveTo(16, y); g.lineTo(w - 16, y); g.stroke(); }
    const ys = [230, 210, 240, 190, 165, 200, 145, 118, 92, 74];
    ys.forEach((cy, i) => {
      const up = i === 0 || cy < ys[i - 1];
      g.fillStyle = up ? '#2eff68' : '#ff4242';
      g.fillRect(36 + i * 44, cy - 18, 22, 42);
      g.fillRect(45 + i * 44, cy - 34, 4, 72);
    });
  }),

  trading_screen_2: () => T(512, 320, (g, w, h) => {
    g.fillStyle = '#111622'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#c82424'; g.fillRect(0, 0, w, 54);
    g.fillStyle = '#fff59c'; g.font = '34px Lilita'; g.textAlign = 'center'; g.fillText('ALERT: VOLATILITY!', w / 2, 38);
    g.textAlign = 'left';
    for (let i = 0; i < 7; i++) {
      const y = 78 + i * 32;
      g.fillStyle = i % 2 ? '#ff4e4e' : '#3dff78';
      g.fillRect(24, y, 120 + (i * 53 % 180), 20);
      g.fillStyle = '#dce8f6'; g.font = 'bold 20px monospace';
      g.fillText((i % 2 ? 'SELL ' : 'BUY  ') + (410 + i * 17) + 'K', 345, y + 17);
    }
  }),

  trading_screen_3: () => T(512, 320, (g, w, h) => {
    g.fillStyle = '#0e2030'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#38d8ff'; g.font = '30px Lilita'; g.fillText('PORTFOLIO MONITOR', 18, 36);
    // pie chart
    const cols = ['#3cff72', '#ffd84a', '#ff5252', '#49a8ff'];
    let a = 0;
    [0.42, 0.25, 0.18, 0.15].forEach((p, i) => {
      g.fillStyle = cols[i]; g.beginPath(); g.moveTo(130, 185); g.arc(130, 185, 88, a, a + p * 6.283); g.closePath(); g.fill();
      a += p * 6.283;
    });
    // right bars
    g.fillStyle = '#ffffff'; g.font = '24px Lilita';
    ['AI GPU  94%', 'CLOUD   82%', 'HYPE   999%'].forEach((t, i) => {
      g.fillStyle = '#d4eeff'; g.fillText(t, 260, 118 + i * 68);
      g.fillStyle = cols[i]; g.fillRect(260, 130 + i * 68, 210 - i * 25, 22);
    });
  }),

  trading_paper: () => T(256, 192, (g, w, h) => {
    g.fillStyle = '#fff9df'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#303846'; g.lineWidth = 6; g.strokeRect(4, 4, w - 8, h - 8);
    g.fillStyle = '#d42c2c'; g.font = '32px Lilita'; g.fillText('ORDER SLIP', 18, 42);
    g.fillStyle = '#3a4b66';
    for (let y = 68; y < 170; y += 26) g.fillRect(18, y, 210 - (y % 40), 9);
  }),

  trading_ceil_tile: () => T(256, 256, (g, w, h) => {
    g.fillStyle = '#e7edf2'; g.fillRect(0, 0, w, h);
    const r = rng(408);
    g.fillStyle = 'rgba(110,126,142,0.28)';
    for (let i = 0; i < 160; i++) g.fillRect(14 + r() * (w - 28), 14 + r() * (h - 28), 4, 4);
    g.strokeStyle = '#9aa8b6'; g.lineWidth = 10; g.strokeRect(5, 5, w - 10, h - 10);
  }),

  // ======================= SET 5: OVAL OFFICE =======================
  oval_floor: () => T(512, 512, (g, w, h) => {
    g.fillStyle = '#c88e4b'; g.fillRect(0, 0, w, h);
    const r = rng(501);
    const cols = ['#d29a54', '#bc8240', '#c98f4a', '#b37939'];
    for (let y = 0; y < h; y += 42) {
      g.fillStyle = cols[Math.floor(r() * cols.length)];
      g.fillRect(0, y, w, 40);
      g.fillStyle = 'rgba(85,48,16,0.12)';
      for (let k = 0; k < 4; k++) g.fillRect(0, y + 6 + k * 9, w, 2);
      g.fillStyle = '#7e5022'; g.fillRect(0, y + 40, w, 2);
      const sx = Math.floor(r() * w); g.fillRect(sx, y, 2, 42);
    }
  }),

  oval_rug: () => T(1024, 1024, (g, w, h) => {
    g.clearRect(0, 0, w, h);
    const cx = w / 2, cy = h / 2;
    // outer gold rim + royal blue oval field
    g.fillStyle = '#e8ba46'; g.beginPath(); g.arc(cx, cy, 495, 0, 7); g.fill();
    g.fillStyle = '#1f4999'; g.beginPath(); g.arc(cx, cy, 466, 0, 7); g.fill();
    // woven wool texture
    g.strokeStyle = 'rgba(255,255,255,0.06)'; g.lineWidth = 3;
    for (let r = 80; r < 460; r += 22) { g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke(); }
    // gold wreath ring
    g.strokeStyle = '#f2c957'; g.lineWidth = 18; g.beginPath(); g.arc(cx, cy, 418, 0, 7); g.stroke();
    g.strokeStyle = '#f8e7b2'; g.lineWidth = 6; g.beginPath(); g.arc(cx, cy, 386, 0, 7); g.stroke();
    // ring of golden stars
    g.fillStyle = '#ffe278'; g.font = '34px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    for (let i = 0; i < 24; i++) {
      const a = (i / 24) * Math.PI * 2;
      g.fillText('★', cx + Math.cos(a) * 338, cy + Math.sin(a) * 338);
    }
    // inner cream-gold medallion + stylized cartoon golden eagle
    g.fillStyle = '#2957b2'; g.beginPath(); g.arc(cx, cy, 275, 0, 7); g.fill();
    g.strokeStyle = '#f5cb54'; g.lineWidth = 10; g.stroke();
    // eagle wings
    g.fillStyle = '#f4c443'; g.strokeStyle = '#754c0b'; g.lineWidth = 6;
    g.beginPath();
    g.moveTo(cx, cy - 35);
    g.quadraticCurveTo(cx - 140, cy - 135, cx - 210, cy - 10);
    g.quadraticCurveTo(cx - 145, cy + 55, cx - 55, cy + 35);
    g.lineTo(cx, cy + 125);
    g.lineTo(cx + 55, cy + 35);
    g.quadraticCurveTo(cx + 145, cy + 55, cx + 210, cy - 10);
    g.quadraticCurveTo(cx + 140, cy - 135, cx, cy - 35);
    g.closePath(); g.fill(); g.stroke();
    // eagle head + red-white-blue shield
    g.fillStyle = '#fff6dc'; g.beginPath(); g.arc(cx, cy - 82, 42, 0, 7); g.fill(); g.stroke();
    g.fillStyle = '#f2a522'; g.beginPath(); g.moveTo(cx + 34, cy - 88); g.lineTo(cx + 70, cy - 76); g.lineTo(cx + 34, cy - 64); g.closePath(); g.fill(); g.stroke();
    // chest shield
    g.fillStyle = '#ffffff'; g.beginPath(); g.rect(cx - 46, cy - 28, 92, 92); g.fill();
    g.fillStyle = '#d42b2b'; for (let sx = -36; sx <= 36; sx += 24) g.fillRect(cx + sx - 5, cy + 6, 12, 58);
    g.fillStyle = '#1b3e82'; g.fillRect(cx - 46, cy - 28, 92, 36);
    g.strokeStyle = '#754c0b'; g.lineWidth = 5; g.strokeRect(cx - 46, cy - 28, 92, 92);
  }),

  oval_seal: () => T(512, 512, (g, w, h) => {
    const cx = w / 2, cy = h / 2;
    g.clearRect(0, 0, w, h);
    g.fillStyle = '#d9a42e'; g.beginPath(); g.arc(cx, cy, 246, 0, 7); g.fill();
    g.fillStyle = '#183675'; g.beginPath(); g.arc(cx, cy, 214, 0, 7); g.fill();
    g.strokeStyle = '#ffdf75'; g.lineWidth = 10; g.beginPath(); g.arc(cx, cy, 176, 0, 7); g.stroke();
    // ring of stars
    g.fillStyle = '#ffe585'; g.font = '24px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; g.fillText('★', cx + Math.cos(a) * 195, cy + Math.sin(a) * 195); }
    // golden eagle silhouette
    g.fillStyle = '#f8cb4c'; g.strokeStyle = '#4f3006'; g.lineWidth = 6;
    g.beginPath(); g.moveTo(cx, cy - 20); g.lineTo(cx - 125, cy - 60); g.lineTo(cx - 95, cy + 25); g.lineTo(cx - 35, cy + 20);
    g.lineTo(cx, cy + 95); g.lineTo(cx + 35, cy + 20); g.lineTo(cx + 95, cy + 25); g.lineTo(cx + 125, cy - 60); g.closePath(); g.fill(); g.stroke();
    g.fillStyle = '#fff5d8'; g.beginPath(); g.arc(cx, cy - 58, 28, 0, 7); g.fill(); g.stroke();
    g.fillStyle = '#d42c2c'; g.fillRect(cx - 28, cy - 10, 56, 54);
    g.fillStyle = '#1b3e82'; g.fillRect(cx - 28, cy - 10, 56, 20);
    g.strokeStyle = '#4f3006'; g.strokeRect(cx - 28, cy - 10, 56, 54);
  }),

  oval_secret: () => T(512, 384, (g, w, h) => {
    g.fillStyle = '#e9ca85'; g.fillRect(0, 0, w, h);
    // folder tab shade
    g.fillStyle = '#d5b064'; g.fillRect(0, 0, w, 34);
    g.strokeStyle = '#6f5020'; g.lineWidth = 8; g.strokeRect(6, 6, w - 12, h - 12);
    // redacted lines
    g.fillStyle = '#221e1a';
    for (let y = 76; y < 320; y += 38) g.fillRect(42, y, 360 - (y * 19 % 140), 16);
    // bold angled red TOP SECRET rubber stamp
    g.save(); g.translate(w / 2, h / 2); g.rotate(-0.22);
    g.fillStyle = 'rgba(235,38,38,0.12)'; g.fillRect(-205, -62, 410, 124);
    g.strokeStyle = '#d41c1c'; g.lineWidth = 12; g.strokeRect(-205, -62, 410, 124);
    g.fillStyle = '#d41c1c'; g.font = '78px Lilita'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('TOP SECRET', 0, 4);
    g.restore();
  }),

  oval_portrait_1: () => T(384, 512, (g, w, h) => drawCartoonPortrait(g, w, h, {
    bg1: '#526f5a', bg2: '#213328', suit: '#223254', tie: '#f5f0e2', skin: '#f6cca5', hair: '#f0ece4', beard: false, glasses: false, wig: true
  })),
  oval_portrait_2: () => T(384, 512, (g, w, h) => drawCartoonPortrait(g, w, h, {
    bg1: '#7d5a3b', bg2: '#332012', suit: '#1e1d20', tie: '#8a2328', skin: '#f0be96', hair: '#2e2420', beard: true, glasses: false
  })),

  oval_clock_face: () => T(512, 512, (g, w, h) => {
    const cx = w / 2, cy = h / 2;
    g.fillStyle = '#f8f0d8'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#c89932'; g.lineWidth = 22; g.beginPath(); g.arc(cx, cy, 224, 0, 7); g.stroke();
    g.strokeStyle = '#2e2214'; g.lineWidth = 6; g.beginPath(); g.arc(cx, cy, 200, 0, 7); g.stroke();
    const nums = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
    g.fillStyle = '#24180e'; g.font = 'bold 38px serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    nums.forEach((n, i) => {
      const a = (i / 12) * Math.PI * 2 - Math.PI / 2;
      g.fillText(n, cx + Math.cos(a) * 162, cy + Math.sin(a) * 162);
    });
    // clock hands (10:10)
    g.strokeStyle = '#1b140d'; g.lineWidth = 14; g.lineCap = 'round';
    g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx - 72, cy - 60); g.stroke();
    g.lineWidth = 9;
    g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + 106, cy - 72); g.stroke();
    g.fillStyle = '#c89932'; g.beginPath(); g.arc(cx, cy, 18, 0, 7); g.fill();
  }),

  oval_flag_us: () => T(512, 320, (g, w, h) => {
    for (let i = 0; i < 13; i++) {
      g.fillStyle = i % 2 === 0 ? '#d8282f' : '#f8f6f0';
      g.fillRect(0, i * (h / 13), w, h / 13 + 1);
    }
    g.fillStyle = '#1c3b82'; g.fillRect(0, 0, w * 0.42, h * (7 / 13));
    g.fillStyle = '#ffffff'; g.font = '20px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) {
      g.fillText('★', 18 + c * 35, 18 + r * 33);
    }
    // soft cloth shading folds
    const gr = g.createLinearGradient(0, 0, w, 0);
    gr.addColorStop(0, 'rgba(0,0,0,0.12)'); gr.addColorStop(0.28, 'rgba(255,255,255,0.16)');
    gr.addColorStop(0.55, 'rgba(0,0,0,0.14)'); gr.addColorStop(0.82, 'rgba(255,255,255,0.12)'); gr.addColorStop(1, 'rgba(0,0,0,0.16)');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
  }),

  oval_flag_pres: () => T(512, 320, (g, w, h) => {
    g.fillStyle = '#193572'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#f2c84b'; g.lineWidth = 14; g.strokeRect(8, 8, w - 16, h - 16);
    const cx = w / 2, cy = h / 2;
    g.fillStyle = '#ffe272'; g.font = '20px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
    for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; g.fillText('★', cx + Math.cos(a) * 110, cy + Math.sin(a) * 110); }
    g.fillStyle = '#f4c542';
    g.beginPath(); g.moveTo(cx, cy - 22); g.lineTo(cx - 75, cy - 35); g.lineTo(cx - 48, cy + 22); g.lineTo(cx, cy + 62);
    g.lineTo(cx + 48, cy + 22); g.lineTo(cx + 75, cy - 35); g.closePath(); g.fill();
    g.fillStyle = '#fff5dc'; g.beginPath(); g.arc(cx, cy - 44, 18, 0, 7); g.fill();
    g.fillStyle = '#d42c2c'; g.fillRect(cx - 18, cy - 8, 36, 36);
  }),

  oval_wall_panel: () => T(512, 512, (g, w, h) => {
    g.fillStyle = '#f4ebd4'; g.fillRect(0, 0, w, h);
    const r = rng(509);
    g.fillStyle = 'rgba(180,155,110,0.08)';
    for (let i = 0; i < 90; i++) g.fillRect(r() * w, r() * h, 24 + r() * 45, 3);
    // upper subtle cream wallpaper stripe + lower colonial wainscot panel
    g.fillStyle = '#efe2c3';
    for (let x = 0; x < w; x += 64) g.fillRect(x, 0, 24, h * 0.72);
    // chair rail
    g.fillStyle = '#fffaf0'; g.fillRect(0, h * 0.7, w, 16);
    g.fillStyle = '#c8b48c'; g.fillRect(0, h * 0.7 + 16, w, 6);
    // lower recessed wainscot boxes
    g.fillStyle = '#f8f2e2'; g.fillRect(0, h * 0.73, w, h * 0.27);
    for (let i = 0; i < 2; i++) {
      g.strokeStyle = '#d2c09a'; g.lineWidth = 8; g.strokeRect(24 + i * 256, h * 0.77, 208, h * 0.18);
      g.strokeStyle = '#ffffff'; g.lineWidth = 3; g.strokeRect(30 + i * 256, h * 0.77 + 6, 196, h * 0.18 - 12);
    }
  }),
};
