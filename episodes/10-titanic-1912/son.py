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
m.ambiance(son('vagues_1'),0,STOP,.08)
m.put(boom(1.2,48),STOP,.55);m.put(cloche(1.3,880),STOP,.2);m.put(whoosh(.5),STOP+.15,.18)


ca,pa,ch=(S(x)[0] for x in('disparu','pere','choix'))
m._add(m.amb,nappe(pa-ca+.4,49,1),ca-.1,.2,0);m._add(m.amb,nappe(ch-pa+.4,46.2,1),pa,.25,0);m._add(m.amb,nappe(D-ch,43.7,1),ch+.2,.24,0)
def toile(d=.35):t=tt(d);return nrm(flt(nz(d),300,2600)*np.sin(np.pi*t/d)**1.5)
def metal(d=1.2,f=70):
    """coque qui gemit : partiels graves qui glissent"""
    t=tt(d);o=sum(a*np.sin(2*np.pi*np.cumsum(f*r*(1+.06*np.sin(2*np.pi*1.3*t+r)))/SR) for r,a in((1,1),(2.76,.6),(5.4,.35),(8.9,.18)));return fades(nrm(o*(.6+.4*np.sin(2*np.pi*11*t))),.15,.4)
def grince(d=.5,f=420):
    """corde et poulie : grincement court"""
    t=tt(d);p=np.cumsum(f*(1+.25*np.sin(2*np.pi*2.2*t)))/SR;return fades(nrm(flt((np.mod(p,1)-.5)*(np.random.default_rng(3).random(len(t))*.4+.6),300,3200)),.05,.15)
def appel(d=.7,f=520):
    """cri d'enfant etouffe, fait maison : voyelle derriere une vitre"""
    t=tt(d);ff=f*(1+.16*np.sin(np.pi*np.minimum(t/d*1.3,1))+.012*np.sin(2*np.pi*6.5*t));p=np.cumsum(ff)/SR;x=sum(np.sin(2*np.pi*k*p)/k for k in range(1,9));return fades(nrm(flt(nrm(flt(x,450,1500))+.06*nz(d),300,1500)),.06,.22)
def goutte():t=tt(.1);return np.sin(2*np.pi*(700+2600*t)*t)*np.exp(-t*45)
def pas(f='pas_1'):return son('frappe_1',.14)
def gr(a,z,v=.07):m.ambiance(nrm(flt(nz(max(2.2,z-a+.6)),60,260)),a,z,v)
def courses(a,z,v=.24,p=.19):
    for i,x in enumerate(np.arange(a+.06,z-.08,p)):m.put(pas(),x,v*(.7+.3*(i%2)),.5 if i%2 else -.5)
