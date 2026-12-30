// node image.mjs episode sortie.jpg t1 t2 ... : planche d'images de controle
import {ouvrir} from './nav.mjs';import fs from 'fs';import {execFileSync} from 'child_process';
const [ep,out,...T]=process.argv.slice(2);const {p,fin}=await ouvrir(ep);const d=fs.mkdtempSync('/tmp/im');
let i=0;for(const t of T){const a=Date.now();fs.writeFileSync(`${d}/${String(i).padStart(3,0)}.jpg`,Buffer.from(await p.evaluate(t=>window.image(t),+t),'base64'));console.log(t,Date.now()-a,'ms');i++}await fin();
execFileSync('montage',[...fs.readdirSync(d).sort().map(f=>d+'/'+f),'-resize','480x','-geometry','+4+4','-tile',Math.min(6,T.length)+'x',out]);
