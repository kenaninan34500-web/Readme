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
def sirene(d=1.4):t=T(d);return np.sign(np.sin(2*np.pi*np.where((t*4).astype(int)%2,740,988)*t))*.5
def tonal(d=1.2):t=T(d);return np.sin(2*np.pi*440*t)*((t*2.6)%1<.5)           # « tut tut » de fin d'appel
def chute(d=.8):t=T(d);return np.sin(2*np.pi*(1500*t-560*t*t/d))*np.minimum(1,t/.05)*(.3+.7*t/d)
def fanfare():
    o=np.zeros(int(1.3*SR))
    for f,a in[(523,0),(659,.12),(784,.24),(1046,.36)]:
        t=T(.7);x=sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,7))*np.exp(-t*5)*np.minimum(1,t/.008);i=int(a*SR);o[i:i+len(x)]+=x[:len(o)-i]
    return o
W=lambda t,db=-3:m.add(Z('whoosh'),max(0,t-.12),db)
mot=lambda l,r:next((w['s'] for w in tl['mots'] if w['l']==l and r in w['t'].lower()),s(l)+.5)
for i in range(1,N):W(deb(i),-2 if i not in(1,4) else -6)
def pas(t,n,p=.13,db=-9,pan=0):
    for k in range(n):m.add(frappe(1),t+k*p,db,pan)
