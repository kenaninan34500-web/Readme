import sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../moteur')
from mixage import Mix,boom
from bruitages import *
m=Mix(H)
a,z=m.scene('hook');m.ambiance(son('orage_1'),a,z,.35);m.put(boom(2.2,38),0,.7);m.put(son('verre_1',1),.75,.25,.4);m.put(son('explosion_1',1.2),.05,.25)
a,z=m.scene('globe');m.put(grave(1),a+.42,.3)
a,z=m.scene('mont');m.ambiance(son('oiseaux_1'),a,z,.16);m.ambiance(foule(3),a,z,.06)
a,z=m.scene('baker');m.ambiance(son('feu_1'),a,z,.24)
a,z=m.scene('quake');m.ambiance(nrm(flt(nz(3),30,160)),a,z,.45);m.put(son('verre_2',1.1),a+.7,.3,-.4);m.put(son('chien_1',1),a+1.2,.16,.5)
m.proteger('meurs','Pompéi','79')
m.finir(H+'/voice.mp3',H+'/out/mix.wav')
