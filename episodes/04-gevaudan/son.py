"""Son sobre, inspire de la video envoyee par le proprietaire : nappe grave continue, pas de batterie, un vrai bruit par action, un choc grave aux moments forts."""
import sys,os,json,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../moteur')
import mixage
from mixage import Mix,boom,whoosh
from bruitages import *
from scipy.signal import butter,sosfilt
mixage.impact=lambda:boom(1.1,44)*.55            # mots forts : simple choc grave
mixage.declic=lambda:np.zeros(100)               # pas de clic aux recadrages
m=Mix(H);W=json.load(open(H+'/words.json'))
def mot(ph,x):return next(w['s'] for w in W if w['ph']==ph and x in w['t'].lower())
def clic(f=1500):t=tt(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*110)
def grogne(d=1.2):
    t=tt(d);f=62+10*np.sin(2*np.pi*2.3*t);p=np.cumsum(f)/SR;return fades(nrm(flt((np.mod(p,1)<.25).astype(float)*(1+.5*nz(d))*(.6+.4*np.sin(2*np.pi*27*t)),70,900)),.05,.2)
def nappe(d,base=55,tension=0):
    """nappe grave originale : accord mineur tres lent, souffle sourd"""
    t=tt(d);o=np.zeros(len(t))
    for r,a in((1,1),(1.5,.5),(2,.4),(2.378,.3),(3,.16))+(((2.119,.3),(4.238,.1)) if tension else ()):
        for q in(-.35,.35):o+=a*np.sin(2*np.pi*(base*r+q*r)*t+r+q)*(.75+.25*np.sin(2*np.pi*(.11+.04*r)*t+r))
    return fades(nrm(nrm(o)+.3*nrm(flt(nz(d),60,260))),.4,.6)
D=m.info['DUR'];S=lambda n:m.scene(n)
def tic(k):
    """tic de roue de la fortune, fait maison : languette souple qui claque sur un picot en bois"""
    t=tt(.13);f=1+.05*np.sin(k*2.7);return nrm(.9*np.sin(2*np.pi*350*f*t)*np.exp(-t*42)+.7*np.sin(2*np.pi*1240*f*t)*np.exp(-t*75)+.35*np.sin(2*np.pi*2650*f*t)*np.exp(-t*120)+.9*nrm(flt(nz(.13),1800,12000))*np.exp(-t*420))
