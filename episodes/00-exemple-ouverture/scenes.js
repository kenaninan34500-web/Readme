const M=require('../00-modele/scenes.js').SC,K=require('../../moteur/decors.js');const {cam,shake,street,man,arm,stones,SK,back,globe}=K;const f=n=>M.find(s=>s[1].startsWith(n+'/'))[2];
const SC=[[0,'hook/coupe',(t,d)=>{const z=1.75-back(t*3.2)*.45;cam(z+t*.05,540,900);shake(16-6*Math.min(1,t));street(.95,{red:.45,col:1,lit:1});man(540,900+Math.sin(t*26)*7,1.0,{beard:1,sc:1,mouth:'scream',look:[Math.sin(t*9)*.5,-.9]});arm([[365,1150],[250,1000],[395,745]],SK,'#efe6d2');arm([[715,1150],[830,1000],[685,745]],SK,'#efe6d2');stones(95,2100)}],
[1.63,'globe/zoom',t=>globe(t,{stop:.4,zoom:.4,lon:14.48,lat:40.75,nom:'POMPÉI'})],
[2.75,'mont/fouet',(t,d)=>f('mont')(t+.4,d)],
[4.28,'baker/zoom',f('baker')],
[5.39,'quake/secousse',(t,d)=>f('quake')(t+.35,d)]];
const DUR=7.80,TITRE={haut:'POMPÉI, AN 79',gros:['SI TU RESTES','TU MEURS']};module.exports={SC,DUR,TITRE};