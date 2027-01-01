import sys,os,json,numpy as np
ici=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ici+'/../../moteur')
from son import *;from bruitages import son as cc0,montee,grave,tonnerre
D,OUT=sys.argv[1:];tl=json.load(open(ici+'/tl.json'));L,M=tl['L'],tl['M'];m=Mix(tl['dur']);Z=lambda n,**k:lire(os.path.expanduser(f'~/snd/{n}.wav'),**k)
for i in range(11):m.dire(lire(f'{D}/l{i}.wav'),L[i]['s'])
def pop(f=520,d=.09):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*38)
def impact(d=.9):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*28))))*np.exp(-t*5)+.35*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*45)
def ding(f=1318,d=.9):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*5)
C=[Z('casse1'),Z('casse2'),Z('casse3')];W=lambda t,db=-3:m.add(Z('whoosh'),t-.12,db)
casse=lambda t,i=0,db=-2,pan=0:m.add(C[i%3],t,db,pan)
# A les assiettes partent toutes seules, l'eponge couine
m.add(C[0],0,4,-.4,a=.001);m.add(Z('eponge'),.1,-9,.3)
for k,c in enumerate([.62,1.95,2.5]):W(c-.2,-5);casse(c,k+1,0,-.4)
W(1.25,1)
# B placards
W(M['placards']);m.add(Z('placards'),M['placards'],1)
for k in range(6):casse(M['placards']+.2+.34*k,k,-5,[-.6,.2,.6][k%3])
m.add(Z('vapeur'),M['placards']+.5,-9)
# C robinet, frigo
W(M['frigo']);m.add(Z('scratch'),M['frigo'],-4);m.add(cc0('eau_1',1.8),M['frigo']+.05,-4);m.add(Z('vapeur'),M['frigo']+.05,-5)
m.add(impact(1.1),M['frigo']+.5,5);m.add(cc0('explosion_1',1.2),M['frigo']+.5,0)
for k in range(5):m.add(pop(260+70*k,.13),M['frigo']+.75+.13*k,-6,[-.5,.5][k%2])
# D a F la tornade
a,b=M['tornade'],M['calme'];t0=Z('tornade');n=int(4.6*SR)
for k,s in enumerate(np.arange(a,b,4.2)):m.add(t0[int(.6*SR):][:int(min(4.6,b-s)*SR)],s,-6,a=.3,r=.3 if b-s>4.6 else .03)
m.add(Z('cri'),a+.1,-4,-.3)
for k in range(7):casse(a+.5+.33*k,k,-8,[-.6,.6,.1][k%3])
W(M['toit']);m.add(montee(1.1),M['arrache']-1.1,-5);m.add(Z('toit'),M['arrache']-.05,5);m.add(impact(1.0),M['arrache'],2)
W(M['papa']);m.add(Z('boing'),M['papa']+.35,-3);m.add(ding(1568,.5),M['papa']+.95,-5,.3);W(M['crie']-.35,1)
for k in range(3):casse(M['papa']+.7+.6*k,k,-9,.5)
W(M['crie'],-2);m.add(Z('cri'),M['pardon']+.35,-8)
# H le calme
m.add(ding(1046,1.2),b+.02,-3);m.add(ding(1568,1.2),b+.14,-4);m.add(cc0('oiseaux_1',2.6),b+.1,-5,a=.1)
for k in range(6):m.add(ding(2300+90*k,.18),b+.16+.085*k,-7,-.4)
m.add(Z('eponge'),M['quoi']+.9,-11,.3)
# I il ne sait pas, le ciel devient noir
m.add(cc0('oiseaux_1',1.2),M['euh'],-10);m.add(Z('scratch'),M['noir']-.02,-1);m.add(tonnerre(2.2),M['noir'],5);m.add(grave(1.0),M['noir'],0)
# J elle n'est pas fachee
m.add(t0[int(1*SR):],M['pasf']-.05,-7,a=.15);m.add(Z('vapeur'),M['pasf']+.1,-6);m.add(Z('cri'),M['pasf']+.35,-7,.3);m.add(tonnerre(1.5),M['pasf']+1.1,-3)
# K appel, la video boucle
W(M['cta']);m.add(ding(1046,.5),M['abo'],-5);m.add(ding(1568,.7),M['abo']+.13,-5);m.add(Z('boing'),M['abo']+.55,-7)
for k in range(5):casse(M['abo']+.5+.38*k,k,-8,[-.5,.5][k%2])
m.add(Z('eponge'),M['cta']+.2,-11,.3);W(tl['dur']-.2,-2)
m.musique(Z('musique'),[(0,M['frigo']),(M['tornade'],M['pardon']-.05),(M['quoi'],M['noir']-.05),(M['cta'],tl['dur'])],-10)
m.finir(OUT)
