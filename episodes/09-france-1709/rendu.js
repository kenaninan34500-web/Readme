// node moteur/rendu.js DOSSIER still 1 5 9   |   node moteur/rendu.js DOSSIER infos   |   node moteur/rendu.js DOSSIER imgDebut imgFin sortie.mp4
const path=require('path'),fs=require('fs'),{spawn}=require('child_process');const {createCanvas}=require('@napi-rs/canvas');
const dir=path.resolve(process.argv[2]);const D=require('../../moteur/draw.js');const {g,cv,INK,cl,lerp,hash,S}=D;const {SC,DUR,TITRE,DYN,GRADE}=require(path.join(dir,'scenes.js'));
const FPS=30,W=1080,H=1920,words=JSON.parse(fs.readFileSync(path.join(dir,'words.json')));
const cut=SC.map(s=>({t:s[0],nom:s[1].split('/')[0],tr:s[1].split('/')[1]||'coupe',f:s[2]}));
// duree (avant, apres) la coupe
const DT={coupe:[0,0],zoom:[.13,.2],fouet:[.13,.17],fouetv:[.13,.17],rideau:[0,.3],iris:[0,.36],cendre:[0,.42],flash:[0,.16],secousse:[0,.25]};
const A=createCanvas(W,H),ga=A.getContext('2d'),B=createCanvas(W,H),gb=B.getContext('2d');
const caps=[];let c=null;for(const w of words){if(/^[?!]$/.test(w.t)){c.w[c.w.length-1].t+=' '+w.t;c.close=1;continue}if(!c||c.close||/^(pour|vers|ou|et)$/i.test(w.t)||c.w.length>=3||(c.w.map(x=>x.t).join(' ')+w.t).length>17){c={w:[],s:w.s};caps.push(c)}c.w.push({...w});if(/[.,…]$/.test(w.t))c.close=1}
const FORTS=GRADE&&GRADE.sobre?[]:words.filter(w=>w.p).map(w=>w.s);
// DYN={bpm:150,batterie:[[debut,fin],...]} : pulsation sur la batterie, camera vivante, recadrages secs dans les plans longs
const JUMPS=[];if(DYN)cut.forEach((c,i)=>{if(c.nom=='globe'||c.nom=='choix')return;const z=cut[i+1]?cut[i+1].t:DUR,d=z-c.t;if(d<1.25)return;const n=Math.max(2,Math.round(d/.8));for(let k=1;k<n;k++){let t=c.t+d*k/n;const w=words.find(w=>w.s>t-.22&&w.s<t+.3);if(w)t=w.s-.03;if(z-t>.35&&t-c.t>.42&&!JUMPS.some(j=>Math.abs(j-t)<.55))JUMPS.push(+t.toFixed(3))}});
function dyn(t){let i=cut.length-1;while(cut[i].t>t+1e-4)i--;const c=cut[i];let z=1.015,x=0,y=0,a=0;const js=JUMPS.filter(j=>j>=c.t&&j<=t),k=js.length;
 if(k%2){z+=.15;x=(hash(i*7+k)-.5)*90;y=70}if(k){const q=Math.max(0,1-(t-js[k-1])/.16);z+=.07*q*q}
 for(const [d,f] of DYN.batterie||[]){if(t<d||t>f)continue;const p=60/(DYN.bpm||150)/2,u=(t-d)/p,b=Math.floor(u)%8;const o=[0,3,6].filter(q=>q<=b).pop(),q=(u%8-o)*p;z+=.022*Math.exp(-q*13)}
 if(c.nom!='globe'){x+=Math.sin(t*2.3+i)*7;y+=Math.sin(t*3.1+i*2)*6;a=Math.sin(t*1.7+i*3)*.006}
 if(z<1.0151&&!x&&!y)return;grab(gb,cv);const m=1+Math.max(Math.abs(x),Math.abs(y))/900*(z<1.05?1:0);z*=m;g.setTransform(z*Math.cos(a),z*Math.sin(a),-z*Math.sin(a),z*Math.cos(a),540-540*z+x+540*z*0,820-820*z+y);g.drawImage(B,0,0);reset()}
