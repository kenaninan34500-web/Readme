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
m.ambiance(son('vent_2'),0,STOP,.05)
m.put(boom(1.2,48),STOP,.55);m.put(cloche(1.3,880),STOP,.2);m.put(whoosh(.5),STOP+.15,.18)
ru,ph,ch=(S(x)[0] for x in('rue','phares','choix'))
m._add(m.amb,nappe(ph-ru+.4,55),ru-.1,.22,0);m._add(m.amb,nappe(ch-ph+.4,49,1),ph,.27,0);m._add(m.amb,nappe(D-ch,46.2,1),ch+.2,.26,0)
def moteur(d,f0=38,f1=62):
    """vieux moteur qui approche : explosions graves irregulieres, sourdes puis plus claires"""
    t=tt(d);f=f0+(f1-f0)*t/d+1.5*np.sin(2*np.pi*5*t);p=np.cumsum(f)/SR;c=(np.mod(p,1)<.3)*(1+.35*np.sin(2*np.pi*p/4))+.35*(np.mod(p*2,1)<.25)
    return fades(nrm(nrm(flt(c-c.mean(),45,420))+.35*(t/d)*nrm(flt(c-c.mean(),400,1800))+.12*nrm(flt(nz(d),100,900))),.08,.12)*(.35+.65*(t/d)**1.3)
def klaxon(d=.35,g=1):
    t=tt(d);x=sum(np.sign(np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*6*t))) for f in(311*g,370*g));return fades(nrm(flt(x,280,1500)),.02,.07)
def pas(a,z,e=.36,v=.22):
    k=0
    while a+k*e<z-.1:m.put(son('pas_%d'%(1+k%2),.3),a+k*e,v,(k%2-.5)*.8);k+=1
a,z=S('rue');m.ambiance(son('vent_1'),a,z,.16);m.put(whoosh(.45),a-.1,.22);m.put(cloche(2,330),a+.1,.16,-.4);m.put(cloche(2,262),a+.75,.15,-.4);m.put(son('toux_1',.6),a+.45,.24,.4);m.put(son('pas_1',.3),a+.95,.24);m.put(son('toux_2',.5),z-.55,.17,-.6)
a,z=S('mains');l=mot(3,'lâche');m.ambiance(son('vent_2'),a,z,.12);pas(a+.1,l-.35,.34,.28);m.put(son('souffle_1',.4),a+.3,.2);m.put(boom(1.1,46),l+.05,.55);m.put(whoosh(.35),l+.02,.34);m.put(frappe(1),l+.03,.4);m.put(son('souffle_2',.4),l+.45,.22)
a,z=S('bras');m.ambiance(son('vent_1'),a,z,.16);m.put(whoosh(.45),a+.02,.32);m.put(whoosh(.3),a+.6,.18,.5);m.put(coeur(z-a,72),a,.3)
a,z=S('vide');m.ambiance(son('vent_2'),a,z,.14);m.put(son('souffle_1',.6),a+.1,.26);m.put(coeur(z-a,80),a,.36);m.put(son('souffle_2',.5),a+.85,.22);m.put(cloche(1.4,196),z-.6,.1,.6)
a,z=S('crie');m.ambiance(son('vent_1'),a,z,.14);m.put(whoosh(.4),a-.08,.24);pas(a+.12,z,.3,.15);m.put(klaxon(.3,.9),a+1.0,.13,-.8);m.put(klaxon(.22,.9),a+1.36,.12,-.8);m.put(son('chien_1',.5),a+1.45,.12,.8);m.put(grave(1),z-.7,.22)
a,z=S('phares');m.put(moteur(z-a+.15),a,.5);m.put(son('porte_1',.4),a+.35,.12);m.put(klaxon(.4),z-.45,.26);m.put(montee(.8),z-.85,.16);m.put(boom(1.1,44),a+.05,.4)
a,z=S('court');m.put(moteur(z-a,46,54)*.8,a,.26);m.put(coeur(z-a,104),a,.42);m.put(whoosh(.3),a+.12,.3);m.put(son('pas_1',.3),a+.02,.34);m.put(son('pas_2',.3),a+.55,.3);m.put(son('souffle_1',.4),a+.75,.2)
a,z=S('roue');m.put(moteur(z-a+.2,60,84),a,.6);m.put(whoosh(.5),a,.34);m.put(boom(1.2,42),a+.04,.5);m.put(son('eau_1',.5),a+.15,.18)
a,z=S('reste');m.put(moteur(z-a,42,62),a,.34);m.put(coeur(z-a,92),a,.42);m.put(son('horloge_1',.4),a+.4,.24);m.put(son('horloge_1',.4),a+.95,.26);m.put(son('souffle_2',.4),a+.7,.18)
a,z=S('visage');m.put(moteur(z-a,62,90),a,.46);m.put(montee(max(.4,z-a-.1)),a,.24);m.put(klaxon(.35,1.1),a+.12,.2);m.put(boom(1,42),a+.02,.36)
a,z=S('comm');m.put(nrm(np.sin(2*np.pi*(420*tt(.14)+1700*tt(.14)**2))*np.exp(-tt(.14)*22)),a+.05,.32);m.put(cloche(.9,880),a+.15,.13);m.put(son('horloge_1',.4),a+.6,.22);m.put(son('horloge_1',.4),a+1.05,.24);m.put(whoosh(.3),z-.3,.18);m.ambiance(son('vent_2'),a,z,.1)
a,z=S('choix');c=mot(10,'bouge');o=mot(10,'ne')-.12;m.ambiance(son('vent_1'),a,z,.12);pas(a+.05,o-.05,.2,.3);m.put(coeur(max(1,c-a+.75),84),a+.05,.36);m.put(son('horloge_1',.4),o+.1,.22);m.put(moteur(max(1.2,c-a+.9),44,58),a,.24);m.put(boom(2,38),c+.98,.55);m.put(cloche(1.8,196),c+1.1,.18);m.put(son('vent_2',1.2),c+1.5,.18)
v2=next(w['s'] for w in W if w['ph']==2);m.put(boom(1.1,50),v2-.03,.34);m.put(whoosh(.3),v2-.2,.2)
a,z=S('phares');m.put(klaxon(.28,.8),a+.95,.14,-.5);m.put(son('chien_2',.4),a+.6,.12,.7)
a,z=S('choix');m.put(son('horloge_1',.4),z-1.15,.2);m.put(son('horloge_1',.4),z-.65,.2)
m.proteger('Londres','brouillard','fumée','lâche','personne','crier','voiture','court','roues','reste','droit','commentaire','cours','bouge')
m.finir(H+'/voice.wav',H+'/out/mix.wav',present=2.3)
