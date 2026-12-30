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
for k,x in enumerate(TICS):m.put(tic(k),x,(.5+.4*x/STOP)*(.45 if x>V1-.05 else 1),(k%2-.5)*.25)      # tics plus bas pendant la phrase dite sous le globe
m.ambiance(son('vent_2'),0,STOP,.05)
m.put(boom(1.2,48),STOP,.55);m.put(cloche(1.3,880),STOP,.2);m.put(whoosh(.5),STOP+.15,.18)
vi,ru,pi,ch=(S(x)[0] for x in('ville','rue','pied','choix'))
m._add(m.amb,nappe(vi+.4,65.4),0,.10,0);m._add(m.amb,nappe(pi-vi+.2,55),vi,.24,0);m._add(m.amb,nappe(D-pi,46.2,1),pi+.25,.28,0)
def tambour(f=92):t=tt(.4);return nrm(np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*30))/30))*np.exp(-t*12)+.35*nrm(flt(nz(.4),300,2600))*np.exp(-t*45))
def flute(notes,d=.19):
    o=[]
    for f in notes:t=tt(d);o.append(fades(np.sin(2*np.pi*f*t+.25*np.sin(2*np.pi*5.5*t))+.3*np.sin(4*np.pi*f*t)+.05*nz(d),.015,.04))
    return nrm(np.concatenate(o))
AIR=[587,659,698,659,587,523,587,440,587,698,784,698,659,587,523,587]          # petit air original
def pas(a,z,e=.36,v=.22):
    k=0
    while a+k*e<z-.1:m.put(son('pas_%d'%(1+k%2),.3),a+k*e,v,(k%2-.5)*.8);k+=1
a,z=S('ville');m.ambiance(son('oiseaux_1'),a,z,.12);m.ambiance(foule(z-a),a,z,.07);m.put(whoosh(.4),a-.1,.2);m.put(cloche(1.6,392),a+.15,.13,-.3);pas(a+.2,z,.38,.2)
a,z=S('pleure');m.ambiance(son('vent_1'),a,z,.09);m.put(son('souffle_1',.6),a+.1,.22);pas(a+.25,z,.4,.18);m.put(son('souffle_2',.5),z-.45,.16)
a,z=S('pieds');m.ambiance(son('vent_2'),a,z,.08);pas(a+.02,z,.34,.42);m.put(son('porte_1',.4),a+.5,.1)
a,z=S('rue');c=mot(4,'centaines');m.ambiance(foule(z-a),a,z,.2);pas(a+.1,z,.19,.26);m.put(montee(.7),max(a,c-.75),.14);m.put(boom(1.2,46),c+.6,.4);m.put(son('rire_1',.6),a+.7,.08,.6)
a,z=S('notables');m.ambiance(foule(z-a),a,z,.08);m.put(son('porte_2',.6),a,.22);m.put(cloche(1.2,740),a+.75,.1,.4);m.put(grave(1),z-.75,.2);m.put(son('toux_1',.5),a+1.15,.1,-.5)
a,z=S('musique');k=0
while a+k*.24<z-.05:m.put(tambour(92 if k%4 else 74),a+k*.24,.34 if k%2==0 else .2,-.4);k+=1
m._add(m.fx,flute(AIR)[:int((z-a)*SR)],a,.1,.4);m.ambiance(foule(z-a),a,z,.12)
a,z=S('scene');m.ambiance(son('oiseaux_2'),a,z,.06);k=0
while a+k*.42<z-.05:m.put(son('frappe_%d'%(1+k%2),.3),a+k*.42,.42,.2);m.put(frappe(1),a+k*.42,.3,.2);k+=1
m.put(son('scie_1',.7),a+.55,.1,-.6)
a,z=S('pied');b=mot(7,'bouge');m.put(son('horloge_1',.4),a+.62,.2);m.put(son('horloge_1',.4),a+1.0,.24);m.put(son('souffle_2',.5),a+.25,.12);m.put(boom(1,42),a+.3,.24)
for i in range(4):
    t=b+.05+(i+1)*np.pi*2/13-.12
    if t<z:m.put(frappe(1),t,.36);m.put(son('pas_1',.25),t,.24)
a,z=S('main');m.ambiance(son('vent_1'),a,z,.1);m.put(whoosh(.45),a+.05,.24);m.put(coeur(z-a,78),a,.34);m.put(son('souffle_1',.5),a+.7,.14)
a,z=S('tiens');m.put(coeur(z-a,92),a,.42);m._add(m.fx,flute(AIR[:8],.21),a+.6,.05,.3);m.put(son('porte_1',.4),a+.9,.09);m.put(tambour(80),z-.5,.16)
a,z=S('tombe');c=mot(10,'tombe');m.ambiance(son('vent_2'),a,z,.12);m.put(coeur(z-a,104),a,.38);pas(a+.1,c,.3,.2);m.put(whoosh(.5),c-.1,.2);m.put(boom(1.3,42),c+.25,.5)
a,z=S('comm');m.put(nrm(np.concatenate([tt(.02)*0,np.sin(2*np.pi*(420*tt(.14)+1700*tt(.14)**2))*np.exp(-tt(.14)*22)])),a+.02,.3);m.put(cloche(.9,880),a+.12,.14);m.put(whoosh(.3),z-.3,.14);m.put(son('horloge_1',.4),a+.75,.2)
a,z=S('choix');c=mot(12,'enfuis');m.ambiance(foule(z-a),a,z,.06);m.put(coeur(max(1,c-a+.7),76),a+.05,.38);m.put(son('souffle_1',.5),a+.55,.12,-.5);m.put(son('pas_2',.5),c-.3,.14,.6);m.put(boom(2,38),c+.8,.5);m.put(cloche(1.8,196),c+1.0,.16);m.put(son('vent_2',1.2),c+1.5,.12)
m.proteger('Strasbourg','quatre','jours','centaines','folle','danser','scène','pied','tiens','laisses','tombe','commentaire','prends','enfuis')
m.finir(H+'/voice.wav',H+'/out/mix.wav',present=2.3)