// GRADE.sobre : sous-titres blancs a empattements, plus petits, sans rebond
function capSobre(t){// EPISODE 7 : grosse police du globe (Pop), 1 ou 2 lignes, corps 150 au lieu de 80, contour noir epais
 let i=caps.length-1;while(i>0&&caps[i].s>t+.03)i--;const c=caps[i];if(!c||t<caps[0].s-.05)return;const ws=c.w.map(w=>({t:w.t.replace(/[.,]$/,'').toUpperCase(),p:w.p&&t>=w.s-.03}));
 g.save();g.textAlign='left';g.lineJoin='round';const M=(l,z)=>{g.font=z+'px Pop';return l.reduce((a,w)=>a+g.measureText(w.t).width,0)+(l.length-1)*z*.3};let best=null;
 for(let k=1;k<=ws.length;k++){const L=[ws.slice(0,k),ws.slice(k)].filter(l=>l.length),z=Math.min(150,...L.map(l=>150*980/M(l,150)));if(!best||z>best.z+1||(z>best.z-1&&L.length<best.L.length))best={L,z}}
 const {L,z}=best,e=.9+.1*cl((t-c.s+.03)*12);g.translate(540,1400);g.scale(e,e);L.forEach((l,n)=>{const y=(n-(L.length-1)/2)*z*1.04+z*.1;for(const f of [0,1]){let x=-M(l,z)/2;for(const w of l){if(f){g.fillStyle=w.p?'#ffd23f':'#fff';g.fillText(w.t,x,y)}else{g.lineWidth=z*.27;g.strokeStyle=INK;g.strokeText(w.t,x,y)}x+=g.measureText(w.t).width+z*.3}}});g.restore()}
function cap(t){if(GRADE&&GRADE.sobre)return capSobre(t);let i=caps.length-1;while(i>0&&caps[i].s>t+.03)i--;const c=caps[i];if(!c||t<caps[0].s-.05)return;const ws=c.w.map(w=>w.t.replace(/[.,]$/,'').toUpperCase());let z=104;g.font=z+'px Pop';const sum=()=>ws.reduce((a,w)=>a+g.measureText(w).width,0)+(ws.length-1)*z*.36;let tw=sum();if(tw>920){z*=920/tw;g.font=z+'px Pop';tw=sum()}
 const k=cl((t-c.s+.03)*9);let s=.8+.2*k+.12*Math.sin(k*Math.PI);const fw=c.w.find(w=>w.p&&t>=w.s-.03),fa=fw?t-fw.s+.03:9,fk=Math.max(0,1-fa/.32);if(fw)s*=1.16+.3*fk*fk;if(tw*s>1000)s=1000/tw;g.save();g.translate(540+(hash(Math.floor(t*30))-.5)*34*fk,1440+(hash(Math.floor(t*30)+3)-.5)*34*fk);g.rotate((c.w[0].s*7%2>1?1:-1)*(fw?.045:.012));g.scale(s,s);let x=-tw/2;g.textAlign='left';g.lineJoin='round';const xs=ws.map(w=>{const q=x;x+=g.measureText(w).width+z*.36;return q});ws.forEach((w,j)=>{g.lineWidth=30;g.strokeStyle=INK;g.strokeText(w,xs[j],0)});ws.forEach((w,j)=>{const on=t>=c.w[j].s-.03&&(j==ws.length-1||t<c.w[j+1].s-.03);g.fillStyle=c.w[j].p&&t>=c.w[j].s-.03?'#ff4326':on?'#ffd23f':'#fff';g.fillText(w,xs[j],0)});g.restore()}
