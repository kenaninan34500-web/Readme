// « J'arrive dans cinq minutes ». Temps cales sur tl.json (L = phrases, M = moments).
import {THREE,Perso,studio,sousTitres,bulle,cl,lerp,adouci,elast,hasard as H} from '/m/lib.js';
import * as D from '/m/decors.js';import * as F from '/m/fete.js';import * as P from '/m/parc.js';
export default async function(){const tl=await(await fetch('/ep/tl.json')).json(),{L,M,mots,env}=tl;window.DUR=tl.dur;const V=(...a)=>new THREE.Vector3(...a),X=4000;
const amp=t=>{const i=t*30,a=Math.floor(i);return a<0||a>=env.length-1?0:lerp(env[a],env[a+1],i-a)};
await studio(async S=>{const {scene:s,g}=S;const CI=D.ciel(s);s.fog=new THREE.Fog(0xcfe6f7,60,420);
 const PA=P.parc();s.add(PA);const HO=P.horloge();HO.position.set(-1.38,0,-1.0);s.add(HO);const VF=P.villeFutur(s);
 const SB=P.salleDeBain();SB.position.set(X,0,0);s.add(SB);const CM=P.chapeauMousse();s.add(CM);const CA=P.canard(1.15);s.add(CA);const TE=P.telephone(0x2b6fe0);s.add(TE);
 const EP=P.boules(s,34,P.mousseMat());
 const BU=P.boules(s,16,new THREE.MeshStandardMaterial({color:0xe8fbff,transparent:true,opacity:.35,roughness:.05}),2);BU.castShadow=false;
 const cree=async(n,a)=>{const p=await Perso.creer(n,a);s.add(p.g);return p};
 const he=await cree('Male_Adult_08',['m_idle_neutral_01','m_idle_nervous_01','m_cell_phone_talk_01']);
 const ke=await cree('Male_Adult_06',['m_cell_phone_talk_01','m_idle_neutral_01']);
 const A=[];for(const [n,a,b] of [['Female_Adult_01','f_idle_waiting_01','f_wave_01'],['Male_Adult_16','m_idle_waiting_01','m_wave_01'],['Business_Female_03','f_idle_waiting_01','f_cheer_01']]){const p=await cree(n,[a,b]);p.a=a;p.b=b;p.br=P.bronze(p);A.push(p)}
 const T=[];for(const [n,a,c] of [['Construction_Male_07','m_idle_neutral_01',0],['Business_Male_07','m_idle_neutral_01',0xf0d9a0],['Female_Adult_17','m_idle_neutral_01',0xffffff]]){const p=await cree(n,[a]);p.a=a;p.tel=P.telephone(0xd8dde2);s.add(p.tel);if(c){p.ch=P.chapeau(c,c==0xffffff?0x2f7fd2:0xe0402f);s.add(p.ch)}T.push(p)}
 const AX=[-.74,0,.74],KX=1.62;
 const RA=AX.map((_,i)=>P.racines(s,i*7+1));
 const SO=[P.socle('ILS ATTENDENT',2.3,.62,235)];SO[0].position.set(0,0,0);s.add(SO[0]);const SK=P.socle('KÉVIN',.72,.62,210);SK.position.set(KX,0,0);s.add(SK);
 const PI=[];for(let i=0;i<7;i++){const p=P.pigeon();s.add(p);PI.push(p)}
 const VO=[0xff3b5c,0xffd23b,0x3bb8ff,0x59d86a,0xc56bff,0xff8c2b].map(c=>P.voitureVolante(s,c));
 const NE=P.boules(s,240,new THREE.MeshStandardMaterial({color:0xffffff,roughness:.9,emissive:0x9fb6d0,emissiveIntensity:.2}),1);
 const EC=P.eclats(s,150);
 const tout=[PA,HO,VF,SB,CM,CA,TE,EP,BU,he.g,ke.g,...A.map(p=>p.g),...T.map(p=>p.g),...T.map(p=>p.tel),...T.filter(p=>p.ch).map(p=>p.ch),...RA,...SO,SK,...PI,...VO,NE,EC];const voir=(...x)=>{for(const o of tout)o.visible=x.includes(o)};
 const ag=A.map(p=>p.g),tr=(t,a)=>[(H(Math.floor(t*30),1)-.5)*a,(H(Math.floor(t*30),2)-.5)*a];let B=[],pil=null;
 // bain : personnage dans la mousse, telephone a l'oreille
 const bain=(p,t,mi,o={})=>{S.soleil(X,1,0,4,[2.4,5,6]);p.place(X+.02,-.6,-.06,o.r||0);p.jouer({m_cell_phone_talk_01:1},1.2+(o.t??t)*.5);p.g.updateMatrixWorld(true);
   const h=p.posTete(),c=o.main||'R',sg=c=='R'?-1:1;const cible=V(h.x+sg*.135,h.y+.0,h.z+.075);P.bras(p,c,cible,V(h.x+sg*.75,h.y-.45,h.z+.2));p.tete((o.hoche||0)-.2,o.tourne||0,(o.penche||0));p.mimique(mi,t+.7);
   const q=p.posTete();TE.position.set(q.x+sg*.112,q.y+.025,q.z+.045);TE.rotation.set(.2,Math.PI+sg*-.75,sg*.12);
   p.surTete(CM,.068,-.03);for(let i=0;i<34;i++){const a=i*2.4,r=.13+.17*H(i);EP.pose(i,X+.02+Math.cos(a)*r*1.15,.72+.1*H(i,1)+(r<.22?.07:0),-.04+Math.sin(a)*r*.75,.05+.035*H(i,2))}
   const u=t*1.3;CA.position.set(X+.37+.02*Math.sin(u),.765+.012*Math.sin(u*2.6),.2);CA.rotation.set(.06*Math.sin(u*2),-.55+.15*Math.sin(u),.08*Math.sin(u*2.3));CA.scale.setScalar(1.15);
   for(let i=0;i<16;i++){const v=(t*.35+H(i))%1;BU.pose(i,X+(H(i,1)-.5)*1.3+.05*Math.sin(t*2+i),.8+v*1.3,-.55+.35*H(i,2),.018+.03*H(i,3))}
   voir(SB,CM,CA,TE,EP,BU,p.g)};
 const statues=(on,y,t,fige=true)=>A.forEach((p,i)=>{p.br(on);p.place(AX[i],y,0,[.22,0,-.22][i]);p.jouer({[p.a]:1},fige?2+i*1.7:t+i)});
 const pigeons=(n,t)=>{const O=[[0,.13],[1,.13],[2,.13]];const L=[];for(let i=0;i<n;i++){const p=PI[i];if(i<3){const h=A[i].posTete();p.position.set(h.x+.01,h.y+.135,h.z-.01)}else p.position.set([-1.0,.38,1.02,1.62][i-3],.62,[.25,.28,.2,.05][i-3]);p.rotation.y=[.6,-.5,.3,1.2,-.7,.2,-.4][i]+.3*Math.sin(t*3+i*2);p.rotation.x=.35*Math.max(0,Math.sin(t*9+i*2));L.push(p)}return L};
 const volent=(t,loin=0)=>VO.map((v,i)=>{const d=i%2?1:-1,z=[-7,-9.5,-12,-15,-8,-18][i]-loin,W=6+Math.abs(z)*.35,p=((t*(.42+.09*(i%3))+H(i))%1)*2-1;v.position.set(d*p*W,[3.3,4.6,5.6,7.4,2.75,9][i]+.12*Math.sin(t*4+i),z);v.rotation.y=d>0?0:Math.PI;v.rotation.z=.05*Math.sin(t*3+i);return v});
 const muet=(p,x={})=>({plisse:.3,...x});
 S.image=t=>{B=[];pil=null;S.rouge=0;S.flash=0;S.env=null;S.hemi.intensity=1.75;S.sol.intensity=3.6;S.sol.color.set(0xfff0d6);S.hemi.color.set(0xdcecff);PA.ville.visible=true;A.forEach(p=>p.br(false));CI.rotation.y=0;
  if(t<M.amis){ // A : dans le bain, il ment
    const a=amp(t);bain(he,t,{sourire:.6,sourcils:.6+.3*Math.sin(t*6),bouche:cl(a*1.2)*.8,regardX:.25,clin:0},{tourne:.12,penche:.05*Math.sin(t*5),hoche:-.02});F.accent(he,{sourire:1.8});const k=adouci(t/M.amis);S.camera([X+.1,1.3-.03*k,2.0-.25*k],[X+.09,1.07,0],38,.015*Math.sin(t*3));
    const [x,y]=S.ecran(he.posTete().add(V(.13,.0,.1)));B.push(['JE SUIS\nEN ROUTE !',640,330,x,y-20,elast(t/.3+.45),{fond:'#ffe128',taille:104,rot:.03}])}
  else if(t<M.err){ // B : les amis attendent, les saisons passent, la neige tombe d'un coup
    const u=t-M.amis,T0=M.err-M.amis,a=u*2.6;const fl=M.neige-M.amis;S.soleil(0,1,0,5,[5*Math.cos(a+.8),6,3+3*Math.abs(Math.sin(a))]);HO.heure(1.7+u*u*3.2);
    A.forEach((p,i)=>{p.place(AX[i],0,0,[.2,0,-.2][i]);const w=u<.75?1:0;p.jouer({[p.a]:1-w,[p.b]:w},t*1.2+i);const n=cl((u-fl)*8);p.tete(.22*Math.exp(-Math.max(0,u-fl)*5)*n-.03,.0,0);if(n)p.mimique({triste:1,inquiet:.9,clin:.25,bouche:.0},1);else p.mimique(w?{sourire:1,sourcils:.8,bouche:.4}:{sourire:.2,inquiet:.5,regardX:[.6,-.6,-.6][i]},t+i);if(n)F.accent(p,{inquiet:1.4});else if(w)F.accent(p,{sourire:2.2})});
    const q=u-fl;for(let i=0;i<240;i++){const c=i%3,h=A[c].posTete(),cap=i<54,j=cap?i/54:(i-54)/186;const y0=5+2*H(i,8),d=cl((q+.28)/.28-.0*H(i));let x,y,z,r;if(cap){const w=i*2.4,rr=.14*Math.sqrt(1-j);x=h.x+Math.cos(w)*rr;z=h.z+Math.sin(w)*rr;y=h.y+.12+.17*j;r=.05+.03*H(i,1)}else{const w=i*2.4,k=H(i,2),rr=.12+.42*Math.sqrt(1-k)*(.7+.3*H(i,3));x=AX[c]+Math.cos(w)*rr;z=Math.sin(w)*rr*.8;y=k*1.18;r=.12+.09*H(i,4)}NE.pose(i,x,q<-.28?-60:q<0?lerp(y0,y,d*d):y,z,r,.85)}
    const [x,y]=q>0?tr(t,.07*Math.exp(-q*5)):[0,0];voir(PA,HO,...ag,NE);const k=adouci(u/T0);S.camera([.25+x,1.5+y,6.3-1.1*k],[-.05+x,1.42,0],38);
    pil='RETARD : '+(u<.45?'5 MINUTES':u<.9?'2 HEURES':q<0?'3 JOURS':'6 MOIS');if(u>.18&&u<fl-.2)B.push(['IL ARRIVE !',560,520,...S.ecran(A[1].posTete().add(V(.06,.13,0))),elast((u-.18)/.3),{taille:92}])}
  else if(t<M.un){ // C : pendant ce temps, il joue avec son canard
    const u=t-M.err,k=elast(u/.4),R=cl((u-.75)/.18);bain(he,t,R?{yeux:1,sourcils:1,etire:.4,bouche:.25}:{sourire:.9,plisse:.6,clin:.75,bouche:.15},{t:u*.6,tourne:-.28*(1-R),hoche:.12*(1-R)});F.accent(he,R?{yeux:3}:{sourire:2.4});
    CA.position.set(X+.27,.8+.1*Math.abs(Math.sin(u*7))*(1-R),.16);CA.rotation.set(0,-.7,.18*Math.sin(u*14)*(1-R));CA.scale.set(1.5*(1+.12*Math.sin(u*28)*(1-R)),1.5*(1-.14*Math.sin(u*28)*(1-R)),1.5);
    const [x,y]=tr(t,.04*Math.exp(-u*4));S.camera([X-.02+x,1.25+y,2.1-.62*k-.1*u],[X+.07,1.09,0],37,-.05*k);S.rouge=R*.9;pil='RETARD : 2 ANS';if(!R)B.push(['POUÊT !',790,480,...S.ecran(V(X+.3,1.03,.16)),elast(u/.25),{fond:'#7df0ff',taille:86,rot:.09}])}
  else if(t<M.deux){ // D : ils prennent racine
    const u=t-M.un,w=cl((t-M.racine)/1.05);S.soleil(0,1,0,5);HO.heure(u*3);A.forEach((p,i)=>{p.place(AX[i],0,0,[.15,0,-.15][i]);p.jouer({[p.a]:1},t*(1-.0*w)+i*2);p.tete(w>.05?.02:.0,[.25,-.2,-.3][i]*cl((t-M.racine)*4)*(1-cl((w-.7)*4)),0);p.mimique(w<.03?{triste:.6,inquiet:.7,plisse:.4}:{yeux:1,sourcils:1,inquiet:.8,bouche:.5*(1-w*.5),etire:.5},t+i);if(w>.03)F.accent(p,{yeux:3,inquiet:1.3});RA[i].anime(p,cl(w*1.15-.07*i),t)});
    voir(PA,HO,...ag,...RA.filter((_,i)=>w*1.15-.07*i>0),...pigeons(w>.85?2:0,t));if(w>.85)PI.slice(0,2).forEach((p,i)=>{const h=A[i*2].posTete();p.position.set(h.x+.02,h.y+.2+.7*(1-cl((w-.85)*7)),h.z+.12)});const k=adouci(u/(M.deux-M.un)),[x,y]=tr(t,.025*(w>0&&w<1?1:0));S.camera([-.7+.75*k+x,lerp(.75,1.35,k)+y,lerp(4.4,6.0,k)],[lerp(-.35,0,k),lerp(.9,1.38,k),0],38,-.03*(1-k));pil='RETARD : '+Math.round(lerp(3,40,w))+' ANS'}
  else if(t<M.trois){ // E : statues et touristes
    const u=t-M.deux,k=adouci(u/.5);S.soleil(.4,1,.5,6);statues(true,.62,t);A.forEach((p,i)=>p.mimique({triste:1,inquiet:1,clin:.35},1));
    T.forEach((p,i)=>{const e=1-Math.pow(1-cl((u-.12*i)/.45),3),x=[-.78,.24,1.2][i],z=[2.1,2.55,2.0][i];p.place(lerp(x*3.2,x,e),Math.abs(Math.sin(u*13+i))*.05*(1-e),z,Math.PI+[-.35,0,.4][i]);p.jouer({[p.a]:1},t+i);const h=p.posTete(),b=cl((u-.45-.1*i)*4),c=V(h.x*.86+.0,lerp(h.y-.45,h.y+.16,adouci(b)),h.z-.42);P.bras(p,'R',c.clone().add(V(.07,-.02,0)),V(h.x+.7,h.y-.7,h.z));P.bras(p,'L',c.clone().add(V(-.07,-.02,0)),V(h.x-.7,h.y-.7,h.z));p.tete(-.16*b,0,0);p.mimique({sourire:1},t);p.tel.position.copy(c).add(V(0,.045,-.02));p.tel.rotation.set(.1,0,Math.PI/2);if(p.ch)p.surTete(p.ch,.02,-.01)});
    const fs=[0,.32,.55,.95,1.25,1.5].map((d,i)=>[t-M.photo-d,i%3]);S.flash=Math.max(0,...fs.map(([d])=>d>=0&&d<.16?.42*(1-d/.16):0));S.eclairs=fs.filter(([d])=>d>=0&&d<.14).map(([d,i])=>[...S.ecran(T[i].tel.position),1-d/.14]);
    voir(PA,HO,...ag,...SO,SK,...T.map(p=>p.g),...T.map(p=>p.tel),...T.filter(p=>p.ch).map(p=>p.ch),...pigeons(3,t));S.camera([.55-.35*k,2.25,7.4-.55*k-.12*u],[.3,1.42,0],40);S.eclairs=fs.filter(([d])=>d>=0&&d<.14).map(([d,i])=>[...S.ecran(T[i].tel.position),1-d/.14]);pil='RETARD : 300 ANS';}
  else if(t<M.arrive){ // F : la ville du futur pousse
    const w=cl((t-M.trois-.1)/1.5),apr=t>=M.la;S.soleil(.4,1,.3,6);statues(true,.62,t);A.forEach((p,i)=>p.mimique({triste:1,inquiet:1,clin:.35},1));const u=t-M.trois,vv=volent(t);PA.ville.visible=w<.35;VF.pousse(w);
    const gz=t-M.vole-.15,z0=VO[4];if(gz>-.25&&gz<.75){z0.position.set(lerp(-5.5,6,cl((gz+.25)/1)),2.35,2.2);z0.rotation.set(.12,.12,-.05)}else if(!apr)z0.position.set(0,-50,0);
    voir(PA,VF,...ag,...SO,SK,...pigeons(7,t),...(w>.5?vv:[]));const k=adouci(u/(M.la-M.trois)),q=apr?adouci((t-M.la)/(M.arrive-M.la)):0,[x,y]=tr(t,(w<1?.03:0)+(gz>0&&gz<.4?.05:0));S.camera([.5+x,lerp(1.5,1.1,k)+y+.5*q,lerp(5.6,8.2,k)-2.3*q],[.35-.25*q,lerp(1.6,3.1,k)-1.35*q,0],lerp(40,46,k)-5*q,.02);pil='RETARD : '+Math.round(lerp(301,1000,w)).toString().replace(/\B(?=(\d{3})+$)/g,' ')+' ANS'}
  else if(t<M.manque){ // G : il arrive, mousse sur la tete
    const u=t-M.arrive,k=1-Math.pow(1-cl(u/.42),3),d=t-M.bouchons,a=d>-.05?amp(t):0;S.soleil(.3,1,1.6,5);statues(true,.62,t);A.forEach((p,i)=>p.mimique({triste:1,inquiet:1,clin:.35},1));VF.pousse(1);PA.ville.visible=false;const vv=volent(t);
    he.place(lerp(2.6,.28,k),.05*Math.abs(Math.sin(u*22))*(1-k),2.35,-.12-.6*(1-k));he.g.rotation.z=.22*(1-k)-.1*Math.sin(cl((u-.36)/.35)*Math.PI);he.jouer({m_idle_neutral_01:1},t*1.3);const h=he.posTete();P.bras(he,'L',V(h.x+.1,h.y-.36,h.z+.3),V(h.x+.5,h.y-.8,h.z));he.tete(-.04+.05*Math.sin(u*9)*cl(u*2),-.0,.12*cl(d*3));
    he.mimique(d>-.05?{sourire:.7,bouche:cl(a*1.2)*.8,sourcils:.9,inquiet:.5}:{bouche:.5,inquiet:.6,yeux:.4},t);F.accent(he,d>-.05?{sourire:2.1}:{});he.surTete(CM,.068,-.03);const m=he.os.Bip01_L_Hand.getWorldPosition(V());CA.position.set(m.x+.03,m.y+.02,m.z+.03);CA.rotation.set(0,-.4,.0);CA.scale.setScalar(1.25);
    voir(PA,VF,...ag,...SO,SK,...pigeons(7,t),...vv,he.g,CM,CA);const [x,y]=tr(t,.05*Math.exp(-Math.abs(u-.4)*7));S.camera([.12+x,1.72+y,4.75-.12*u],[.16,1.62,1.6],38,-.02);pil='RETARD : 1 000 ANS'}
  else if(t<M.vide){ // H : les statues se reveillent
    const u=t-M.manque,on=u<.12,[x,y]=tr(t,.09*Math.exp(-u*5));S.soleil(0,1.3,0,4);statues(on,.62,t,on);const a=amp(t);A.forEach((p,i)=>{if(!on){p.tete(.0,[.3,.0,-.3][i],.05*Math.sin(t*20)*Math.exp(-u*2));p.mimique(i==1?{yeux:1,sourcils:1,bouche:cl(a*1.2),inquiet:1}:{yeux:1,sourcils:1,bouche:.3},t);F.accent(p,{yeux:3})}else p.mimique({triste:1,inquiet:1},1)});EC.anime(u-.12,AX.map(q=>[q,.62,.1]));VF.pousse(1);PA.ville.visible=false;
    voir(PA,VF,...ag,...SO,SK,...volent(t,7),...(on?pigeons(3,t):[]),...(on?[]:[EC]));S.camera([.0+x,1.95+y,4.6-.5*adouci(u/.8)],[0,1.98,0],38)}
  else if(t<M.kevin){ // I : le socle vide de Kevin
    const u=t-M.vide,k=1-Math.pow(1-cl(u/.3),3);S.soleil(1.2,1,0,4);statues(false,.62,t,false);A.forEach((p,i)=>{p.tete(.1,.75*k,0);p.mimique({inquiet:1,sourcils:.7,bouche:.3,regardX:.7},t+i);F.accent(p,{yeux:2.4,inquiet:1.4})});VF.pousse(1);PA.ville.visible=false;const pg=pigeons(7,t).slice(6);
    voir(PA,VF,...ag,...SO,SK,...volent(t,7),...pg);S.camera([lerp(.4,1.6,k),1.45,lerp(4.2,3.75-.25*u,k)],[lerp(.1,1.4,k),1.15,0],38);const [x,y]=S.ecran(V(KX,1.45,0));S.trou=[x,y,elast((u-.12)/.35)]}
  else{ // J : Kevin est dans son bain
    const u=t-M.kevin,e=t-M.envoie,a=e<-.05?amp(t):0;bain(ke,t,e<0?{sourire:.6,sourcils:.7,bouche:cl(a*1.2)*.8}:{sourire:.8,sourcils:.8,clin:.0,plisse:.3},{t:Math.min(u,1.3),tourne:.12*(1-cl(e*5)),penche:.05*Math.sin(t*5)});F.accent(ke,{sourire:2.2});if(e>0)F.forme(ke,'AK_09_EyeBlinkLeft',cl(1-Math.abs(e-.45)*5)*1);
    const k=adouci(t>M.kevin?u/(M.fin-M.kevin):0);S.camera([X+.1,1.28,1.8+.22*k],[X+.09,1.07,0],38,.015*Math.sin(t*3));if(e<0){const [x,y]=S.ecran(ke.posTete().add(V(.13,0,.1)));B.push(['JE SUIS\nEN ROUTE !',640,330,x,y-20,elast(u/.3+.1),{fond:'#ffe128',taille:104,rot:.03}])}else S.env=e}
 };
 const base=S.image;S.image=t=>{S.trou=null;S.eclairs=[];base(t);CI.position.set(S.cam.position.x,0,S.cam.position.z)};
 S.calque=t=>{const W=S.w,Hh=S.h;
  if(S.rouge){const k=.4*S.rouge,q=g.createRadialGradient(W/2,Hh*.42,320,W/2,Hh*.42,1150);q.addColorStop(0,'rgba(255,20,20,0)');q.addColorStop(1,`rgba(255,20,20,${k})`);g.fillStyle=q;g.fillRect(0,0,W,Hh);g.save();g.translate(W/2,Hh*.42);g.fillStyle=`rgba(255,255,255,${.5*S.rouge})`;for(let i=0;i<30;i++){const a=i/30*6.283+.1*H(Math.floor(t*15),i),r=640+130*H(i,Math.floor(t*15));g.beginPath();g.moveTo(Math.cos(a)*r,Math.sin(a)*r);g.lineTo(Math.cos(a-.018)*1400,Math.sin(a-.018)*1400);g.lineTo(Math.cos(a+.018)*1400,Math.sin(a+.018)*1400);g.fill()}g.restore()}
  for(const [x,y,k] of S.eclairs){const q=g.createRadialGradient(x,y,0,x,y,330);q.addColorStop(0,`rgba(255,255,255,${k})`);q.addColorStop(.25,`rgba(255,255,230,${.7*k})`);q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(x-330,y-330,660,660)}
  if(S.flash){g.fillStyle=`rgba(255,255,255,${S.flash})`;g.fillRect(0,0,W,Hh)}
  if(S.trou&&S.trou[2]>0){const [x,y,k]=S.trou;g.save();g.translate(x,y);g.scale(k,k);g.font='900 330px M9';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.lineWidth=60;g.strokeStyle='#111';g.rotate(.06*Math.sin(t*12));g.strokeText('?',0,0);g.fillStyle='#ff3b30';g.fillText('?',0,0);g.restore()}
  for(const b of B)bulle(g,...b);
  if(pil){g.save();g.font='900 66px M9';const w=g.measureText(pil).width+90;g.translate(W/2,225);g.fillStyle='#111';g.beginPath();g.roundRect(-w/2-8,-63,w+16,126,63);g.fill();g.fillStyle='#e0205a';g.beginPath();g.roundRect(-w/2,-55,w,110,55);g.fill();g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(pil,0,4);g.restore()}
  if(S.env!=null){const k=elast(S.env/.35),p=1+.035*Math.sin(t*12);g.save();g.translate(W/2,330);g.scale(k*p,k*p);g.fillStyle='#111';g.beginPath();g.roundRect(-452,-143,904,286,90);g.fill();g.fillStyle='#fe2c55';g.beginPath();g.roundRect(-438,-129,876,258,80);g.fill();g.fillStyle='#fff';g.font='900 104px M9';g.textAlign='center';g.textBaseline='middle';g.fillText('ENVOIE ÇA À',0,-54);g.fillStyle='#ffe128';g.fillText('TON KÉVIN',-60,64);g.strokeStyle=g.fillStyle='#fff';g.lineWidth=20;g.lineCap='round';g.beginPath();g.moveTo(282,98);g.quadraticCurveTo(290,48,345,48);g.stroke();g.beginPath();g.moveTo(342,8);g.lineTo(402,50);g.lineTo(342,92);g.fill();g.restore()}
  const fl=M.coupes.map(c=>t-c).find(u=>u>=0&&u<.1);if(fl!=null){g.fillStyle=`rgba(255,255,255,${.38*(1-fl/.1)})`;g.fillRect(0,0,W,Hh)}
  sousTitres(g,mots,t,{y:1360})};
})}
