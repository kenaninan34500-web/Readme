// « Trop loin ». Temps cales sur tl.json (L = phrases, M = moments).
import {THREE,Perso,studio,sousTitres,bulle,cl,lerp,adouci,elast,hasard as H} from '/m/lib.js';
import * as D from '/m/decors.js';import * as P from '/m/parc.js';import * as F from '/m/fete.js';import * as R from '/m/rue.js';import {vis} from '/m/visage.js';
export default async function(){const tl=await(await fetch('/ep/tl.json')).json(),{L,M,mots}=tl;window.DUR=tl.dur;const V=(...a)=>new THREE.Vector3(...a),pi=Math.PI;
await studio(async S=>{const {scene:s,g}=S;const CI=D.ciel(s);s.fog=new THREE.Fog(0xcfe6f7,45,230);
 const RU=R.rue();s.add(RU);const E=R.entree();s.add(E);
 const HO=P.horloge();HO.position.set(.95,0,-4.2);s.add(HO);
 const BA=D.banderole(s,'RETRAITE !',0,2.95,-2.2,2.5);
 BA.castShadow=false;const cf=D.confettis(s,300);const NE=P.boules(s,160,P.mousseMat(),1),FE=P.boules(s,120,new THREE.MeshStandardMaterial({color:0xff8a2b,roughness:.8}),0);NE.castShadow=FE.castShadow=false;
 const PG=P.pigeon();s.add(PG);
 const CA=[0,1,2,3,4,5,6,7].map(i=>{const c=P.canard();c.scale.setScalar(i?2.6+.5*H(i):6.2);s.add(c);return c});
 const cree=async(n,a)=>{const p=await Perso.creer(n,a);R.surPlace(p);p.g.rotation.order='YXZ';return p};
 const he=await cree('Male_Adult_08',['m_idle_neutral_01','m_idle_nervous_01','m_cheer_01','m_run_slow_01','m_run_neutral_01']),vx=await cree('Business_Male_07',['m_run_slow_01']),je=await cree('Male_Adult_06',['m_idle_neutral_01']);
 for(const p of[he,vx,je])s.add(p.g);
 const KB=[];for(const [n,a] of[['Male_Adult_16','m_run_fast_01'],['Female_Adult_01','f_run_fast_01'],['Construction_Male_07','m_run_neutral_01'],['Business_Female_03','f_run_fast_01'],['Medical_Male_03','m_run_fast_01']]){const fe=n.includes('Female');KB.push([await Perso.creer(n,[a,fe?'f_cheer_01':'m_cheer_01']),a])}
 const CO=R.coureurs(s,KB,34);
 const FO=F.foule(s,KB.map(([p],i)=>[p,i==1||i==3?'f_cheer_01':'m_cheer_01',1+i*.5,{sourire:1,sourcils:.7,bouche:.4}]),15);
 const VH=F.visageBise(he),VV=F.visageBise(vx),B1=F.barbe(s),B2=F.barbe(s);VV.etat(0,1,0);
 let B=[];const tout=[RU,E,HO,BA,cf,NE,FE,PG,...CA,he.g,vx.g,je.g,CO,FO,B1,B2];const voir=(...x)=>{for(const o of tout)o.visible=x.includes(o)};
 const tr=(t,a)=>[(H(Math.floor(t*30),1)-.5)*a,(H(Math.floor(t*30),2)-.5)*a];
 const A1=1.47;
 // p tient la porte (main droite sur la poignee)
 const tient=(p,t,o={})=>{const a=o.porte??A1;E.porte(a);const c=E.poignee(1.12,-.1);p.g.position.set(c.x+.36,0,c.z+.42);p.g.rotation.set(0,(o.r??.3)+(o.sec||0)*.12*Math.sin(t*23),(o.sec||0)*.05*Math.sin(t*19));p.jouer({[o.a||'m_idle_neutral_01']:1},t*(o.v??1));P.bras(p,'R',c,V(c.x-.2,.75,c.z+.5))};
 // barbu qui court au loin
 const court=(p,x,z,r,t,an='m_run_slow_01')=>{p.g.position.set(x,0,z);p.g.rotation.set(0,r,0);p.jouer({[an]:1},t)};
 E.sortie.visible=false;const CAM=[[.5,1.56,3.35],[-.03,1.36,-1],41];
 const ruelle=(z,z2)=>S.soleil(0,1,z,z2||4,[2.2,5.5,6]);
 // flot de coureurs : tete du flot a la position zf
 const flot=(t,n,zf,v,long=34,o={})=>{CO.debut();for(let i=0;i<n;i++){let z=zf-(i/n)*long-1.2*H(i,4);if(o.boucle){const L0=long+5;z=5-((((zf-z)-v*t)%L0)+L0)%L0;if(z>zf+v*(o.u||0))continue}if(z>3.4||z<-60)continue;const w=(H(i,1)-.5)*(o.large||4.2),k=adouci((z+7)/6),x=lerp(w,.24+.3*H(i,2),k),x2=lerp(x,1.9,adouci((z-.2)/2));CO.pose(i,x2,.03*Math.abs(Math.sin(t*9+i)),z,z>.2?.55:(k>.02&&k<.98?-(w-.4)*.18:0),t)}CO.fin()};
 const plume=(p,Ba,l,t)=>Ba.anime(p,l,t);
 S.image=t=>{B=[];S.rouge=0;S.flash=0;S.cta=null;S.fl=0;S.comp='';S.sol.color.set(0xfff0d6);S.sol.intensity=3.5;S.hemi.intensity=1.85;S.hemi.color.set(0xdcecff);he.g.scale.setScalar(1);E.fond.visible=true;
  if(t<M.err){ // A : il tient la porte ; coup de zoom sur celui qui est trop loin
    const z=t>M.zoom&&t<M.err?elast(cl((t-M.zoom)/.35)):0;ruelle(-1);tient(he,t,{porte:A1-.3*Math.exp(-t*9)});vis(he,t,[[-1,'joie'],[M.zoom-.05,'doute']],{force:1.5,regard:[-.3,0],tete:.7});he.tete(0,-.1,0);VH.etat(0,0,0);
    court(vx,1.3,-33+1.0*t,-.02,t*.8);vis(vx,t,'joie',{force:1.2,tete:.4});plume(vx,B2,.75,t*3);voir(RU,E,he.g,vx.g,B2);const h=vx.posTete();
    const c=V(...CAM[0]),l=V(...CAM[1]).lerp(V(h.x,h.y-.3,h.z),z);S.camera([c.x,c.y,c.z-.16*t],[l.x,l.y,l.z],lerp(41,4.6,z),0);S.comp=`${(3+t*1.4).toFixed(0)} SECONDES`;
    if(!z){const e=S.ecran(h.clone().add(V(0,.35,0)));B.push(["J'ARRIVE !",700,420,e[0],e[1],elast(t/.3+.75),{taille:92,rot:.03}]);S.fl=e}
    else B.push(["J'ARRIVE !",560,390,...S.ecran(h.clone().add(V(0,.16,0))),z,{taille:120,rot:-.04}])}
  else if(t<M.un){ // B : toute la rue arrive derriere lui
    const u=t-M.err,d=M.un-M.err,k=elast(u/.4);ruelle(-1);tient(he,t,{a:'m_idle_nervous_01'});vis(he,t,[[0,'surprise'],[M.err+.55,'panique']],{force:1.15,regard:[-.1,0]});flot(t,34,lerp(-30,-3.5,Math.pow(u/d,.85)),0,22,{large:6});voir(RU,E,he.g,CO);const [x,y]=tr(t,.03+.04*u);S.camera([.5+x,1.58+y,3.3-.5*k],[.0,1.38,-1],43,.05*k);S.rouge=.7;S.comp='2 MINUTES';B.push(['MOI AUSSI !',330,400,...S.ecran(V(-.9,1.9,-14)),elast((u-.15)/.3),{fond:'#ffe128',taille:84,rot:-.06}]);B.push(['ATTENDS !',790,560,...S.ecran(V(1.2,1.9,-12)),elast((u-.6)/.3),{fond:'#7df0ff',taille:78,rot:.06}])}
  else if(t<M.canards){ // C : le flot passe, il est secoue
    const u=t-M.un;ruelle(-.5,5);const q=Math.abs(Math.sin(u*8.5));tient(he,t,{a:'m_idle_nervous_01',sec:1,porte:A1+.05*Math.sin(t*21)});he.tete(0,.25*Math.sin(t*13),.12*Math.sin(t*17));vis(he,t,[[0,'panique'],[M.un+1.1,'peur']],{force:1.15});flot(t,34,-3.5,6.2,24,{boucle:1,u});voir(RU,E,he.g,CO);const [x,y]=tr(t,.045);S.camera([.42+x,1.56+y,3.5+.35*cl(u)],[-.05,1.36,-1],46,.03*Math.sin(t*6));S.comp='6 HEURES';[['MERCI !',260,420,-.1],['MERCI !',800,500,.08],['PARDON !',330,620,.05],['MERCI !',790,380,-.05]].forEach(([w,x,y,r],i)=>{const e=u-.25-.42*i;if(e>0&&e<.8)B.push([w,x,y,x<540?x+120:x-100,y+170,elast(e/.25),{taille:74,rot:r,fond:['#fff','#ffe128','#7df0ff','#fff'][i]}])})}
  else if(t<M.quarante){ // D : les canards
    const u=t-M.canards;ruelle(0,4);tient(he,t,{a:'m_idle_nervous_01',v:.6});he.tete(.3,-.28,0);vis(he,t,[[0,'surprise'],[M.canards+.9,'doute']],{force:1.2,regard:[-.5,-.6],tete:.4});CA.forEach((c,i)=>{const z=-1.6-(i?1.15+i*.62:0)+u*1.75,x=i?.28+.16*Math.sin(i*2.2):.3,w=Math.sin(t*11+i*1.4),k=adouci((z-.6)/2);c.position.set(lerp(x,1.1,k),.05*Math.abs(w)*c.scale.x/2.6,z);c.rotation.set(0,.5*k,.16*w)});voir(RU,E,he.g,...CA);const k=adouci(u/(M.quarante-M.canards));S.camera([.62-.1*k,1.15,3.75],[-.02,1.1,-1],46,-.02);S.comp='12 JOURS';const e=S.ecran(V(CA[0].position.x,1.0,CA[0].position.z));if(u>.15&&u<1.15)B.push(['COIN !',790,470,e[0]+20,e[1],elast((u-.15)/.25),{taille:112,fond:'#ffe128',rot:.06}]);if(u>1)B.push(['COIN COIN !',300,330,360,500,elast((u-1)/.25),{taille:70,rot:-.05}])}
  else if(t<M.la){ // E : quarante ans passent
    const u=t-M.quarante,d=M.la-M.quarante,q=cl((t-M.pousse)/(d-(M.pousse-M.quarante)-.25)),a=u*6;ruelle(-.6,3);S.sol.position.x+=9*Math.cos(a);const n=.5+.5*Math.sin(u*13);S.sol.color.setHSL(.07+.03*n,.9,.58+.3*n);S.sol.intensity=2.9+1.2*n;S.hemi.intensity=2.3;S.hemi.color.setHSL(.6,.5,.72+.16*n);tient(he,t,{v:.5});VH.etat(0,q,.25);he.tete(.02+.05*q,-.05,.03*Math.sin(t*2));vis(he,t,[[0,'peur'],[M.pousse+.5,'triste']],{force:1.1,regard:[-.1,0]});B1.anime(he,.02+.95*q*q+.1*q,t);const o=new THREE.Object3D();he.surTete(o,.145,-.02);PG.visible=q>.45;PG.position.copy(o.position);PG.position.y+=.5*Math.max(0,1-cl((q-.45)*7));PG.rotation.set(0,.6,.1*Math.sin(t*9));HO.heure(u*9);
    for(let i=0;i<160;i++){const f=(t*.55+H(i))%1,x=(H(i,1)-.5)*4;NE.pose(i,q<.55?x+.2*Math.sin(t*3+i):0,q<.55?3.4*(1-f):-60,-1.2-4*H(i,2),.022+.02*H(i,3))}for(let i=0;i<120;i++){const f=(t*.5+H(i,5))%1;FE.pose(i,(H(i,6)-.5)*4+.3*Math.sin(t*4+i),q>.5?3.2*(1-f):-60,-1.1-4*H(i,7),.035+.02*H(i,8),.3)}
    flot(t*1.4,18,8,6.2,34,{boucle:1,u:9,large:3.5});const vp=q>.45;voir(RU,E,he.g,CO,NE,FE,HO,B1,...(vp?[PG]:[]));const k=adouci(u/d),h=he.posTete();S.camera([h.x+.28,h.y-.02-.12*k,h.z+1.35+.75*k],[h.x+.1,h.y+.02-.14*k,h.z],41,0);S.comp=q<=0?'1 AN':`${Math.max(1,Math.round(40*q))} ANS`}
  else if(t<M.non){ // F : la retraite
    const u=t-M.la,f=t-M.fete;ruelle(-1,5);const k=elast(cl(u/.5));E.porte(A1);he.g.position.set(.0,0,-.75);he.g.rotation.set(0,.1,0);he.jouer({m_cheer_01:1},u*1.1+.5);VH.etat(0,1,.3);vis(he,t,'fourire',{force:.9,tete:.4});B1.anime(he,1.0,t);for(let i=0;i<15;i++){const r=Math.floor(i/5),c=i%5;FO.pose(i,(c-2)*.72+(r%2?.3:0)+(H(i)-.5)*.1,.16*Math.abs(Math.sin(t*(7+2*H(i,2))+i)),-2.3-r*.85,(H(i,3)-.5)*.5)}cf.anime(f+.05,[0,1.6,-1.2]);voir(RU,E,he.g,B1,FO,BA,cf);const [x,y]=tr(t,.06*Math.exp(-Math.abs(f)*4));S.camera([.18+x,1.55+y,lerp(2.6,3.5,k)],[.0,1.52,-1],46,.02*Math.sin(t*3));BA.position.set(.04,2.36+.9*(1-k),.22);BA.scale.setScalar(.47);S.comp='40 ANS !'}
  else if(t<M.jarrive){ // G1 : au loin, un jeune lui tient la porte
    const u=t-M.non,d=M.jarrive-M.non;const z0=-20;S.soleil(1,1,z0,5,[3,6,-3]);E.fond.visible=true;const zz=elast(cl((u-.25)/.35));E.porte(A1);je.g.position.set(-.02,0,-1.2);je.g.rotation.set(0,pi+.05,0);je.jouer({m_idle_neutral_01:1},t);P.bras(je,'L',E.poignee(1.12,.1),V(-.5,.7,-1.5));{const h=je.posTete();P.bras(je,'R',h.clone().add(V(.36+.1*Math.sin(t*13),.24,-.12)),h.clone().add(V(.6,-.5,-.1)))}vis(je,t,'joie',{force:1.3});
    he.g.position.set(.06,0,z0);he.g.rotation.set(0,0,0);he.jouer({m_idle_nervous_01:1},t);VH.etat(0,1,.1);B1.anime(he,1.0,t);voir(RU,E,he.g,je.g,B1);S.camera([.35,1.85,z0-2.1+.2*u],[lerp(.1,.0,zz),lerp(1.5,1.55,zz),0],lerp(42,14.5,zz));S.comp='';const e=S.ecran(je.posTete().add(V(0,.16,0)));B.push(['JE VOUS\nLA TIENS !',590,380,e[0],e[1],elast((u-.3)/.3),{taille:104,rot:-.03}])}
  else if(t<M.cta){ // G2 : il court, face a nous
    const u=t-M.jarrive,d=M.cta-M.jarrive,z=-34+3.2*u;S.soleil(0,1,z,4,[2.2,5.5,6]);court(he,.1,z,0,t*1.15,'m_run_neutral_01');VH.etat(0,1,.5);he.tete(-.05,0,.05*Math.sin(t*9));vis(he,t,[[0,'peur'],[M.jarrive+.3,'panique']],{force:1.15,mots:null});B1.anime(he,1.0,t*4);voir(RU,he.g,B1);const [x,y]=tr(t,.03);S.camera([.25+x,1.35+y,z+2.9-.5*cl(u/d)],[.08,1.28,z],44,.06*Math.sin(t*8));B.push(["J'ARRIVE !",560,390,...S.ecran(he.posTete().add(V(0,.2,0))),elast(u/.3),{taille:118,fond:'#ffe128',rot:-.04}])}
  else{ // H : meme image que la premiere, roles inverses
    const u=t-M.cta,f=t-M.lache,d=M.fin-M.cta;ruelle(-1);const po=f>0?A1-.5*adouci(f/.45)+.05*Math.sin(f*14)*Math.exp(-f*3):A1;tient(je,t,{porte:po});vis(je,t,'malin',{force:1.25,regard:[-.1,0],mots:mots.filter(m=>m.l==7)});
    court(he,1.3,-33+1.0*u,-.02,t*.8);VH.etat(0,1,0);vis(he,t,'panique');B1.anime(he,.95,t*3);voir(RU,E,je.g,he.g,B1);const q=adouci(u/d);S.camera([.5,1.56,lerp(3.1,3.35,q)],CAM[1],41);const e=S.ecran(he.posTete().add(V(0,.35,0)));S.fl=e;S.cta=u}
 };
 const base=S.image;S.image=t=>{base(t);CI.position.set(S.cam.position.x,0,S.cam.position.z)};
 S.calque=t=>{const W=S.w,Hh=S.h;
  if(S.rouge){const q=g.createRadialGradient(W/2,Hh*.42,380,W/2,Hh*.42,1150);q.addColorStop(0,'rgba(255,20,20,0)');q.addColorStop(1,`rgba(255,20,20,${.4*S.rouge})`);g.fillStyle=q;g.fillRect(0,0,W,Hh)}
  if(S.fl){const [x,y]=S.fl,r=92+9*Math.sin(t*11);g.lineWidth=13;g.strokeStyle='#111';g.beginPath();g.ellipse(x,y+72,r*.82,r,0,0,7);g.stroke();g.lineWidth=8;g.strokeStyle='#ff2d3d';g.stroke()}
  for(const b of B)bulle(g,...b);
  if(S.comp){const tx='PORTE TENUE : '+S.comp,p=1+.03*Math.max(0,Math.sin(t*9));g.save();let T=60;g.font=`900 ${T}px M9`;let w=g.measureText(tx).width+90;if(w>980){T*=980/w;g.font=`900 ${T}px M9`;w=980}g.translate(W/2,205);g.scale(p,p);g.fillStyle='#111';g.beginPath();g.roundRect(-w/2-8,-61,w+16,122,61);g.fill();g.fillStyle=/ANS/.test(S.comp)?'#d8232f':'#1f6fd0';g.beginPath();g.roundRect(-w/2,-53,w,106,53);g.fill();g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.fillText(tx,0,4);g.restore()}
  if(S.cta!=null){const k=elast((S.cta+.03)/.35),p=1+.03*Math.sin(t*12);g.save();g.translate(W/2,330);g.scale(k*p,k*p);g.fillStyle='#111';g.beginPath();g.roundRect(-462,-153,924,306,90);g.fill();g.fillStyle='#fe2c55';g.beginPath();g.roundRect(-448,-139,896,278,80);g.fill();g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.font='900 118px M9';g.fillText('ABONNE-TOI',0,-54);g.fillStyle='#ffe128';g.font='900 60px M9';g.fillText('OU JE LÂCHE LA PORTE',0,62);g.restore()}
  const fl=M.coupes.map(c=>t-c).find(u=>u>=0&&u<.1);if(fl!=null){g.fillStyle=`rgba(255,255,255,${.3*(1-fl/.1)})`;g.fillRect(0,0,W,Hh)}
  sousTitres(g,mots,t,{y:1400,taille:100})};
})}