const vg=g.createRadialGradient(540,850,620,540,900,1300);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(8,2,24,.62)');
const reset=()=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over'};
// GRADE={sat:.2,teinte:[.93,.98,1.06]} (facultatif) : couleurs eteintes, sauf les jaunes et rouges vifs qui restent l'accent ; le globe n'est pas touche
function eteint(){const im=g.getImageData(0,0,W,H),p=im.data,k=GRADE.sat,[a,b,c]=GRADE.teinte;for(let i=0;i<p.length;i+=4){const r=p[i],v=p[i+1],u=p[i+2];if((r>205&&v>125&&u<95&&r-u>140)||(r>185&&v<85&&u<85))continue;const l=.3*r+.59*v+.11*u;p[i]=(l+(r-l)*k)*a;p[i+1]=(l+(v-l)*k)*b;p[i+2]=(l+(u-l)*k)*c}g.putImageData(im,0,0)}
function scene(i,t){globalThis.T=t;reset();g.save();cut[i].f(t-cut[i].t,(cut[i+1]?cut[i+1].t:DUR)-cut[i].t);g.restore();reset();if(GRADE&&cut[i].nom!='globe')eteint();g.fillStyle=vg;g.fillRect(0,0,W,H)}
const grab=(x,c)=>{x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.clearRect(0,0,W,H);x.drawImage(c,0,0)};
function flou(n,f){for(let j=0;j<n;j++){g.globalAlpha=1/(j+1);f(j/(n-1)-.5)}g.globalAlpha=1}
function pose(tr,k,sens){// k 0..1 : intensite ; sens 1 = sortie, -1 = entree
 if(tr=='zoom'){const z=1+(sens>0?.9:.35)*k*k;grab(gb,cv);flou(13,q=>{const s=z*(1+q*.16*k);g.setTransform(s,0,0,s,540*(1-s),820*(1-s));g.drawImage(B,0,0)});reset()}
 else if(tr=='fouet'||tr=='fouetv'){const v=tr=='fouetv',L=v?H:W,o=-sens*k*k*L*.85;grab(gb,cv);flou(19,q=>{const d=o+q*k*L*.28;for(const m of [-1,0,1]){g.save();if(v){g.translate(0,d+m*H);if(m){g.translate(0,H);g.scale(1,-1)}}else{g.translate(d+m*W,0);if(m){g.translate(W,0);g.scale(-1,1)}}g.drawImage(B,0,0);g.restore()}});reset()}}
// miniature : TITRE={haut:'PARIS, 1348',gros:['TU OUVRES','OU PAS ?']} affichee des la 1re image, puis sort vers le haut
function titre(t){if(!TITRE)return;const F=TITRE.fin||1;if(t>F+.25)return;const o=t<F?0:Math.pow((t-F)/.25,2)*-900;g.save();g.translate(540,(TITRE.y||300)+o);g.rotate(-.03);g.textAlign='center';g.lineJoin='round';
 const l=(x,y,z,c)=>{g.font=z+'px Pop';const w=g.measureText(x).width;if(w>940){z*=940/w;g.font=z+'px Pop'}g.lineWidth=z*.3;g.strokeStyle=INK;g.strokeText(x,0,y);g.fillStyle=c;g.fillText(x,0,y)};
 if(TITRE.haut){g.font='62px Pop';const w=g.measureText(TITRE.haut).width+70;g.fillStyle='#d3272f';g.strokeStyle=INK;g.lineWidth=12;g.beginPath();g.roundRect(-w/2,-122,w,92,22);g.stroke();g.fill();g.fillStyle='#fff';g.fillText(TITRE.haut,0,-54)}
 TITRE.gros.forEach((x,i)=>l(x,110+i*158,160,i==TITRE.gros.length-1?'#ffd23f':'#fff'));g.restore()}
