// Essai du moteur (5 s) : heros en pied qui pleure sur la place, puis deux gros plans. Sert aussi a verifier que tout marche.
import {Perso,studio,sousTitres,adouci,cl} from '/m/lib.js';import * as D from '/m/decors.js';import {larmes} from '/m/larmes.js';
export default async function(){window.DUR=5;
 const mots=[['Si',.1,.3],['tu',.3,.5],['pleures',.5,1.1,1],['à',1.2,1.35],['chaque',1.35,1.7],['bonne',1.7,2],['nouvelle…',2,2.6],['On',2.8,3],['te',3,3.15],['prête',3.15,3.5],['un',3.6,3.75],['parapluie !',3.75,4.6,1]].map(([t,s,e,p])=>({t,s,e,p,l:s<2.7?0:1}));
 await studio(async S=>{D.ciel(S.scene);S.scene.add(D.place());const A=['m_gestic_talk_sad_01','m_idle_neutral_01'];
  const h=await Perso.creer('Male_Adult_08',A),k=await Perso.creer('Male_Adult_16',A),f=await Perso.creer('Female_Adult_01',['f_gestic_talk_sad_01']);for(const x of[h,k,f])S.scene.add(x.g);const la=larmes(S.scene);
  const pleure=(q,t,a)=>{q.jouer({[a]:1},t*1.1);const b=Math.abs(Math.sin(t*6));q.tete(-.12+.03*Math.sin(t*19),0,.08*Math.sin(t*3));q.mimique({bouche:.35+.4*b,triste:1,inquiet:1,plisse:.8,etire:.4},t)};
  S.image=t=>{const q=t<2.6?h:t<3.8?f:k;for(const x of[h,k,f])x.g.visible=x==q;q.place(0,0,0,0);pleure(q,t,q==f?'f_gestic_talk_sad_01':A[0]);S.soleil(0,1,0,3);
   if(t<2.6){const z=adouci(t/2.6);S.camera([.25,1.35,3.9-.5*z],[0,.92,0],36)}else{const p=q.posTete(),s=t<3.8?-1:1;S.camera([p.x+.18*s,p.y+.04,p.z+.95],[p.x,p.y+.0,p.z],34)}
   la.anime(q,t,1,{avance:cl((t-.1)/.7),flaque:t<2.6?.12+.3*adouci(t/2.4):0})};
  S.calque=t=>sousTitres(S.g,mots,t)})}
