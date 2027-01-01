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
def croc(k=0,d=.12):t=T(d);return np.random.default_rng(k).standard_normal(len(t))*np.exp(-t*45)*(1+np.sign(np.sin(2*np.pi*90*t)))
def canard(d=.18):t=T(d);return np.sign(np.sin(2*np.pi*(620*t+900*t*t)))*np.sin(np.pi*t/d)*.5
W=lambda t,db=-3:m.add(Z('whoosh'),max(0,t-.12),db)
mot=lambda l,r,d=.4:next((w['s'] for w in tl['mots'] if w['l']==l and r in w['t'].lower()),s(l)+d)
for i in range(1,N):W(deb(i),-3 if i not in(1,2,15,21) else -8)
A=lambda i:(m.add(ding(1046,.4),deb(i),-4),m.add(ding(1568,.5),deb(i)+.11,-4))
B=lambda i:(m.add(ding(784,.4),deb(i),-4),m.add(ding(587,.5),deb(i)+.11,-4))
# 0-3 le lit : explosion de chips tout de suite
m.add(impact(),0,-3);m.add(Z('chips'),0,-5);m.add(Z('cri'),.85,-6);m.add(Z('gronde',0,1.5),1.15,-7,.3);m.add(Z('boing',0,.9),.05,-7)
for k in range(5):m.add(croc(k),1.3+k*.33,-9,(-.3,.3)[k%2])
A(1);m.add(Z('gronde',.3),mot(1,'appara')+.05,-3,.25);m.add(impact(.6),deb(1)+.35*dur(1),-5)
for k in range(6):m.add(croc(k+9,.09),deb(2)+.1+k*.21,-5,.3)
m.add(pop(300,.15),e(2),-6)
m.add(Z('scratch'),deb(3)-.2,-5);m.add(Z('chips',0,.9),deb(3)+.3,-6);m.add(Z('boing'),deb(3)+.45,-7);m.add(Z('gronde',.8),e(3)-.15,-2,.3)
# 4-5 le bain
B(4);m.add(cc0('eau_1',2.2),deb(4)+.1,-13);P=mot(4,'patron')-.25;m.add(canard(),deb(4)+.9,-9);m.add(Z('plouf'),P-.05,2);m.add(impact(),P,0);m.add(Z('choc'),P+.25,-6)
m.add(Z('ahem'),e(4)-.05,-2,.3);m.add(splat(.3,2),deb(5)+.15,-3);m.add(canard(),deb(5)+.55,-7);m.add(impact(.6),mot(5,'urgent')-.03,-2);m.add(Z('wahwah',0,1.3),e(5)-.1,-6)
# 6-7 le frigo
A(6);m.add(Z('frigo'),deb(6)+.05,0);m.add(cc0('verre_1',.4),deb(6)+dur(6)*.55,-6);m.add(cc0('porte_2',.6) ,deb(7)-.35,-3)
m.add(Z('frigo'),deb(7)-.02,2);m.add(impact(),deb(7)+.05,1);m.add(Z('scratch'),deb(7),-5);m.add(Z('choc'),deb(7)+.3,-7);m.add(grave(1.2),deb(7)+.1,-7);m.add(Z('gronde'),e(7)-.35,-2,.3)
# 8-9 la pizza
B(8);m.add(Z('harpe',0,1.8),deb(8)+.25,-9)
for k in range(3):m.add(pop(420+60*k,.1),deb(8)+1.2+k*.35,-8)
m.add(splat(.5,4),deb(9)+.24,3);m.add(frappe(2),deb(9)+.24,0);m.add(impact(),deb(9)+.24,0);m.add(Z('boing',0,1.2),deb(9)+.3,-5);m.add(Z('ahem'),e(9)-.15,-1,.3)
# 10-11 le rendez-vous
A(10);m.add(Z('harpe'),deb(10)+.15,-8);m.add(ding(2093,.6),mot(10,'dis')+.3,-7)
for k in range(6):m.add(frappe(1),deb(11)+.05+k*.09,-9)
c=mot(11,'mère')-.3;m.add(Z('cloche'),c-.03,1);m.add(impact(),c,1);m.add(Z('choc'),c+.2,-5);m.add(Z('gronde',0,1.1),mot(11,'cloche')-.3,-9);m.add(Z('scratch'),mot(11,'brûle',2)-.25,-6);m.add(Z('wahwah',0,2.2),e(11)-.15,-3)
# 12-13 la plage
B(12);m.add(Z('plage',0,dur(12)+dur(13)),deb(12),-10);m.add(ding(1760,.5),deb(12)+1.1,-9);m.add(grave(1.2),deb(13)-1.0,-7)
m.add(Z('sable'),deb(13)+.05,3);m.add(impact(1.1),deb(13)+.07,2);m.add(Z('boing',0,1.),deb(13)+.15,-6);m.add(Z('ahem'),mot(13,'la')-.5,-6,.3);m.add(pop(900),deb(13)+.35*dur(13),-3);m.add(ding(988,.4),deb(13)+.35*dur(13)+.1,-5);m.add(ding(1318,.5),deb(13)+.35*dur(13)+.25,-5);m.add(Z('wahwah',0,1.2),e(13)-.05,-5)
# 14-16 les deux
m.add(Z('scratch'),deb(14)-.05,-3);m.add(pop(700),deb(14)+.2,-5);m.add(montee(.7),deb(15)-.7,-8)
m.add(Z('chips'),deb(15)+.1,1);m.add(impact(),deb(15)+.1,1);m.add(Z('plouf',0,1.),deb(15)+.45,-4,.3);m.add(impact(),deb(15)+.48,1);m.add(Z('gronde',0,1.3),e(15)-.35,-4,-.3);m.add(Z('ahem'),e(15)-.1,-5,.3)
m.add(coeur(1.6,90),deb(16)+.1,-5);m.add(Z('harpe'),mot(16,'tombent')-.3,0)
for k,f in enumerate([1046,1318,1568,2093]):m.add(ding(f,.6),mot(16,'amoureux')+k*.12,-6)
m.add(pop(900,.12),e(16)+.05,-3)
# 17-18 le mariage
m.add(Z('noces',0,dur(17)),deb(17),-5);m.add(ding(1568,.6),mot(17,'alliances'),-3);m.add(ding(2093,.6),mot(17,'alliances')+.12,-3);m.add(splat(.2,8),e(17)-.1,-8)
m.add(Z('scratch'),mot(18,'beau')-.25,-5);m.add(impact(),mot(18,'beau')-.03,1);m.add(Z('choc'),mot(18,'beau')+.15,-5);m.add(Z('wahwah',0,2.),e(18)-.15,-3)
# 19 la nuit
m.add(Z('ronfle',0,1.5),deb(19)+.03,-1,.35);m.add(Z('ronfle',1.5,1.2),e(19)-.02,-3,.35);m.add(impact(.6),mot(19,'bonne')-.03,-5);m.add(Z('boing',0,.7),e(19)+.05,-6)
# 20-22 fin
m.add(impact(),deb(20),0);m.add(ding(1046,.5),mot(20,'mère'),-2);m.add(Z('gronde',0,.8),mot(20,'mère')+.3,-9,-.3);m.add(ding(784,.5),mot(20,'patron'),-2);m.add(Z('ahem',0,.9),mot(20,'patron')+.35,-9,.3)
for k in range(8):m.add(pop(620+(k%2)*240,.07),deb(21)+.1+k*.36,-5,(-.3,.3)[k%2])
m.add(impact(.7),mot(21,'deux')-.03,-2)
m.add(Z('chips'),deb(22)+.02,1);m.add(impact(),deb(22)+.02,0);m.add(pop(900),s(22)+.35,-3);m.add(ding(1568,.7),s(22)+.5,-4);m.add(Z('gronde',.2),e(22)-.1,0)
mu=Z('musique')
m.musique(mu,[(.9,deb(3)-.1),(deb(4)+.1,P-.05),(P+.6,deb(6)-.5),(deb(6)+.1,deb(7)-.3),(deb(7)+.8,deb(8)-.1),(deb(8),deb(9)-.05),(deb(9)+.6,deb(10)-.1),(deb(12),deb(13)-.9),(deb(13)+.9,deb(14)-.1),(deb(15)+.9,deb(16)-.05),(deb(18),mot(18,'beau')-.3),(deb(20)+.1,FIN)],-9)
ro=Z('romance');ro=np.concatenate([np.zeros((int(deb(10)*SR),2)),ro,np.zeros((m.n,2))])[:m.n+10];m.musique(ro/1.0,[(deb(10),deb(11)-.02)],-10)
ro=Z('romance');ro=np.concatenate([np.zeros((int((mot(16,'tombent')-.3)*SR),2)),ro,np.zeros((m.n,2))])[:m.n+10];m.musique(ro,[(mot(16,'tombent')-.3,deb(18)-.05)],-11)
m.finir(OUT,-11.6)
