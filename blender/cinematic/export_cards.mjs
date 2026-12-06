/** Render pose banks for Blender with the kit's Canvas character renderer. */
import { chromium } from '../../tools/node_modules/playwright/index.mjs';
import { createServer } from 'node:http';
import { createReadStream } from 'node:fs';
import { mkdir, writeFile } from 'node:fs/promises';
import { once } from 'node:events';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = fileURLToPath(new URL('../../',import.meta.url));
const [moduleFile, output] = process.argv.slice(2);
if (!moduleFile || !output) throw new Error('Usage: node export_cards.mjs cast.mjs data/cards');
const modulePath = path.relative(ROOT,path.resolve(moduleFile)).split(path.sep).map(encodeURIComponent).join('/');
if (modulePath.startsWith('../')) throw new Error('The cast module must be inside the kit.');
const server = createServer((request,response)=>{
  const url = new URL(request.url,'http://127.0.0.1');
  if (url.pathname === '/') {
    response.writeHead(200,{'Content-Type':'text/html'}).end('<!doctype html><meta charset=utf-8>');
    return;
  }
  const name = path.resolve(ROOT,'.'+decodeURIComponent(url.pathname));
  if (!name.startsWith(ROOT) || !/\.(js|mjs)$/.test(name)) {
    response.writeHead(404).end();
    return;
  }
  response.writeHead(200,{'Content-Type':'text/javascript; charset=utf-8'});
  const input = createReadStream(name);
  input.on('error',()=>response.end());
  input.pipe(response);
});
server.listen(0,'127.0.0.1');
await once(server,'listening');
let browser;
try {
  browser=await chromium.launch({channel:'msedge',headless:true});
  const page=await browser.newPage();
  await page.goto('http://127.0.0.1:'+server.address().port+'/');
  const banks=await page.evaluate(async name=>{
    const { rick }=await import('/characters/rick.js');
    const { cast, banks }=await import('/'+name);
    const channelDefaults = {look:0, lookY:0, turn:0, brow:0, closure:0,
      talk:0, headTilt:0, headDrop:0, headShift:0, squash:0};
    const ease = t => t*t*(3-2*t);
    const keysFor = (keys, left, right, expr) => {
      if (!keys.length || keys[0].at !== 0 || keys.some((key,i) =>
          !Number.isFinite(key.at) || key.at>1 || (i>0 && key.at<=keys[i-1].at))) {
        throw new Error('Acting keys start at 0 and increase through normalized time 1.');
      }
      let last = {...channelDefaults,L:left,R:right,expr};
      return keys.map(key => (last = {...last,...key}));
    };
    const sample = (keys,time) => {
      const index = keys.findIndex(key=>key.at>time);
      const a = keys[index < 0 ? keys.length-1 : Math.max(0,index-1)];
      const b = keys[index < 0 ? keys.length-1 : index];
      const progress = a.at === b.at ? 0 : ease((time-a.at)/(b.at-a.at));
      const pose = Object.fromEntries(Object.keys(channelDefaults).map(name=>
        [name, a[name] + (b[name]-a[name])*progress]));
      return {...pose,expr:a.expr,expressionTo:b.expr,faceProgress:progress,
        L:{a:a.L,b:b.L,t:progress},R:{a:a.R,b:b.R,t:progress}};
    };
    window.renderBank=(who,action)=>{
      const c=document.createElement('canvas');
      c.width=840;
      c.height=1460;
      const g=c.getContext('2d');
      const options=banks[who][action];
      const keys=options.acting ? keysFor(options.acting,options.l ?? 'hang',options.r ?? 'hang',
                                         options.expr ?? 'neutral') : null;
      const { L='hang', R='hang', l='hang', r='hang', stop, seated, gaze=0, expr='neutral', tilt=0 }=options;
      const variants=[];
      const steps=options.steps ?? 12;
      for (let i=0;i<steps;i++){
        const t=i/(steps-1);
        const blend=(a,b)=>({a,b,t});
        const look=gaze*.70 + .18*Math.sin(t*3.14);
        g.clearRect(0,0,c.width,c.height);
        g.save();
        g.translate(420,seated?1126:1440);
        g.scale(1.76,1.76);
        const hands={};
        rick(g,cast[who],{
          pose:options.pose ?? (seated?'sit':'stand'),
          expr:stop && t>.56?stop:expr,
          L:blend(l,L),
          R:blend(r,R),
          propL:options.propL,
          propR:options.propR,
          backView:options.backView,
          look,
          headTilt:tilt*t,
          weight:1.27,
          blink:options.blink && (i===4 || i===5),
          ...(keys ? sample(keys,t) : {}),
          ...(keys ? {} : {talk:options.talk ? (i%4===2 ? 0.72 : i%4===3 ? 0.35 : 0) : 0}),
          walk:options.walk?t:undefined,
          plantedWalk:options.plantedWalk,
          detachedArm:options.detachedArm,
          onShoulder:point=>{ hands.shoulder=[point.x/c.width,1-point.y/c.height]; },
          onHand:(side,point)=>{ hands[side < 0 ? 'L' : 'R']=[point.x/c.width,1-point.y/c.height]; }
        });
        g.restore();
        variants.push([who+'-'+action+'-'+i,c.toDataURL('image/png').split(',')[1],hands]);
      }
      return variants;
    };
    return Object.entries(banks).map(([who, actions])=>[who,Object.keys(actions)]);
  },modulePath);
  await mkdir(output,{recursive:true});
  const hands={};
  for(const [who,actions] of banks){
    let count=0;
    for (const action of actions) {
      const frames=await page.evaluate(([who,action])=>window.renderBank(who,action),[who,action]);
      for(const [key,content,anchors] of frames){
        await writeFile(path.join(output,key+'.png'),Buffer.from(content,'base64'));
        hands[key]=anchors;
      }
      count+=frames.length;
    }
    console.log(who,count,'poses');
  }
  await writeFile(path.join(output,'hands.json'),JSON.stringify(hands));
} finally {
  if(browser) await browser.close();
  server.close();
}
