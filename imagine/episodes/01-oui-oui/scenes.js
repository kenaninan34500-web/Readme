// « Oui oui sans avoir entendu la question ». Temps cales sur tl.json (L = phrases, M = moments).
import {THREE,Perso,studio,sousTitres,bulle,cl,lerp,adouci,elast,hasard as H} from '/m/lib.js';
import * as D from '/m/decors.js';
export default async function(){const tl=await(await fetch('/ep/tl.json')).json(),{L,M,mots,env,envA}=tl;window.DUR=tl.dur;
const amp=(e,t)=>{const i=t*30,a=Math.floor(i);return a<0||a>=e.length-1?0:lerp(e[a],e[a+1],i-a)};
await studio(async S=>{const {scene:s,g}=S;const CI=D.ciel(s);s.fog=new THREE.Fog(0xcfe6f7,60,420);
 const PL=D.place();s.add(PL);const TI=D.pasDeTir();TI.position.set(1500,0,0);s.add(TI);const FU=D.fusee();FU.position.set(1500,.5,0);s.add(FU);const FM=D.fumee(TI,120);const CA=D.cabine();CA.position.set(3000,0,0);s.add(CA);
 const lc=new THREE.PointLight(0xfff1dc,5,6);lc.position.set(3000,2.6,1.1);s.add(lc);const la=new THREE.PointLight(0xff2a10,0,5);la.position.set(3000.5,2.1,.8);s.add(la);
 const ba=D.banderole(PL,'IL A DIT OUI !',0,3.2,-1.7,2.5);for(const x of[-1.27,1.27])D.cyl(PL,.03,.03,3.9,D.mat(0xffffff),x,1.95,-1.72);
 const cf=D.confettis(s,280);
 const he=await Perso.creer('Male_Adult_08',['m_idle_neutral_01','m_idle_nervous_01','m_gestic_listen_accept_01','m_gestic_listen_nervous_01','m_sit_chair_idle_nervous_01','m_sit_chair_breathe_01']);
 const as=await Perso.creer('Business_Male_04',['m_gestic_talk_excited_01','m_gestic_talk_neutral_02','m_cheer_01','m_cheer_03','m_claphands_01','m_wave_01','m_idle_neutral_01']);
 const ma=await Perso.creer('Business_Female_03',['f_gestic_talk_sad_01']);
 const F=[];for(const [n,a] of [['Female_Adult_01','f_claphands_01'],['Female_Adult_17','f_cheer_01'],['Male_Adult_06','m_claphands_02'],['Business_Male_07','m_claphands_01'],['Construction_Male_07','m_cheer_03'],['Medical_Male_03','m_claphands_01']]){const p=await Perso.creer(n,[a]);p.a=a;F.push(p)}
 for(const p of[he,as,ma,...F])s.add(p.g);
 const ca=D.casque();s.add(ca);
 // salon + television : l'ecran montre un vrai plateau filme
 const SA=new THREE.Group();SA.position.set(5000,0,0);s.add(SA);const pp=D.toile(1024,1024,(q)=>{q.fillStyle='#e9c98f';q.fillRect(0,0,1024,1024);for(let i=0;i<16;i++){q.fillStyle=i%2?'#e2bd7c':'#efd5a4';q.fillRect(i*64,0,64,1024)}for(let i=0;i<16;i++)for(let j=0;j<12;j++){q.fillStyle='rgba(190,110,60,.35)';q.beginPath();q.arc(i*64+32,j*86+(i%2)*43,11,0,7);q.fill()}});const mu=new THREE.Mesh(new THREE.PlaneGeometry(8,5),new THREE.MeshStandardMaterial({map:pp}));mu.position.set(0,2.5,-.6);SA.add(mu);const pq=D.boite(SA,8,.1,6,D.mat(0x9a6238),0,-.05,2);D.boite(SA,1.9,.5,.5,D.mat(0x7a4a28),0,.25,-.25);for(const x of[-.48,.48]){D.boite(SA,.88,.4,.03,D.mat(0x945c34),x,.25,.01);D.boule(SA,.03,D.mat(0xd9b24a,{metalness:.8,roughness:.3}),x*.25,.25,.05)}
 D.boite(SA,1.5,1.72,.16,D.mat(0x15171a,{roughness:.3}),0,1.4,-.28);const rt=new THREE.WebGLRenderTarget(900,1040,{samples:4});rt.texture.colorSpace=THREE.SRGBColorSpace;const ec=new THREE.Mesh(new THREE.PlaneGeometry(1.38,1.595),new THREE.MeshBasicMaterial({map:rt.texture,toneMapped:false}));ec.position.set(0,1.4,-.195);SA.add(ec);
 for(const [x,z,k] of[[-.85,-.2,1],[.86,-.2,0]]){if(k){D.cyl(SA,.13,.09,.24,D.mat(0x2f7f8f),x,.62,z);for(let i=0;i<14;i++){const f=D.boite(SA,.04,.4,.01,D.mat(0x3f8d3a),x+(H(i)-.5)*.2,.9,z+(H(i,2)-.5)*.15);f.rotation.z=(H(i,3)-.5)*1.3}}else{D.boite(SA,.24,.3,.03,D.mat(0xd9b24a),x,.68,z);const ph=new THREE.Mesh(new THREE.PlaneGeometry(.2,.26),new THREE.MeshBasicMaterial({color:0x9fd0ee}));ph.position.set(x,.68,z+.018);SA.add(ph);D.boule(SA,.05,D.mat(0xe0b090),x,.71,z+.01)}}
 const ST=new THREE.Group();ST.position.set(6000,0,0);s.add(ST);const fo=new THREE.Mesh(new THREE.PlaneGeometry(9,6),new THREE.MeshBasicMaterial({map:D.toile(1024,700,(q,w,h)=>{const k=q.createLinearGradient(0,0,w,h);k.addColorStop(0,'#0f3d8c');k.addColorStop(1,'#1d86d6');q.fillStyle=k;q.fillRect(0,0,w,h);q.strokeStyle='rgba(255,255,255,.22)';q.lineWidth=3;for(let i=0;i<9;i++){q.beginPath();q.ellipse(w/2,h/2,40+i*55,230,0,0,7);q.stroke();q.beginPath();q.moveTo(0,i*88);q.lineTo(w,i*88);q.stroke()}})}));fo.position.set(0,1.8,-1.6);ST.add(fo);const mi=[];for(const [x,c,r] of[[-.34,0xe23b2e,.35],[0,0x2f7fd2,0],[.34,0xf0c030,-.35]]){const m=new THREE.Group();D.cyl(m,.022,.018,.5,D.mat(0x1b1b1b),0,-.25,0);D.boule(m,.05,D.mat(0x333333),0,.04,0);D.boite(m,.11,.09,.09,D.mat(c),0,-.09,0);m.position.set(x,1.12,.55);m.rotation.z=r;m.rotation.x=-.35;ST.add(m);mi.push(m)}
 const bn=new THREE.Mesh(new THREE.PlaneGeometry(1.02,.3),new THREE.MeshBasicMaterial({toneMapped:false,map:D.toile(1240,365,(q)=>{q.fillStyle='#10244a';q.fillRect(0,0,1240,105);q.fillStyle='#e0202c';q.fillRect(0,0,430,105);q.fillStyle='#fff';q.font='900 70px M9';q.textBaseline='middle';q.fillText('EN DIRECT',18,56);q.fillStyle='#fff';q.fillRect(0,105,1240,165);q.fillStyle='#10244a';q.font='900 104px M9';q.fillText('« IL A DIT OUI »',40,192);q.fillStyle='#10244a';q.fillRect(0,270,1240,95);q.fillStyle='#ffe128';q.font='900 58px M9';q.fillText('SA MÈRE EST SOUS LE CHOC',40,320)})}));const ct=new THREE.PerspectiveCamera(32,900/1040,.05,50);ct.add(bn);bn.position.set(0,-.178,-.9);bn.scale.setScalar(.425);ST.add(ct);
 const la1=[0,1].map(()=>{const l=new THREE.Mesh(new THREE.SphereGeometry(.0065,14,10),new THREE.MeshStandardMaterial({color:0x9adfff,roughness:.05,transparent:true,opacity:.85}));l.scale.y=1.5;s.add(l);return l});const lar=[];for(let i=0;i<8;i++){const l=la1[i%2].clone();s.add(l);lar.push(l)}
 const tout=[PL,TI,FU,CA,SA,ST,ca,cf,he.g,as.g,ma.g,...F.map(f=>f.g),...lar,...la1];const voir=(...x)=>{for(const o of tout)o.visible=x.includes(o)};
 const tr=(t,a,f=1)=>[(H(Math.floor(t*30),1)-.5)*a,(H(Math.floor(t*30),2)-.5)*a];
 let B=[];
 const parle=(p,a,x={})=>({bouche:cl(a*1.25),rond:.35*a,...x});
 const duo=(t,h,a)=>{he.place(-.42,0,0,.75);as.place(.44,0,.02,-.85);he.jouer({[h]:1},t+3);as.jouer({[a]:1},t*1.15+2)};
 S.image=t=>{B=[];S.rendu=null;la.intensity=0;lc.intensity=0;S.hemi.intensity=1.75;S.sol.intensity=3.6;const [L0,L1,L2,L3,L4,L5,L6,L7,L8,L9]=L;
  if(t<M.gros){ // A : la question
    voir(PL,he.g,as.g);S.soleil(0,1,0,5);duo(t,'m_gestic_listen_nervous_01','m_gestic_talk_excited_01');const a=amp(envA,t);as.tete(.05*Math.sin(t*7),0,.05);as.mimique(parle(as,Math.max(a,.25+.5*Math.abs(Math.sin(t*13))),{sourcils:.6,sourire:.3}),t);he.tete(-.03,.12,.22);he.mimique({inquiet:.7,plisse:.6,sourcils:.2,regardX:.3},t+1);
    const k=adouci(t/M.gros);S.camera([-.1+.12*k,1.55,3.25-.45*k],[.02,1.38,0],36);const q=as.posTete();B.push(['Blbl brmbl\nblblbl ?',650,330,...S.ecran(q.add(new THREE.Vector3(-.09,.02,.1))),elast(t/.35+.35),{rot:-.03+.02*Math.sin(t*9)}])}
  else if(t<M.err){ // B : gros plan heros, n'a rien compris puis oui oui
    voir(PL,he.g,as.g);S.soleil(0,1,0,5);const oui=cl((t-M.oui)/.2);duo(t,oui>0?'m_gestic_listen_accept_01':'m_gestic_listen_nervous_01','m_gestic_talk_neutral_02');const n=oui*Math.max(0,Math.sin((t-M.oui)*11));he.tete(.02+.32*n,.1,.2*(1-oui));he.mimique({inquiet:.9*(1-oui),plisse:.7*(1-oui),triste:.3*(1-oui),sourire:oui*.95,sourcils:.4+.4*oui,bouche:oui*.35*Math.abs(Math.sin((t-M.oui)*11)),regardX:.4},t+1);as.mimique({sourire:.6},t);
    const h=[-.4,1.58,.03],k=adouci((t-M.gros)/(M.err-M.gros));S.camera([.18-.1*k,1.6,1.32-.2*k],[h[0]+.05,h[1]+.03,h[2]],36,-.03);
    if(oui>0){const q=he.posTete();B.push(['OUI OUI !',620,300,...S.ecran(q.add(new THREE.Vector3(.05,.1,.12))),elast((t-M.oui)/.4),{fond:'#ffe128',taille:104,rot:.04}])}}
  else if(t<M.un){ // C : ERREUR
    voir(PL,he.g);S.soleil(0,1,0,5);he.place(0,0,0,0);he.jouer({m_idle_neutral_01:1},1);const u=t-M.err,k=elast(u/.5);he.tete(-.06,0,.05*Math.sin(u*30)*Math.exp(-u*3));he.mimique({yeux:1,sourcils:1,bouche:.55,etire:.6},1);const [x,y]=tr(t,.05*Math.exp(-u*3.5));S.camera([x,1.5+y,2.6-1.45*k],[x*.5,1.56+.04*k,0],38,.09*k);S.rouge=1}
  else if(t<M.deux){ // D : beaucoup trop content
    voir(PL,he.g,as.g,cf);S.soleil(0,1,0,5);const u=t-M.un;he.place(-.5,0,.25,.35);as.place(.42,0,-.3,-.3);he.jouer({m_idle_nervous_01:1},t);as.jouer({m_cheer_01:1},M.cheer+u*1.25);as.g.position.y=.16*Math.abs(Math.sin(u*8));as.mimique({sourire:1,bouche:.8,sourcils:1},t);as.tete(-.12,0,.1*Math.sin(u*8));const v=cl((u-.8)/.3);he.tete(0,.6*(1-v)-.1*v,0);he.mimique({inquiet:1,sourcils:.3,etire:.45*v,regardX:.7*(1-v),triste:.4},t+2);
    cf.anime(u,[.1,1.4,-.3],1.5);S.camera([-.12+.1*u*.4,1.38,3.35-.2*u],[-.02,1.36,0],38);const q=as.posTete();B.push(['YOUPIII !',690,290,...S.ecran(q.add(new THREE.Vector3(0,.12,.1))),elast((u-.15)/.35),{fond:'#7dffb0',taille:92,rot:.05*Math.sin(u*14)}])}
  else if(t<M.casque+.62){ // E : le casque tombe
    voir(PL,he.g,ca,as.g);S.soleil(0,1,0,5);const u=t-M.casque;he.place(0,0,0,0);as.place(.62,0,-.85,-.35);as.jouer({m_claphands_01:1},t);as.mimique({sourire:1,sourcils:.6},t);he.jouer({m_idle_neutral_01:1},t);const im=u>0?Math.exp(-u*6):0;he.tete(.25*im*Math.cos(u*22),0,u<0?.12:0);if(u<0)he.tete(-.28*cl((u+.55)/.3),0,0);he.mimique(u<0?{inquiet:.8,sourcils:.8,regardY:.9*cl((u+.55)/.2)}:{yeux:1-cl(u*2),etire:.8,clin:cl(1-u*5),sourcils:.8},t+2);he.surTete(ca,.085,.015);const c=u<0?1.6*Math.pow(-u/.35,1.4):.02*im;ca.position.y+=c;if(u<0){ca.rotation.z=-u*3;ca.visible=u>-.42}const [x,y]=tr(t,.05*im);S.camera([x,1.56+y,1.95],[x,1.6+.02,0],36);S.clang=u>=0&&u<.5?u:null}
  else if(t<M.trois){ // F : tout le monde applaudit
    voir(PL,he.g,ca,cf,...F.map(f=>f.g),as.g);S.soleil(0,1.4,-.5,6);const u=t-M.casque-.62;he.place(0,0,.75,0);he.jouer({m_idle_neutral_01:1},t+4);he.tete(0,.14*Math.sin(u*2.6),0);;he.mimique({inquiet:1,sourire:.5,etire:.4,regardX:Math.sin(u*2.6)},t);he.surTete(ca,.085,.015);
    [[-.68,-.35],[.7,-.3],[-1.0,-.95],[1.02,-1.0],[-.36,-1.15],[.62,-1.35]].forEach(([x,z],i)=>{const p=F[i];p.place(x,i%2?.05*Math.abs(Math.sin(u*8+i)):0,z,-x*.35);p.jouer({[p.a]:1},t*1.1+i*1.7+4);p.tete(-.05,0,.06*Math.sin(t*6+i));p.mimique({sourire:1,bouche:.35+.35*Math.sin(t*9+i*2),sourcils:.7},t+i)});as.place(.27,.16*Math.abs(Math.sin(u*9)),-.95,0);as.jouer({m_cheer_03:1},t+3);as.mimique({sourire:1,bouche:.8},t);
    cf.anime(u+.25,[0,1.9,-.2],2.6);const k=adouci(u/1.6);S.camera([.2-.3*k,1.66+.1*k,4.3+1.0*k],[0,1.6+.2*k,-.3],42)}
  else if(t<M.la){ // G : maman a la tele
    voir(SA);S.soleil(5000,1,0,4,[-1.5,5,5]);S.hemi.intensity=2.1;const u=t-M.trois,k=adouci(u/(M.la-M.trois));S.camera([5000+.35-.35*k,1.3,4.5-1.0*k],[5000,1.08,-.2],38,.02*Math.sin(u*2));S.tele=u}
  else if(t<M.fusee){ // H : serre, il respire dans son casque
    cab(t,0);const k=adouci((t-M.la)/(M.fusee-M.la));S.camera([3000+.03,1.32,1.12+.1*k],[3000,1.24,0],34)}
  else if(t<M.radio){ // I : la fusee
    voir(TI,FU);FU.position.y=.5;FU.flamme.visible=false;FM.anime(-1);TI.bras.visible=true;S.soleil(1500,8,0,20,[3.2,4,5]);const u=t-M.fusee,k=adouci(u/(M.radio-M.fusee)),e=Math.exp(-u*5);const [x,y]=tr(t,.4*e);S.camera([1504+x-2*k,1.6+y,30-2*k],[1500-.6,9.6,0],46,-.03);S.boum=u}
  else if(t<M.oui2){ // J : la radio pose une question
    const u=t-M.radio;cab(t,0);const q=t-M.flou;const k=adouci(u/.5);if(q<0){S.camera([3000+.02+.08*k,1.42,2.15-.2*k],[3000+.17,1.3,0],38)}else if(q<M.flouD){const [x,y]=tr(t,.012);S.camera([3000+.12+x,1.5+y,.78],[3000.36,1.52,.05],34,.05);B.push(['Krrr blbl\nkrr brmbl ?',450,420,...S.ecran(CA.radio.getWorldPosition(new THREE.Vector3()).add(new THREE.Vector3(-.04,.1,.07))),elast(q/.3),{fond:'#dff3ff',rot:.03*Math.sin(t*20)}])}else{const v=q-M.flouD;S.camera([3000,1.33,1.2-.1*v],[3000,1.235,0],34)}}
  else if(t<M.feu){ // K : oui oui
    cab(t,0);S.camera([3000+.02,1.34,1.3],[3000+.02,1.23,0],37);const u=t-M.oui2;B.push(['… OUI OUI ?',480,330,...S.ecran(he.posTete().add(new THREE.Vector3(.0,.235,.12))),elast((u-.25)/.35),{fond:'#ffe128',taille:92,rot:-.04}])}
  else if(t<M.cri){ // L : decollage
    voir(TI,FU);const u=t-M.feu;TI.bras.visible=u<.15;FU.flamme.visible=true;FU.flamme.scale.set(1+.15*H(Math.floor(t*30)),.8+.4*H(Math.floor(t*30),3)+cl(u)*.4,1);const y=.5+1.6*Math.pow(Math.max(0,u-.1),2.5)*2.6;FU.position.y=y;FM.anime(u+.35);S.soleil(1500,8,0,20,[3.2,4,5]);const [x,z]=tr(t,.35);S.camera([1503+x,2+z,31],[1500,8.5+(y-.5)*.75,0],50,.02*Math.sin(t*40))}
  else if(t<M.fin){ // M : le cri
    const u=t-M.cri;cab(t,1);const [x,y]=tr(t,.03);const k=adouci(u/(M.fin-M.cri));S.camera([3000+x,1.34+y,1.55-.4*k],[3000+x*.6,1.22,0],38,.05*Math.sin(t*31))}
  else{ // N : a ton tour (se raccorde au debut)
    voir(PL,as.g);S.soleil(0,1,0,5);const u=t-M.fin;as.place(0,0,0,0);as.jouer({m_idle_neutral_01:1},t);const a=amp(envA,t);as.tete(.08+.05*Math.sin(t*7),0,.12);as.mimique(parle(as,Math.max(a,u<.95?.2+.5*Math.abs(Math.sin(t*13)):0),{sourcils:.9,sourire:.7}),t);S.camera([.04,1.6,1.75-.25*adouci(u/1.3)],[0,1.6,0],36);B.push(['Blbl brmbl\nblblbl ?',700,330,...S.ecran(as.posTete().add(new THREE.Vector3(.1,.06,.03))),elast(u/.35),{rot:.03*Math.sin(t*9)}])}
  };
 const cab=(t,vol)=>{voir(CA,he.g,ca);S.soleil(3000,1,0,3,[1,5,6]);S.sol.intensity=1.1;S.hemi.intensity=1.5;lc.intensity=3.2;he.place(3000,-.03,-.02,0);he.jouer({m_sit_chair_breathe_01:1},t*(vol?1.8:.9)+4);CA.cielH.offset.y=vol?-(t*1.7%1):.02*Math.sin(t*.3);CA.radio.led.visible=vol?Math.floor(t*12)%2==0:Math.floor(t*4)%2==0;
   if(vol){const [x,y]=tr(t,.03);he.g.position.x+=x*.5;he.g.position.y+=y*.5;la.intensity=5*(Math.sin(t*16)>0);const a=amp(env,t);he.tete(-.12+.05*Math.sin(t*40),.06*Math.sin(t*33),.05*Math.sin(t*27));he.mimique({yeux:1,sourcils:1,bouche:.55+.75*cl(a*1.3),etire:.6},1)}
   else if(t<M.radio){he.tete(.02,.12*Math.sin(t*3),0);he.mimique({inquiet:1,yeux:.5,regardX:Math.sin(t*3.4),etire:.3,triste:.4},t)}
   else if(t<M.flou){he.tete(-.02,-.1,0);he.mimique({inquiet:.7,sourcils:.5,regardX:.8},t)}
   else if(t<M.oui2){const v=t-M.flou-M.flouD;he.tete(0,v>0?(v<.3?.25:-.2)*cl(v*6):.45,.12);he.mimique({inquiet:1,plisse:v<0?.7:0,yeux:v>0?.6:0,regardX:v>.3?-.9:v>0?.9:.5,triste:.5},v>0?1:t)}
   else{const u=t-M.oui2,a=amp(env,t);he.tete(.02+.2*Math.max(0,Math.sin(u*9))*cl((u-.3)*3),0,.1);he.mimique({inquiet:.8,sourire:.75*cl(u*2),sourcils:.5,bouche:cl(a*1.2)*.8,etire:.3},t)}
   he.surTete(ca,.085,.015)};
 const base=S.image;S.image=t=>{S.rouge=0;S.clang=S.boum=S.tele=null;base(t);CI.position.set(S.cam.position.x,0,S.cam.position.z);
  if(S.tele!=null){const u=S.tele;const vis=tout.map(o=>o.visible);voir(ST,ma.g,...lar,...la1);S.sol.position.set(6002,5,5);S.sol.target.position.set(6000,1,0);S.sol.target.updateMatrixWorld();ma.place(6000,0,0,.05);ma.jouer({f_gestic_talk_sad_01:1},t+2);ma.tete(-.1+.1*Math.abs(Math.sin(u*8)),.1*Math.sin(u*3),.12*Math.sin(u*2.2));ma.mimique({inquiet:1,triste:1,plisse:.8,clin:.45,bouche:.3+.45*Math.abs(Math.sin(u*8)),etire:.5},9);const h=ma.posTete();
    lar.forEach((l,i)=>{const c=i%2?1:-1,q=(u*1.5+i*.27)%1;l.position.copy(h).add(new THREE.Vector3(c*(.034+.012*q),.05-.17*q,.115-.02*q-.03*q*q));l.visible=true});la1.forEach(l=>l.visible=false);
    const [x,y]=[.02*Math.sin(u*2.1),.015*Math.sin(u*3)];ct.position.set(x,1.5+y,1.75);ct.lookAt(6000+x*.5,1.38,0);ct.updateMatrixWorld();S.r.setRenderTarget(rt);S.r.render(s,ct);S.r.setRenderTarget(null);tout.forEach((o,i)=>o.visible=vis[i]);S.soleil(5000,1,0,4,[-1.5,5,5])}};
 S.calque=t=>{const W=S.w,Hh=S.h;
  if(S.rouge){const u=t-M.err,k=.55*Math.exp(-u*1.2)+.2,q=g.createRadialGradient(W/2,Hh*.42,300,W/2,Hh*.42,1150);q.addColorStop(0,'rgba(255,20,20,0)');q.addColorStop(1,`rgba(255,20,20,${k})`);g.fillStyle=q;g.fillRect(0,0,W,Hh);g.save();g.translate(W/2,Hh*.42);g.fillStyle='rgba(255,255,255,.5)';for(let i=0;i<30;i++){const a=i/30*6.283+.1*H(Math.floor(t*15),i),r=560+130*H(i,Math.floor(t*15));g.beginPath();g.moveTo(Math.cos(a)*r,Math.sin(a)*r);g.lineTo(Math.cos(a-.018)*1400,Math.sin(a-.018)*1400);g.lineTo(Math.cos(a+.018)*1400,Math.sin(a+.018)*1400);g.fill()}g.restore()}
  if(S.clang!=null){const k=elast(S.clang/.3);g.save();g.translate(560,330);g.rotate(-.07);g.scale(k,k);g.font='900 150px M9';g.textAlign='center';g.lineJoin='round';g.lineWidth=38;g.strokeStyle='#111';g.strokeText('CLONK !',0,0);g.fillStyle='#ff8c1a';g.fillText('CLONK !',0,0);g.restore()}
  // question marks quand il n'entend rien
  if(t>M.gros&&t<M.oui)for(let i=0;i<4;i++){const u=t-M.gros-.12*i;if(u<0)continue;const k=elast(u/.4);g.save();g.translate([250,820,170,900][i],[420,360,700,660][i]-30*u);g.rotate([-.3,.25,-.15,.35][i]+.1*Math.sin(t*6+i));g.scale(k,k);g.font=`900 ${[210,250,150,170][i]}px M9`;g.textAlign='center';g.lineJoin='round';g.lineWidth=36;g.strokeStyle='#111';g.strokeText('?',0,0);g.fillStyle=['#ffe128','#3bb8ff','#ff5b7c','#7dffb0'][i];g.fillText('?',0,0);g.restore()}
  if(t<1e9)for(const b of B)bulle(g,...b);
  const fl=M.coupes.map(c=>t-c).find(u=>u>=0&&u<.1);if(fl!=null){g.fillStyle=`rgba(255,255,255,${.38*(1-fl/.1)})`;g.fillRect(0,0,W,Hh)}
  sousTitres(g,mots,t,{y:t>M.trois&&t<M.la?1590:1330})};
})}
