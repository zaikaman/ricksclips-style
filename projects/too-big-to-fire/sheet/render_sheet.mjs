// node projects/too-big-to-fire/sheet/render_sheet.mjs  ->  projects/too-big-to-fire/sheet/cast_sheet.png
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), proj = path.dirname(here), root = path.resolve(proj, '..', '..');
const { chromium } = createRequire(path.join(root, 'tools', 'package.json'))('playwright');
const map = (u) => u.startsWith('/fonts/') ? path.join(root, 'tools', u) : u.startsWith('/web/') ? path.join(proj, u) : path.join(here, u);
const srv = http.createServer((q, s) => { const p = map(decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'Content-Type': p.endsWith('.js') ? 'text/javascript' : p.endsWith('.ttf') ? 'font/ttf' : 'text/html' }); fs.createReadStream(p).pipe(s); }).listen(0);
await new Promise(r => srv.on('listening', r));
const br = await chromium.launch({ channel: 'msedge' }); const pg = await br.newPage({ viewport: { width: 2400, height: 2050 } });
pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('console', m => console.log('LOG', m.text()));
await pg.goto(`http://localhost:${srv.address().port}/${process.argv[2] || 'sheet.html'}`); await pg.waitForFunction(() => window.ready, null, { timeout: 30000 });
const out = path.join(here, process.argv[3] || 'cast_sheet.png');
await (await pg.$('canvas')).screenshot({ path: out }); console.log('wrote', out);
await br.close(); srv.close();
