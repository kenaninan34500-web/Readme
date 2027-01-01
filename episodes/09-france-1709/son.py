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
m.ambiance(son('vent_1'),0,STOP,.07)
m.put(boom(1.2,48),STOP,.55);m.put(cloche(1.3,880),STOP,.2);m.put(whoosh(.5),STOP+.15,.18)

ca,pa,ch=(S(x)[0] for x in('cache','partage','choix'))
m._add(m.amb,nappe(pa-ca+.4,49),ca-.1,.2,0);m._add(m.amb,nappe(ch-pa+.4,46.2,1),pa,.25,0);m._add(m.amb,nappe(D-ch,43.7,1),ch+.2,.24,0)
def grains(d=.6,n=26):
    """graines qui tombent : petits chocs secs et aigus"""
    def p():t=tt(.03);f=rng.uniform(1800,4200);return np.sin(2*np.pi*f*t)*np.exp(-t*190)+.5*nrm(flt(nz(.03),2500,11000))*np.exp(-t*240)
    return seq(d+.05,[(rng.uniform(0,d),p(),rng.uniform(.3,1)) for _ in range(n)])
def paille(d=.5):
    """paille froissee"""
    t=tt(d);return fades(nrm(nrm(flt(nz(d),1500,9000))*(rng.random(len(t))>.7)*(.35+.65*np.abs(np.sin(2*np.pi*5.3*t)))),.03,.15)
def toile(d=.35):t=tt(d);return nrm(flt(nz(d),300,2600)*np.sin(np.pi*t/d)**1.5)
def casse():
    """tige gelee qui casse net"""
    t=tt(.16);return nrm(nrm(flt(nz(.16),1400,9500))*np.exp(-t*60)+.8*np.sin(2*np.pi*820*t)*np.exp(-t*70))
def gr(a,z,v=.07):m.ambiance(nrm(flt(nz(max(2.2,z-a+.6)),60,260)),a,z,v)
a,z=S('cache');gr(a,z);m.put(whoosh(.3),a-.2,.2);m.put(toile(.5),a+.1,.3,-.2);m.put(paille(.6),a+.3,.34);m.put(boom(1,46),mot(2,'caches')-.05,.4);m.put(son('souffle_1',.4),a+.75,.18,.5);m.put(paille(.55),a+1.05,.34,.3);m.put(grains(.3,10),a+1.45,.26);m.put(coeur(max(.9,z-a),84),a,.3)
a,z=S('gel');q=mot(3,'tu');m.ambiance(son('vent_1'),a,z,.17);m.put(son('vent_2',1),a+.05,.28,-.4);m.put(cloche(.8,1200),a+.3,.1);m.put(son('corbeau_1',.7),a+.55,.24,.5);m.put(casse(),q-.03,.6);m.put(boom(1,50),q,.42);m.put(grains(.4,12),q+.1,.24);m.put(casse(),q+.45,.26,-.5);m.put(casse(),q+.8,.2,.5)
a,z=S('mois');gr(a,z);m.ambiance(son('feu_1'),a,z,.12);m.put(son('frappe_1',.3),a+.05,.3);m.put(cloche(.35,1500),a+.35,.15,.2);m.put(toile(.6),a+.55,.2);m.put(cloche(.3,1650),a+.85,.13,.3);m.put(son('frappe_2',.3),mot(4,'un')-.03,.34,-.3);m.put(son('souffle_2',.4),z-.45,.2)
a,z=S('semer');m.ambiance(son('oiseaux_1'),a,z,.08);m.put(grains(z-a,44),a+.05,.42);m.put(toile(.35),a+.12,.26,-.3);m.put(boom(.8,52),mot(5,'mes')-.02,.3);m.put(toile(.3),a+.75,.22,.3)
a,z=S('famille');m.ambiance(son('oiseaux_2'),a,z,.16);m.put(son('rire_1',.9),a+.1,.26,.4);m.put(son('frappe_1',.25),a+.2,.26,-.3);m.put(cloche(1,1047),a+.15,.13);m.put(son('coq_1',.8),a+.55,.15,-.6);m.put(son('frappe_2',.25),a+.85,.24,.3);m.put(toile(.3),a+1.15,.2)
a,z=S('partage');f=mot(6,'personne');k=mot(6,'il');gr(a,z);m.put(epee(.5),a+.02,.16);m.put(son('frappe_1',.35),a+.27,.6);m.put(boom(1,48),a+.28,.5);m.put(grains(.6,34),a+.35,.42);m.put(toile(.3),a+.55,.22);m.put(son('frappe_2',.25),k-.1,.3,-.5);m.put(son('frappe_2',.25),k+.12,.3,.5);m.put(boom(1.1,42),f,.5);m.put(son('frappe_1',.3),f+.02,.34)
a,z=S('trouve');f=mot(7,'trouve');gr(a,z);m.put(paille(.5),a+.08,.48);m.put(son('porte_1',.5),a+.3,.16,.5);m.put(paille(.4),a+.55,.36,-.3);m.put(boom(1.2,40),f-.03,.48);m.put(grains(.3,12),f+.15,.28);m.put(son('souffle_1',.4),f+.35,.3,.5)
a,z=S('souffle');m.ambiance(son('feu_1'),a,z,.09);m.put(coeur(max(.9,z-a),62),a,.42);m.put(son('souffle_2',.5),a+.08,.22);m.put(toile(.5),a+.7,.18,.4);m.put(boom(1.2,40),mot(8,'semer')-.15,.28);m.put(cloche(1.2,659),mot(8,'semer')+.3,.1);m.put(son('vent_2',.9),z-1,.14,-.4);m.put(toile(.35),z-.4,.2)
a,z=S('question');gr(a,z);m.put(coeur(max(.9,z-a),78),a,.38);m.put(toile(.35),a+.08,.3);m.put(cloche(.9,880),a+.15,.12);m.put(grains(.25,8),a+.8,.24,.3);m.put(son('horloge_1',.4),a+1.25,.24);m.put(son('souffle_1',.35),a+1.6,.2,-.4);m.put(son('horloge_1',.4),a+2.1,.26);m.put(toile(.4),z-.4,.2)
a,z=S('choix');o_=next(w['s'] for w in W if w['ph']==10 and w['t'].lower()=='ou');f=mot(10,'graines');gr(a,z);m.put(cloche(.3,1500),a+.2,.15,-.6);m.put(son('frappe_1',.25),a+.45,.26,-.6);m.put(toile(.3),a+.8,.2,-.5);m.put(boom(1,48),o_-.02,.34);m.put(grains(1,34),o_+.05,.34,.6);m.put(son('vent_2',1),o_+.1,.16,.5)
m.put(cloche(.3,1400),a+1.15,.13,-.5);m.put(toile(.3),o_-.3,.2,-.4)
m.put(grains(.4,14),o_+.6,.3,.5);m.put(boom(2,38),f+.8,.5);m.put(cloche(1.8,196),f+.9,.17);m.put(grains(.5,14),f+1.35,.24,.5);m.put(son('horloge_1',.4),f+1.9,.2);m.put(son('horloge_1',.4),z-.4,.16)
m.proteger('mère','faim','caches','graines','gel','blé','nourrir','mois','sèmes','été','partagé','personne','trouve','sac','semer','tiendrai','commentaire','nourris')
m.finir(H+'/voice.wav',H+'/out/mix.wav',present=2.3)
