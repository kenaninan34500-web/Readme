import http from 'http';import fs from 'fs';import{spawn}from'child_process';import{createRequire}from'module';import path from'path';import{fileURLToPath}from'url';
// node render.mjs EPISODE s NOM t1 t2...   images de controle dans st/
// node render.mjs EPISODE r IMG0 IMG1 out/a.mp4   rendu (30 images/s)
// node render.mjs EPISODE m   miniature out/mini.png (episodes 2 et 3 : fonction mini1)
const D=path.dirname(fileURLToPath(import.meta.url));let pw;try{pw=createRequire(D+'/')('playwright')}catch{pw=createRequire('/opt/npm-tools/node_modules/')('playwright')}const{chromium}=pw;
const[,,ep,mode,...a]=process.argv;process.chdir(path.join(D,'episodes',ep));fs.mkdirSync('out',{recursive:true});
const srv=http.createServer((q,r)=>{const p=D+decodeURIComponent(q.url.split('?')[0]);try{const b=fs.readFileSync(p);r.setHeader('content-type',{js:'text/javascript',html:'text/html',json:'application/json',ttf:'font/ttf'}[p.split('.').pop()]||'application/octet-stream');r.end(b)}catch{r.statusCode=404;r.end()}}).listen(0);
const port=srv.address().port;const br=await chromium.launch({env:{...process.env,CHROMIUM_WEBGL_RENDERER:'lavapipe-patched'},args:['--enable-webgl','--ignore-gpu-blocklist','--use-gl=angle']});
const pg=await br.newPage();pg.on('console',m=>/error|warn/i.test(m.type())&&!/GPU stall/.test(m.text())&&console.log(m.text().slice(0,600)));pg.on('pageerror',e=>console.log('ERR',e.stack?.slice(0,900)));
await pg.goto(`http://localhost:${port}/index.html?ep=${ep}`);await pg.waitForFunction('window.ready',null,{timeout:90000});
const get=async t=>Buffer.from((await pg.evaluate(t=>frame(t),t)).split(',')[1],'base64');
if(mode=='s'){const t0=Date.now();fs.mkdirSync('st',{recursive:true});let i=0;for(const t of a.slice(1)){fs.writeFileSync(`st/${a[0]}_${String(i++).padStart(3,'0')}.jpg`,await get(+t))}console.log(i,'images',(Date.now()-t0)/i,'ms')}
else if(mode=='m')fs.writeFileSync('out/mini.png',Buffer.from((await pg.evaluate(()=>mini1())).split(',')[1],'base64'))
else{const[f0,f1,o]=[+a[0],+a[1],a[2]];const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-r','30',o+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});const t0=Date.now();
 for(let f=f0;f<f1;f++){const b=await get(f/30);if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r));if((f-f0)%100==99)console.log(o,f-f0+1,'/',f1-f0,((Date.now()-t0)/(f-f0+1)|0)+'ms')}
 ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(c==0)fs.renameSync(o+'.tmp.mp4',o);console.log('fin',o,c)}
await br.close();srv.close();
