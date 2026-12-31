// Serveur local + Chromium. Dossiers : /m = moteur, /ep = episode, /rb = avatars
import http from 'http';import fs from 'fs';import path from 'path';import {createRequire} from 'module';
const {chromium}=createRequire(import.meta.url)('playwright');
const M=path.dirname(new URL(import.meta.url).pathname),RB=process.env.RB||process.env.HOME+'/rb';
export async function ouvrir(ep,script='scenes.js',w=1080,h=1920){
  const R={m:M,ep:path.resolve(ep),rb:RB},ty={'.js':'text/javascript','.html':'text/html','.png':'image/png','.json':'application/json'};
  const s=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]).split('/');const f=path.join(R[u[1]]||M,...u.slice(2));if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':ty[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
  await new Promise(r=>s.listen(0,'127.0.0.1',r));
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const p=await b.newPage({viewport:{width:w,height:h}});p.on('console',m=>{if(!/GPU stall|404|PropertyBinding|FBXLoader|weights/.test(m.text()))console.log('[page]',m.text().slice(0,1500))});
  await p.goto(`http://127.0.0.1:${s.address().port}/m/page.html?e=${script}`);
  await p.waitForFunction('window.pret||window.erreur',null,{timeout:600000});const e=await p.evaluate('window.erreur');if(e)throw new Error(e);
  return {p,fin:async()=>{await b.close();s.close()}}}
