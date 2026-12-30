"""python3 mix.py dossier_voix sortie.wav : mixage. Bruitages dans ~/snd (Soundza, identifiants dans le LISEZMOI) et moteur/sons (CC0)."""
import sys,os,json,numpy as np
R=os.environ.get('DEPOT','/home/claude/readme');sys.path.insert(0,R+'/imagine/moteur');sys.path.insert(0,R+'/moteur')
from son import *;from bruitages import son as cc0,montee,grave,coeur,frappe,pluie,tonnerre,eau
D,OUT=sys.argv[1:];ici=os.path.dirname(os.path.abspath(__file__));tl=json.load(open(ici+'/tl.json'));L=tl['L'];FIN=tl['dur'];m=Mix(FIN)
_c={}
def Z(n,ss=0,d=None):
    if n not in _c:_c[n]=lire(os.path.expanduser(f'~/snd/{n}.wav'))
    x=_c[n][int(ss*SR):];return x[:int(d*SR)] if d else x
s=lambda i:L[i]['s'];e=lambda i:L[i]['e'];deb=lambda i:L[i]['s']-.08 if i<24 else FIN;dur=lambda i:deb(i+1)-deb(i)
for i in range(24):m.dire(lire(f'{D}/l{i}.wav'),s(i))
T=lambda d:np.arange(int(d*SR))/SR
def pop(f=520,d=.09):t=T(d);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*38)
def impact(d=.9):t=T(d);return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*28))))*np.exp(-t*5)+.35*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*45)
def ding(f=1318,d=.9):t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*5)
def splash(d=.35,k=0):t=T(d);return np.random.default_rng(k).standard_normal(len(t))*np.exp(-t*16)*np.minimum(1,t/.01)
def fanfare():
    o=np.zeros(int(1.5*SR))
    for f,a in[(523,0),(523,.13),(523,.26),(784,.39),(659,.62),(784,.75)]:
        t=T(.7);x=sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,7))*np.exp(-t*(4 if a>.7 else 11))*np.minimum(1,t/.008);i=int(a*SR);o[i:i+len(x)]+=x[:len(o)-i]
    return o
def sirene(d=1.4):t=T(d);return np.sign(np.sin(2*np.pi*np.where((t*4).astype(int)%2,740,988)*t))*.5
def voixfoule(d):return Z('rue',4,d)
W=lambda t,db=-3:m.add(Z('whoosh'),t-.12,db)
rire=lambda t,d,db=-2,b=0,ss=0.:m.add(Z('rireB' if b else 'rireA',ss,d),t,db,r=.12)
pleur=lambda t,d,db=-4,b=0,ss=0.:m.add(Z('pleurB' if b else 'pleurA',ss,d),t,db,r=.12)
def pas(t,n,p=.13,db=-9,pan=0):
    for k in range(n):m.add(frappe(1),t+k*p,db,pan*(1-2*k/max(1,n)))
for i in range(1,24):
    if i not in(7,8,9):W(deb(i))
