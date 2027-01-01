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

ca,pl,ch=(S(x)[0] for x in('chute','plan','choix'))
m._add(m.amb,nappe(pl-ca+.4,49),ca-.1,.2,0);m._add(m.amb,nappe(ch-pl+.4,46.2,1),pl,.25,0);m._add(m.amb,nappe(D-ch,43.7,1),ch+.2,.24,0)
def goutte(f=900):
    """goutte d'eau dans une galerie, avec deux echos"""
    def g1():t=tt(.12);return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*38)
    return seq(.75,[(0,g1(),1),(.2,g1(),.4),(.4,g1(),.18)])
def eboulis(n=9,d=.8):
    """petites pierres qui roulent"""
    def p():t=tt(.09);f=rng.uniform(160,520);return np.sin(2*np.pi*f*t)*np.exp(-t*50)+.6*nrm(flt(nz(.09),400,3500))*np.exp(-t*70)
    return seq(d,[(rng.uniform(0,d-.12),p(),rng.uniform(.4,1)) for _ in range(n)])
def craque(d=.5):return porte(d)
def air(d):return nrm(flt(nz(d),350,2200)*np.sin(np.pi*tt(d)/d)**1.4)
def macher():t=tt(.16);return nrm(flt(nz(.16),700,5200)*(rng.random(len(t))>.55))*np.exp(-t*16)
def grotte(a,z,v=.1):m.ambiance(nrm(flt(nz(max(2.2,z-a+.6)),50,210)),a,z,v)
v2=next(w['s'] for w in W if w['ph']==2);m.put(whoosh(.3),v2-.25,.2)
a,z=S('chute');grotte(a,z);m.put(son('souffle_1',.4),a+.05,.26);m.put(whoosh(.4),a+.25,.3);m.put(boom(1.1,44),a+.68,.62);m.put(son('frappe_1',.4),a+.68,.4);m.put(eboulis(),a+.78,.3,.4);m.put(goutte(),min(a+1.35,z-.35),.2,-.5)
a,z=S('fond');m.put(eboulis(12,1.0),a+.1,.2,-.4);m.put(whoosh(.8),a+.05,.26);m.put(craque(.8),a+.35,.2,.4);m.put(boom(1.3,38),a+min(1,(z-a)*.7),.26);m.put(goutte(760),a+.75,.2,.5)
a,z=S('lampe');e=mot(3,'teintes')-.28;m._add(m.fx,son('feu_1',max(.4,e-a)),a,.34,0);m.put(son('verre_1',.35),a+.12,.14,.3);m.put(son('frappe_2',.3),a+.45,.16,-.3);m.put(air(.35),e-.02,.4);m.put(boom(1,46),e+.05,.4)
a,z=S('yeux');m.put(coeur(max(.9,z-a),72),a,.44);m.put(goutte(1050),a+.12,.24,-.6);m.put(son('souffle_2',.4),a+.5,.2,.4);m.put(goutte(820),a+.85,.2,.6)
a,z=S('ecorce');grotte(a,z);q=.05
while a+q<z-.12:m.put(macher(),a+q,.34,.15);q+=.238*2
m.put(craque(.35),a+.1,.3,.3);m.put(son('frappe_2',.25),a+.75,.2,.4);m.put(goutte(),z-.5,.15,-.6)
a,z=S('air');f=mot(5,'sens');grotte(a,z,.07);m.put(goutte(1000),a+.05,.2,.5);m.put(air(1.3),f-.05,.42,-.3);m.put(cloche(1.5,784),f+.1,.13);m._add(m.amb,son('vent_2',max(1,z-f)),f+.1,.2,.2);m.put(air(.7),z-.75,.28,.5)
a,z=S('porter');f=mot(6,'faible');grotte(a,z);m.put(son('souffle_1',.45),a+.03,.32);m.put(nrm(flt(nz(.35),250,2400)*np.sin(np.pi*tt(.35)/.35)**2),a+.3,.3);m.put(son('pas_1',.3),a+.55,.26,-.3);m.put(boom(.9,48),f+.2,.42);m.put(eboulis(6,.6),f+.28,.24,.4);m.put(goutte(),z-.4,.16,-.5)
a,z=S('souffle');m.put(coeur(max(.9,z-a),62),a,.44);m.put(son('souffle_2',.5),a+.08,.24);m.put(goutte(700),a+.75,.18,.6);m.put(boom(1.2,40),mot(7,'partir')-.12,.3)
m.put(son('souffle_1',.45),z-.75,.2,-.3);m.put(goutte(880),z-.35,.14,.5)
a,z=S('plan');f=mot(8,'jamais');grotte(a,z);q=.1;n=0
while a+q<f-.1:m.put(son('pas_%d'%(1+n%2),.3),a+q,.3-.02*n,-.5+.12*n);q+=.3;n+=1
m.put(boom(1.3,38),f-.03,.5);m.put(air(.3),f-.05,.3,-.5);m.put(goutte(620),f+.65,.2,-.4)
a,z=S('paupieres');m.put(coeur(max(.9,z-a),54),a,.48);m.put(cloche(.9,880),a+.12,.13);m.put(whoosh(.3),a+.35,.24);m.put(son('horloge_1',.4),a+.85,.26);m.put(son('horloge_1',.4),a+1.4,.28);m.put(whoosh(.7),z-.85,.26)
a,z=S('choix');o=mot(10,'ou')-.02;c=mot(10,'frais');grotte(a,z,.08);m.put(son('souffle_1',.4),a+.15,.2,-.6);m.put(goutte(),a+.7,.2,-.6);m.put(boom(1,48),o,.34);m.put(air(1.4),o+.1,.34,.5)
for i,x in enumerate((.35,.7,1.05)):m.put(son('pas_%d'%(1+i%2),.3),o+x,.24,.5)
m.put(boom(2,38),c+.8,.55);m.put(cloche(1.8,196),c+.9,.18);m.put(goutte(560),c+1.5,.22);m.put(son('horloge_1',.4),z-.65,.2)
m.proteger('mort','père','noir','mine','française','lampes','éteintes','bois','survivre','frais','faible','porter','pars','jamais','retrouver','commentaire','yeux','restes')
m.finir(H+'/voice.wav',H+'/out/mix.wav',present=2.3)