function frame(t){let i=cut.length-1;while(cut[i].t>t+1e-4)i--;const n=cut[i+1],me=cut[i],a=t-me.t;scene(i,t);
 if(n&&n.t-t<DT[n.tr][0])pose(n.tr,1-(n.t-t)/DT[n.tr][0],1);
 const d=DT[me.tr][1];if(i&&a<d){const k=a/d,e=1-Math.pow(1-k,3);
  if(['zoom','fouet','fouetv'].includes(me.tr))pose(me.tr,1-e,-1);
  else if(me.tr=='flash'){g.fillStyle=`rgba(255,250,228,${(1-k)*.95})`;g.fillRect(0,0,W,H)}
  else if(me.tr=='secousse'){grab(gb,cv);const q=(1-k)*46,x=(hash(Math.floor(t*30))-.5)*q,y=(hash(Math.floor(t*30)+9)-.5)*q,s=1+.09*(1-k);g.setTransform(s,0,0,s,540*(1-s)+x,860*(1-s)+y);g.drawImage(B,0,0);reset()}
  else if(['rideau','iris','cendre'].includes(me.tr)){grab(ga,cv);scene(i-1,me.t-.001);const p=[];
   if(me.tr=='rideau'){const x=lerp(1350,-420,e);for(let j=0;j<=12;j++)p.push([x+Math.sin(j*1.3+t*20)*46+(j%2)*70,j*165-30]);p.push([1700,2000],[1700,-60])}
   else if(me.tr=='iris'){const r=e*1250;for(let j=0;j<26;j++){const u=j/26*6.283;p.push([540+Math.cos(u)*r*(1+.05*Math.sin(j*2.1)),860+Math.sin(u)*r*(1+.05*Math.cos(j*1.7))])}}
   else{const y=lerp(-160,2080,e);p.push([-60,-200]);p.push([1140,-200]);for(let j=14;j>=0;j--)p.push([j*82-30,y+(hash(j)-.5)*230+Math.sin(t*16+j)*26])}
   D.path(p,me.tr!='rideau');g.save();g.clip();g.drawImage(A,0,0);g.restore();D.path(p,me.tr!='rideau');g.lineJoin='round';if(me.tr=='cendre'){g.lineWidth=58;g.strokeStyle='#ff7a22';g.stroke();g.lineWidth=30;g.strokeStyle='#ffd56a';g.stroke()}g.lineWidth=20;g.strokeStyle=INK;g.stroke();
   if(me.tr=='cendre')for(let j=0;j<40;j++){g.fillStyle=j%3?'#ffb04a':'#3a2a30';g.beginPath();g.arc(hash(j)*1080,lerp(-160,2080,e)+(hash(j+5)-.3)*330,5+hash(j+8)*9,0,7);g.fill()}}}
 reset();if(DYN)dyn(t);for(const f of FORTS){const q=t-f+.03;if(q<0||q>.34)continue;const k=Math.pow(1-q/.34,2),z=1+.2*k;grab(gb,cv);flou(5,u=>{const s=z*(1+u*.07*k);g.setTransform(s,0,0,s,540*(1-s)+(hash(Math.floor(t*30))-.5)*40*k,800*(1-s)+(hash(Math.floor(t*30)+5)-.5)*40*k);g.drawImage(B,0,0)});reset();
  g.fillStyle=`rgba(255,248,225,${.85*k})`;const b=Math.floor(t*30);for(let i=0;i<34;i++){const a=i/34*6.283+hash(i+b)*.12,r=760+hash(i*3+b)*330;g.beginPath();g.moveTo(540+Math.cos(a-.014)*1500,800+Math.sin(a-.014)*1500);g.lineTo(540+Math.cos(a)*r,800+Math.sin(a)*r);g.lineTo(540+Math.cos(a+.014)*1500,800+Math.sin(a+.014)*1500);g.fill()}}
 reset();titre(t);if(!TITRE||t>=(TITRE.fin||1))cap(t)}
const m=process.argv[3];
if(m=='infos')console.log(JSON.stringify({DUR,images:Math.round(DUR*FPS),coupes:cut.map(({t,nom,tr})=>({t,nom,tr})),sauts:JUMPS,titres:caps.map(c=>c.s)}));
else if(m=='still'){fs.mkdirSync(path.join(dir,'st'),{recursive:true});for(const t of process.argv.slice(4)){frame(+t);fs.writeFileSync(path.join(dir,'st',(+t).toFixed(2).padStart(5,'0')+'.jpg'),cv.toBuffer('image/jpeg',90))}}
else{const f=spawn('ffmpeg',['-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r',''+FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-bf','0',process.argv[5]],{stdio:['pipe','inherit','inherit']});f.on('exit',c=>process.exitCode=c);
(async()=>{for(let i=+m;i<+process.argv[4];i++){frame(i/FPS);if(!f.stdin.write(Buffer.from(cv.data())))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end()})()}
