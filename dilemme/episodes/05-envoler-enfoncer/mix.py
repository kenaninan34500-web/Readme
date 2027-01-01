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
# 0-3 : la place, d'une seule traite
m.add(Z('siffle'),0,-5);m.add(Z('harpe',0,1.6),.1,-8);m.add(pop(500),.9,-8);m.add(pop(700),1.3,-8);m.add(pop(900),1.7,-8)
m.add(Z('siffle'),s(1)+.3,-4);m.add(Z('youhou'),s(1)+1.05,-8);m.add(vent(2.2),s(1)+.3,-16)
tp=deb(2)+.12;t2=mot(2,'enfoncer')-.1;ti=t2+.38;m.add(Z('pigeon'),tp-1.0,-4,.3);m.add(splat(.35,2),tp-.1,-3);chute(ti,-5,.38,-15)
m.add(Z('wahwah',0,1.3),e(2)-.15,-6)
for k in(.55,1.15,1.75):q=deb(3)+k*dur(3)/2.6;m.add(frappe(2),q,-2);m.add(Z('beton',0,.6),q,-6);m.add(gliss(500,300,.2),q,-9)
m.add(Z('photos',1.2),e(3)-.3,-5,.3)
# 4-5 : le but, la voisine
A(4);m.add(coeur(1.2,110),deb(4)+.1,-5);b=mot(4,'but')-.08;m.add(Z('but'),b-.05,-5);m.add(Z('siffle',0,.5),b,-5);m.add(Z('plafond'),b+.3,0);m.add(impact(),b+.32,1)
m.add(Z('plafond'),deb(5)-.1,-10);m.add(Z('crie'),deb(5)+.75,-10,.3);m.add(cc0('verre_1',.4),deb(5)+.3,-6);m.add(splat(.25,5),deb(5)+.5,-2);m.add(Z('wahwah',0,1.2),e(5)-.05,-5)
# 6-7 : le cinema
B(6);m.add(Z('popcorn',0,dur(6)+dur(7)-.1),deb(6),-11);m.add(pop(900),mot(6,'bon')-.05,-4);m.add(ding(1568,.5),e(6)-.05,-7)
q=mot(7,'aussi')+.35;m.add(pop(600),mot(7,'vous')-.05,-5);m.add(Z('scratch'),q-.12,-3);m.add(impact(.6),q,1);m.add(Z('beton',0,1.1),q,-3);q=mot(7,'taille')-.25;m.add(frappe(2),q,0);m.add(Z('beton',.3),q,-5);m.add(Z('wahwah',0,1.3),e(7)-.05,-5)
# 8-9 : les vacances
A(8);m.add(Z('siffle'),deb(8)+.05,-5);m.add(vent(dur(8)+dur(9),5),deb(8),-15);m.add(Z('youhou'),e(8)-.25,-6);m.add(Z('avion'),deb(9)-.35,-3);m.add(ding(988,.4),e(9)-.1,-6);m.add(ding(784,.5),e(9)+.06,-6)
# 10-11 : coucou
B(10);m.add(pop(800),deb(10)+.2,-4);m.add(cc0('oiseaux_1',dur(10)+.8),deb(10)+.1,-12);m.add(Z('harpe',0,1.3),deb(10)+.5,-14)
q=mot(11,'saluait')-.1;m.add(Z('scratch'),deb(11)+.02,-3);m.add(impact(.6),q,0);m.add(Z('beton',0,.9),q,-4)
for k in(.75,1.45):m.add(frappe(2),q+k,0);m.add(Z('beton',.2,.7),q+k,-5);m.add(gliss(480,280,.2),q+k,-8)
m.add(pop(950),q+.12,-4);m.add(Z('wahwah',0,.6),e(11)-.1,-7)
# 12-14 : maman, la Terre, les manchots
W(deb(12)-.1,-8);m.add(grave(1.2),deb(12)+.4,-9);q=mot(12,'maman')-.12;m.add(pop(900),q-.03,-5);m.add(splat(.25,7),q+.2,-6);chute(q+.55,2,.15);m.add(gliss(900,120,.8),q+.6,-4)
m.add(gliss(1400,180,dur(13)),deb(13),-5);m.add(vent(dur(13),9),deb(13),-8);m.add(grave(1.4),deb(13),-5)
m.add(impact(),deb(14)+.02,2);m.add(Z('beton',0,.8),deb(14)+.02,-4);m.add(Z('manchots',0,dur(14)+.1),deb(14)+.2,-5);
for k in range(3):m.add(pop(700+150*k),deb(14)+dur(14)*.42+.13*k,-3)
m.add(Z('wahwah',0,.7),e(14)-.05,-9)
# 15-16 : le piege, la Lune
W(deb(15)-.05,-10);m.add(Z('harpe',0,1.2),deb(15)+.6,-14);m.add(impact(),mot(15,'piège')-.03,0);m.add(Z('siffle'),e(15)-.75,-6)
m.add(vent(dur(16),12),deb(16),-19);m.add(ding(1568,.9),deb(16)+.3,-13);m.add(Z('confetti'),deb(16)+.05,-11);q=mot(16,'seul');m.add(Z('scratch'),q-.25,-6);m.add(impact(),q-.03,-1);m.add(grave(1.6),q+.2,-7);m.add(pop(500),mot(16,'pour')+.5,-5);m.add(ding(440,1.),mot(16,'pour')-.1,-8);m.add(Z('wahwah',0,2.),e(16)-.1,-4)
# 17-18 : on te filme
B(17);m.add(Z('photos',0,dur(17)),deb(17)+.15,-4)
for k in range(6):m.add(pop(1500,.03),deb(17)+.2+k*.4,-6,(-.4,.4)[k%2])
for k in(.15,.45,.75):q=deb(18)+k*dur(18);m.add(frappe(2),q,1);m.add(Z('beton',.1,.6),q,-4);m.add(gliss(520,260,.25),q,-7)
m.add(Z('photos',.5),deb(18)+.1,-7);m.add(ding(1318,.5),deb(18)+.35*dur(18),-4);m.add(Z('scratch'),e(18)+.05,-4)
# 19-21 : la fin
m.add(impact(),deb(19),-2);q=mot(19,'envoler')-.1;m.add(ding(1046,.5),q,-4);m.add(Z('siffle'),q,-4);chute(mot(19,'enfoncer')+.13,0,.28)
for k in range(7):m.add(pop(620+(k%2)*300,.07),deb(20)+.1+k*.38,-6,(-.3,.3)[k%2])
m.add(impact(.7),mot(20,'écris')-.03,-4);m.add(grave(1.),deb(21),-8);m.add(pop(900),s(21)+.1,-4)
q=mot(21,'remonter')-.1;m.add(Z('siffle'),q,-1);m.add(Z('beton',0,1.),q,-5);m.add(Z('confetti'),q+.1,1);m.add(Z('youhou'),e(21)-.1,-2);m.add(Z('harpe',0,1.1),e(21)-.05,-6)
mu=Z('musique')
m.musique(mu,[(.0,tp-.05),(ti+.9,deb(4)-.05),(deb(4),b-.05),(deb(5)+.8,deb(6)-.1),(deb(6)+.1,mot(7,'aussi')+.2),(deb(8),deb(10)-.1),(deb(10),deb(11)-.02),(deb(12),mot(12,'maman')-.15),(deb(15),mot(16,'seul')-.28),(deb(17),e(18)),(deb(19)+.1,FIN)],-10)
m.finir(OUT,-12.0)