# 0 enterrement
m.add(pluie(dur(0)),0,-13);m.add(impact(),.0,1);rire(0,.35,1,0,.3);rire(.35,dur(0)-.3,-8,0,.65);m.add(tonnerre(2.0),.9,-13);m.add(cc0('corbeau_1',1.),1.5,-11,.5);k0=deb(0)+dur(0)*.52;W(k0,-5);m.add(Z('choc'),k0,-6);rire(e(0)-.05,.35,0,0,1.6)
# 1 grand tirage
m.add(Z('confetti'),deb(1),0);m.add(fanfare(),deb(1)+.02,-10);pleur(deb(1)+.1,dur(1)-.1,-8);m.add(Z('foule',0,dur(1)),deb(1),-12);pleur(e(1),.4,-1,0,2)
# 2-5 bureau
b=deb(2);m.add(Z('rue',2,deb(6)-b),b,-17);m.add(ding(988,.6),b+.05,-7);m.add(cc0('toux_1',.6),b+2.3,-15,.4)
m.add(Z('pleurB',0,1.5),b+.2,-10,-.4);m.add(pop(500),b+.12,-5);
for k in range(9):m.add(pop(1500+120*(k%3),.03),b+.5+k*.16,-19,-.5)
m.add(Z('scratch'),deb(3)-.12,-3);rire(s(3)+.45,dur(3)-.4,-6,1);rire(e(3),deb(4)-e(3),2,1,1.9);m.add(Z('boing'),deb(3)+dur(3)*.48,-7,d=1.0);m.add(frappe(2),e(3)+.35,-6)
m.add(cc0('porte_1',.7),deb(4),-7,-.4);v=deb(4)+dur(4)*.55;m.add(impact(),v,2);m.add(cc0('verre_1',.7),v+.1,-11);m.add(frappe(2),deb(4)+.55,-9)
rire(deb(5)+.1,e(5)-deb(5)-.1,-10);pas(deb(5)+dur(5)*.3,6,.13,-6,.6);m.add(sirene(1.2),deb(5)+dur(5)*.42,-15);rire(e(5)-.02,deb(6)-e(5)+.05,1,0,2.4);pas(e(5),7,.14,-8)
# 6-10 tribunal
m.add(grave(1.3),deb(6),-6);m.add(Z('marteau',0,1.2),deb(6)+.02,-2);m.add(Z('choc'),deb(6)+.55,-9);m.add(cc0('horloge_1',5.),deb(6)+.3,-17)
for i in(7,8,9):
    m.add(Z('marteau',0,1.3),e(i)-.05,4+(i-7));m.add(impact(.8),e(i)-.05,(i-7)*1.5);W(e(i)+.13,-5);rire(e(i)+.13,deb(i+1)-e(i)-.1,0+(i-7),i%2,[0,2.6,1.2][i-7]);m.add(pop(420+90*i),e(i)+.02,-6)
