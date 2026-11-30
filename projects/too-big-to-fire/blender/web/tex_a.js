// Builder A textures (hq + lobby). Each entry: name: () => canvas. Use T(w, h, (g, w, h) => {...}).
export const T = (w, h, draw) => {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  draw(c.getContext('2d'), w, h);
  return c;
};

function rrect(g, x, y, w, h, r) {
  g.beginPath();
  g.moveTo(x + r, y);
  g.arcTo(x + w, y, x + w, y + h, r);
  g.arcTo(x + w, y + h, x, y + h, r);
  g.arcTo(x, y + h, x, y, r);
  g.arcTo(x, y, x + w, y, r);
  g.closePath();
}

function drawNvidiaEye(g, cx, cy, r, fg = '#76b900', bg = '#151b1f') {
  g.save();
  g.translate(cx, cy);
  rrect(g, -r, -r, r * 2, r * 2, r * 0.18);
  g.fillStyle = fg;
  g.fill();
  g.lineWidth = r * 0.08;
  g.strokeStyle = '#d4ff66';
  g.stroke();
  // Stylized geometric eye-spiral emblem
  g.strokeStyle = bg;
  g.lineWidth = r * 0.16;
  g.lineCap = 'round';
  g.beginPath();
  g.arc(0, 0, r * 0.62, Math.PI * 0.9, Math.PI * 2.15);
  g.stroke();
  g.beginPath();
  g.arc(r * 0.05, r * 0.05, r * 0.36, -Math.PI * 0.25, Math.PI * 1.15);
  g.stroke();
  g.fillStyle = bg;
  g.beginPath();
  g.arc(0, 0, r * 0.14, 0, Math.PI * 2);
  g.fill();
  g.restore();
}

