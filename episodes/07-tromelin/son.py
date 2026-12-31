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
V1=next(w['s'] for w in W if w['ph']==1)
for k,x in enumerate(TICS):m.put(tic(k),x,(.5+.4*x/STOP)*(.36 if x>V1-.05 else 1),(k%2-.5)*.25)      # tics plus bas pendant la phrase dite sous le globe
m.ambiance(son('vagues_1'),0,STOP,.07)
m.put(boom(1.2,48),STOP,.55);m.put(cloche(1.3,880),STOP,.2);m.put(whoosh(.5),STOP+.15,.18)
gr,ho,ch=(S(x)[0] for x in('groupe','horizon','choix'))
m._add(m.amb,nappe(ho-gr+.4,55),gr-.1,.2,0);m._add(m.amb,nappe(ch-ho+.4,49,1),ho,.25,0);m._add(m.amb,nappe(D-ch,46.2,1),ch+.2,.24,0)
def goeland(d=.5,f=1150):
    """cri d'oiseau de mer, fait maison"""
    t=tt(d);q=f*(1+.28*np.sin(np.pi*t/d))-250*t/d;p=2*np.pi*np.cumsum(q)/SR;return fades(nrm(np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3*p))*(.6+.4*np.sin(2*np.pi*24*t)),.03,.12)
def craque(d=.5):return porte(d)
V=lambda d:nrm(flt(nz(d),120,2600)*np.sin(np.pi*tt(d)/d)**1.6)   # une vague qui casse
def tampon():return frappe(1)
a,z=S('ilot');m.ambiance(son('vagues_1'),a,z,.2);m.put(whoosh(.5),a-.1,.3);m.put(goeland(),a+.35,.13,-.5);m.put(goeland(.4,1300),a+.85,.11,.5);m.put(V(.9),a+.5,.26,.4)
a,z=S('groupe');m.ambiance(son('vagues_2'),a,z,.16);m.put(boom(1.2,46),a+.02,.5);m.put(son('vent_2',1.0),a+.25,.2,-.4);m.put(cloche(1.6,262),a+.1,.14);m.put(V(.8),z-.75,.2,.5)
a,z=S('carte');m.put(tampon(),a+.03,.36)
for i in range(8):m.put(tampon(),a+.16+i*.085,.15,-.4+i*.1)
m.put(boom(1.1,50),a+.76,.45);m.put(son('frappe_1',.4),a+.76,.34)
a,z=S('visage');m.put(coeur(max(.9,z-a),76),a,.42);m.put(boom(1.2,42),a+.04,.42);m.put(son('souffle_1',.5),a+.45,.2);m.put(epee(.5)*.6,a+.1,.1)
a,z=S('promesse');m.ambiance(son('vagues_1'),a,z,.2);m.put(craque(.7),a+.1,.22,.4);m.put(nrm(flt(nz(.35),250,2400)*np.sin(np.pi*tt(.35)/.35)**2),a+.3,.3,.3);m.put(goeland(.45),a+.8,.12,-.6);m.put(V(.8),z-.8,.24);m.put(craque(.5),z-.6,.15,.4)
a,z=S('horizon');u=(z-a)/3;m.ambiance(son('vagues_2'),a,z,.13)
for i in range(3):m.put(son('frappe_2',.3),a+i*u+.03,.36,.4);m.put(whoosh(.5),a+i*u+.25*u,.18,-.5+i*.5);m.put(cloche(1.1,392-i*49),a+i*u+.5*u,.15)
m.put(son('vent_1',1.2),a+.3,.2)
a,z=S('pousse');m.ambiance(son('vagues_1'),a,z,.24);k=0
while a+k*.36<z-.15:m.put(son('pas_%d'%(1+k%2),.3),a+k*.36,.26,-.5);k+=1
m.put(craque(.6),a+.05,.26);m.put(son('eau_1',.8),a+.5,.32,.4);m.put(son('souffle_2',.4),a+.3,.22,-.4);m.put(V(.9),a+1.0,.34,.5);m.put(son('eau_2',.7),z-.75,.28,.4)
a,z=S('large');m.ambiance(son('vagues_2'),a,z,.24);m.put(craque(.8),a+.1,.2);m.put(V(1.1),a+.15,.3,-.5);m.put(son('vent_1',1.4),a+.3,.24);m.put(boom(1.2,40),mot(7,'cinq')-.1,.45);m.put(V(1.0),z-1.0,.32,.5)
a,z=S('place');m.ambiance(son('vagues_1'),a,z,.15);m.put(coeur(z-a,100),a,.42);m.put(cloche(1.2,660),a+.08,.18);m.put(craque(.5),a+.5,.2,-.4);m.put(son('eau_1',.6),a+.95,.2,.4)
a,z=S('main');m.put(whoosh(.35),a+.02,.4);m.put(coeur(z-a,116),a,.44);m.put(montee(max(.5,z-a-.1)),a,.22);m.put(V(.8),a+.35,.26,.5);m.put(son('souffle_1',.4),a+.7,.2)
a,z=S('comm');m.put(nrm(np.sin(2*np.pi*(420*tt(.14)+1700*tt(.14)**2))*np.exp(-tt(.14)*22)),a+.05,.32);m.put(cloche(.9,880),a+.15,.13);m.put(son('horloge_1',.4),a+.55,.24);m.put(son('horloge_1',.4),a+1.05,.26);m.put(whoosh(.3),z-.3,.18);m.ambiance(son('vagues_2'),a,z,.1)
a,z=S('choix');o=mot(10,'ou')-.02;c=mot(10,'promis');m.ambiance(son('vagues_1'),a,z,.17);m.put(craque(.4),a+.02,.1,-.6);m.put(V(.8),a+.8,.22,-.6);m.put(boom(1,48),o,.34);m._add(m.fx,son('feu_1',min(3.5,z-o)),o,.4,.5);m.put(son('horloge_1',.4),o+.55,.22);m.put(son('horloge_1',.4),o+1.05,.22);m.put(boom(2,38),c+.98,.55);m.put(cloche(1.8,196),c+1.1,.18);m.put(son('vent_2',1.2),c+1.5,.2);m.put(son('horloge_1',.4),z-.65,.2)
v2=next(w['s'] for w in W if w['ph']==2);m.put(whoosh(.3),v2-.2,.2)
m.proteger('terre','îlot','océan','Indien','quatre-vingts','arrachés','Madagascar','vendus','promis','revenir','vide','radeau','cinq','cents','kilomètres','place','partent','maintenant','commentaire','montes','attends','bateau')
m.finir(H+'/voice.wav',H+'/out/mix.wav',present=2.3)
