// « La bise de la bonne annee ». Temps cales sur tl.json (L = phrases, M = moments).
import {THREE,Perso,studio,sousTitres,bulle,cl,lerp,adouci,elast,hasard as H} from '/m/lib.js';
import * as D from '/m/decors.js';import * as F from '/m/fete.js';
export default async function(){const tl=await(await fetch('/ep/tl.json')).json(),{L,M,mots,env}=tl;window.DUR=tl.dur;const pi=Math.PI;
const amp=t=>{const i=t*30,a=Math.floor(i);return a<0||a>=env.length-1?0:lerp(env[a],env[a+1],i-a)};
await studio(async S=>{const {scene:s,g}=S;const CI=D.ciel(s);s.fog=new THREE.Fog(0xcfe6f7,60,420);
 const PL=D.place();s.add(PL);
 F.sapin(PL,-3.6,-2.2,1.05);F.sapin(PL,3.9,-2.4,.95);F.guirlande(PL,[-4.6,3.7,-3.4],[5,3.7,-3.4],.7,30);F.guirlande(PL,[-9,6.2,-9.4],[9,6.2,-9.4],1.4,46);F.guirlande(PL,[-4.6,3.7,-3.4],[-9,6,-9],.5,18);F.guirlande(PL,[5,3.7,-3.4],[9,6,-9],.5,18);
 const BA=D.banderole(PL,'BONNE ANNÉE !',.1,4.35,-3.5,4.2);
 const DA=F.panneauDate(s,-1.75,-1.9,'31','DÉCEMBRE');DA.rotation.y=.3;
 const cf=D.confettis(s,300);
 const he=await Perso.creer('Male_Adult_08',['m_idle_neutral_01','m_idle_nervous_01','m_gestic_talk_sad_01','m_gestic_talk_excited_01']);
 const K=[];for(const [n,a] of [['Business_Female_03','f_wave_01'],['Male_Adult_06','m_cheer_01'],['Female_Adult_01','f_cheer_01'],['Construction_Male_07','m_cheer_03'],['Female_Adult_17','f_claphands_01'],['Business_Male_04','m_wave_01'],['Medical_Male_03','m_cheer_04'],['Business_Male_07','m_claphands_01']]){const id=n[0]=='F'||/Female/.test(n)?'f_gestic_talk_sad_01':'m_idle_neutral_01';const p=await Perso.creer(n,[a,id]);p.a=a;p.id=id;K.push(p)}
 for(const p of[he,...K])s.add(p.g);
 const V=F.visageBise(he),BB=F.barbe(s);
 const FO=F.foule(s,[...K.map((p,i)=>[p,p.a,1+i*.6,{sourire:1,sourcils:.7,bouche:.35}]),],52);
 const BU=F.autocar('BONNE ANNÉE !');s.add(BU);
 const tout=[PL,DA,cf,he.g,BB,FO,BU,...K.map(k=>k.g)];const voir=(...x)=>{for(const o of tout)o.visible=x.includes(o)};
 const tr=(t,a)=>[(H(Math.floor(t*30),1)-.5)*a,(H(Math.floor(t*30),2)-.5)*a];
 let B=[],SM=[];// SM : textes SMACK [temps ecoule, x, y, i]
 // suite de bises : une toutes les P secondes, alternees gauche/droite. renvoie le choc 0..1 et le cote
 const rafale=(u,P,qui,t,recul=.4)=>{const vus=[];let choc=0,c0=1;for(let j=0;j<2;j++){const cote=j?-1:1,n=Math.floor((u/P-j)/2),q=(u/P-j)/2-n;const p=K[qui[((n*2+j)%qui.length+qui.length)%qui.length]];const k=q<.5?adouci(q/.32)*(1-adouci((q-.4)/.14)):0;if(vus.includes(p))continue;F.bise(p,he,cote,k,t*1.2,p.id,recul+.55*cl((q-.55)*2.6));vus.push(p);const d=(q-.32)*2*P;if(d>=0&&d<.5){const e=Math.exp(-d*9);if(e>choc){choc=e;c0=cote}if(u>0)SM.push([d,cote,n*2+j])}}return{choc,c0,vus}};
 const ordre=(k,t,u,arr=1)=>{// serpentin de 5 par rangee devant le heros
   for(let i=0;i<k;i++){const r=Math.floor(i/5),c=i%5,sg=r%2?-1:1,x=sg*(c-2)*.78+(H(i)-.5)*.16,z=-.95+r*.92+(H(i,2)-.5)*.14,j=Math.abs(Math.sin(t*(5+2*H(i,3))+i*1.7))*.13;FO.pose(i,x,j,z,(H(i,5)-.5)*.9,.0)}FO.montrer(k)};
 let compte=null;
 S.image=t=>{BA.visible=true;B=[];SM=[];compte=null;S.rouge=0;S.grand=null;S.hemi.intensity=1.75;S.sol.intensity=3.6;S.sol.color.set(0xfff0d6);S.hemi.color.set(0xdcecff);const P=K.map(k=>k.g);he.g.rotation.order='YXZ';he.g.rotation.set(0,0,0);BB.visible=false;
  if(t<M.file){ // A : deux bises, tout va bien
    S.soleil(0,1,0,5);he.place(0,0,0,0);const u=t+.52;he.jouer({m_idle_neutral_01:1},t+2);he.tete(0,0,0);const r=rafale(u,.82,[2,3,0,1],t);he.tete(-.02,.05*Math.sin(t*3),-r.c0*.24*r.choc);he.mimique({sourire:1-.3*r.choc,sourcils:.4+.5*r.choc,yeux:.4*r.choc,plisse:.3},t+1);F.accent(he,{sourire:2.4});V.etat(t<.02?0:t<.85?1:2,0,.15);voir(PL,he.g,...r.vus.map(p=>p.g));const k=adouci(t/M.file);S.camera([.02,1.64,1.3-.12*k],[0,1.6,0],37,.02*Math.sin(t*2));compte=t<.02?0:t<.85?1:2}
  else if(t<M.err){ // B : la grue decouvre la file
    const u=t-M.file,k=adouci(u/(M.err-M.file)*1.12),k0=1-Math.pow(1-cl(u/(M.err-M.file)),2.4);S.soleil(0,1,2,9);he.place(0,0,-2.3,0);he.jouer({m_idle_nervous_01:1},t);he.tete(.0,.4*Math.sin(u*4),0);he.mimique({inquiet:1,yeux:.8,sourcils:.8,bouche:.3},1);ordre(45,t,u);voir(PL,he.g,FO);S.camera([.2,lerp(2.3,6.9,k0),lerp(.6,10.6,k0)],[0,lerp(1.5,.55,k0),lerp(-2.3,.35,k0)],lerp(40,43,k),.03*(1-k0));compte=2;
    if(u>.55)B.push(['BONNE ANNÉE !',540,400,...S.ecran(new THREE.Vector3(.1,1.9,-.8)),elast((u-.55)/.4),{fond:'#ffe128',taille:88,rot:-.04}])}
  else if(t<M.un){ // C : ERREUR
    const u=t-M.err,k=elast(u/.5);S.soleil(0,1,0,5);he.place(0,0,0,0);he.jouer({m_idle_neutral_01:1},1);he.tete(0,0,0);for(const [i,c] of[[4,1],[6,-1]]){F.bise(K[i],he,c,.35+.35*cl(u/1.4),t,K[i].id,.36)}he.tete(-.06,0,.05*Math.sin(u*30)*Math.exp(-u*3));he.mimique({yeux:1,sourcils:1,bouche:.6,etire:.6},1);F.accent(he,{yeux:3.3,inquiet:1.5});V.etat(2,0,.15);voir(PL,he.g,K[4].g,K[6].g);const [x,y]=tr(t,.05*Math.exp(-u*3.5));S.camera([x,1.6+y,2.5-1.4*k],[x*.5,1.61,0],37,.08*k);S.rouge=1;compte=2}
  else if(t<M.deux){ // D : les joues gonflent
    const u=t-M.un;S.soleil(0,1,0,5);he.place(0,0,0,0);he.jouer({m_idle_nervous_01:1},t*.6);he.tete(0,0,0);const r=rafale(u+.2,.3,[1,4,3,2,5,0,6,7],t,.3),G=cl((t-M.gonfle+.15)/1.0);he.tete(-.03,0,-r.c0*.2*r.choc);he.mimique({inquiet:1,yeux:.5+.5*r.choc,sourcils:.6,regardX:-.8*r.c0*(1-r.choc)},1);F.accent(he,{yeux:2.2+r.choc,inquiet:1.4});F.joues(he,.4+G*3.2+.5*r.choc*G);V.etat(3+Math.min(8,Math.floor(u/.3)),0,.3+.7*G);voir(PL,he.g,...r.vus.map(p=>p.g));S.camera([.05,1.64,1.2-.16*adouci(u/2)],[0,1.61,0],37);compte=12+Math.floor(u/.3)*31}
  else if(t<M.trois){ // E : l'autocar
    const u=t-M.bus,k=1-Math.pow(1-cl(u/.95),3);S.soleil(1,1,0,7);he.place(-.75,0,1.7,.55);he.jouer({m_idle_nervous_01:1},t);he.tete(-.02,.45*cl((t-M.deux)*4),0);he.mimique({yeux:1,sourcils:1,bouche:.6,inquiet:.7},1);F.accent(he,{yeux:3});F.joues(he,3.8);V.etat(11,0,1);const bx=lerp(14,.95,k);BU.position.set(bx,0,-1.1);BU.rotation.z=u>.2&&u<2?.025*Math.sin((u-.2)*14)*Math.exp(-(u-.75)*(u>.75?4:0)):0;BU.roues.forEach(w=>w.rotation.z=bx*2);
    for(let i=0;i<14;i++){const j=Math.abs(Math.sin(t*8+i*1.3))*.14;FO.pose(i,bx-3.3+(i%7)*1.08,.62+j,-1.45+(i>6?.55:0),(H(i)-.5)*.6)}
    const w=t-M.bus-1.0;for(let i=14;i<26;i++){const a=(i-14),q=cl((w-.05*a)/.55);const x=-1.35+(a%4)*.86+(H(i)-.5)*.2,z=lerp(0,.3+Math.floor(a/4)*.35,q);if(q<=0)FO.pose(i,0,-50,0,0,0,.001);else FO.pose(i,x+.45,Math.sin(q*pi)*.55+(q>=1?Math.abs(Math.sin(t*9+i))*.13:0),z,-.4,0)}for(let i=26;i<FO.n;i++)FO.pose(i,0,-50,0,0,0,.001);
    voir(PL,he.g,FO,BU);const [x,y]=tr(t,.05*Math.exp(-Math.abs(u-.8)*4));BA.visible=false;S.camera([.1+x,2.1+y,8.6],[.1,1.95,0],44);compte=248;if(u>.75)S.tut=u-.75}
  else if(t<M.abo){ // F : la barbe, le temps file
    const u=t-M.trois,q=cl((t-M.barbe)/1.7),a=u*3.4;S.soleil(0,1,0,5,[5*Math.cos(a),6,2.5+4*Math.abs(Math.sin(a))]);const n=.5+.5*Math.sin(u*7.5);S.sol.color.setHSL(.08+.02*n,.9,.6+.25*n);S.hemi.color.setHSL(.6,.5+.4*(1-n),.75+.12*n);he.place(0,0,0,0);he.jouer({m_idle_neutral_01:1},t);he.tete(0,0,0);const r=rafale(u+.1,.26,[2,5,0,7,4,1,6,3],t*1.6,.34);he.tete(.04+.06*q,0,-r.c0*.13*r.choc);he.mimique({inquiet:1,triste:.8,yeux:.3*r.choc,clin:.35},1);F.joues(he,3.8);V.etat(16,q,1);BB.anime(he,.02+1.3*q*q+.1*q,t);voir(PL,he.g,BB,...r.vus.map(p=>p.g));const k=adouci(u/(M.abo-M.trois));S.camera([.05,1.56-.16*k,1.5+1.75*k],[0,1.52-.3*k,0],38);compte=Math.min(50000,Math.floor(248+Math.pow(q,2)*49752)+Math.floor(u*30)*(q<1?7:1))}
  else if(t<M.la){ // G : abonne-toi
    const u=t-M.abo,k=adouci(u/.5),a=amp(t);S.soleil(0,1,0,5);he.place(0,0,0,0);he.g.rotation.x=.16*k;he.jouer({m_idle_neutral_01:1},t);const f=cl((t-L[6].e+.05)/.2);he.tete(-.12*k,.05*Math.sin(t*6),.08*Math.sin(t*4));he.mimique({sourire:.6*(1-f),sourcils:.6+.4*f,bouche:cl(a*1.2)*.8*(1-f),clin:.75*f,plisse:.4},f?1:t);F.accent(he,{sourire:2.2*(1-f)});F.joues(he,3.2);F.moue(he,1.1*f+.0001);V.etat(16,1,.8);BB.anime(he,1.35,t);voir(PL,he.g,BB);S.camera([.0,1.6,1.78-.12*k-.18*f],[0,1.52,.15],38);S.abo=u}
  else if(t<M.date){ // H : place vide
    const u=t-M.la;S.soleil(0,1,0,6);he.place(.25,0,0,-.1);he.jouer({m_idle_neutral_01:1},t*.8);const so=Math.sin(cl(u/1.6)*pi);he.tete(.1-.2*so,0,.06);he.mimique({sourire:.7*cl(u-.5),clin:cl(u<1.2?1:.2),bouche:.25*so,sourcils:.5},1);F.accent(he,{sourire:2.4*cl(u-.7)});F.joues(he,3);V.etat(16,1,.7);BB.anime(he,1.35,t*.6);voir(PL,he.g,BB);BA.visible=false;S.camera([.1,1.5,3.5+.25*u],[.22,1.36,0],39);compte=50000;S.fini=1}
  else if(t<M.horreur){ // I : le panneau
    const u=t-M.date,k=elast(u/.45);S.soleil(-1.7,1,-2,5);voir(PL,DA);const [x,y]=tr(t,.05*Math.exp(-u*5));S.camera([-1.15+x,2.2+y,4.2-1.1*k],[-1.75,2.12,-1.9],38,.04*k)}
  else if(t<M.ruee){ // J : horreur
    const u=t-M.horreur,k=adouci(u/.8);S.soleil(0,1,0,5);he.place(.25,0,0,0);he.jouer({m_idle_nervous_01:1},t);const [x,y]=tr(t,.012);he.tete(-.05,0,.03*Math.sin(t*40));he.mimique({yeux:1,sourcils:1,inquiet:1,bouche:.45+.6*amp(t),etire:.7},1);F.accent(he,{yeux:3.5,inquiet:1.6});F.joues(he,2.6);V.etat(16,1,.7);BB.anime(he,1.35,t);voir(PL,he.g,BB);S.camera([.25+x,1.57+y,1.9-.55*k],[.2,1.56,0],37,-.06*k)}
  else{ // K : la ruee, puis la bise plein cadre qui se raccorde au debut
    const u=t-M.ruee,T=M.fin-M.ruee,k=cl(u/T);S.soleil(0,1,-1,7);const zc=2.55;for(let i=0;i<40;i++){const r=Math.floor(i/5),c=i%5,v=1.7+.5*H(i,3),z=-3.4-r*.95+v*u*1.55+(H(i,2)-.5)*.5,x=(c-2)*.72+(H(i)-.5)*.35;const zz=Math.min(z,.3-r*.6);FO.pose(i,x*(zz>-.6?1.12:1),Math.abs(Math.sin(t*(8+3*H(i,4))+i*1.7))*.24,zz,-x*.12,.13)}FO.montrer(40);
    const p=K[2];p.g.rotation.order='YXZ';const e=adouci((u-(T-.75))/.68);if(e>0)FO.pose(2,0,-50,0,0,0,.001);p.place(lerp((H(2)-.5)*.35*1.12,.02,e),0,lerp(.3,1.9,e),0);p.g.rotation.x=.16;p.jouer({[p.id]:1},t);p.tete(-.16,0,.1*Math.sin(t*5));p.mimique({clin:.92*cl(e*2.5),sourcils:.5},1);F.accent(p,{sourire:2*(1-e)});F.moue(p,.75*cl(e*1.6-.3));p.g.position.y=.02+1.62-p.posTete().y-.02+Math.abs(Math.sin(t*9))*.05*(1-e);cf.anime(u,[0,2.2,-.6],3);voir(PL,FO,cf,...(e>0?[p.g]:[]));const [x,y]=tr(t,.03);S.camera([x,1.62+y,zc],[x*.5,1.55+.06*e,0],44,.03*Math.sin(t*9));S.fond=cl((t-M.fin+.07)/.07);
    if(e<=.05)B.push(['BONNE ANNÉE !',540,360,540,760,elast(u/.35),{fond:'#ffe128',taille:112,rot:.04*Math.sin(t*16)}])}
 };
 const base=S.image;S.image=t=>{S.abo=null;S.fini=0;S.tut=null;S.fond=0;base(t);CI.position.set(S.cam.position.x,0,S.cam.position.z)};
 const nb=n=>String(n).replace(/\B(?=(\d{3})+$)/g,' ');
 const gros=(T,x,y,ta,c,k,r=0)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(k,k);g.font=`900 ${ta}px M9`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=ta*.26;g.strokeStyle='#111';g.strokeText(T,0,0);g.fillStyle=c;g.fillText(T,0,0);g.restore()};
 S.calque=t=>{const W=S.w,Hh=S.h;
  if(S.rouge){const u=t-M.err,k=.5*Math.exp(-u*1.2)+.18,q=g.createRadialGradient(W/2,Hh*.42,320,W/2,Hh*.42,1150);q.addColorStop(0,'rgba(255,20,20,0)');q.addColorStop(1,`rgba(255,20,20,${k})`);g.fillStyle=q;g.fillRect(0,0,W,Hh);g.save();g.translate(W/2,Hh*.42);g.fillStyle='rgba(255,255,255,.5)';for(let i=0;i<30;i++){const a=i/30*6.283+.1*H(Math.floor(t*15),i),r=620+130*H(i,Math.floor(t*15));g.beginPath();g.moveTo(Math.cos(a)*r,Math.sin(a)*r);g.lineTo(Math.cos(a-.018)*1400,Math.sin(a-.018)*1400);g.lineTo(Math.cos(a+.018)*1400,Math.sin(a+.018)*1400);g.fill()}g.restore()}
  for(const [d,c,i] of SM){const k=elast(d/.22)*(1-cl((d-.36)/.14));if(k>0)gros(i%3==1?'SMAAACK !':'SMACK !',540+c*(230+30*H(i)),[470,560,400][((i%3)+3)%3],i%3==1?98:t<M.file?124:104,['#ff5b9a','#ffe128','#ff8c1a','#7dffb0'][((i%4)+4)%4],k,c*.14)}
  if(S.tut!=null)gros('TUUUT !',540,1580,170,'#ffe128',elast(S.tut/.35)*(1+.04*Math.sin(t*50)),.05*Math.sin(t*22));
  for(const b of B)bulle(g,...b);
  if(compte!=null&&compte>0){const T=S.fini?'50 000 BISES':`BISE N° ${nb(compte)}`;g.save();g.font='900 62px M9';const w=g.measureText(T).width+84;g.translate(W/2,225);const z=1+.06*Math.max(0,...SM.map(x=>1-x[0]*5));g.scale(z,z);g.fillStyle='#111';g.beginPath();g.roundRect(-w/2-7,-57,w+14,114,57);g.fill();g.fillStyle=S.fini?'#2fbf5b':'#e0205a';g.beginPath();g.roundRect(-w/2,-50,w,100,50);g.fill();g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(T,0,4);g.restore()}
  if(S.abo!=null){const k=elast(S.abo/.45),p=1+.04*Math.sin(t*11);g.save();g.translate(W/2,330);g.scale(k*p,k*p);g.fillStyle='#111';g.beginPath();g.roundRect(-388,-93,776,186,93);g.fill();g.fillStyle='#fe2c55';g.beginPath();g.roundRect(-376,-81,752,162,81);g.fill();g.fillStyle='#fff';g.font='900 84px M9';g.textAlign='center';g.textBaseline='middle';g.fillText("+ ABONNE-TOI",0,6);g.restore()}
  const fl=M.coupes.map(c=>t-c).find(u=>u>=0&&u<.1);if(fl!=null){g.fillStyle=`rgba(255,255,255,${.38*(1-fl/.1)})`;g.fillRect(0,0,W,Hh)}
  sousTitres(g,mots,t,{y:1360})};
})}
