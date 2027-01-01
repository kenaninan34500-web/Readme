# scenes.js = moteur de l'episode 6 + decor.js + cousine.js + plans.js
import re
g=open('../06-addition/scenes.js').read().split('\n');f=lambda p:next(k for k,l in enumerate(g) if l.startswith(p))
i=f('// ============ LE REST');j=f('const sets=');k=f("// toile d'araignee");a=f('// bras vers');b=f('function carIn')
rd=lambda n:open(n).read().rstrip().split('\n')
s='\n'.join(g[:i]+rd('decor.js')+g[j:k]+rd('cousine.js')+["hd.head.add(ch);fo.head.add(cf);const W3=new THREE.Vector3();"]+g[k:a]+rd('plans.js')+g[b:])
s=s.replace("const ALL=[bill,wal,walF,...notes,fork,plate,cup2,","const ALL=[tel,cake,cream,zap,co.root,")
s=re.sub(r"const big=/.*?/i?\.test\(x\)","const big=/ALLÔ|QUOI|NON !|LOIN|VERRES|HAUT-PARLEUR|BOULANGER|SE MARIE|EUX|RIEN|MATINS|TÉLÉCOMMANDE|ENTENDUE|SILENCE|ÉTEINT|HIER|À QUI|TRÈS BIEN|EN FACE|CHER|D'ABORD|CRIER|DE TE DIRE|GÂTEAU/i.test(x)",s)
s=re.sub(r"const j=/.*?/\.test\(x\)","const j=/ALLÔ|QUOI|NON !|BOULANGER|MARIE|SILENCE|EUX|D'ABORD/.test(x)",s)
s=re.sub(r"const whip=\{.*?\}","const whip={souffle:1,casque:1,felic:1,quip:1,cta:1}",s)
s=s.replace("R:'#ff9a3d'}[src]","R:'#ff9a3d',C:'#c79bff',V:'#8dff9c'}[src]")
# ondes de cri : x, y, force, direction
s=s.replace(" if(fx.impact){"," if(fx.cri){const[x,y,k,dir=1]=fx.cri;g.save();g.translate(x*W,y*H);g.lineCap='round';for(let i=0;i<5;i++){const q=(T*2.6+i/5)%1,r=130+q*950;g.globalAlpha=k*(1-q)*.95;for(const[c,w]of[['#fff6c0',24]]){g.strokeStyle=c;g.lineWidth=w*(1-q*.4);g.beginPath();dir==0?g.arc(0,0,r,0,7):g.arc(0,0,r,dir>0?-.62:PI-.62,dir>0?.62:PI+.62);g.stroke()}}g.restore()}\n if(fx.btn){const[tx,q,c]=fx.btn,k=back(q*4),p=1+.04*abs(sin(T*7));g.save();g.translate(W/2,235);g.rotate(-.03);g.scale(k*p,k*p);g.fillStyle=c;g.strokeStyle='#fff';g.lineWidth=12;g.beginPath();g.roundRect(-440,-92,880,184,92);g.fill();g.stroke();g.font='800 88px Poppins';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.fillText(tx,0,8,820);g.restore()}\n if(fx.impact){",1)
open('scenes.js','w').write(s)
