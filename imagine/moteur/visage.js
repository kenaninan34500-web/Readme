// Visages vivants (01/01/2027) : emotions fortes, regard, tete, levres qui suivent le texte. Remplace tete() + mimique(). Appeler APRES jouer().
// import {vis,EMOTIONS} from '/m/visage.js';
// vis(p,t,'panique')                                       une emotion
// vis(p,t,[[0,'calme'],[1.2,'surprise'],[2,'panique']])    elle change a 1,2 s puis 2 s (passage sec, avec rebond)
// options : {force:1, mots:[{t,s,e}] = ce que CE personnage dit, regard:[x,y], tete:1 (0 = tete fixe), plus:{AK_..:v}}
import {cl,hasard} from '/m/lib.js';
const LR=(k,a,b,v,w=v)=>({['AK_'+a+'_'+k+'Left']:v,['AK_'+b+'_'+k+'Right']:w});
// f = formes du visage (au-dela de 1 : voulu). tete [hoche,tourne,penche]. tr = tremblement, vif = vitesse de tete et d'yeux, sac = ampleur du regard, rit = secousses de rire
export const EMOTIONS={
 calme:{f:{...LR('MouthSmile',44,45,.22,.3)},tete:[0,0,.03],sac:.25,vif:.6},
 joie:{f:{...LR('MouthSmile',44,45,1.8,2),...LR('CheekSquint','07','08',1),...LR('BrowOuterUp','04','05',.7),AK_03_BrowInnerUp:.4,AK_25_JawOpen:.3,...LR('MouthUpperUp',48,49,.2)},tete:[-.05,0,.08],sac:.3,vif:1},
 fourire:{f:{...LR('MouthSmile',44,45,2.3),...LR('CheekSquint','07','08',1.2),...LR('EyeSquint',19,20,1),...LR('EyeBlink','09',10,.55),AK_03_BrowInnerUp:.8,AK_25_JawOpen:.72,...LR('MouthUpperUp',48,49,.3)},tete:[-.16,0,.06],sac:.1,vif:1,rit:1},
 surprise:{f:{AK_03_BrowInnerUp:1.3,...LR('BrowOuterUp','04','05',1.4),...LR('EyeWide',21,22,1.9),AK_25_JawOpen:.85,AK_32_MouthFunnel:.5},tete:[-.12,0,0],sac:.12,vif:1.4},
 peur:{f:{AK_03_BrowInnerUp:1.6,...LR('BrowOuterUp','04','05',.35),...LR('EyeWide',21,22,1.7),...LR('MouthStretch',46,47,1.1),...LR('MouthFrown',30,31,.55),...LR('MouthLowerDown',34,35,.6),AK_25_JawOpen:.22},tete:[.02,.05,.05],sac:.7,vif:2,tr:1},
 panique:{f:{AK_03_BrowInnerUp:1.6,...LR('BrowOuterUp','04','05',1),...LR('EyeWide',21,22,2),...LR('MouthStretch',46,47,.9),...LR('MouthLowerDown',34,35,.6),...LR('MouthUpperUp',48,49,.4),AK_25_JawOpen:.8},tete:[-.1,.08,0],sac:.6,vif:2.6,tr:.7},
 colere:{f:{...LR('BrowDown','01','02',2.1,1.9),...LR('NoseSneer',50,51,.9,1.1),...LR('EyeSquint',19,20,.7),...LR('EyeWide',21,22,.4),...LR('MouthFrown',30,31,.7),...LR('MouthPress',36,37,.8),AK_23_JawForward:.6},tete:[.12,0,.02],sac:.08,vif:1.2,tr:.25},
 degout:{f:{...LR('NoseSneer',50,51,1.4,1.1),...LR('BrowDown','01','02',.9,.5),...LR('EyeSquint',19,20,.9),...LR('MouthUpperUp',48,49,.5,.35),...LR('MouthFrown',30,31,.3),AK_42_MouthShrugLower:.6,AK_25_JawOpen:.12},tete:[-.08,-.14,-.08],sac:.2,vif:.8},
 triste:{f:{AK_03_BrowInnerUp:1.7,...LR('MouthFrown',30,31,.85,.8),AK_42_MouthShrugLower:.8,...LR('EyeSquint',19,20,.5),...LR('EyeBlink','09',10,.2)},tete:[.13,0,.1],sac:.2,vif:.5},
 gene:{f:{...LR('MouthSmile',44,45,.5,1.1),...LR('MouthStretch',46,47,.9,.6),...LR('MouthLowerDown',34,35,.4),AK_03_BrowInnerUp:1.4,...LR('EyeWide',21,22,.5)},tete:[.03,.1,.12],sac:.9,vif:1.6},
 malin:{f:{...LR('MouthSmile',44,45,.1,1.5),AK_29_MouthDimpleRight:.8,...LR('BrowDown','01','02',.9,0),AK_05_BrowOuterUpRight:1.5,...LR('EyeSquint',19,20,.8,.3)},tete:[.05,.1,-.1],sac:.15,vif:.6},
 doute:{f:{...LR('BrowDown','01','02',1.2,0),AK_05_BrowOuterUpRight:1.7,...LR('EyeSquint',19,20,.9,.2),AK_39_MouthRight:.7,AK_38_MouthPucker:.4,...LR('MouthFrown',30,31,.3,.6)},tete:[-.03,-.08,.14],sac:.2,vif:.6}};
