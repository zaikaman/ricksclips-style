// node projects/too-big-to-fire/branding/render_brand.mjs
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), proj = path.dirname(here), root = path.resolve(proj, '..', '..');
const { chromium } = createRequire(path.join(root, 'tools', 'package.json'))('playwright');
const map = (u) => u.startsWith('/fonts/') ? path.join(root, 'tools', u) : u.startsWith('/web/') ? path.join(proj, u) : path.join(here, u);
const srv = http.createServer((q, s) => { const p = map(decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'Content-Type': p.endsWith('.js') ? 'text/javascript' : p.endsWith('.ttf') ? 'font/ttf' : 'text/html' }); fs.createReadStream(p).pipe(s); }).listen(0);
await new Promise(r => srv.on('listening', r));
const br = await chromium.launch({ channel: 'msedge' });
for (const [html, out, w, h] of [
  ['pfp.html', 'sketchy_stories_pfp.png', 1024, 1024],
  ['banner.html', 'sketchy_stories_banner.png', 2560, 1440],
]) {
  const pg = await br.newPage({ viewport: { width: w, height: h } });
  pg.on('pageerror', e => console.log('ERR', e.message));
  await pg.goto(`http://localhost:${srv.address().port}/${html}`);
  await pg.waitForFunction(() => window.ready, null, { timeout: 30000 });
  const dst = path.join(here, out);
  await (await pg.$('canvas')).screenshot({ path: dst });
  console.log('wrote', dst);
  await pg.close();
}
await br.close(); srv.close();