function seeded(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

export const TEX = {
  // ======================= SET 1: HQ =======================
  hq_sign: () => T(1024, 256, (g, w, h) => {
    // Sleek dark architectural signboard with glowing green NVIDIA HQ lettering
    const grad = g.createLinearGradient(0, 0, 0, h);
    grad.addColorStop(0, '#182228');
    grad.addColorStop(0.5, '#10161a');
    grad.addColorStop(1, '#1d2830');
    g.fillStyle = grad;
    g.fillRect(0, 0, w, h);

    // Subtle brushed-metal horizontal lines
    g.strokeStyle = 'rgba(255,255,255,0.04)';
    g.lineWidth = 2;
    for (let y = 8; y < h; y += 8) {
      g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke();
    }

    // Glowing Nvidia green outer bezel & top/bottom accent strips
    g.strokeStyle = '#76b900';
    g.lineWidth = 14;
    rrect(g, 10, 10, w - 20, h - 20, 18);
    g.stroke();
    g.strokeStyle = '#c8ff4d';
    g.lineWidth = 3;
    rrect(g, 20, 20, w - 40, h - 40, 12);
    g.stroke();

    // Emblem
    drawNvidiaEye(g, 124, h / 2, 74, '#76b900', '#12181c');

    // Bold glowing title
    g.font = '132px Lilita';
    g.textAlign = 'left';
    g.textBaseline = 'middle';
    g.shadowColor = '#76b900';
    g.shadowBlur = 22;
    g.fillStyle = '#92e600';
    g.fillText('NVIDIA', 225, h / 2 + 6);
    g.shadowBlur = 0;
    g.lineWidth = 5;
    g.strokeStyle = '#0c1208';
    g.strokeText('NVIDIA', 225, h / 2 + 6);
    g.fillStyle = '#a8ff1a';
    g.fillText('NVIDIA', 225, h / 2 + 6);

    // HQ pill badge
    rrect(g, 725, 58, 240, 140, 22);
    g.fillStyle = '#76b900';
    g.fill();
    g.lineWidth = 6;
    g.strokeStyle = '#e2ff99';
    g.stroke();
    g.fillStyle = '#111810';
    g.font = '112px Lilita';
    g.textAlign = 'center';
    g.fillText('HQ', 845, h / 2 + 6);

    // Corner mounting bolts
    for (const bx of [38, w - 38]) {
      for (const by of [38, h - 38]) {
        g.fillStyle = '#8d9ba6';
        g.beginPath(); g.arc(bx, by, 7, 0, Math.PI * 2); g.fill();
      }
    }
  }),

  hq_pavers: () => T(512, 512, (g, w, h) => {
    const rnd = seeded(101);
    g.fillStyle = '#cfc7b8';
    g.fillRect(0, 0, w, h);
    const cols = 4, rows = 4;
    const tw = w / cols, th = h / rows;
    const tones = ['#e4dccb', '#ddd4c2', '#e9e2d4', '#d6cdbb', '#e0d8c8'];
    for (let r = 0; r < rows; r++) {
      const off = (r % 2) * (tw * 0.5);
      for (let c = -1; c <= cols; c++) {
        const x = c * tw + off, y = r * th;
        g.fillStyle = tones[Math.floor(rnd() * tones.length)];
        g.fillRect(x + 3, y + 3, tw - 6, th - 6);
        // Subtle bevel highlight & shadow
        g.fillStyle = 'rgba(255,255,255,0.22)';
        g.fillRect(x + 3, y + 3, tw - 6, 5);
        g.fillStyle = 'rgba(70,60,48,0.12)';
        g.fillRect(x + 3, y + th - 8, tw - 6, 5);
      }
    }
    // Mortar lines & fine stone speckles
    g.strokeStyle = '#9c9282';
    g.lineWidth = 4;
    for (let r = 0; r <= rows; r++) {
      g.beginPath(); g.moveTo(0, r * th); g.lineTo(w, r * th); g.stroke();
    }
    for (let i = 0; i < 600; i++) {
      g.fillStyle = rnd() > 0.5 ? 'rgba(95,86,72,0.16)' : 'rgba(255,252,245,0.22)';
      g.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 3, 2 + rnd() * 3);
    }
    // Subtle decorative green-slate inlay diamond in center
    g.save();
    g.translate(w / 2, h / 2);
    g.rotate(Math.PI / 4);
    g.fillStyle = '#738b7c';
    g.fillRect(-16, -16, 32, 32);
    g.strokeStyle = '#4e6357';
    g.lineWidth = 3;
    g.strokeRect(-16, -16, 32, 32);
    g.restore();
  }),

  hq_road: () => T(512, 512, (g, w, h) => {
    const rnd = seeded(202);
    g.fillStyle = '#464b54';
    g.fillRect(0, 0, w, h);
    for (let i = 0; i < 1600; i++) {
      const v = 55 + Math.floor(rnd() * 38);
      g.fillStyle = `rgb(${v},${v + 3},${v + 8})`;
      g.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 3, 2 + rnd() * 3);
    }
    // Subtle tire wear bands
    g.fillStyle = 'rgba(30,34,40,0.22)';
    g.fillRect(0, 110, w, 65);
    g.fillRect(0, 330, w, 65);
    // Crisp dashed yellow center divider
    g.fillStyle = '#f2c138';
    g.fillRect(30, h / 2 - 12, 180, 24);
    g.fillRect(290, h / 2 - 12, 180, 24);
    // White edge lines
    g.fillStyle = '#e8ecf0';
    g.fillRect(0, 26, w, 12);
    g.fillRect(0, h - 38, w, 12);
  }),

  hq_awning: () => T(512, 256, (g, w, h) => {
    const stripes = 10;
    const sw = w / stripes;
    for (let i = 0; i < stripes; i++) {
      g.fillStyle = i % 2 === 0 ? '#d93829' : '#fff6e5';
      g.fillRect(i * sw, 0, sw + 1, h);
      // Subtle fabric seam shadow
      g.fillStyle = 'rgba(40,18,12,0.14)';
      g.fillRect(i * sw, 0, 4, h);
    }
    // Top-to-bottom sun gradient
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, 'rgba(255,255,255,0.18)');
    gr.addColorStop(0.75, 'rgba(0,0,0,0.0)');
    gr.addColorStop(1, 'rgba(35,10,8,0.28)');
    g.fillStyle = gr;
    g.fillRect(0, 0, w, h);
    // Bottom stitched trim band
    g.fillStyle = '#9e1f14';
    g.fillRect(0, h - 18, w, 18);
    g.strokeStyle = '#ffdf85';
    g.setLineDash([10, 8]);
    g.lineWidth = 3;
    g.beginPath(); g.moveTo(0, h - 26); g.lineTo(w, h - 26); g.stroke();
  }),

  hq_news_sign: () => T(1024, 256, (g, w, h) => {
    g.fillStyle = '#1b3554';
    g.fillRect(0, 0, w, h);
    // Warm cream inner signboard with double red/gold border
    rrect(g, 16, 16, w - 32, h - 32, 18);
    g.fillStyle = '#fdf4de';
    g.fill();
    g.lineWidth = 10;
    g.strokeStyle = '#d93829';
    g.stroke();
    rrect(g, 30, 30, w - 60, h - 60, 12);
    g.lineWidth = 4;
    g.strokeStyle = '#e8a825';
    g.stroke();

    // Little red star accents
    g.fillStyle = '#d93829';
    g.font = '60px Lilita';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillText('★', 84, 108);
    g.fillText('★', w - 84, 108);

    // Main title
    g.font = '126px Lilita';
    g.fillStyle = '#c8291d';
    g.strokeStyle = '#241712';
    g.lineWidth = 7;
    g.strokeText('DAILY TECH', w / 2, 110);
    g.fillText('DAILY TECH', w / 2, 110);

    // Sub-banner
    rrect(g, 160, 174, w - 320, 44, 10);
    g.fillStyle = '#1b3554';
    g.fill();
    g.fillStyle = '#ffdf78';
    g.font = 'bold 26px sans-serif';
    g.fillText('SILICON VALLEY NEWS  •  MAGAZINES  •  COFFEE', w / 2, 197);
  }),

  hq_tabloid: () => T(512, 640, (g, w, h) => {
    // Aged newsprint paper
    g.fillStyle = '#f5ecd8';
    g.fillRect(0, 0, w, h);
    g.strokeStyle = '#2a221c';
    g.lineWidth = 10;
    g.strokeRect(10, 10, w - 20, h - 20);

    // Top newspaper masthead
    g.fillStyle = '#1b2736';
    g.fillRect(22, 22, w - 44, 54);
    g.fillStyle = '#f5ecd8';
    g.font = 'bold 30px sans-serif';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillText('THE SILICON VALLEY DAILY', w / 2, 50);

    // Huge red SCANDAL! banner
    g.fillStyle = '#d92626';
    g.fillRect(22, 86, w - 44, 112);
    g.font = '94px Lilita';
    g.fillStyle = '#fff9eb';
    g.strokeStyle = '#1a0a0a';
    g.lineWidth = 7;
    g.strokeText('SCANDAL!', w / 2, 146);
    g.fillText('SCANDAL!', w / 2, 146);

    // Sub-headline
    g.fillStyle = '#1a1714';
    g.font = 'bold 30px sans-serif';
    g.fillText('TECH EXEC FIRED IN SHOCK PROBE!', w / 2, 224);

    // Cartoon silhouette photo box on left
    g.fillStyle = '#d3dfea';
    g.fillRect(28, 250, 224, 230);
    g.strokeStyle = '#1e1b18';
    g.lineWidth = 6;
    g.strokeRect(28, 250, 224, 230);
    // Mysterious spy silhouette (fedora + trenchcoat + big red ?)
    g.fillStyle = '#202630';
    g.beginPath(); g.arc(140, 336, 36, 0, Math.PI * 2); g.fill();
    g.fillRect(92, 304, 96, 14);
    g.fillRect(106, 276, 68, 30);
    g.beginPath();
    g.moveTo(86, 476); g.lineTo(108, 372); g.lineTo(172, 372); g.lineTo(194, 476);
    g.closePath(); g.fill();
    g.font = '82px Lilita';
    g.fillStyle = '#e62e2e';
    g.fillText('?', 216, 314);

    // Fake printed article columns on right & bottom
    g.fillStyle = '#3d3730';
    for (let y = 260; y < 478; y += 22) {
      const lw = (y % 44 === 0) ? 175 : 206;
      g.fillRect(272, y, lw, 10);
    }
    for (let y = 502; y < 606; y += 22) {
      g.fillRect(28, y, 210, 10);
      g.fillRect(262, y, 214, 10);
    }
    // Subtle fold crease down middle
    g.strokeStyle = 'rgba(60,48,32,0.22)';
    g.lineWidth = 4;
    g.beginPath(); g.moveTo(0, h / 2); g.lineTo(w, h / 2); g.stroke();
  }),

  hq_spy_stamp: () => T(1024, 512, (g, w, h) => {
    const rnd = seeded(303);
    // Warm aged manila/kraft background framed with distressed crimson stamp border
    g.fillStyle = '#fcf0d5';
    g.fillRect(0, 0, w, h);

    // Diagonal warning stripes faintly along edges
    g.fillStyle = '#d61f26';
    g.fillRect(0, 0, w, 26);
    g.fillRect(0, h - 26, w, 26);

    // Thick double rubber-stamp border
    rrect(g, 34, 42, w - 68, h - 84, 28);
    g.lineWidth = 20;
    g.strokeStyle = '#c8191e';
    g.stroke();
    rrect(g, 58, 66, w - 116, h - 132, 18);
    g.lineWidth = 7;
    g.strokeStyle = '#c8191e';
    g.stroke();

    // Top small stamp header
    g.fillStyle = '#c8191e';
    g.font = 'bold 34px sans-serif';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillText('★  CONFIDENTIAL  •  BREAKING ALERT  ★', w / 2, 112);

    // Huge SUSPECTED SPY?
    g.font = '144px Lilita';
    g.fillStyle = '#d1171f';
    g.strokeStyle = '#4f070a';
    g.lineWidth = 8;
    g.strokeText('SUSPECTED', w / 2, 232);
    g.fillText('SUSPECTED', w / 2, 232);
    g.font = '156px Lilita';
    g.strokeText('SPY?', w / 2, 372);
    g.fillText('SPY?', w / 2, 372);

    // Ink distress speckles so it reads like a real stamped plaque
    for (let i = 0; i < 420; i++) {
      g.fillStyle = rnd() > 0.35 ? 'rgba(252,240,213,0.45)' : 'rgba(180,18,24,0.25)';
      g.beginPath();
      g.arc(rnd() * w, rnd() * h, 1.5 + rnd() * 5, 0, Math.PI * 2);
      g.fill();
    }
  }),

  hq_magazines: () => T(512, 256, (g, w, h) => {
    const mags = [
      { bg: '#218c9c', ac: '#ffd447', title: 'CHIP', sub: '2026' },
      { bg: '#e6b822', ac: '#1c2430', title: 'TECH', sub: 'PRO' },
      { bg: '#d93b58', ac: '#ffffff', title: 'SPY?', sub: 'NEWS' },
      { bg: '#68a800', ac: '#152010', title: 'GPU!', sub: 'MAX' },
    ];
    const mw = w / 4;
    mags.forEach((m, i) => {
      const x = i * mw;
      g.fillStyle = m.bg;
      g.fillRect(x + 6, 8, mw - 12, h - 16);
      g.strokeStyle = '#1c1816';
      g.lineWidth = 6;
      g.strokeRect(x + 6, 8, mw - 12, h - 16);
      g.fillStyle = m.ac;
      g.font = '44px Lilita';
      g.textAlign = 'center';
      g.fillText(m.title, x + mw / 2, 62);
      // Graphic box
      g.fillStyle = 'rgba(255,255,255,0.85)';
      g.fillRect(x + 18, 86, mw - 36, 98);
      g.fillStyle = m.bg;
      g.beginPath();
      g.arc(x + mw / 2, 135, 28, 0, Math.PI * 2);
      g.fill();
      g.fillStyle = '#ffffff';
      g.font = 'bold 24px sans-serif';
      g.fillText(m.sub, x + mw / 2, 222);
    });
  }),

  hq_plaza_banner: () => T(256, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#5ea100');
    gr.addColorStop(1, '#265c00');
    g.fillStyle = gr;
    g.fillRect(0, 0, w, h);
    g.strokeStyle = '#d2ff6e';
    g.lineWidth = 10;
    g.strokeRect(10, 10, w - 20, h - 20);
    // Decorative circuit traces
    g.strokeStyle = 'rgba(210,255,110,0.35)';
    g.lineWidth = 4;
    for (let y = 60; y < h - 60; y += 64) {
      g.beginPath(); g.moveTo(24, y); g.lineTo(90, y); g.lineTo(120, y + 24); g.lineTo(w - 24, y + 24); g.stroke();
    }
    drawNvidiaEye(g, w / 2, 130, 62, '#a3f000', '#16240c');
    g.fillStyle = '#ffffff';
    g.font = '56px Lilita';
    g.textAlign = 'center';
    g.fillText('NVIDIA', w / 2, 280);
    g.fillStyle = '#d8ff7a';
    g.font = 'bold 30px sans-serif';
    g.fillText('SILICON', w / 2, 345);
    g.fillText('CAMPUS', w / 2, 385);
  }),

  hq_glass_facade: () => T(512, 512, (g, w, h) => {
    // Bright daytime reflective sky-blue curtain-wall glass with subtle warm interior hints
    const gr = g.createLinearGradient(0, 0, w, h);
    gr.addColorStop(0, '#a8defa');
    gr.addColorStop(0.35, '#6cb8e6');
    gr.addColorStop(0.65, '#89cdf2');
    gr.addColorStop(1, '#4b93c9');
    g.fillStyle = gr;
    g.fillRect(0, 0, w, h);
    // Diagonal bright sky reflection streaks
    g.fillStyle = 'rgba(255,255,255,0.28)';
    g.beginPath(); g.moveTo(40, 0); g.lineTo(150, 0); g.lineTo(0, 260); g.lineTo(0, 140); g.closePath(); g.fill();
    g.beginPath(); g.moveTo(260, 0); g.lineTo(350, 0); g.lineTo(120, h); g.lineTo(40, h); g.closePath(); g.fill();
    // Subtle warm interior ceiling-strip glow bands
    g.fillStyle = 'rgba(255,244,205,0.22)';
    g.fillRect(0, 120, w, 26);
    g.fillRect(0, 340, w, 26);
  }),

  // ======================= SET 2: LOBBY =======================
  lobby_floor: () => T(512, 512, (g, w, h) => {
    const rnd = seeded(404);
    g.fillStyle = '#e7e2d7';
    g.fillRect(0, 0, w, h);
    // Large architectural terrazzo/marble tiles (2x2)
    const s = w / 2;
    const cols = ['#efeae0', '#e8e2d6', '#ece7dc', '#e4ded2'];
    for (let r = 0; r < 2; r++) {
      for (let c = 0; c < 2; c++) {
        g.fillStyle = cols[r * 2 + c];
        g.fillRect(c * s + 3, r * s + 3, s - 6, s - 6);
      }
    }
    // Fine terrazzo speckles (warm gold, slate, sage green, white)
    const chips = ['#b8b0a0', '#96a892', '#d2b47c', '#ffffff', '#7e8991'];
    for (let i = 0; i < 900; i++) {
      g.fillStyle = chips[Math.floor(rnd() * chips.length)];
      g.globalAlpha = 0.32;
      g.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 5, 2 + rnd() * 4);
    }
    g.globalAlpha = 1;
    // Crisp warm-brass/stone grout seams
    g.strokeStyle = '#bfb6a4';
    g.lineWidth = 4;
    g.strokeRect(2, 2, w - 4, h - 4);
    g.beginPath(); g.moveTo(s, 0); g.lineTo(s, h); g.moveTo(0, s); g.lineTo(w, s); g.stroke();
    // Subtle geometric emerald-and-gold corner inlay at intersection
    g.save();
    g.translate(s, s);
    g.rotate(Math.PI / 4);
    g.fillStyle = '#5a8f49';
    g.fillRect(-14, -14, 28, 28);
    g.strokeStyle = '#d4af52';
    g.lineWidth = 3;
    g.strokeRect(-14, -14, 28, 28);
    g.restore();
  }),

  lobby_wall_panel: () => T(512, 512, (g, w, h) => {
    const rnd = seeded(505);
    g.fillStyle = '#f2ede2';
    g.fillRect(0, 0, w, h);
    // Warm vertical stone wall panels with subtle cream/warm-grey banding
    const pw = w / 4;
    for (let i = 0; i < 4; i++) {
      g.fillStyle = i % 2 === 0 ? '#f4efe4' : '#ece6d9';
      g.fillRect(i * pw + 2, 0, pw - 4, h);
      g.fillStyle = '#cfc6b6';
      g.fillRect(i * pw, 0, 3, h);
    }
    // Horizontal reveal groove
    g.fillStyle = '#c8beac';
    g.fillRect(0, h / 2 - 2, w, 4);
    for (let i = 0; i < 400; i++) {
      g.fillStyle = 'rgba(130,120,100,0.08)';
      g.fillRect(rnd() * w, rnd() * h, 3, 2);
    }
  }),

  lobby_logo: () => T(1024, 320, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, w, h);
    gr.addColorStop(0, '#1a2328');
    gr.addColorStop(1, '#11181c');
    g.fillStyle = gr;
    g.fillRect(0, 0, w, h);
    // Green architectural neon frame
    rrect(g, 14, 14, w - 28, h - 28, 20);
    g.strokeStyle = '#76b900';
    g.lineWidth = 10;
    g.stroke();
    // Subtle glowing radial aura behind emblem
    const rg = g.createRadialGradient(170, h / 2, 10, 170, h / 2, 140);
    rg.addColorStop(0, 'rgba(118,185,0,0.45)');
    rg.addColorStop(1, 'rgba(118,185,0,0)');
    g.fillStyle = rg;
    g.fillRect(0, 0, 360, h);
    drawNvidiaEye(g, 170, h / 2, 86, '#84cc00', '#121a1e');
    g.font = '154px Lilita';
    g.textAlign = 'left';
    g.textBaseline = 'middle';
    g.fillStyle = '#97eb00';
    g.strokeStyle = '#0c1408';
    g.lineWidth = 6;
    g.strokeText('NVIDIA', 300, h / 2 + 8);
    g.fillText('NVIDIA', 300, h / 2 + 8);
  }),

  lobby_ticker: () => T(1024, 144, (g, w, h) => {
    g.fillStyle = '#0d151c';
    g.fillRect(0, 0, w, h);
    // Subtle LED pixel grid
    g.fillStyle = 'rgba(255,255,255,0.05)';
    for (let x = 0; x < w; x += 8) g.fillRect(x, 0, 2, h);
    for (let y = 0; y < h; y += 8) g.fillRect(0, y, w, 2);
    // Top/bottom glowing teal strips
    g.fillStyle = '#76b900';
    g.fillRect(0, 0, w, 8);
    g.fillRect(0, h - 8, w, 8);
    // Crisp readable LED headlines
    g.font = 'bold 46px sans-serif';
    g.textBaseline = 'middle';
    g.textAlign = 'left';
    g.fillStyle = '#98ff2b';
    g.fillText('NVDA ▲ +4.8%', 28, h / 2);
    g.fillStyle = '#ffd54a';
    g.fillText('•  AI CHIPS 99%', 375, h / 2);
    g.fillStyle = '#5ee6ff';
    g.fillText('•  HQ ATRIUM', 725, h / 2);
  }),

  lobby_vending: () => T(512, 192, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#ff4638');
    gr.addColorStop(1, '#b81919');
    g.fillStyle = gr;
    g.fillRect(0, 0, w, h);
    rrect(g, 14, 14, w - 28, h - 28, 18);
    g.fillStyle = '#fff3cf';
    g.fill();
    g.lineWidth = 9;
    g.strokeStyle = '#ffbe26';
    g.stroke();
    g.font = '106px Lilita';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillStyle = '#d62222';
    g.strokeStyle = '#29100e';
    g.lineWidth = 7;
    g.strokeText('SNACKS', w / 2, h / 2 + 6);
    g.fillText('SNACKS', w / 2, h / 2 + 6);
    // Little yellow stars
    g.fillStyle = '#ffae19';
    g.font = '44px Lilita';
    g.fillText('★', 54, h / 2 + 4);
    g.fillText('★', w - 54, h / 2 + 4);
  }),

  lobby_never: () => T(1024, 256, (g, w, h) => {
    const rnd = seeded(606);
    // Warm rough wood plank base
    g.fillStyle = '#c48947';
    g.fillRect(0, 0, w, h);
    for (let i = 0; i < 42; i++) {
      g.fillStyle = i % 2 === 0 ? 'rgba(92,52,18,0.18)' : 'rgba(255,222,170,0.14)';
      g.fillRect(0, rnd() * h, w, 3 + rnd() * 7);
    }
    // Bold yellow-and-black hazard bars at left and right ends
    for (const sx of [0, w - 96]) {
      g.save();
      g.beginPath(); g.rect(sx, 0, 96, h); g.clip();
      g.fillStyle = '#f2be22';
      g.fillRect(sx, 0, 96, h);
      g.fillStyle = '#1c1816';
      for (let d = -260; d < 360; d += 44) {
        g.beginPath();
        g.moveTo(sx + d, 0); g.lineTo(sx + d + 22, 0);
        g.lineTo(sx + d - 68, h); g.lineTo(sx + d - 90, h);
        g.closePath(); g.fill();
      }
      g.restore();
    }
    // Dark painted border
    g.strokeStyle = '#3d2210';
    g.lineWidth = 14;
    g.strokeRect(7, 7, w - 14, h - 14);
    // Bold chunky red/cream NEVER COME BACK!
    g.font = '104px Lilita';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.strokeStyle = '#1d0d08';
    g.lineWidth = 12;
    g.strokeText('NEVER COME BACK!', w / 2, h / 2 + 6);
    g.fillStyle = '#ff3629';
    g.fillText('NEVER COME BACK!', w / 2, h / 2 + 6);
    // Inner cream highlight
    g.lineWidth = 3;
    g.strokeStyle = '#fff1cc';
    g.strokeText('NEVER COME BACK!', w / 2, h / 2 + 6);
  }),

  lobby_day1: () => T(512, 640, (g, w, h) => {
    drawCalendarPage(g, w, h, 1, 'LOCKOUT', 'DOORS SEALED!', 0);
  }),
  lobby_day5: () => T(512, 640, (g, w, h) => {
    drawCalendarPage(g, w, h, 5, 'LOCKOUT', 'STILL GONE...', 4);
  }),
  lobby_day11: () => T(512, 640, (g, w, h) => {
    drawCalendarPage(g, w, h, 11, 'DAY 11!', "HE'S BACK!!", 10, true);
  }),

  lobby_monitor: () => T(512, 256, (g, w, h) => {
    g.fillStyle = '#0e1d26';
    g.fillRect(0, 0, w, h);
    g.fillStyle = '#183747';
    g.fillRect(14, 14, w - 28, 42);
    g.fillStyle = '#8ef000';
    g.font = 'bold 24px sans-serif';
    g.textAlign = 'left';
    g.textBaseline = 'middle';
    g.fillText('NVIDIA SECURITY OS v4.2', 26, 36);
    // Red alert box
    rrect(g, 20, 72, 260, 160, 10);
    g.fillStyle = '#b81d24';
    g.fill();
    g.strokeStyle = '#ff8a8a';
    g.lineWidth = 4;
    g.stroke();
    g.fillStyle = '#ffffff';
    g.font = '38px Lilita';
    g.textAlign = 'center';
    g.fillText('ACCESS', 150, 128);
    g.fillText('REVOKED', 150, 174);
    // Mini green bar chart on right
    const bars = [64, 96, 128, 84, 142];
    bars.forEach((bh, i) => {
      g.fillStyle = i === 4 ? '#ffbe26' : '#58d68d';
      g.fillRect(306 + i * 36, 224 - bh, 24, bh);
    });
  }),

  lobby_gpu_plaque: () => T(512, 192, (g, w, h) => {
    g.fillStyle = '#181c20';
    g.fillRect(0, 0, w, h);
    rrect(g, 10, 10, w - 20, h - 20, 12);
    g.strokeStyle = '#e0b84c';
    g.lineWidth = 8;
    g.stroke();
    g.fillStyle = '#f5d46e';
    g.font = '56px Lilita';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillText('TITAN GPU', w / 2, 74);
    g.fillStyle = '#92e600';
    g.font = 'bold 28px sans-serif';
    g.fillText('FLAGSHIP SILICON ENGINE', w / 2, 138);
  }),

  lobby_exit_sign: () => T(512, 128, (g, w, h) => {
    g.fillStyle = '#162126';
    g.fillRect(0, 0, w, h);
    g.strokeStyle = '#76b900';
    g.lineWidth = 8;
    g.strokeRect(6, 6, w - 12, h - 12);
    g.fillStyle = '#a8ff24';
    g.font = '58px Lilita';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillText('MAIN ENTRANCE', w / 2, h / 2 + 4);
  }),
};

