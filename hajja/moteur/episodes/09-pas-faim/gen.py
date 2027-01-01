# scenes.js = moteur de l'episode 8 + decor.js (patio, plante) + plans.js
import re
g=open('../08-chauffage/scenes.js').read().split('\n');f=lambda p:next(k for k,l in enumerate(g) if l.startswith(p))
j=f('const sets=');a=f('const lk=');b=f('function carIn')
rd=lambda n:open(n).read().rstrip().split('\n')
s='\n'.join(g[:j]+rd('decor.js')+g[j:a]+rd('plans.js')+g[b:])
s=s.replace('import {merge as','import {Arm,merge as',1).replace('const sets=[K,R,Sa,En,Fa]','const sets=[K,R,Sa,En,Fa,Pt]').replace('const ALL=[','const ALL=[pl.root,as1,mar,lo,cap2,')
s=s.replace("false,En.sc);for(let i=0;i<120","false,Pt.sc);for(let i=0;i<120").replace("mat('#d9d0e0'),true,En.sc)","mat('#d9d0e0'),true,Pt.sc)")
s=s.replace(' setL(En.tab,',' setL(gr,1);setL(Pt.tab,fx.split&&!fx.notab?1:0);setL(En.tab,').replace('resetProps();capSnow','resetProps();gr.visible=false;feuille.visible=false;capSnow')
s=s.replace("const capSnow=G(hd.cap)","const cap2=hd.cap.clone(true);cap2.visible=true;const lo=C.Ladle();const feuille=G(fo.head);for(let i=0;i<5;i++)M(sph(.16,12,8),i%2?'#6cd05c':'#3fa048',{to:feuille,p:[(i-2)*.09,.60+.05*(i%2),.05],r:[.2,0,(2-i)*.5],s:[.55,1.5,.3]});const capSnow=G(hd.cap)")
s=re.sub(r"const big=/.*?/i?\.test\(x\)","const big=/[A-ZÉÇ]{4}|PAS FAIM|QUI a dit|Vite|estomac|maigre|le vent|fermée|plante !|C'est moi|trop bon|secours|chante|cuisini|Pardon|tout mangé|mamie|belle,|câlin|Abonne|Et moi/.test(x)",s)
s=re.sub(r"const j=/.*?/\.test\(x\)","const j=/FAIM|ENCORE|MANGE|EXPLOSER|MARMITE|secours|PLAFOND/.test(x)",s)
s=re.sub(r"const whip=\{.*?\}","const whip={bouge:1,casq:1,petite:1,cta:1}",s)
open('scenes.js','w').write(s)
