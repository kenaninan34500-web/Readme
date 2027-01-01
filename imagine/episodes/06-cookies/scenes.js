// « Les cookies ». Temps cales sur tl.json (L = phrases, M = moments).
import {THREE,Perso,studio,sousTitres,bulle,cl,lerp,adouci,elast,hasard as H} from '/m/lib.js';
import * as D from '/m/decors.js';import * as P from '/m/parc.js';import * as R from '/m/rue.js';import * as SL from '/m/salon.js';import {vis} from '/m/visage.js';
export default async function(){const tl=await(await fetch('/ep/tl.json')).json(),{L,M,mots}=tl;window.DUR=tl.dur;const V=(...a)=>new THREE.Vector3(...a),X=4000;
await studio(async S=>{const {scene:s,g}=S;const CI=D.ciel(s);s.fog=new THREE.Fog(0xcfe6f7,45,300);
 const SA=SL.salon();s.add(SA);const SB=P.salleDeBain();SB.position.set(X,0,0);s.add(SB);const PA=P.parc();s.add(PA);
 const TE=P.telephone(0x15181c);s.add(TE);const CM=P.chapeauMousse(),CM2=P.chapeauMousse();s.add(CM,CM2);const DU=P.canard(1.15),DU2=P.canard(1.3);s.add(DU,DU2);
 const C=[{},{pied:0x2f7fd2},{valise:1,pied:0xffc93c},{lunettes:1,dossier:1},{pied:0x43b75a},{pied:0x8e5bd0},{tuba:1},{pied:0xff8c2b}].map((o,i)=>{const c=SL.cookie(i*1.3+.4,o);s.add(c);return c});
 const PL=SL.pluie(s,110),LA=SL.lait(s),RAD=new THREE.Group();s.add(RAD);const ra=SL.pluie(RAD,1);ra.pose(0,[0,0,0],[-Math.PI/2,0,.5],.95);
 const MI=P.eclats(s,220,[0xd9964e,0xe8b06a,0x4a2413,0xb87434]);
 const he=await Perso.creer('Male_Adult_08',['m_idle_neutral_01','m_idle_nervous_01','m_cheer_01','m_run_neutral_01','m_sit_chair_breathe_01']);R.surPlace(he);he.g.rotation.order='YXZ';s.add(he.g);
 const tout=[SA,SB,PA,TE,CM,CM2,DU,DU2,...C,PL,LA,RAD,MI,he.g];const voir=(...x)=>{for(const o of tout)o.visible=x.includes(o)};let B=[];
 const tr=(t,a)=>[(H(Math.floor(t*30),1)-.5)*a,(H(Math.floor(t*30),2)-.5)*a];
 // assis sur le canape, telephone dans la main droite
 const assis=(t,o={})=>{he.g.position.set(0,.06+(o.saut||0),.1);he.g.rotation.set(0,o.r||0,0);he.jouer({m_sit_chair_breathe_01:1},t);const h=he.posTete();const c=V(h.x-.17,h.y-.36+(o.haut||0),h.z+.36);if(o.libre){P.bras(he,'R',V(h.x-.36,h.y+.02,h.z+.16),V(h.x-.8,h.y-.5,h.z));P.bras(he,'L',V(h.x+.36,h.y+.02,h.z+.16),V(h.x+.8,h.y-.5,h.z));TE.visible=false}
   else{P.bras(he,'R',c,V(h.x-.5,h.y-.75,h.z+.1));P.bras(he,'L',V(h.x+.2,h.y-.55,h.z+.34),V(h.x+.5,h.y-.6,h.z+.05));TE.position.set(c.x+.02,c.y+.075,c.z+.05);TE.rotation.set(.5,Math.PI+.25,0)}};
 const interieur=(k=1)=>{S.soleil(0,1,0,4.2,[1.6,5,6.5]);S.sol.intensity=2.9;S.hemi.intensity=2.0};
 const CAM=[[.12,1.5,2.6],[.02,1.2,-.3],43];
 // cookies qui tombent : [temps, x, z, R, y pose, ry]
 const choc=t=>{let e=0;for(const a of A0)if(t>a[0])e+=Math.exp(-(t-a[0])*8);return e};
 const QI=[0,1,5,4],A0=[[.42,.47,.12,.25,.47,-.3],[.82,-.47,.12,.25,.47,.3],[1.22,.02,-.62,.5,.35,0],[1.62,.42,.95,.27,0,-.3]];
 const tombe=(t,liste,hum='joie')=>liste.forEach(([a,x,z,r,y,ry],i)=>{const u=t-a,f=u<0?4.5*Math.pow(Math.min(1,-u/.3),1.3):.22*Math.abs(Math.sin(u*11))*Math.exp(-u*6);const c=C[QI[i]];if(u<-.3){c.visible=false;return}c.pose(x,y+f,z,r,ry,t,{humeur:hum,parle:u>.1,bras:u<.35?2.3:.6,rz:u<0?u*4:0})});
 const miettes=(u,O)=>MI.anime(u,O);
 const nuee=(t,t0)=>{for(let i=0;i<110;i++){const a=t0+.9*H(i,7)*.9-.35,x=(H(i,1)-.5)*3.4,z=-2.9+4.3*H(i,2),r=.15+.17*H(i,3),d=Math.hypot(x/.95,(z-.05)/.75);const pile=.06+.5*H(i,4)*cl(1.5-Math.abs(x)*.25)*(z<-.5?1.2:.5),xx=d<1?x+Math.sign(x||1)*.95:x,u=t-a,y=u<0?5*-u/.45:.3*Math.abs(Math.sin(u*9))*Math.exp(-u*5);if(u<-.45){PL.pose(i,[0,-60,0],[0,0,0],.001);continue}const k=cl(u*5+1);PL.pose(i,[xx,pile+y,z],[lerp(H(i,5)*6+u*6,-1.35+.5*H(i,5),k),lerp(u*5,.5*(H(i,6)-.5),k),H(i,8)*6],r)}};
 S.image=t=>{B=[];S.fen=null;S.comp='';S.cta=null;S.rouge=0;S.sol.color.set(0xfff0d6);S.sol.intensity=3.5;S.hemi.intensity=1.85;SA.porte(0);SA.canape.visible=true;MI.visible=false;
  if(t<M.err){ // A : il accepte, les cookies tombent du plafond
    interieur();voir(SA,TE,he.g);assis(t,{saut:.05*choc(t)});for(const c of C)c.visible=false;tombe(t,A0);vis(he,t,[[-1,'joie'],[.45,'surprise'],[1.2,'panique']],{force:1.2,regard:t<.42?[-.2,-.5]:[.5-1*(t>.82),0]});
    const e=choc(t),[x,y]=tr(t,.09*e),k=adouci(t/M.err);S.camera([CAM[0][0]+x,CAM[0][1]+y+.05*k,CAM[0][2]+.45*k],CAM[1],CAM[2],.02*e);const m=A0.filter(a=>t>a[0]).at(-1);if(m){MI.visible=true;miettes(t-m[0]+.02,[[m[1],m[4]-.3,m[2]+.1]])}
    const n=A0.filter(a=>t>a[0]).length;S.comp=n?`COOKIES : ${n}`:'';S.fen={titre:'ACCEPTER\nLES COOKIES ?',b:[['REFUSER','#9aa3ad'],['TOUT ACCEPTER','#1f9d55']],k:t<.34?1:1-cl((t-.34)/.1),appui:[1,cl(t/.16)]};
    if(t>.5)B.push(['SALUT !',790,430,...S.ecran(V(.47,1.15,.15)),elast((t-.5)/.25)*(t<1.2?1:0),{taille:96,fond:'#ffe128',rot:.06}]);if(t>1.28)B.push(['ON EST LÀ !',520,430,...S.ecran(V(.02,1.75,-.55)),elast((t-1.28)/.25),{taille:104,rot:-.04}])}
  else if(t<M.un){ // B : deluge
    const u=t-M.err,d=M.un-M.err;interieur();voir(SA,he.g,PL,TE);assis(t,{libre:1,saut:.03*Math.abs(Math.sin(t*14))});he.tete(0,0,0);vis(he,t,[[0,'surprise'],[M.err+.5,'panique']],{force:1.2});tombe(t,A0);nuee(t,M.err);const k=adouci(u/d),[x,y]=tr(t,.05);S.camera([.25+x,1.75+.35*k+y,3.1+1.1*k],[.05,.95,-.5],47,.03*Math.sin(t*4));S.rouge=.5;S.comp=`COOKIES : ${Math.round(4+3996*Math.pow(u/d,2)).toLocaleString('fr-FR').replace(/\s/g,' ')}`}
  else if(t<M.deux){ // C : ils entrent par la porte avec leurs valises
    const u=t-M.un;interieur();voir(SA,he.g,TE);assis(t,{});SA.porte(1.75*elast(cl(u/.35)));vis(he,t,[[0,'surprise'],[M.un+.9,'peur']],{force:1.2,regard:[.55,.1]});he.tete(0,.35*cl(u*3),0);
    [2,0,4,1,5,7].forEach((c,i)=>{const z=-3.7-.85*i+1.5*u+(i?0:.25),x=z<-2.9?.8:lerp(.8,[.62,-.55,.95,-.9,.35,.9][i],adouci((z+2.9)/1.9));C[c].pose(x,.5*adouci((Math.min(z,-.75)+1.9)/1),Math.min(z,-.75),[.5,.4,.45,.4,.45,.4][i],0,t,{marche:11,parle:1,bras:i%2?2.2:.6})});
    const k=adouci(u/1.8);S.camera([.38,2.1,2.9-.3*k],[.42,.95,-1.6],46);S.comp='COOKIES : 4 000';if(u<1)B.push(["C'EST ICI ?",400,420,...S.ecran(C[2].position.clone().add(V(0,.3,0))),elast((u-.25)/.25),{taille:92,fond:'#ffe128',rot:-.05}]);if(u>1)B.push(['ON RESTE\nDIX ANS !',800,500,...S.ecran(C[4].position.clone().add(V(0,.3,0))),elast((u-1)/.25),{taille:76,rot:.05}])}
  else if(t<M.trois){ // D : ils savent tout
    const u=t-M.deux;interieur();voir(SA,he.g,TE);assis(t,{});vis(he,t,[[0,'peur'],[M.deux+.55,'gene']],{force:1.3,regard:[.3*Math.sign(Math.sin(t*4)),0]});C[3].pose(.4,.74,-.34,.28,-.28,t,{humeur:'malin',parle:1,rz:-.08});C[0].pose(-.42,.72,-.34,.28,.3,t,{humeur:'malin',parle:u>1,bras:1.9,rz:.08});C[1].pose(.0,1.16,-.5,.27,0,t,{humeur:'joie',parle:1,bras:2.3});
    const k=adouci(u/2);S.camera([.03,1.42,2.15-.3*k],[.01,1.2,-.3],41,.03*Math.sin(t*2));S.comp='ILS SAVENT TOUT';B.push(['TON CODE,\nC’EST 1234 !',745,420,...S.ecran(V(.42,1.45,-.25)),elast((u-.15)/.25)*(u<1.15?1:0),{taille:80,fond:'#ffe128',rot:.05}]);if(u>1.1)B.push(['TU DORS AVEC\nUN DOUDOU !',400,420,...S.ecran(V(-.4,1.42,-.25)),elast((u-1.1)/.25),{taille:82,rot:-.05}])}
  else if(t<M.parc){ // E1 : dans le bain
    const u=t-M.trois;S.soleil(X,1,0,4,[2.4,5,6]);voir(SB,CM,CM2,DU,he.g);he.g.position.set(X-.12,-.6,-.06);he.g.rotation.set(0,0,0);he.jouer({m_idle_neutral_01:1},t);vis(he,t,[[0,'calme'],[M.trois+.3,'panique']],{force:1.25,regard:[.6,0]});he.surTete(CM,.068,-.03);C[0].pose(X+.38,.52,-.02,.22,-.25,t,{parle:1,bras:2.3});CM2.position.copy(C[0].position).add(V(0,.1,0));CM2.scale.setScalar(.9);CM2.rotation.set(0,0,0);
    [[1,-.62,.66,.3],[4,.06,.95,.3],[5,.72,.7,.3]].forEach(([c,x,y,r],i)=>{const k=elast(cl((u-.1*i)/.3));C[c].pose(X+x,y-1.1*(1-k),-.66,r,-x*.3,t,{parle:1,bras:1.8})});DU.position.set(X+.06,.79,.24);DU.rotation.set(0,-.4,.08*Math.sin(t*6));const [x,y]=tr(t,.01);S.camera([X+.06+x,1.5+y,2.35-.12*u],[X+.04,1.16,0],42);S.comp='ILS TE SUIVENT';B.push(['TU FROTTES\nMAL !',715,420,...S.ecran(C[0].position.clone().add(V(0,.25,.1))),elast((u-.25)/.22),{taille:88,fond:'#7df0ff',rot:.05}])}
  else if(t<M.la){ // E2 : dans le parc
    const u=t-M.parc,z=-9+3.4*u;S.soleil(.4,1,z,6,[2.4,5.5,6]);voir(PA,he.g);he.g.position.set(.4,0,z);he.g.rotation.set(0,0,0);he.jouer({m_run_neutral_01:1},t*1.15);vis(he,t,'panique',{force:1.2});C.forEach((c,i)=>{const r=Math.floor(i/3);c.pose(.4+((i%3)-1)*(.72+.18*r)+(r%2?.3:0),0,z-1.0-1.05*r-.2*(i%2),.42+.13*r,0,t,{marche:16,parle:1,bras:2.4})});const [x,y]=tr(t,.045);S.camera([.62+x,1.25+y,z+2.75],[.4,1.3,z-.4],48,.05*Math.sin(t*8));S.comp='ILS TE SUIVENT';B.push(['ATTENDS-NOUS !',540,410,...S.ecran(C[2].position.clone().add(V(0,.3,0))),elast(u/.22),{taille:96,rot:-.03}])}
  else if(t<M.non){ // F : tout refuser
    const u=t-M.la,f=t-M.refus-.12;interieur();voir(SA,he.g,TE,...(f>0?[MI]:[]));assis(t,{});vis(he,t,[[0,'colere'],[M.refus+.3,'joie'],[M.refus+.75,'malin']],{force:1.2,regard:f<0?[-.2,-.4]:null});const PO=[[1,.47,.12,.25,.47,-.3],[4,-.47,.12,.25,.47,.3],[0,.02,-.62,.5,.35,0],[5,.58,.95,.27,0,-.35],[7,-.58,.95,.27,0,.35]];
    PO.forEach(([c,x,z,r,y,ry],i)=>{const q=f-.07*i;if(q>0){C[c].visible=false;return}const gonf=1+.18*cl(1+q*6);C[c].pose(x,y,z,r*gonf,ry,t,{humeur:t>M.refus-.55?'triste':'joie',parle:t<M.refus-.55,rz:t>M.refus-.3?.06*Math.sin(t*50):0})});
    if(f>0)miettes(f*1.15,PO.map(([c,x,z,r,y])=>[x,y+r*1.3-.7,z+.1]));const e=f>0?Math.exp(-f*4):0,[x,y]=tr(t,.09*e),k=adouci(u/1.5);S.camera([CAM[0][0]+x,CAM[0][1]+.05+y,3.0-.35*k],CAM[1],CAM[2]);S.comp=f>.1?'COOKIES : 0':'COOKIES : 4 000';S.fen={titre:'ET MAINTENANT ?',b:[['TOUT REFUSER','#e0303c'],['GARDER','#9aa3ad']],k:f<0?elast(u/.3):1-cl((f-.02)/.12),appui:[0,cl((t-M.refus+.45)/.5)]};if(f>.25)B.push(['OUF…',330,430,...S.ecran(he.posTete().add(V(-.06,.02,.1))),elast((f-.25)/.25),{taille:104,rot:-.05}])}
  else if(t<M.cta){ // G : le lait
    const u=t-M.non,f=t-M.lait;interieur();voir(SA,he.g,TE,...(f>0?[LA]:[]));assis(t,{libre:f>.25});vis(he,t,[[0,'doute'],[M.non+.35,'surprise'],[M.lait+.1,'panique']],{force:1.25,regard:f<0?[-.2,-.4]:null});if(f>0){SA.porte(2.2*cl(f/.12));LA.vague(-3.3+2.75*Math.pow(f/(M.cta-M.lait),1.15),1.75,t)}const [x,y]=tr(t,f>0?.06+.08*f:0),k=adouci(f/.4);S.camera([CAM[0][0]+.1*k+x,CAM[0][1]+.25*k+y,CAM[0][2]+.45*k],[.04*k,1.02+.18*k,-.3],lerp(42,45,k));S.comp=f>0?'LAIT : 4 000 LITRES':'';S.rouge=f>0?.5:0;
    S.fen={titre:'ACCEPTER\nLE LAIT ?',b:[['OUI','#1f9d55'],['OUI AUSSI','#1f6fd0']],k:f<0?elast(u/.25):1-cl((f-.05)/.12),appui:[1,cl((t-M.lait+.4)/.3)]};if(f>.2)B.push(['SPLAAASH !',540,420,...S.ecran(V(.5,1.8,-2)),elast((f-.2)/.2),{taille:120,fond:'#7df0ff',rot:-.05}])}
  else{ // H : radeau sur un cookie, mer de lait
    const u=t-M.cta,h=1.0;interieur();voir(SA,LA,RAD,he.g,DU2);SA.canape.visible=false;SA.porte(1.75);LA.mer(h,t);const w=Math.sin(t*2.6),yy=h+.1+.05*w;RAD.position.set(0,yy,-.3);RAD.rotation.set(.05*Math.sin(t*2.1),.1*Math.sin(t),.05*w);he.g.position.set(0,yy-.27,.6);he.g.rotation.set(0,0,.03*w);he.jouer({m_sit_chair_breathe_01:1},t);const hh=he.posTete();P.bras(he,'L',hh.clone().add(V(.42+.08*Math.sin(t*11),.22,.1)),hh.clone().add(V(.7,-.4,0)));P.bras(he,'R',hh.clone().add(V(-.3,-.52,.25)),hh.clone().add(V(-.6,-.5,-.1)));vis(he,t,[[0,'fourire'],[M.cta+.8,'joie']],{force:1.15,mots:mots.filter(m=>m.l==7)});
    C[6].pose(-.47,h-.2+.05*Math.sin(t*3),1.12,.19,.3,t,{nage:1,parle:1,bras:2.2,rz:.1*Math.sin(t*4)});C[1].pose(.5,h-.2+.05*Math.sin(t*3+2),1.1,.18,-.3,t,{nage:1,bras:2.3,rz:-.1*Math.sin(t*4+1)});C[4].pose(.5,h-.2+.05*Math.sin(t*3+1),-1.3,.36,-.15,t,{nage:1,bras:2.3});DU2.position.set(.02+.05*w,h+.0+.03*Math.sin(t*3+1),.98);DU2.rotation.set(0,-.5+.2*w,.1*w);
    const k=adouci(u/(M.fin-M.cta));S.camera([.1,2.05-.05*k,3.55-.2*k],[.0,1.8,-.3],44,.025*w);const r=t-(M.fin-.3);S.cta=r>0?null:u;if(r>0)S.fen={titre:'ACCEPTER\nLES COOKIES ?',b:[['REFUSER','#9aa3ad'],['TOUT ACCEPTER','#1f9d55']],k:elast(r/.25)}}
 };
 const base=S.image;S.image=t=>{for(const c of C)c.visible=false;base(t);CI.position.set(S.cam.position.x,0,S.cam.position.z)};
 const voir0=voir;
 S.calque=t=>{const W=S.w,Hh=S.h;
  if(S.rouge){const q=g.createRadialGradient(W/2,Hh*.42,420,W/2,Hh*.42,1150);q.addColorStop(0,'rgba(255,20,20,0)');q.addColorStop(1,`rgba(255,20,20,${.34*S.rouge})`);g.fillStyle=q;g.fillRect(0,0,W,Hh)}
  for(const b of B)bulle(g,...b);
  if(S.comp){const tx=S.comp,p=1+.03*Math.max(0,Math.sin(t*9));g.save();let T=70;g.font=`900 ${T}px M9`;const w=g.measureText(tx).width+100;g.translate(W/2,205);g.scale(p,p);g.fillStyle='#111';g.beginPath();g.roundRect(-w/2-8,-66,w+16,132,66);g.fill();g.fillStyle=/LAIT/.test(tx)?'#1f6fd0':/: 0/.test(tx)?'#1f9d55':'#b5561a';g.beginPath();g.roundRect(-w/2,-58,w,116,58);g.fill();g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(tx,0,4);g.restore()}
  if(S.fen)SL.fenetre(g,W,S.fen);
  if(S.cta!=null){const k=elast((S.cta+.03)/.35),p=1+.03*Math.sin(t*12);g.save();g.translate(W/2,340);g.scale(k*p,k*p);g.fillStyle='#111';g.beginPath();g.roundRect(-462,-153,924,306,90);g.fill();g.fillStyle='#fe2c55';g.beginPath();g.roundRect(-448,-139,896,278,80);g.fill();g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.font='900 118px M9';g.fillText('ABONNE-TOI',0,-50);g.fillStyle='#ffe128';g.font='900 66px M9';g.fillText('GARANTI SANS COOKIES',0,66);g.restore()}
  const fl=M.coupes.map(c=>t-c).find(u=>u>=0&&u<.1);if(fl!=null){g.fillStyle=`rgba(255,255,255,${.3*(1-fl/.1)})`;g.fillRect(0,0,W,Hh)}
  sousTitres(g,mots,t,{y:1400,taille:100})};
})}
