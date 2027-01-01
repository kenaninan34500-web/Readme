# scenes.js = moteur de l'episode 7 + decor.js + cousine.js + plans.js
import re
g=open('../07-allo/scenes.js').read().split('\n');f=lambda p:next(k for k,l in enumerate(g) if l.startswith(p))
i=f('// ============ LE SALON');j=f('const sets=');a=f("// telephone a l'oreille");b=f('function carIn')
rd=lambda n:open(n).read().rstrip().split('\n')
s='\n'.join(g[:i]+rd('decor.js')+g[j:a]+rd('plans.js')+g[b:])
s=s.replace('hd.head.add(ch);fo.head.add(cf);','hd.head.add(bon);pul.forEach((p,i)=>{hd.root.add(p)});')
s=s.replace('const sets=[K,R,Sa,En]','const sets=[K,R,Sa,En,Fa]').replace("const ALL=[tel,cake,cream,zap,co.root,","const ALL=[va1,va2,va3,event,loupe,fac,co.root,")
s=re.sub(r"const big=/.*?/i?\.test\(x\)","const big=/QUI|TOUCHÉ|CHAUFFAGE|DIX-HUIT|VINGT|MOI !|JURE|FOURRURE|SORT|PORTE|PARLER|DEGRÉS|COÛTE|FACTURE|ÉCHARPES|REGARDE|VOLEUR|SILENCE|EMPREINTES|BABOUCHE|SUJET|C'EST VOUS|AUX PIEDS|BONNET|DIX-NEUF|FÊTE|FOLLE|FATMA|COUPABLE|DÉNONCE|ALLUMÉE/i.test(x)",s)
s=re.sub(r"const j=/.*?/\.test\(x\)","const j=/QUI|CHAUFFAGE|VINGT|DIX-NEUF|SORT|SILENCE|ALLUMÉE|C'est vous/.test(x)",s)
s=re.sub(r"const whip=\{.*?\}","const whip={finit:1,emprun:1,fete:1,dormir:1,cta:1}",s)
open('scenes.js','w').write(s)
