src=open('../05-on-y-va/scenes.js').read().split('\n')
i=next(k for k,l in enumerate(src) if l.startswith('// ============ ENTREE'));j=next(k for k,l in enumerate(src) if l.startswith('const sets='))
a=next(k for k,l in enumerate(src) if l.startswith('// Renardo sous les toiles'));b=next(k for k,l in enumerate(src) if l.startswith('function carIn'))
out=src[:i]+open('decor.js').read().rstrip().split('\n')+src[j:a]+open('plans.js').read().rstrip().split('\n')+src[b:]
s='\n'.join(out)
import re
s=s.replace("const ALL=[ha.root","const ALL=[bill,wal,walF,...notes,fork,plate,cup2,ha.root")
s=re.sub(r"const big=/.*?/\.test\(x\)","const big=/ADDITION !|JE PAYE|INVITE|VOLEUR|LA POCHE|ENFANTS|CASQUETTE|MENTEUR|À LA CAISSE|JE T'AI VU|ENCORE|MORTE|PORTEFEUILLE|OH NON|AVANT D'ENTRER|PARLE PLUS|PLUS MANGER|CHANTAGE|REFROIDIR|DU RENARD|GRATUIT|DESSERTS/i.test(x)",s)
s=re.sub(r"const j=/.*?/\.test\(x\)","const j=/ADDITION !|MENTEUR|MON PORTEFEUILLE|LE VOLEUR/.test(x)",s)
s=re.sub(r"const whip=\{.*?\}","const whip={voleur:1,poche:1,casquette:1,leve:1,menteur:1,tirent:1,morte:1,portef:1,vole:1,gratuit:1}",s)
s=s.replace("RENARDO',10,12","RENARDO',10,12").replace("hd.stuck.visible=false;","hd.stuck.visible=false;resetProps();")
s=s.replace(" if(fx.impact){"," if(fx.note!==undefined)for(let i=0;i<4;i++){const q=(fx.note*.8+i*.27)%1;g.save();g.translate((.62+sin(T*3+i)*.05+i*.05)*W,(.32-q*.2)*H);g.globalAlpha=sin(q*PI);g.font='800 110px Poppins';g.lineWidth=16;g.strokeStyle='#160a26';g.strokeText('\u266a',0,0);g.fillStyle='#ffd21f';g.fillText('\u266a',0,0);g.restore()}\n if(fx.wcarrow!==undefined){const k=back(fx.wcarrow*5);g.save();g.translate(W*.5+sin(T*12)*14,235);g.scale(k,k);g.fillStyle='#1c2a6e';g.strokeStyle='#fff';g.lineWidth=12;g.beginPath();g.moveTo(-430,0);g.lineTo(-300,-120);g.lineTo(-300,-80);g.lineTo(400,-80);g.lineTo(400,80);g.lineTo(-300,80);g.lineTo(-300,120);g.closePath();g.fill();g.stroke();g.font='800 100px Poppins';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.fillText('TOILETTES',50,8);g.restore()}\n if(fx.impact){",1)
s=s.replace(" if(sk){cam"," setL(En.tab,fx.split&&!fx.notab?1:0);\n if(sk){cam",1);assert 'setL(En.tab' in s;s=s.replace('800 110px Poppins','800 210px Poppins')
open('scenes.js','w').write(s)