m.add(Z('choc'),e(9)+.1,-6);rire(deb(10)+.05,dur(10)-.1,-9,0,3.6);m.add(Z('wahwah',0,1.4),e(10)-.35,-8)
# 11
m.add(Z('scratch'),deb(11)-.05,-1);m.add(ding(784,.5),s(11)+.55,-6);m.add(splash(.4,3),deb(11)+.6,-11);m.add(pop(600),deb(11)+.5,-6);m.add(cc0('souffle_1',.7),deb(11)+.1,-9)
# 12-13 anniversaire
m.add(Z('confetti'),deb(12),1);m.add(Z('foule',.3,dur(12)*.7),deb(12),-9);m.add(fanfare(),deb(12)+.35,-13)
for k,f in enumerate([523,523,587,659,784]):m.add(ding(f*2,.4),deb(12)+dur(12)*.55+k*.17,-12)
m.add(Z('scratch'),deb(13)-.1,-2);pleur(deb(13)+.05,dur(13)-.05,-8,1);x=deb(13)+dur(13)*.5;W(deb(13)+dur(13)*.42,-6)
for k in range(7):m.add(splash(.25,k),x+k*.07,-5,(k-3)/6)
m.add(Z('choc'),deb(13)+dur(13)*.78,-3);pleur(e(13),deb(14)-e(13),0,1,3);m.add(Z('boing',0,.7),e(13)+.2,-10)
# 14-15 mariage
for k in range(3):m.add(cc0('cloche_2',1.4),deb(14)+k*.75,-10,(-.3,.3,0)[k])
m.add(cc0('oiseaux_1',4.),deb(14),-14);o=deb(14)+dur(14)*.5;m.add(ding(1318,.8),o,-3);m.add(Z('foule',.2,1.0),o+.05,-9);m.add(Z('confetti'),o,-1)
m.add(Z('scratch'),deb(15)-.05,-2);pleur(deb(15)+.05,dur(15)-.05,-8,0,1.5);f=deb(15)+dur(15)*.42;m.add(Z('whoosh'),f,-1);m.add(Z('choc'),f+.05,-3);pas(f,16,.115,-10,.3);m.add(cc0('verre_2',.7),f+.55,-10);pleur(e(15),deb(16)-e(15),0,0,4)
# 16-17 loto
m.add(montee(.5),deb(16)-.1,-9);m.add(Z('confetti'),deb(16)+.05,1);m.add(fanfare(),deb(16)+.1,-7);m.add(Z('foule',.1,dur(16)),deb(16)+.1,-8);m.add(Z('boing',0,.8),deb(16)+.35,-11)
for k in range(8):m.add(ding(1568+k*120,.25),s(16)+.9+k*.09,-13)
pleur(deb(17)+.05,dur(17)*.5,-7,1,1);x=deb(17)+(e(17)-deb(17))*.55;m.add(Z('whoosh'),x,0);m.add(Z('boing',0,.9),x+.1,-9);m.add(ding(1568,.6),x+.35,-5);m.add(Z('foule',1,deb(18)-x-.2),x+.2,-8);m.add(Z('wahwah',0,1.0),e(17)-.05,-5);pleur(e(17)+.05,.8,-2,1,4)
# 18 piege
m.add(Z('scratch'),deb(18)-.1,-3);m.add(sirene(dur(18)-.1),deb(18)+.05,-15);m.add(impact(),deb(18)+.1,-3);m.add(coeur(dur(18),130),deb(18)+.1,-3);m.add(montee(.9),deb(19)-.9,-9)
# 19 tout le monde fuit
z=deb(19);d=dur(19);m.add(Z('rue',8,deb(21)-z),z,-15);m.add(cc0('oiseaux_1',3.),z+.1,-15,.3);W(z+.3*d,-5);rire(z+.3*d,.3*d,-8,1);x=z+.6*d;m.add(Z('choc'),x-.05,0);pas(x,14,.09,-4,.7);pas(x+.05,14,.1,-7,-.7);m.add(cc0('verre_1',.7),x+.4,-8);rire(x,.27*d,-9,1,2.5);m.add(cc0('vent_1',.9),z+d*.86,-7);m.add(cc0('corbeau_2',.6),e(19)+.65,-9)
# 20 la fete
z=deb(20);d=dur(20);m.add(pluie(d*.55),z,-11);m.add(cc0('souffle_2',.8),z+.1,-9);m.add(coeur(1.6,60),z+.4,-9);m.add(tonnerre(1.6),z+.8,-12);x=z+d*.55;m.add(Z('confetti'),x,3);m.add(Z('confetti'),x+.3,-1,.5);m.add(fanfare(),x,-6);m.add(Z('foule',.2,deb(21)-x),x,-3);m.add(Z('boing',0,.9),e(20)+.25,-8)
# 21-23 final
mi=next((w['s'] for w in tl['mots'] if w['l']==21 and 'pleurer' in w['t'].lower()),s(21)+2)
m.add(impact(),deb(21),1);rire(deb(21),mi-deb(21)-.1,-9);W(mi,0);pleur(mi,e(21)-mi,-9);m.add(ding(1046,.5),s(22),-3);m.add(ding(1318,.5),s(22)+.35,-3);rire(deb(22)+.6,1.0,-11,1);pleur(deb(22)+.9,1.0,-12,1);m.add(pop(700),s(22)+.75,-4);m.add(pop(900),s(23),-4);m.add(ding(1568,.7),s(23)+.35,-5)
rire(e(23)-.05,FIN-e(23),0,0,.3);pleur(e(23),FIN-e(23),-5,1,.3);m.add(impact(.6),e(23)-.02,0)
m.musique(Z('musique'),[(0,deb(2)-.1),(deb(2),v-.35),(deb(5),deb(6)-.05),(e(10),deb(13)-.1),(deb(14),deb(15)-.05),(deb(16),deb(18)-.1),(deb(19),z-.05),(x,deb(21)),(deb(21)+.1,FIN)],-9)
m.finir(OUT,-11.8)
