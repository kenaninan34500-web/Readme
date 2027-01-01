"""python3 mix.py dossier_voix sortie.wav : mixage. Bruitages ~/snd (Soundza, identifiants dans le LISEZMOI de l'episode) et moteur/sons (CC0)."""
import sys,os,json,numpy as np
R=os.environ.get('DEPOT','/home/claude/readme');sys.path.insert(0,R+'/imagine/moteur');sys.path.insert(0,R+'/moteur')
from son import *;from bruitages import son as cc0,montee,grave,coeur,frappe
D,OUT=sys.argv[1:];ici=os.path.dirname(os.path.abspath(__file__));tl=json.load(open(ici+'/tl.json'));L=tl['L'];N=len(L);FIN=tl['dur'];m=Mix(FIN)
_c={}
def Z(n,ss=0,d=None):
    if n not in _c:_c[n]=lire(os.path.expanduser(f'~/snd/{n}.wav'))
    x=_c[n][int(ss*SR):];return x[:int(d*SR)] if d else x
s=lambda i:L[i]['s'];e=lambda i:L[i]['e'];deb=lambda i:max(0,L[i]['s']-.08) if i<N else FIN;dur=lambda i:deb(i+1)-deb(i)
for i in range(N):m.dire(lire(f'{D}/l{i}.wav'),s(i))
T=lambda d:np.arange(int(d*SR))/SR
def pop(f=520,d=.09):t=T(d);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*38)
def impact(d=.9):t=T(d);return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*28))))*np.exp(-t*5)+.35*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*45)
def ding(f=1318,d=.9):t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*5)
def splat(d=.35,k=0):t=T(d);return np.random.default_rng(k).standard_normal(len(t))*np.exp(-t*16)*np.minimum(1,t/.01)+.8*np.sin(2*np.pi*(190*t-160*t*t))*np.exp(-t*14)
def gliss(a,b,d):t=T(d);f=a*(b/a)**(t/d);p=2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*7*t)))/SR;return (np.sin(p)+.25*np.sin(2*p))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05)
def vent(d,k=3):x=np.random.default_rng(k).standard_normal(int(d*SR));return bande(x,300,1400)*(.6+.4*np.sin(2*np.pi*.7*T(d)[:len(x)]))
mot=lambda l,r,d=.4:next((w['s'] for w in tl['mots'] if w['l']==l and r in w['t'].lower()),s(l)+d)
W=lambda t,db=-4:m.add(Z('whoosh'),max(0,t-.12),db)
def chute(t,db=-1,d=.38,g=-6):m.add(gliss(1500,260,d),t-d,g);m.add(impact(),t,db+1);m.add(Z('beton'),t,db)
A=lambda i:(m.add(ding(784,.4),deb(i)-.14,-7),m.add(ding(1175,.4),deb(i)-.04,-8),W(deb(i)-.05,-7))
B=lambda i:(m.add(ding(784,.4),deb(i)-.14,-7),m.add(ding(523,.4),deb(i)-.04,-8),W(deb(i)-.05,-7))
# 0-3 : les deux portes, un seul plan
t1=s(1)-.06;t2=s(2)-.2;V=Z('vortex');m.add(V,0,-5,-.3,d=t1+.1);m.add(vent(t2,2),0,-12);m.add(Z('crie'),.0,-11);m.add(Z('claque'),0.02,-4,-.3)
m.add(Z('claque'),t1,0,-.3);W(t1+.15,0);m.add(Z('vortex',.3),t1+.1,-5,.3,d=t2-t1);m.add(gliss(300,900,.4),t1+.05,-10)
m.add(Z('claque'),t2,3,.3);m.add(impact(),t2+.02,0);m.add(frappe(1),t2+.36,0);m.add(pop(420),t2+.85,-6)
m.add(Z('craie',0,.7),s(2)+.75,-7,-.3);m.add(Z('craie',1,.6),s(2)+1.6,-9,-.3);q=mot(2,'quatre')-.3;m.add(impact(),mot(2,'il')-.15,1);m.add(grave(1.4),mot(2,'il')-.1,-7);m.add(Z('harpe',0,1.2),e(2)-.1,-12)
W(deb(3)+.1,-5);m.add(cc0('horloge_1',dur(3)),deb(3),-10);m.add(pop(700),deb(3)+.75,-7);m.add(pop(560),deb(3)+1.8,-7);m.add(Z('scratch',0,.3),e(3)-.05,-9)
# 4-5 : le karaoke
A(4);m.add(Z('claque'),deb(4)-.1,-7);m.add(Z('foule',0,dur(4)+.4),deb(4),-11);m.add(ding(1568,.6),deb(4)+.3,-8);m.add(Z('youhou'),deb(4)+.05,-9)
m.add(Z('foule',2,dur(5)),deb(5)+.75,-9);m.add(Z('confetti'),deb(5)+.85,-2);q=mot(5,'même')-.1;W(q,-3);m.add(pop(900),q+.15,-4);m.add(ding(988,.4),e(5)-.05,-5);m.add(ding(1318,.5),e(5)+.08,-5)
# 6 : la petanque
W(deb(6),-3);m.add(cc0('oiseaux_1',dur(6)),deb(6),-12);tc=mot(6,'pétanque')+.1;m.add(bande(np.random.default_rng(4).standard_normal(int(1.1*SR)),200,1200),tc-1.1,-12);m.add(Z('clac'),tc-.03,4);m.add(impact(.4),tc,-5);m.add(Z('youhou'),tc+.35,-9);m.add(Z('harpe',0,1.3),mot(6,'papi')-.3,-9)
# 7 : minuit
m.add(Z('foule',3,.6),deb(7)-.55,-12);q=mot(7,'minuit')+.1;m.add(cc0('cloche_1',2.2),q,-3);m.add(Z('claque'),q+.05,1);m.add(Z('scratch'),q-.1,-4);m.add(cc0('horloge_1',e(7)-q),q+.4,-9);m.add(pop(480),mot(7,'même')+.15,-5);m.add(Z('wahwah',0,1.4),e(7)-.05,-5)
# 8-9 : la vitre
B(8);m.add(cc0('oiseaux_2',dur(8)),deb(8),-13)
for k in range(int(dur(8)/.5)):m.add(pop(190,.05),deb(8)+.2+k*.5,-4)
m.add(Z('vitre'),s(9)+.06,5);m.add(impact(),s(9)+.09,3);m.add(Z('rires'),s(9)+.5,-5);q=mot(9,'pouf')-.35;m.add(gliss(500,1500,.5),q,-7);W(q+.1,2);m.add(splat(.3,3),q+.25,-4);m.add(ding(1568,.7),q+.55,-4)
# 10-11 : elle
B(10);m.add(pop(760),deb(10)+.3,-5);m.add(Z('harpe'),deb(10)+.5,-11);q=s(10)+.42*dur(10);m.add(pop(950),q,-3);m.add(ding(1318,.8),q+.1,-6)
m.add(coeur(dur(11)+.2,70),deb(11),-4);m.add(ding(880,1.2),mot(11,'femme')-.05,-6)
# 12-13 : elle s'efface
q=mot(12,'photos')-.1
for k in range(3):m.add(ding(1046-170*k,.5),q+.13*k,-3)
q=mot(12,'canapé')-.15;m.add(Z('efface'),q,-2);m.add(vent(1.4,8),q,-13);q=mot(12,'mémoire');m.add(gliss(700,180,.7),q,-9);m.add(pop(500),q+.45,-4);m.add(grave(1.),e(12)-.2,-8)
q=mot(13,'canapé')-.1;m.add(Z('confetti'),q,2);m.add(splat(.3,9),q,-3);m.add(impact(),q+.27,4);m.add(frappe(1),q+.3,0);m.add(Z('wahwah',0,2.),e(13)-.05,-4)
# 14-17 : la craie
A(14);m.add(cc0('porte_1',1.4),deb(14)+.35*dur(14),-3,-.3);m.add(Z('vortex',0),deb(14)+.55*dur(14),-10,-.3,d=1.2)
m.add(grave(1.6),deb(15),-7);q=mot(15,'craie')-.35;W(q,-4);m.add(coeur(1.9,95),q+.1,-1);m.add(ding(330,1.4),e(15)-.1,-4);m.add(Z('choeur'),e(15)-.1,-9)
tf=mot(16,'et')-.05;m.add(Z('craie',0,min(3.2,tf-deb(16))),deb(16),-6,-.3)
for k in range(int((tf-deb(16))/.32)):m.add(pop(420+45*k,.06),deb(16)+k*.32,-5,(-.3,.3)[k%2])
m.add(Z('scratch'),tf-.05,-4);m.add(impact(),tf,0);m.add(cc0('horloge_1',e(16)-tf),tf+.2,-10);m.add(impact(.6),mot(16,'oublié')-.1,-3)
W(deb(17),-3);m.add(Z('crie'),deb(17)+.15,-11);m.add(gliss(300,760,.45),deb(17)+.2,-6);m.add(impact(),deb(17)+.1,2);m.add(Z('wahwah',0,.7),e(17)-.05,-8)
# 18-20 : le choix
q=s(18)+.42;m.add(ding(1046,.6),q,-4);m.add(Z('vortex'),q,-10,-.4,d=1.2);q=mot(18,'effacer')-.3;m.add(Z('claque'),q,-3,-.3);m.add(Z('vortex',.3),q+.1,-9,.4,d=1.3);m.add(ding(523,.6),q+.1,-4)
m.add(ding(1046,.5),deb(19)+.05,-4,.3);m.add(ding(523,.5),mot(19,'ou')-.02,-4,-.3)
q=mot(19,'écris')-.1
for k in range(4):m.add(pop(620+(k%2)*300,.07),q+k*.3,-6,(-.3,.3)[k%2])
m.add(pop(900),s(20)+.1,-4);q=mot(20,'avant')-.25;m.add(Z('claque'),q,-4,-.3);m.add(Z('vortex'),q,-5,-.3,d=FIN-q);m.add(vent(FIN-q,2),q,-12);m.add(Z('crie'),e(20)-.05,-6)
mu=Z('musique');di=Z('disco')
m.musique(mu,[(.0,t1-.02),(t1+.1,t2-.05),(t2+.45,mot(2,'il')-.2),(deb(3),deb(4)-.05),(deb(6)+.05,mot(7,'minuit')+.05),(deb(8),s(9)),(deb(10),deb(11)),(deb(14),deb(15)),(deb(16),tf-.05),(deb(18),FIN)],-8)
k=int(deb(4)*SR);x=np.zeros((m.n,2));y=np.concatenate([di,di])[:int((deb(6)-deb(4))*SR)];x[k:k+len(y)]=y;m.mu[k:k+len(y)]+=fondu(y/rms(y)*.2*10**(-7/20),.02,.1)
m.finir(OUT,-12.0)
