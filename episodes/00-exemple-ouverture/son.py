import sys,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../moteur')
from mixage import Mix,boom,whoosh
from bruitages import *
m=Mix(H)
# roue qui ralentit : un clic tous les ~45 degres du globe
def clic():t=tt(.05);return np.sin(2*np.pi*1500*t)*np.exp(-t*110)
us=np.linspace(0,1,4000);av=(1-us)**2*(1-us*.15)*3.2*8
for k in range(int(av[0]),0,-1):m.put(clic(),us[np.argmin(np.abs(av-k))]*1.75,.16)
m.put(coeur(1.5,110),.2,.3);m.put(montee(.7),1.05,.12);m.put(boom(1.4,48),1.75,.45)
a,z=m.scene('hook');m.ambiance(son('orage_1'),a,z,.35);m.put(boom(2.2,38),a,.7);m.put(son('verre_1',1),a+.75,.25,.4)
a,z=m.scene('baker');m.ambiance(son('feu_1'),a,z,.24)
a,z=m.scene('quake');m.ambiance(nrm(flt(nz(3),30,160)),a,z,.45);m.put(son('verre_2',1.1),a+.7,.3,-.4);m.put(son('chien_1',1),a+1.2,.16,.5)
m.rythme(0,1.35,150,.24);m.rythme(3.0,8.05,150,.3)
m.put(montee(.45),2.53,.22)
m.finir(H+'/voice.mp3',H+'/out/mix.wav')