function drawCalendarPage(g, w, h, dayNum, header, footer, xCount, dramatic = false) {
  // Crisp off-white paper page
  g.fillStyle = dramatic ? '#fff8e3' : '#fdfbf5';
  g.fillRect(0, 0, w, h);
  g.strokeStyle = '#241e1a';
  g.lineWidth = 10;
  g.strokeRect(8, 8, w - 16, h - 16);

  // Red calendar top banner
  g.fillStyle = dramatic ? '#d91e1e' : '#cc2929';
  g.fillRect(13, 13, w - 26, 132);
  // Spiral punch holes
  for (let i = 0; i < 7; i++) {
    const hx = 58 + i * 66;
    g.fillStyle = '#261a18';
    g.beginPath(); g.arc(hx, 38, 12, 0, Math.PI * 2); g.fill();
  }
  g.fillStyle = '#ffffff';
  g.font = '58px Lilita';
  g.textAlign = 'center';
  g.textBaseline = 'middle';
  g.fillText(header, w / 2, 104);

  // Starburst behind Day 11
  if (dramatic) {
    g.save();
    g.translate(w / 2, 310);
    g.fillStyle = '#ffe052';
    g.beginPath();
    for (let i = 0; i < 24; i++) {
      const a = (i / 24) * Math.PI * 2;
      const r = i % 2 === 0 ? 175 : 132;
      if (i === 0) g.moveTo(Math.cos(a) * r, Math.sin(a) * r);
      else g.lineTo(Math.cos(a) * r, Math.sin(a) * r);
    }
    g.closePath();
    g.fill();
    g.restore();
  }

  // Huge DAY N lettering
  g.font = '82px Lilita';
  g.fillStyle = '#26201c';
  g.fillText('DAY', w / 2, 212);
  g.font = '210px Lilita';
  g.fillStyle = dramatic ? '#d91c1c' : '#1b222c';
  g.strokeStyle = dramatic ? '#3b0909' : '#000000';
  g.lineWidth = 8;
  if (dramatic) g.strokeText(String(dayNum), w / 2, 355);
  g.fillText(String(dayNum), w / 2, 355);

  // Mini 11-day progress boxes with red X marks
  const bw = 36, gap = 6, startX = (w - (11 * bw + 10 * gap)) / 2;
  for (let i = 0; i < 11; i++) {
    const bx = startX + i * (bw + gap), by = 472;
    g.fillStyle = i + 1 === dayNum ? '#ffdf4d' : '#efeae0';
    g.fillRect(bx, by, bw, 44);
    g.strokeStyle = '#4a423a';
    g.lineWidth = 3;
    g.strokeRect(bx, by, bw, 44);
    if (i < xCount) {
      g.strokeStyle = '#d92626';
      g.lineWidth = 5;
      g.beginPath();
      g.moveTo(bx + 5, by + 6); g.lineTo(bx + bw - 5, by + 38);
      g.moveTo(bx + bw - 5, by + 6); g.lineTo(bx + 5, by + 38);
      g.stroke();
    }
  }

  // Bottom stamp ribbon
  rrect(g, 52, 536, w - 104, 72, 12);
  g.fillStyle = dramatic ? '#76b900' : '#243140';
  g.fill();
  g.strokeStyle = '#141210';
  g.lineWidth = 5;
  g.stroke();
  g.fillStyle = dramatic ? '#111a08' : '#ffe375';
  g.font = '44px Lilita';
  g.fillText(footer, w / 2, 575);
}