// lettres -> forme de bouche
const VI={a:'10_aa',e:'11_E',i:'12_I',o:'13_O',u:'14_U',p:'01_PP',b:'01_PP',m:'01_PP',f:'02_FF',v:'02_FF',t:'04_DD',d:'04_DD',n:'08_nn',l:'08_nn',k:'05_KK',g:'05_KK',c:'07_SS',s:'07_SS',z:'07_SS',j:'06_CH',h:'06_CH',r:'09_RR'};
const suite=m=>m._v??=(()=>{let x=m.t.toLowerCase().replace(/œu|eu/g,'u').replace(/eau|au/g,'o').replace(/ou/g,'u').replace(/oi/g,'ua').replace(/ch/g,'h').replace(/qu/g,'k').replace(/ph/g,'f').replace(/[oa]n|am|em|en/g,'a').normalize('NFD').replace(/[^a-z]/g,'').replace(/(.)\1/g,'$1');if(x.length>3)x=x.replace(/(?:es|e|s|t|nt)$/,'');return[...x].map(c=>VI[c]).filter(Boolean)})();
function levres(mots,t){const o={};let parle=0;for(const m of mots){if(t<m.s-.08||t>m.e+.1)continue;const v=suite(m),d=(m.e-m.s)/Math.max(1,v.length);v.forEach((q,i)=>{const c=m.s+(i+.5)*d,w=cl(1-Math.abs(t-c)/(Math.max(d,.07)*1.15));if(w>0){const k='AA_VI_'+q;o[k]=Math.max(o[k]||0,w*w*(3-2*w)*(/^1[0-4]/.test(q)?1.15:.95));parle=Math.max(parle,w)}})}return{o,parle}}
const ress=x=>x<=0?0:x>=.5?1:1-Math.exp(-13*x)*Math.cos(15*x); // arrive en 0,1 s, depasse un peu, se pose
const doux=(x,s)=>{const i=Math.floor(x),f=x-i,k=f*f*(3-2*f);return(hasard(i,s)*(1-k)+hasard(i+1,s)*k)*2-1}; // bruit lisse -1..1
export function vis(p,t,plan,{force=1,mots=null,regard=null,tete=1,plus=null}={}){
  const L=typeof plan=='string'?[[-9,plan]]:plan;let i=0;while(i<L.length-1&&t>=L[i+1][0])i++;
  const g=p.nom.length*1.7+[...p.nom].reduce((a,c)=>a+c.charCodeAt(0),0)%50,A=EMOTIONS[L[Math.max(0,i-1)][1]],B=EMOTIONS[L[i][1]];if(!A||!B)throw new Error('emotion inconnue : '+L[i][1]+'. Choix : '+Object.keys(EMOTIONS).join(' '));
  const d=t-L[i][0],k=i?ress(d):1,mi=q=>(A[q]||0)*(1-k)+(B[q]||0)*k,o={};
  for(const q of new Set([...Object.keys(A.f),...Object.keys(B.f)]))o[q]=Math.max(0,((A.f[q]||0)*(1-k)+(B.f[q]||0)*k)*force*(1+.1*doux(t*1.7,g+q.length)));
  const tr=mi('tr')*force,vif=mi('vif'),rit=mi('rit')*force;
  const br=.16*force*Math.max(0,doux(t*1.3,g+3));o.AK_03_BrowInnerUp=(o.AK_03_BrowInnerUp||0)+br;o.AK_05_BrowOuterUpRight=(o.AK_05_BrowOuterUpRight||0)+br; // sourcils jamais figes
  const ha=rit*Math.abs(Math.sin(t*15));if(rit)o.AK_25_JawOpen*=.72+.45*ha;
  if(mots){const{o:v,parle}=levres(mots,t),ouv=mots.some(m=>t>m.s-.1&&t<m.e+.12);if(ouv){for(const q of['AK_25_JawOpen','AK_32_MouthFunnel','AK_36_MouthPressLeft','AK_37_MouthPressRight','AK_38_MouthPucker','AK_42_MouthShrugLower'])if(o[q])o[q]*=.3;for(const q in v)o[q]=(o[q]||0)+v[q]}if(parle)o.AK_03_BrowInnerUp+=.25*parle*Math.max(0,doux(t*3,g+8))}
  // clignement irregulier, et un clignement au moment ou l'emotion change
  const n=Math.floor(t/2.6),c=t-n*2.6-.3-1.9*hasard(n,g),cli=x=>x>0&&x<.15?Math.sin(x/.15*Math.PI):0,w=Math.max(cli(c),i?cli(d+.05):0);
  if(w){for(const q of['AK_09_EyeBlinkLeft','AK_10_EyeBlinkRight'])o[q]=Math.max(o[q]||0,w);for(const q of['AK_21_EyeWideLeft','AK_22_EyeWideRight'])if(o[q])o[q]*=1-w}
  // regard : saute d'un point a l'autre, ou fixe {regard}
  const sn=Math.floor(t*vif*1.3+g),sa=mi('sac'),x=cl((regard?regard[0]:0)+sa*(hasard(sn,g)*2-1)*(regard?.25:1),-1,1),y=cl((regard?regard[1]:0)+sa*.4*(hasard(sn,g+5)*2-1)*(regard?.25:1),-1,1);
  const E=(a,b,v)=>{o['AK_'+a]=v;o['AK_'+b]=v};x>0?E('15_EyeLookOutLeft','14_EyeLookInRight',x):E('13_EyeLookInLeft','16_EyeLookOutRight',-x);y>0?E('17_EyeLookUpLeft','18_EyeLookUpRight',y):E('11_EyeLookDownLeft','12_EyeLookDownRight',-y);
  if(plus)for(const q in plus)o[q]=(o[q]||0)+plus[q];
  p.visage(o);
  if(tete){const h=[0,1,2].map(j=>((A.tete[j]*(1-k)+B.tete[j]*k)*force+.045*doux(t*vif*1.1,g+10+j)*(j?1.5:1))*tete),u=i&&d<.3?-.09*Math.sin(d/.3*Math.PI):0; // petit recul quand l'emotion change
    p.tete(h[0]+(u+.012*tr*Math.sin(t*43)+.05*ha+(mots?.03*doux(t*4,g+20):0))*tete,h[1]+(.1*x+.014*tr*Math.sin(t*51))*tete,h[2]+.01*tr*Math.sin(t*37)*tete)}
}
