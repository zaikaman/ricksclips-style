// Builder C textures (stage + gags + marina + playground). Each entry: name: () => canvas.  Use T(w, h, (g, w, h) => {...}).
export const T = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };

const rr = (g, x, y, w, h, r) => {
  g.beginPath(); g.moveTo(x + r, y); g.lineTo(x + w - r, y); g.quadraticCurveTo(x + w, y, x + w, y + r);
  g.lineTo(x + w, y + h - r); g.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  g.lineTo(x + r, y + h); g.quadraticCurveTo(x, y + h, x, y + h - r);
  g.lineTo(x, y + r); g.quadraticCurveTo(x, y, x + r, y); g.closePath();
};

export const TEX = {
  // ======================== SET 6: STAGE (TECH KEYNOTE ARENA) ========================
  stage_screen: () => T(1024, 512, (g, w, h) => {
    // Vibrant saturated royal-blue to electric-teal backdrop
    const bg = g.createLinearGradient(0, 0, 0, h);
    bg.addColorStop(0, '#0f2b78'); bg.addColorStop(0.5, '#1945a8'); bg.addColorStop(1, '#0d2666');
    g.fillStyle = bg; g.fillRect(0, 0, w, h);

    // Glowing radial spotlight aura behind the hero chip
    const rad = g.createRadialGradient(w * 0.5, h * 0.58, 20, w * 0.5, h * 0.58, 380);
    rad.addColorStop(0, 'rgba(118, 220, 40, 0.55)');
    rad.addColorStop(0.45, 'rgba(40, 210, 255, 0.28)');
    rad.addColorStop(1, 'rgba(15, 43, 120, 0)');
    g.fillStyle = rad; g.fillRect(0, 0, w, h);

    // Subtle hexagonal/tech grid
    g.strokeStyle = 'rgba(110, 215, 255, 0.14)'; g.lineWidth = 2;
    for (let x = 0; x < w; x += 48) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
    for (let y = 0; y < h; y += 48) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }

    // Bold glowing neon Nvidia-green & cyan circuit traces on left & right wings
    const drawTraces = (sx) => {
      g.save();
      if (sx < 0) { g.translate(w, 0); g.scale(-1, 1); }
      const lines = [
        [[20, 120], [120, 120], [160, 160], [290, 160], [330, 200]],
        [[20, 220], [180, 220], [220, 260], [350, 260]],
        [[20, 320], [110, 320], [150, 290], [260, 290], [300, 330]],
        [[40, 410], [190, 410], [240, 360], [340, 360]],
        [[80, 70], [160, 70], [200, 110], [280, 110]],
      ];
      lines.forEach((pts, idx) => {
        g.strokeStyle = idx % 2 === 0 ? '#76e018' : '#3eeeff';
        g.lineWidth = idx % 2 === 0 ? 6 : 4;
        g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke();
        const end = pts[pts.length - 1];
        g.fillStyle = idx % 2 === 0 ? '#c8ff52' : '#b8faff';
        g.beginPath(); g.arc(end[0], end[1], 9, 0, 7); g.fill();
        g.strokeStyle = '#0d2666'; g.lineWidth = 3; g.stroke();
      });
      // Telemetry equalizer bars
      for (let i = 0; i < 6; i++) {
        const bh = 24 + ((i * 37) % 70);
        g.fillStyle = i % 2 === 0 ? 'rgba(118, 224, 24, 0.7)' : 'rgba(62, 238, 255, 0.65)';
        g.fillRect(36 + i * 22, h - 42 - bh, 14, bh);
      }
      g.restore();
    };
    drawTraces(1); drawTraces(-1);

    // Decorative glowing concentric tech rings around center
    g.strokeStyle = 'rgba(118, 224, 24, 0.45)'; g.lineWidth = 4;
    g.beginPath(); g.arc(w * 0.5, h * 0.60, 145, 0, 7); g.stroke();
    g.strokeStyle = 'rgba(62, 238, 255, 0.38)'; g.setLineDash([22, 14]); g.lineWidth = 5;
    g.beginPath(); g.arc(w * 0.5, h * 0.60, 190, 0, 7); g.stroke();
    g.setLineDash([]);

    // Top banner frame
    rr(g, w * 0.16, 22, w * 0.68, 134, 20);
    g.fillStyle = 'rgba(9, 24, 68, 0.85)'; g.fill();
    g.strokeStyle = '#76e018'; g.lineWidth = 6; g.stroke();

    // Main title: AI KEYNOTE
    g.font = '96px Lilita'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.lineWidth = 14; g.strokeStyle = '#091844'; g.strokeText('AI KEYNOTE', w * 0.5, 92);
    const tg = g.createLinearGradient(0, 42, 0, 134);
    tg.addColorStop(0, '#ffffff'); tg.addColorStop(0.55, '#c8ff6e'); tg.addColorStop(1, '#76e018');
    g.fillStyle = tg; g.fillText('AI KEYNOTE', w * 0.5, 92);

    // Subtitle pill
    rr(g, w * 0.30, 166, w * 0.40, 44, 18);
    g.fillStyle = '#76b900'; g.fill();
    g.strokeStyle = '#ffffff'; g.lineWidth = 3; g.stroke();
    g.font = '26px Lilita'; g.fillStyle = '#091a38';
    g.fillText('NEXT-GEN SILICON  •  LIVE', w * 0.5, 190);

    // Crisp outer neon border
    g.strokeStyle = '#76e018'; g.lineWidth = 10; g.strokeRect(8, 8, w - 16, h - 16);
  }),

  stage_chip: () => T(512, 512, (g, w, h) => {
    // Rich emerald-green silicon PCB substrate
    g.fillStyle = '#145222'; g.fillRect(0, 0, w, h);
    // Subtle inner dark green bevel frame
    g.strokeStyle = '#257d36'; g.lineWidth = 16; g.strokeRect(18, 18, w - 36, h - 36);

    // Radiating gold & neon-green circuit bus traces
    for (let i = 0; i < 10; i++) {
      const p = 76 + i * 40;
      g.strokeStyle = i % 2 === 0 ? '#ffd84a' : '#8aff2a'; g.lineWidth = 5;
      // Top/bottom buses
      g.beginPath(); g.moveTo(p, 20); g.lineTo(p, 115); g.stroke();
      g.beginPath(); g.moveTo(p, h - 20); g.lineTo(p, h - 115); g.stroke();
      // Left/right buses
      g.beginPath(); g.moveTo(20, p); g.lineTo(115, p); g.stroke();
      g.beginPath(); g.moveTo(w - 20, p); g.lineTo(w - 115, p); g.stroke();
      // Solder pads
      g.fillStyle = '#ffe57a';
      [[p, 38], [p, h - 38], [38, p], [w - 38, p]].forEach(([x, y]) => {
        g.beginPath(); g.arc(x, y, 7, 0, 7); g.fill();
      });
    }

    // Diagonal corner traces + gold fiducial triangles
    g.fillStyle = '#ffd24a';
    [[34, 34], [w - 34, 34], [34, h - 34], [w - 34, h - 34]].forEach(([cx, cy]) => {
      g.beginPath(); g.arc(cx, cy, 14, 0, 7); g.fill();
      g.fillStyle = '#145222'; g.beginPath(); g.arc(cx, cy, 6, 0, 7); g.fill();
      g.fillStyle = '#ffd24a';
    });

    // Central brushed metallic silicon die plate
    rr(g, 118, 118, w - 236, h - 236, 22);
    const dm = g.createLinearGradient(118, 118, w - 118, h - 118);
    dm.addColorStop(0, '#445870'); dm.addColorStop(0.5, '#1e2c3e'); dm.addColorStop(1, '#31445c');
    g.fillStyle = dm; g.fill();
    g.strokeStyle = '#ffd84a'; g.lineWidth = 8; g.stroke();

    // Inner glowing green core frame
    rr(g, 144, 144, w - 288, h - 288, 14);
    g.strokeStyle = '#76e018'; g.lineWidth = 6; g.stroke();

    // Chip label
    g.font = '74px Lilita'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.lineWidth = 10; g.strokeStyle = '#091522'; g.strokeText('AI-X1', w * 0.5, h * 0.45);
    g.fillStyle = '#b4ff4a'; g.fillText('AI-X1', w * 0.5, h * 0.45);
    g.font = '32px Lilita'; g.fillStyle = '#ffd84a';
    g.fillText('1000 TFLOPS', w * 0.5, h * 0.62);
  }),

  stage_deck: () => T(512, 512, (g, w, h) => {
    // Polished dark-slate stage deck tiles with subtle blue reflection & panel seams
    g.fillStyle = '#24304a'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 64) {
      for (let x = 0; x < w; x += 64) {
        const shade = ((x + y) / 64) % 2 === 0 ? '#293856' : '#222e47';
        g.fillStyle = shade; g.fillRect(x + 2, y + 2, 60, 60);
        // Subtle diagonal specular streak
        g.fillStyle = 'rgba(130, 195, 255, 0.06)';
        g.fillRect(x + 6, y + 6, 52, 12);
      }
    }
    // Crisp tile seam lines + neon green accent dots at intersections
    g.strokeStyle = '#151e33'; g.lineWidth = 3;
    for (let i = 0; i <= w; i += 64) {
      g.beginPath(); g.moveTo(i, 0); g.lineTo(i, h); g.stroke();
      g.beginPath(); g.moveTo(0, i); g.lineTo(w, i); g.stroke();
    }
    g.fillStyle = '#76e018';
    for (let y = 64; y < h; y += 128) {
      for (let x = 64; x < w; x += 128) {
        g.beginPath(); g.arc(x, y, 4, 0, 7); g.fill();
      }
    }
  }),

  stage_side_banner: () => T(256, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#143c9c'); gr.addColorStop(0.55, '#1d5cd1'); gr.addColorStop(1, '#10307a');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    // Diagonal bright green chevron stripes
    g.fillStyle = '#76e018';
    for (let y = 40; y < h - 40; y += 110) {
      g.beginPath(); g.moveTo(0, y); g.lineTo(w, y - 30); g.lineTo(w, y - 8); g.lineTo(0, y + 22); g.fill();
    }
    // Center emblem box
    rr(g, 24, 140, w - 48, 220, 18);
    g.fillStyle = 'rgba(10, 26, 70, 0.9)'; g.fill();
    g.strokeStyle = '#ffd84a'; g.lineWidth = 6; g.stroke();
    g.font = '56px Lilita'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillStyle = '#b4ff4a'; g.fillText('LIVE', w / 2, 206);
    g.font = '34px Lilita'; g.fillStyle = '#ffffff'; g.fillText('AI WORLD', w / 2, 268);
    g.fillStyle = '#3eeeff'; g.fillText('KEYNOTE', w / 2, 314);
    g.strokeStyle = '#76e018'; g.lineWidth = 8; g.strokeRect(6, 6, w - 12, h - 12);
  }),

  stage_phone: () => T(128, 256, (g, w, h) => {
    g.fillStyle = '#1842a8'; g.fillRect(0, 0, w, h);
    // Glowing mini-chip silhouette on camera preview
    g.fillStyle = '#76e018'; rr(g, 28, 76, 72, 72, 10); g.fill();
    g.fillStyle = '#ffd84a'; g.fillRect(42, 90, 44, 44);
    // REC indicator
    g.fillStyle = '#ff3640'; g.beginPath(); g.arc(24, 24, 9, 0, 7); g.fill();
    g.font = 'bold 20px sans-serif'; g.fillStyle = '#ffffff'; g.fillText('REC', 40, 31);
    // White shutter circle
    g.strokeStyle = '#ffffff'; g.lineWidth = 5; g.beginPath(); g.arc(w / 2, h - 34, 18, 0, 7); g.stroke();
  }),

  // ======================== SET 7: GAGS (DINNER + SHOWER) ========================
  gags_bistro_wall: () => T(512, 512, (g, w, h) => {
    // Classic warm cream & dusty-rose striped upscale restaurant wallpaper
    g.fillStyle = '#f6e7cf'; g.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 64) {
      g.fillStyle = '#ebd2b4'; g.fillRect(x, 0, 32, h);
      g.fillStyle = '#d4a65a'; g.fillRect(x + 30, 0, 3, h); g.fillRect(x, 0, 2, h);
    }
    // Repeating small gold fleur/diamond motifs
    g.fillStyle = 'rgba(180, 120, 42, 0.35)';
    for (let y = 32; y < h; y += 64) {
      for (let x = 16; x < w; x += 64) {
        const ox = ((y / 64) % 2) * 32;
        g.beginPath(); g.moveTo(x + ox, y - 12); g.lineTo(x + ox + 8, y);
        g.lineTo(x + ox, y + 12); g.lineTo(x + ox - 8, y); g.fill();
      }
    }
  }),

  gags_bistro_floor: () => T(512, 512, (g, w, h) => {
    // Rich warm oak parquet wood planks
    g.fillStyle = '#8f562e'; g.fillRect(0, 0, w, h);
    const ph = 64, pw = 128;
    const tones = ['#9c5e32', '#874f28', '#a6683a', '#7c4722'];
    for (let r = 0; r < h / ph; r++) {
      const off = (r % 2) * (pw / 2);
      for (let c = -1; c <= w / pw + 1; c++) {
        const x = c * pw + off, y = r * ph;
        g.fillStyle = tones[(r * 3 + c + 8) % tones.length];
        g.fillRect(x + 2, y + 2, pw - 4, ph - 4);
        // Wood grain streaks
        g.strokeStyle = 'rgba(60, 28, 10, 0.22)'; g.lineWidth = 2;
        for (let k = 12; k < ph - 8; k += 14) {
          g.beginPath(); g.moveTo(x + 4, y + k); g.lineTo(x + pw - 6, y + k + ((c % 2) ? 3 : -2)); g.stroke();
        }
      }
    }
    g.strokeStyle = '#522c14'; g.lineWidth = 3;
    for (let y = 0; y <= h; y += ph) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  }),

  gags_painting1: () => T(384, 512, (g, w, h) => {
    // Warm romantic cartoon still life (wine bottle, grapes, loaf of bread)
    const bg = g.createLinearGradient(0, 0, 0, h);
    bg.addColorStop(0, '#3a2248'); bg.addColorStop(0.62, '#7d3b46'); bg.addColorStop(0.63, '#c8884a'); bg.addColorStop(1, '#94562a');
    g.fillStyle = bg; g.fillRect(0, 0, w, h);
    // Warm glow behind bottle
    const rad = g.createRadialGradient(w * 0.45, h * 0.45, 20, w * 0.45, h * 0.45, 190);
    rad.addColorStop(0, 'rgba(255, 224, 140, 0.55)'); rad.addColorStop(1, 'rgba(255, 180, 90, 0)');
    g.fillStyle = rad; g.fillRect(0, 0, w, h);
    // Wine bottle
    g.fillStyle = '#1f5230'; rr(g, 118, 170, 74, 185, 22); g.fill();
    g.fillRect(142, 95, 26, 85);
    g.fillStyle = '#f6e7c2'; g.fillRect(126, 225, 58, 72);
    g.fillStyle = '#a3222a'; g.beginPath(); g.arc(155, 260, 14, 0, 7); g.fill();
    // Golden bread loaf
    g.fillStyle = '#e8a848'; g.beginPath(); g.ellipse(255, 345, 76, 44, -0.1, 0, 7); g.fill();
    g.strokeStyle = '#9e5d1e'; g.lineWidth = 5; g.stroke();
    // Cluster of purple grapes
    g.fillStyle = '#6f2e8f';
    [[190, 350], [212, 355], [200, 374], [224, 376], [210, 394], [182, 370]].forEach(([x, y]) => {
      g.beginPath(); g.arc(x, y, 16, 0, 7); g.fill();
    });
    // Crisp dark border inside frame
    g.strokeStyle = '#2a1610'; g.lineWidth = 10; g.strokeRect(5, 5, w - 10, h - 10);
  }),

  gags_painting2: () => T(384, 512, (g, w, h) => {
    // Sunset Parisian cityscape painting
    const sky = g.createLinearGradient(0, 0, 0, h * 0.72);
    sky.addColorStop(0, '#2e4488'); sky.addColorStop(0.5, '#d65a6e'); sky.addColorStop(1, '#ffba52');
    g.fillStyle = sky; g.fillRect(0, 0, w, h);
    // Setting sun
    g.fillStyle = '#fff0a8'; g.beginPath(); g.arc(w * 0.5, h * 0.55, 62, 0, 7); g.fill();
    // River reflection
    g.fillStyle = '#38467a'; g.fillRect(0, h * 0.7, w, h * 0.3);
    g.fillStyle = '#ffb85a';
    for (let y = h * 0.73; y < h - 16; y += 18) g.fillRect(w * 0.36, y, w * 0.28, 7);
    // Eiffel-style tower silhouette
    g.fillStyle = '#251a33';
    g.beginPath(); g.moveTo(w * 0.5, 65); g.lineTo(w * 0.68, h * 0.7); g.lineTo(w * 0.57, h * 0.7);
    g.quadraticCurveTo(w * 0.5, h * 0.57, w * 0.43, h * 0.7); g.lineTo(w * 0.32, h * 0.7); g.closePath(); g.fill();
    g.strokeStyle = '#2a1610'; g.lineWidth = 10; g.strokeRect(5, 5, w - 10, h - 10);
  }),

  gags_menu: () => T(256, 384, (g, w, h) => {
    g.fillStyle = '#22181a'; g.fillRect(0, 0, w, h);
    rr(g, 14, 14, w - 28, h - 28, 12); g.fillStyle = '#fbf0d9'; g.fill();
    g.strokeStyle = '#c8922e'; g.lineWidth = 6; g.stroke();
    g.font = '38px Lilita'; g.textAlign = 'center'; g.fillStyle = '#8c1a2a';
    g.fillText('LE CHIC', w / 2, 74); g.fillText('BISTRO', w / 2, 114);
    g.fillStyle = '#c8922e'; g.fillRect(46, 134, w - 92, 4);
    g.font = '24px Lilita'; g.fillStyle = '#3b241c';
    ['• FINE DINING', '• VINTAGE WINE', '• DRESS CODE:', '  BLACK TIE'].forEach((t, i) => g.fillText(t, w / 2, 182 + i * 42));
  }),

  gags_tile: () => T(512, 512, (g, w, h) => {
    // Cheerful bright turquoise & crisp white ceramic bathroom tiles
    g.fillStyle = '#d9eef2'; g.fillRect(0, 0, w, h); // grout
    const s = 64;
    for (let r = 0; r < 8; r++) {
      for (let c = 0; c < 8; c++) {
        const isTeal = (r + c) % 2 === 0;
        const x = c * s + 3, y = r * s + 3, tw = s - 6;
        g.fillStyle = isTeal ? '#46ced6' : '#f7fdff';
        rr(g, x, y, tw, tw, 5); g.fill();
        // Glossy ceramic highlight
        g.fillStyle = isTeal ? 'rgba(255,255,255,0.32)' : 'rgba(130, 225, 235, 0.22)';
        g.fillRect(x + 6, y + 6, tw - 14, 10);
      }
    }
    // Decorative turquoise horizontal accent stripe in middle
    g.fillStyle = '#1ba5b5'; g.fillRect(0, 250, w, 12);
  }),

  gags_bath_floor: () => T(512, 512, (g, w, h) => {
    // Clean white & aqua checkered ceramic bathroom floor tiles
    g.fillStyle = '#bddde3'; g.fillRect(0, 0, w, h);
    const s = 64;
    for (let r = 0; r < 8; r++) {
      for (let c = 0; c < 8; c++) {
        g.fillStyle = (r + c) % 2 === 0 ? '#ffffff' : '#8ae4eb';
        g.fillRect(c * s + 3, r * s + 3, s - 6, s - 6);
      }
    }
  }),

  gags_shower_sign: () => T(640, 320, (g, w, h) => {
    // Funny enameled bathroom warning plaque: NO LEATHER IN SHOWER
    g.fillStyle = '#ffe13a'; g.fillRect(0, 0, w, h);
    // Hazard diagonal stripes on top & bottom borders
    g.fillStyle = '#d92632';
    for (let x = -40; x < w + 40; x += 48) {
      g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 24, 0); g.lineTo(x + 8, 28); g.lineTo(x - 16, 28); g.fill();
      g.beginPath(); g.moveTo(x, h - 28); g.lineTo(x + 24, h - 28); g.lineTo(x + 8, h); g.lineTo(x - 16, h); g.fill();
    }
    // Clean white inner enamel panel
    rr(g, 18, 36, w - 36, h - 72, 16); g.fillStyle = '#fffdf5'; g.fill();
    g.strokeStyle = '#221a18'; g.lineWidth = 7; g.stroke();

    // Cute crossed-out black leather jacket icon on left
    const ix = 112, iy = h / 2;
    g.fillStyle = '#23232a';
    // Jacket torso & sleeves
    rr(g, ix - 34, iy - 34, 68, 72, 8); g.fill();
    g.fillRect(ix - 54, iy - 28, 22, 54); g.fillRect(ix + 32, iy - 28, 22, 54);
    // Silver zipper & lapels
    g.strokeStyle = '#cfd9e3'; g.lineWidth = 4;
    g.beginPath(); g.moveTo(ix, iy - 30); g.lineTo(ix, iy + 36); g.stroke();
    // Red prohibition circle + slash
    g.strokeStyle = '#e0242c'; g.lineWidth = 11;
    g.beginPath(); g.arc(ix, iy, 62, 0, 7); g.stroke();
    g.beginPath(); g.moveTo(ix - 44, iy - 44); g.lineTo(ix + 44, iy + 44); g.stroke();

    // Bold funny text
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '68px Lilita'; g.lineWidth = 8; g.strokeStyle = '#221a18';
    g.strokeText('NO LEATHER', 402, 118); g.fillStyle = '#e0242c'; g.fillText('NO LEATHER', 402, 118);
    g.font = '62px Lilita';
    g.strokeText('IN SHOWER!', 402, 198); g.fillStyle = '#1b5eb8'; g.fillText('IN SHOWER!', 402, 198);

    // Corner rivets
    g.fillStyle = '#8b99a8';
    [[34, 52], [w - 34, 52], [34, h - 52], [w - 34, h - 52]].forEach(([x, y]) => {
      g.beginPath(); g.arc(x, y, 7, 0, 7); g.fill();
    });
  }),

  gags_mirror: () => T(384, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, w, h);
    gr.addColorStop(0, '#c8f0fa'); gr.addColorStop(0.5, '#e8fbff'); gr.addColorStop(1, '#9fd9eb');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    // Diagonal specular glass reflections
    g.fillStyle = 'rgba(255,255,255,0.45)';
    g.beginPath(); g.moveTo(40, 0); g.lineTo(110, 0); g.lineTo(0, 170); g.lineTo(0, 90); g.fill();
    g.beginPath(); g.moveTo(w - 60, 0); g.lineTo(w, 0); g.lineTo(90, h); g.lineTo(20, h); g.fill();
    // Steamy fog clouds along edges
    g.fillStyle = 'rgba(255, 255, 255, 0.72)';
    [[40, 60, 80], [340, 90, 95], [50, 440, 100], [330, 430, 110], [190, 470, 90], [200, 35, 70]].forEach(([x, y, r]) => {
      g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
    });
    // Cute smiley wiped into the steam
    g.strokeStyle = '#6eb8cf'; g.lineWidth = 7; g.lineCap = 'round';
    g.beginPath(); g.arc(w / 2, h / 2, 54, 0.25, Math.PI - 0.25); g.stroke();
    g.fillStyle = '#6eb8cf';
    g.beginPath(); g.arc(w / 2 - 26, h / 2 - 26, 9, 0, 7); g.fill();
    g.beginPath(); g.arc(w / 2 + 26, h / 2 - 26, 9, 0, 7); g.fill();
  }),

  // ======================== SET 8: MARINA (SUNNY LUXURY MARINA) ========================
  marina_wood: () => T(512, 512, (g, w, h) => {
    // Warm sun-bleached wooden pier planks
    g.fillStyle = '#704926'; g.fillRect(0, 0, w, h);
    const tones = ['#cfa068', '#c28f55', '#d9ad76', '#b8834b', '#cca06a'];
    const ph = 64;
    for (let r = 0; r < 8; r++) {
      g.fillStyle = tones[r % tones.length];
      g.fillRect(0, r * ph + 3, w, ph - 6);
      // Grain lines
      g.strokeStyle = 'rgba(105, 62, 24, 0.22)'; g.lineWidth = 2;
      for (let k = 14; k < ph - 10; k += 14) {
        g.beginPath(); g.moveTo(0, r * ph + k); g.lineTo(w, r * ph + k + ((r % 2) ? 3 : -3)); g.stroke();
      }
      // Plank vertical joint & rusty nail heads
      const jx = ((r * 173 + 90) % 360) + 60;
      g.strokeStyle = '#5e3a1c'; g.lineWidth = 4;
      g.beginPath(); g.moveTo(jx, r * ph + 3); g.lineTo(jx, (r + 1) * ph - 3); g.stroke();
      g.fillStyle = '#472d18';
      [jx - 14, jx + 14, 24, w - 24].forEach((nx) => {
        g.beginPath(); g.arc(nx, r * ph + 18, 4, 0, 7); g.fill();
        g.beginPath(); g.arc(nx, r * ph + ph - 18, 4, 0, 7); g.fill();
      });
    }
  }),

  marina_forsale: () => T(1024, 320, (g, w, h) => {
    // Giant vivid red nautical vinyl banner: FOR SALE - 50% OFF
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, '#f02b36'); gr.addColorStop(0.5, '#d61c26'); gr.addColorStop(1, '#b5141e');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    // Subtle vinyl fabric ripple shading
    g.fillStyle = 'rgba(255,255,255,0.08)';
    for (let x = 60; x < w; x += 180) g.fillRect(x, 0, 50, h);
    // Bold yellow-and-white inner border
    g.strokeStyle = '#ffe03b'; g.lineWidth = 12; g.strokeRect(14, 14, w - 28, h - 28);
    g.strokeStyle = '#ffffff'; g.lineWidth = 4; g.strokeRect(28, 28, w - 56, h - 56);

    // Main bold text
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '136px Lilita'; g.lineWidth = 16; g.strokeStyle = '#2b080b';
    g.strokeText('FOR SALE', w * 0.44, 118);
    g.fillStyle = '#ffffff'; g.fillText('FOR SALE', w * 0.44, 118);

    // Price slash bar
    rr(g, 110, 198, 560, 78, 16); g.fillStyle = '#ffe03b'; g.fill();
    g.strokeStyle = '#2b080b'; g.lineWidth = 6; g.stroke();
    g.font = '60px Lilita'; g.fillStyle = '#b5141e';
    g.fillText('50% OFF  •  MUST GO!', 390, 240);

    // Starburst badge on right
    const sx = 865, sy = 160;
    g.fillStyle = '#ffe03b'; g.beginPath();
    for (let i = 0; i < 24; i++) {
      const a = (i / 24) * Math.PI * 2, rad = i % 2 === 0 ? 114 : 84;
      const px = sx + Math.cos(a) * rad, py = sy + Math.sin(a) * rad;
      i ? g.lineTo(px, py) : g.moveTo(px, py);
    }
    g.closePath(); g.fill(); g.strokeStyle = '#2b080b'; g.lineWidth = 6; g.stroke();
    g.font = '44px Lilita'; g.fillStyle = '#d61c26';
    g.fillText('URGENT', sx, sy - 16); g.fillText('SALE!', sx, sy + 28);

    // Brass grommets at corners
    g.fillStyle = '#e8c45a'; g.strokeStyle = '#403014'; g.lineWidth = 4;
    [[34, 34], [w - 34, 34], [34, h - 34], [w - 34, h - 34]].forEach(([x, y]) => {
      g.beginPath(); g.arc(x, y, 12, 0, 7); g.fill(); g.stroke();
    });
  }),

  marina_ssdip: () => T(512, 256, (g, w, h) => {
    // Adorable nautical flag for the tiny mini-yacht: S.S. DIP
    g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h);
    // Bold navy nautical stripes top & bottom
    g.fillStyle = '#173b7a'; g.fillRect(0, 0, w, 44); g.fillRect(0, h - 44, w, 44);
    g.fillStyle = '#e62e38'; g.fillRect(0, 44, w, 12); g.fillRect(0, h - 56, w, 12);
    // Text: S.S. DIP
    g.font = '112px Lilita'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.lineWidth = 12; g.strokeStyle = '#173b7a'; g.strokeText('S.S. DIP', w * 0.5, h * 0.52);
    g.fillStyle = '#ffcf2b'; g.fillText('S.S. DIP', w * 0.5, h * 0.52);
  }),

  marina_pier_sign: () => T(512, 256, (g, w, h) => {
    // Weathered painted wooden harbor sign
    g.fillStyle = '#1e5e8f'; g.fillRect(0, 0, w, h);
    g.strokeStyle = '#f5e8cc'; g.lineWidth = 10; g.strokeRect(12, 12, w - 24, h - 24);
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '56px Lilita'; g.fillStyle = '#ffe052'; g.fillText('YACHT CLUB', w / 2, 86);
    g.font = '46px Lilita'; g.fillStyle = '#ffffff'; g.fillText('MARINA • SLIP 42', w / 2, 168);
  }),

  marina_water: () => T(512, 512, (g, w, h) => {
    // Bright sparkling Mediterranean turquoise sea
    g.fillStyle = '#19bfd1'; g.fillRect(0, 0, w, h);
    // Soft aqua wave bands
    for (let y = 0; y < h; y += 64) {
      g.fillStyle = (y / 64) % 2 === 0 ? 'rgba(84, 236, 245, 0.32)' : 'rgba(12, 146, 178, 0.25)';
      g.beginPath(); g.moveTo(0, y);
      for (let x = 0; x <= w; x += 64) g.quadraticCurveTo(x + 32, y + 18, x + 64, y);
      g.lineTo(w, y + 40); g.lineTo(0, y + 40); g.closePath(); g.fill();
    }
    // Crisp white sunlight sparkles
    g.fillStyle = 'rgba(255, 255, 255, 0.55)';
    for (let i = 0; i < 42; i++) {
      const x = (i * 137) % w, y = (i * 97) % h;
      g.fillRect(x, y, 18 + (i % 20), 4);
    }
  }),

  // ======================== SET 9: PLAYGROUND (SUNNY FOOTBALL FIELD) ========================
  play_grass: () => T(1024, 1024, (g, w, h) => {
    // Vibrant sunny football field grass with mowed lawn stripes + chalk yard lines
    const stripes = 8, sh = h / stripes;
    for (let i = 0; i < stripes; i++) {
      g.fillStyle = i % 2 === 0 ? '#55b848' : '#4aa83e';
      g.fillRect(0, i * sh, w, sh);
    }
    // Organic grass speckles & sunlit blades
    for (let i = 0; i < 900; i++) {
      const x = (i * 223 + 31) % w, y = (i * 397 + 19) % h;
      g.fillStyle = i % 3 === 0 ? 'rgba(165, 238, 92, 0.28)' : 'rgba(34, 104, 28, 0.22)';
      g.fillRect(x, y, 6 + (i % 8), 3);
    }
    // Subtle warm dirt wear patch near center play area
    const dirt = g.createRadialGradient(w * 0.5, h * 0.55, 10, w * 0.5, h * 0.55, 130);
    dirt.addColorStop(0, 'rgba(176, 134, 72, 0.25)'); dirt.addColorStop(1, 'rgba(176, 134, 72, 0)');
    g.fillStyle = dirt; g.fillRect(0, 0, w, h);

    // Painted chalk white football yard lines
    g.fillStyle = 'rgba(252, 252, 245, 0.88)';
    // Sidelines
    g.fillRect(42, 48, w - 84, 14);
    g.fillRect(42, h - 62, w - 84, 14);
    // Vertical yard lines across the field
    for (let x = 112; x <= w - 112; x += 160) {
      g.fillRect(x, 48, 12, h - 96);
      // Hash marks
      for (let y = 120; y < h - 120; y += 64) {
        g.fillRect(x - 16, y, 44, 6);
      }
    }
    // Painted yard numbers
    g.font = '68px Lilita'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillStyle = 'rgba(255, 255, 255, 0.78)';
    g.fillText('20', 278, 170); g.fillText('50', 512, 170); g.fillText('20', 752, 170);
    g.fillText('20', 278, h - 170); g.fillText('50', 512, h - 170); g.fillText('20', 752, h - 170);
  }),

  play_sign: () => T(768, 320, (g, w, h) => {
    // Weathered wooden playground scoreboard sign: NO BALL = NO GAME
    g.fillStyle = '#204e32'; g.fillRect(0, 0, w, h);
    // Subtle wood plank seams
    g.strokeStyle = 'rgba(10, 32, 18, 0.35)'; g.lineWidth = 4;
    for (let y = 80; y < h; y += 80) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
    // Crisp varsity cream & gold frame
    g.strokeStyle = '#ffd63a'; g.lineWidth = 14; g.strokeRect(12, 12, w - 24, h - 24);
    g.strokeStyle = '#ffffff'; g.lineWidth = 4; g.strokeRect(26, 26, w - 52, h - 52);

    // Main title
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '86px Lilita'; g.lineWidth = 12; g.strokeStyle = '#122618';
    g.strokeText('NO BALL = NO GAME', w / 2, 114);
    g.fillStyle = '#ffe047'; g.fillText('NO BALL = NO GAME', w / 2, 114);

    // Funny scoreboard strip underneath
    rr(g, 84, 188, w - 168, 82, 14); g.fillStyle = '#142e1d'; g.fill();
    g.strokeStyle = '#ffffff'; g.lineWidth = 4; g.stroke();
    g.font = '42px Lilita';
    g.fillStyle = '#ff6b4a'; g.fillText('OWNER: 99', w * 0.32, 230);
    g.fillStyle = '#ffffff'; g.fillText('|', w * 0.5, 230);
    g.fillStyle = '#7ce8ff'; g.fillText('KIDS: 0', w * 0.68, 230);
  }),

  play_brick: () => T(512, 512, (g, w, h) => {
    // Warm sunlit terracotta red-brick schoolhouse wall
    g.fillStyle = '#dfd5c3'; g.fillRect(0, 0, w, h); // mortar
    const bh = 32, bw = 64;
    const cols = ['#c44b3b', '#b84233', '#cf5644', '#ae3b2e', '#c94f3d'];
    for (let r = 0; r < h / bh; r++) {
      const off = (r % 2) * (bw / 2);
      for (let c = -1; c <= w / bw + 1; c++) {
        g.fillStyle = cols[(r * 5 + c + 12) % cols.length];
        g.fillRect(c * bw + off + 3, r * bh + 3, bw - 6, bh - 6);
      }
    }
  }),

  play_siding: () => T(512, 512, (g, w, h) => {
    // Suburban painted clapboard wood siding (white/neutral base tinted or bright cream)
    g.fillStyle = '#fff5d6'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 42) {
      g.fillStyle = 'rgba(180, 148, 92, 0.22)'; g.fillRect(0, y + 36, w, 6);
      g.fillStyle = 'rgba(255, 255, 255, 0.35)'; g.fillRect(0, y, w, 6);
    }
  }),
};
