import { chromium } from '../../../tools/node_modules/playwright/index.mjs';
import { createServer } from 'node:http';
import { createReadStream, existsSync } from 'node:fs';
import { mkdir, writeFile } from 'node:fs/promises';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const project = fileURLToPath(new URL('..', import.meta.url));
const root = path.resolve(project, '..', '..');
const entry = '/projects/the-shed-at-dulwich/Claude/index.html';
const [mode = 'stills', out = path.join(project, 'Raw', 'stills'), width = '450', fpsArg = '30'] = process.argv.slice(2);
const fps = Number(fpsArg);
const server = createServer((request, response) => {
  const name = path.resolve(root, '.' + decodeURIComponent(new URL(request.url, 'http://localhost').pathname));
  if (!name.startsWith(root + path.sep) || !existsSync(name)) {
    response.writeHead(404).end();
    return;
  }
  const mimetype = name.endsWith('.js') ? 'text/javascript' : 'text/html';
  response.writeHead(200, { 'Content-Type': mimetype });
  createReadStream(name).pipe(response);
});
server.listen(0, '127.0.0.1');
await once(server, 'listening');
let browser, encoder;

try {
  browser = await chromium.launch({
    channel: 'msedge', headless: true,
    args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--disable-renderer-backgrounding']
  });
  const page = await browser.newPage({ viewport: { width: Number(width), height: Math.round(Number(width) * 16 / 9) } });
  const pageErrors = [];
  page.on('pageerror', error => { pageErrors.push(error); console.error(error.message); });
  await page.goto(`http://127.0.0.1:${server.address().port}${entry}?w=${width}`);
  await page.waitForFunction(() => window.ready, null, { timeout: 12000 });
  const info = await page.evaluate(() => {
    const gl = document.createElement('canvas').getContext('webgl2');
    const ext = gl.getExtension('WEBGL_debug_renderer_info');
    return { mids: window.shotMids, end: window.movieDuration, gpu: gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) };
  });
  console.log(info.gpu);
  const times = mode === 'stills'
    ? [0, ...info.mids, info.end - .10]
    : Array.from({ length: Math.ceil(info.end * fps) }, (_,i) => i / fps);
  if (mode === 'stills') await mkdir(out,{recursive:true});
  else {
    await mkdir(path.dirname(out),{recursive:true});
    encoder = spawn('ffmpeg', ['-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate',String(fps),
      '-vcodec','mjpeg','-i','pipe:0','-an','-c:v','libx264','-threads','6','-preset','veryfast','-crf','15',
      '-pix_fmt','yuv420p','-movflags','+faststart',out], {stdio:['pipe','ignore','inherit']});
  }
  const started = Date.now();
  for (let i = 0; i < times.length; i++) {
    if (pageErrors.length) throw pageErrors[0];
    const data = await page.evaluate(({ time, quality }) => {
      window.renderFrame(time);
      return document.querySelector('#picture').toDataURL('image/jpeg',quality).split(',')[1];
    }, { time: times[i], quality: mode==='proxy' ? .83 : .94 });
    const jpeg = Buffer.from(data,'base64');
    if (mode === 'stills') await writeFile(path.join(out,`${String(i).padStart(2,'0')}_${times[i].toFixed(2)}.jpg`),jpeg);
    else if (!encoder.stdin.write(jpeg)) await once(encoder.stdin,'drain');
    if ((i+1)%150===0) console.log(`${i+1}/${times.length} frames in ${((Date.now()-started)/1000).toFixed(1)} s`);
  }
  if (encoder) {
    encoder.stdin.end();
    const [exit] = await once(encoder,'close');
    if (exit) throw new Error(`FFmpeg exited with status ${exit}`);
  }
  console.log(`${times.length} frames finished in ${((Date.now()-started)/1000).toFixed(1)} s`);
} finally {
  if (encoder?.exitCode === null) encoder.kill();
  if (browser) await browser.close();
  server.close();
}