# 0-1 le telephone sonne tout de suite
m.add(impact(),0,1);m.add(Z('ring',0,dur(0)+dur(1)),0,-7);m.add(Z('vibre',0,dur(0)),0,-7);m.add(Z('vibre',1,dur(1)),deb(1),-9)
for k in range(5):m.add(frappe(2),.35+k*.42,-7,(-.3,.3)[k%2])                        # il tape sur la vitre
x=deb(1)+dur(1)*.45;m.add(impact(.7),x,-1);m.add(ding(880,.7),x,-7)
# 2-5 il decroche
m.add(ding(1046,.4),deb(2),-3);m.add(ding(1568,.5),deb(2)+.12,-3);m.add(fanfare(),deb(2)+.15,-13)
m.add(grave(1.4),deb(3),-6);x=mot(3,'douze');m.add(impact(),x,2);m.add(Z('choc'),x+.05,-5);m.add(coeur(dur(4)+.5,140),deb(4)-.3,-3);m.add(Z('boing',0,.7),deb(4)+.05,-12)
m.add(Z('scratch'),deb(5)-.1,-2);m.add(tonal(dur(5)-.1),deb(5)+.12,-7);m.add(cc0('corbeau_1',1.),e(5)-.1,-11,.4)
# 6-7 il laisse sonner
m.add(ding(784,.5),deb(6),-4);m.add(Z('ring',0,dur(6)),deb(6),-9);m.add(Z('vibre',0,dur(6)),deb(6),-9);m.add(Z('ring',0,dur(7)*.4),deb(7),-12)
for k in range(6):m.add(splat(.12,k),deb(7)+.35+k*.3,-10,.2)
m.add(ding(660,.35),deb(7)+dur(7)*.4,-4);m.add(ding(440,.5),deb(7)+dur(7)*.4+.14,-4)
# 8-9 le coiffeur
m.add(cc0('cloche_1',.9),deb(8),-9);m.add(Z('tondeuse',0,dur(8)-.1),deb(8)+.1,-9);m.add(Z('scratch'),deb(9)-.12,-1);m.add(Z('boing'),deb(9)+.02,-1);m.add(impact(.7),deb(9)+.75,-2);m.add(Z('choc'),deb(9)+.8,-7);m.add(Z('wahwah',0,2.2),e(9)-.15,-3)
# 10 pates
k0=s(10)-.08+dur(10)*.52;m.add(ding(1046,.5),deb(10),-5);m.add(cc0('eau_1',2.5),deb(10)+.2,-19);m.add(chute(.33),k0-.35,-11);m.add(splat(.5,3),k0,3);m.add(frappe(2),k0,-1);m.add(Z('boing',0,.8),k0+.1,-9);m.add(splat(.3,5),e(10)+.05,-4);m.add(Z('scratch'),e(10)+.02,-15)
# 11 papier bulle
m.add(ding(1046,.5),deb(11),-5);b=Z('bulles');q=deb(11)+.1
while q<deb(12)-.3:m.add(b[:int(min(2.4,deb(12)-q)*SR)],q,-4);q+=2.3
for k in range(10):m.add(pop(700+130*(k%4),.06),deb(11)+.2+k*.27,-6,(-.4,.4)[k%2])
m.add(Z('choc'),deb(11)+dur(11)*.62,-5)
# 12 barricade
m.add(impact(),deb(12),1);m.add(Z('marteau'),deb(12)+.05,-3);m.add(Z('marteau',.5,1.2),e(12)-.2,-6);m.add(coeur(dur(12),110),deb(12),-6)
# 13-15 le piano
m.add(ding(784,.5),deb(13),-4);m.add(cc0('oiseaux_1',4.),deb(13),-13);X=s(14)+.42
m.add(Z('siffle',0,X-deb(13)-.5),deb(13)+.05,-8);m.add(chute(.85),X-.85,-4);m.add(Z('piano'),X,6);m.add(impact(1.2),X,5);m.add(cc0('verre_1',.7),X+.15,-4)
for k in range(9):m.add(ding((262,330,392,523,220,294)[k%6],.5),X+.2+k*.13,-8,(k%3-1)*.4)
m.add(Z('choc'),X+.55,-3);m.add(Z('siffle',.4,dur(15)+.2),deb(15),-6);pas(deb(15),7,.42,-10);m.add(cc0('corbeau_2',.6),e(15)+.05,-8)
# 16 piege
m.add(Z('scratch'),deb(16)-.1,-3);m.add(sirene(dur(16)-.1),deb(16)+.05,-14);m.add(impact(),deb(16)+.1,-2);m.add(coeur(dur(16),130),deb(16)+.1,-3);m.add(montee(.8),deb(17)-.8,-9)
# 17-18 l'amour frappe
for k,f in enumerate([1046,1318,1568,2093]):m.add(ding(f,.7),deb(17)+.05+k*.13,-8)
k=deb(17)+dur(17)*.42;m.add(Z('toc'),k+.1,0);m.add(Z('toc'),k+1.15,-2);m.add(coeur(dur(18),130),deb(18),-5);m.add(Z('wahwah',0,2.2),mot(18,'jamais')+.45,-6);pas(e(18)-.2,4,.3,-8,.6)
# 19-20 elle fuit
m.add(ding(784,.5),deb(19),-4);m.add(cc0('porte_1',.8),deb(19)+.08,-2);m.add(fanfare(),deb(19)+.4,-12);v=deb(19)+dur(19)*.5;m.add(Z('scratch'),v,-4);m.add(Z('boing',0,1.),v+.15,-5)
m.add(Z('cri'),deb(20)+.02,-2);pas(deb(20)+.4,14,.1,-3,.6);m.add(Z('whoosh'),deb(20)+.4,0);m.add(splat(.3,7),deb(20)+1.05,-5);m.add(Z('boing',0,.8),deb(20)+1.3,-3);m.add(Z('wahwah',0,1.0),deb(20)+1.3,-7)
# 21-23 fin
m.add(impact(),deb(21),1);m.add(Z('ring',0,dur(21)),deb(21),-11);m.add(ding(1046,.5),mot(21,'décroches'),-3);m.add(ding(784,.5),mot(21,'laisses'),-3)
m.add(pop(700),s(22)+.3,-3);m.add(pop(900),s(22)+.7,-3);m.add(Z('vibre',0,dur(22)),deb(22),-12);m.add(pop(900),s(23)+.1,-4);m.add(ding(1568,.7),s(23)+.3,-4);m.add(fanfare(),s(23)+.3,-12)
x=e(23)-.05;m.add(Z('ring',0,FIN-x),x,-2);m.add(Z('vibre',0,FIN-x),x,-4)
m.musique(Z('musique'),[(.1,mot(3,'douze')-.3),(deb(6)+.1,deb(9)-.1),(deb(10),k0-.05),(k0+.5,deb(12)-.05),(deb(12)+.2,deb(13)-.1),(deb(14)+.9+.5,deb(16)-.1),(deb(17),mot(18,'jamais')-.1),(deb(19),v),(deb(20)+.1,deb(21)-.1),(deb(21)+.1,FIN)],-9)
m.finir(OUT,-11.8)