a,z=S('disparu');f=mot(2,'disparu');m.ambiance(foule(3),a,z,.13);m.ambiance(son('vagues_2'),a,z,.07);courses(a,z);m.put(whoosh(.3),a-.15,.2);m.put(toile(.3),a+.22,.32,-.4);m.put(metal(1.1,74),a+.4,.2);m.put(boom(1.1,44),f-.04,.5);m.put(son('souffle_1',.4),z-.45,.24)
a,z=S('supplie');l=mot(3,'lui');m.ambiance(son('vagues_1'),a,z,.15);m.put(coeur(max(.9,z-a),96),a,.4);m.put(son('souffle_2',.4),a+.02,.26);m.put(toile(.4),a+.12,.3,-.5);m.put(toile(.4),a+.5,.28,.5);m.put(boom(1,46),l-.03,.36);m.put(goutte(),l+.35,.2,-.2);m.put(son('frappe_2',.25),l+.55,.28,.4);m.put(goutte(),z-.35,.2,.3)
a,z=S('barre');m.ambiance(foule(3),a,z,.1);m.put(whoosh(.35),a+.1,.34);m.put(son('frappe_1',.3),a+.4,.62);m.put(boom(1,48),a+.4,.5);m.put(toile(.3),a+.55,.26,-.4);m.put(metal(.9,66),a+.7,.18);m.put(pas(),z-.3,.34,.4);m.put(pas(),z-.12,.34,.4)
a,z=S('treize');v=mot(4,'vieux');m.ambiance(son('vent_1'),a,z,.12);m.put(cloche(1.4,330),a+.03,.24);m.put(boom(1,50),a+.03,.4);m.put(toile(.3),a+.5,.24);m.put(son('frappe_2',.3),a+.85,.3,.3);m.put(son('porte_1',.5),v-.04,.4);m.put(boom(1.3,40),v-.02,.6)
a,z=S('pere');h=mot(5,'hurle');m.ambiance(foule(3),a,z,.2);m.put(whoosh(.3),a,.3);m.put(grogne(.9),h-.05,.3);m.put(boom(1,46),h-.04,.5);m.put(son('frappe_1',.3),a+.22,.44,-.4);m.put(son('frappe_2',.3),h+.3,.4,.4);m.put(metal(.8,80),h+.35,.16)
a,z=S('passe');m.ambiance(son('vagues_2'),a,z,.15);m.put(toile(.35),a+.05,.34,.4);m.put(whoosh(.35),a+.25,.26);m.put(son('frappe_1',.35),a+.72,.56,-.3);m.put(grince(.4,300),a+.8,.16);m.put(boom(.9,52),a+.72,.36);m.put(son('souffle_1',.4),z-.4,.28)
a,z=S('entends');e=mot(6,'entends');m.ambiance(son('vagues_1'),a,z,.08);m.put(coeur(max(.9,z-a),70),a,.44);m.put(appel(.55,500),max(a+.05,e-.3),.22,.4);m.put(metal(.9,62),a+.4,.16);m.put(appel(.45,540),z-.5,.2,.5);m.put(toile(.25),a+.6,.22)
a,z=S('crier');c=mot(6,'crier');p=mot(6,'pont');m.ambiance(son('eau_1'),a,z,.17);m.put(whoosh(.35),a-.12,.3);m.put(appel(.7,560),a+.1,.3);m.put(son('verre_1',.3),c+.15,.26,-.3);m.put(son('frappe_2',.2),c+.35,.42,-.3);m.put(son('frappe_2',.2),c+.55,.42,.3);m.put(eau(.9),c+.7,.26);m.put(boom(1,44),p+.05,.34);m.put(appel(.5,520),p+.3,.26);m.put(son('frappe_2',.2),z-.25,.34,.3)
a,z=S('descend');q=mot(7,'minute');m.ambiance(son('vagues_2'),a,z,.1)
for i,x in enumerate(np.arange(a+.62,z-.2,.5)):m.put(grince(.3,340+60*(i%3)),x,.15,-.6 if i%2 else .6);m.put(son('horloge_1',.2),x+.25,.3)
m.put(toile(.4),a+.02,.16);m.put(metal(1.1,58),a+.8,.16);m.put(boom(1.1,44),q-.03,.48);m.put(cloche(1,880),q+.02,.15);m.put(eau(.8),z-.5,.26)
a,z=S('question');gr(a,z);m.put(coeur(max(.9,z-a),92),a,.42);m.put(toile(.35),a+.05,.28);m.put(bulle(700) if 'bulle' in globals() else goutte(),a+.1,.3);m.put(cloche(.8,990),a+.15,.14)
for i,x in enumerate(np.arange(a+.3,z-.1,.5)):m.put(son('horloge_1',.25),x,.3,.3*(-1)**i)
m.put(goutte(),a+.62,.2,.3);m.put(metal(.8,64),a+.9,.14);m.put(goutte(),a+1.3,.2,-.3)
a,z=S('choix');o_=mot(9,'ou');f=mot(9,'chercher');m.ambiance(son('eau_2'),a,z,.1);m.put(toile(.3),a+.15,.22,-.6);m.put(eau(.7),a+.5,.22,-.6);m.put(son('frappe_1',.25),a+.85,.26,-.5);m.put(boom(1,48),o_-.02,.4)
for i in range(6):m.put(pas(),o_+.1+i*.16,.34,.55)
m.put(appel(.5,540),f+.55,.24,.6);m.put(boom(2,38),f+.85,.5);m.put(cloche(1.8,196),f+.95,.17);m.put(son('frappe_2',.25),f+1.35,.28,-.5);m.put(son('horloge_1',.4),f+1.7,.28);m.put(goutte(),f+2,.2);m.put(son('horloge_1',.4),z-.35,.22)
m.proteger('trop','grand','monter','frère','disparu','viens','lui','supplie','barre','treize','vieux','passer','entends','crier','pont','minute','choix','commentaire','place','chercher')
m.finir(H+'/voice.wav',H+'/out/mix.wav',present=2.3)
