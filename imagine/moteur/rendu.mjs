// node rendu.mjs episode sortie.mp4 [i/s=30] [processus=1 : 2 depasse la memoire de 8 Go avec 9 avatars] : rendu complet, sans son. Reprend les images deja faites.
import {ouvrir} from './nav.mjs';import fs from 'fs';import {execFileSync} from 'child_process';
const [ep,out,fps='30',n='1']=process.argv.slice(2);const d=out+'.img';fs.mkdirSync(d,{recursive:true});let N;
await Promise.all([...Array(+n)].map(async(_,k)=>{const {p,fin}=await ouvrir(ep);N=Math.round(await p.evaluate('window.DUR')*fps);for(let i=k;i<N;i+=+n){const f=`${d}/${String(i).padStart(5,0)}.jpg`;if(fs.existsSync(f))continue;fs.writeFileSync(f+'.t',Buffer.from(await p.evaluate(t=>window.image(t),i/fps),'base64'));fs.renameSync(f+'.t',f);if(i%60==0)console.log(i,'/',N)}await fin()}));
execFileSync('ffmpeg',['-v','error','-y','-framerate',fps,'-i',d+'/%05d.jpg','-frames:v',''+N,'-c:v','libx264','-crf','17','-preset','medium','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p',out]);console.log('ok',out,N);