STOP,NT=3.2,31;us=np.linspace(0,1,32001);an=(1-us)**2*(1-us*.15)*NT-.35;ix=[i for i in range(1,32001) if np.floor(an[i-1])>np.floor(an[i]) and an[i]>-1];TICS=us[ix]*STOP
print('tics',len(TICS),'ecarts ms',(np.diff(TICS)*1000).round().astype(int).tolist())
for k,x in enumerate(TICS):m.put(tic(k),x,.5+.4*x/STOP,(k%2-.5)*.25)
m.ambiance(son('vent_2'),0,STOP,.05)
m.put(boom(1.2,48),STOP,.55);m.put(cloche(1.3,880),STOP,.2);m.put(whoosh(.5),STOP+.15,.18)
a=S('yeux')[0];b=S('bond')[0];c=S('nom')[0];e=S('choix')[0]
m._add(m.amb,nappe(a+.4,65.4),0,.10,0);m._add(m.amb,nappe(b-a+.5,55),a,.27,0);m._add(m.amb,nappe(c-b+.5,49,1),b,.32,0);m._add(m.amb,nappe(D-c,46.2,1),c,.30,0)
a,z=S('yeux');m.ambiance(son('vent_1'),a,z,.14);m.put(boom(1.5,40),a,.4);m.put(son('souffle_1',.6),a+.9,.18);m.put(grogne(z-a-.2),a+.25,.3)
a,z=S('sabot');m.ambiance(son('vent_2'),a,z,.16);m.put(son('frappe_1',.4),a+.03,.26);m.put(son('corbeau_1',.9),z-.55,.14,.5)
a,z=S('toi');m.ambiance(son('vent_1'),a,z,.12);m.put(coeur(z-a,85),a,.4);m.put(son('souffle_2',.5),a+.3,.16);m.put(grave(1),a+1.05,.24)
a,z=S('troupeau');m.ambiance(son('vent_2'),a,z,.12);m.put(son('vache_1',1.3),a+.2,.2,-.5);m.put(cloche(.8,740),a+.7,.09,.4);m.put(son('mouton_1',.8),a+1.4,.12,.5);m.put(cloche(.8,830),a+1.8,.08,-.4)
a,z=S('batons');m.ambiance(son('vent_1'),a,z,.12)
for i in range(3):m.put(frappe(1),a+.25+i*.16,.3,(i-1)*.5)
m.put(son('pas_1',.7),a+1.3,.18)
a,z=S('lame');m.ambiance(son('vent_2'),a,z,.1);m.put(epee(1.2),a+.35,.2);m.put(son('porte_1',.5),a+1.1,.1)
a,z=S('tourne');m.ambiance(son('vent_1'),a,z,.14)
for i in range(int((z-a)/.34)):m.put(son('pas_2',.25),a+i*.34,.22,np.sin(i*1.2)*.9)
m.put(grogne(1.2),a+.4,.26,.6);m.put(son('souffle_1',.5),z-.45,.18)
a,z=S('bond');b=mot(8,'bondit');m.put(montee(.45),max(a,b-.45),.2);m.put(boom(1.4,40),b+.28,.6);m.put(grogne(max(.4,z-b-.2)),b+.2,.3)
a,z=S('frappe');r,v=mot(9,'recule'),mot(9,'revient');m.put(frappe(1),a+.12,.4,-.4);m.put(frappe(1),a+.3,.34,.4);m.put(whoosh(.4),r,.2,.4);m.put(boom(1,46),v+.2,.4);m.put(grogne(.8),v+.1,.3)
a,z=S('bras');b=mot(10,'bras');m.ambiance(son('vent_2'),a,z,.12);m.put(whoosh(.3),a,.2);m.put(grogne(1),a+.4,.2);m.put(son('scie_1',.3),b-.25,.1);m.put(boom(.9,50),b+.15,.35)
a,z=S('emporte');m.ambiance(son('vent_1'),a,z,.2);m.put(sabots(z-a),a,.22,.4);m.put(whoosh(.6),a+.7,.18,.6)
a,z=S('nom');m.ambiance(son('vent_2'),a,z,.18);m.put(cloche(1.8,196),a+.05,.12);m.put(coeur(z-a-.3,95),a+.3,.36);m.put(son('corbeau_2',.6),z-.5,.1,-.5)
a,z=S('copain');m.ambiance(son('vent_1'),a,z,.12);m.put(son('souffle_1',.5),a+.05,.2);m.put(frappe(1),a+.7,.18);m.put(whoosh(.4),z-.75,.16,-.5);m.put(son('pas_1',.6),z-.35,.26,-.6)
a,z=S('serre');m.put(coeur(z-a,80),a,.42);m.put(son('porte_1',.5),a+.5,.14)
a,z=S('secondes')
for i in range(3):m.put(son('horloge_1',.4),a+i*(z-a)/3,.36);m.put(boom(.6,50),a+i*(z-a)/3,.3)
a,z=S('choix');c=mot(16,'chercher');m.ambiance(son('vent_1'),a,z,.14);m.put(coeur(c-a+.6,75),a+.1,.36);m.put(boom(2,38),c+.75,.5);m.put(son('pas_2',.5),a+.9,.16,-.5);m.put(son('vent_2',1),c+1.9,.12);m.put(cloche(1.8,196),c+1.1,.14)
m.proteger('troupeau','tourne','nom','copain','Gévaudan','tué','onze','chercher','bondit','Vous','frappez','enfuit','emporte','Soudain','recule','petit','crie')
m.finir(H+'/voice.wav',H+'/out/mix.wav',present=2.3)
