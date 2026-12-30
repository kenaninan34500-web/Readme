// node planche.mjs sortie.jpg i|t ... : images de controle. « 3 » = 4 images de la phrase 3 ; « t12.5 » = temps exact
import {ouvrir} from '../../imagine/moteur/nav.mjs';import fs from 'fs';import {execFileSync} from 'child_process';
const [out,...A]=process.argv.slice(2);const ep=process.env.HOME+'/d/ep',tl=JSON.parse(fs.readFileSync(ep+'/tl.json')),L=tl.L;const T=[];for(const a of A){if(a[0]=='t')T.push(+a.slice(1));else{const i=+a,s=L[i].s-.05,e=(L[i+1]?.s??tl.dur)-.12;for(const k of [.02,.35,.68,1])T.push(s+(e-s)*k)}}
const DEC=[0,1,2,2,2,2,3,3,3,3,3,7,4,4,5,5,1,1,7,6,6,7,7,7];const dec=t=>{let i=0;while(i<23&&t>=L[i+1].s-.08)i++;return DEC[i]};const d=fs.mkdtempSync('/tmp/im');
for(const p of [...new Set(T.map(dec))]){const {p:pg,fin}=await ouvrir(ep,'scenes.js&p='+p);for(const [k,t] of T.entries())if(dec(t)==p){const a=Date.now();fs.writeFileSync(`${d}/${String(k).padStart(3,0)}.jpg`,Buffer.from(await pg.evaluate(t=>window.image(t),t),'base64'));if(k%4==1)console.log(t.toFixed(2),Date.now()-a,'ms')}await fin()}
execFileSync('montage',[...fs.readdirSync(d).sort().map(f=>d+'/'+f),'-resize','330x','-geometry','+3+3','-tile','8x',out]);
