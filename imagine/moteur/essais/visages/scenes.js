// Essai de visage.js (5 s) : heros qui parle (les levres suivent le texte) et change d'emotion, deux autres qui reagissent. Modele a copier pour jouer une replique.
import {Perso,studio,sousTitres,adouci} from '/m/lib.js';import * as D from '/m/decors.js';import {vis} from '/m/visage.js';
export default async function(){window.DUR=5;
 const mots=[['Désolé,',.14,.7],['il',.92,1.06],['y',1.06,1.22],['avait',1.22,1.42],['des',1.42,1.66],['bouchons !',1.66,2.14,1],['Attends,',2.49,2.91],['il',3.19,3.29],['manque',3.29,3.63,1],['Kévin !',3.63,4.15]].map(([t,s,e,p])=>({t,s,e,p,l:s<2.3?0:1}));
 await studio(async S=>{D.ciel(S.scene);S.scene.add(D.place());
  const h=await Perso.creer('Male_Adult_08',['m_gestic_talk_neutral_02','m_idle_neutral_01']),k=await Perso.creer('Male_Adult_16',['m_idle_neutral_01']),f=await Perso.creer('Female_Adult_01',['f_idle_waiting_01']);for(const x of[h,k,f])S.scene.add(x.g);
  S.image=t=>{h.place(0,0,0);f.place(-.62,0,-.35,.25);k.place(.62,0,-.35,-.25);S.soleil(0,1,0,3);
   h.jouer({m_gestic_talk_neutral_02:1},t);f.jouer({f_idle_waiting_01:1},t);k.jouer({m_idle_neutral_01:1},t+1);
   vis(h,t,[[0,'gene'],[1.6,'joie'],[2.42,'surprise'],[3.1,'panique']],{mots});
   vis(f,t,[[0,'colere'],[1.9,'degout'],[2.7,'peur'],[3.9,'fourire']]);vis(k,t,[[0,'doute'],[2.1,'malin'],[2.8,'surprise'],[3.9,'triste']]);
   if(t<1.3)S.camera([.2,1.3,3.9-.4*adouci(t/1.3)],[0,.95,0],36);else if(t<3.9){const q=h.posTete();S.camera([q.x+.1,q.y+.06,q.z+1.15-.25*adouci((t-1.3)/2.6)],[q.x,q.y+.02,q.z],34)}else{const x=t<4.45?f:k,q=x.posTete();S.camera([q.x+(x==f?.2:-.2),q.y+.05,q.z+.95],[q.x,q.y+.02,q.z],34)}};
  S.calque=t=>sousTitres(S.g,mots,t)})}
