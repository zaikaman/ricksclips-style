// Export ONLY the canvas textures (no story needed):  node export_tex.mjs [data]   ->  data/tex/*.png
import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path';
const outdir = process.argv[2] || 'data'; fs.mkdirSync(path.join(outdir, 'tex'), { recursive: true });
const root = path.resolve('web'), font = path.resolve('..', '..', '..', 'tools', 'fonts', 'LilitaOne.ttf');
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]); const p = u === '/LilitaOne.ttf' ? font : path.join(root, u);
  if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': p.endsWith('.js') ? 'text/javascript' : p.endsWith('.ttf') ? 'font/ttf' : 'text/html' }); fs.createReadStream(p).pipe(s); }).listen(0);
await new Promise(r => srv.on('listening', r));
const br = await chromium.launch({ channel: 'msedge' }); const pg = await br.newPage(); pg.on('pageerror', e => console.log('ERR', e.message));
await pg.goto(`http://localhost:${srv.address().port}/export_tex.html`); await pg.waitForFunction(() => window.ready || window.failed, null, { timeout: 60000 });
const names = await pg.evaluate(() => window.textureNames || []);
for (const n of names) { const d = await pg.evaluate((n) => window.texture(n), n); fs.writeFileSync(path.join(outdir, 'tex', n + '.png'), Buffer.from(d.split(',')[1], 'base64')); }
console.log('exported', names.length, 'textures:', names.join(', '));
await br.close(); srv.close();
