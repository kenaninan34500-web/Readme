import sys,os,json,numpy as np
ici=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ici+'/../../moteur')
from son import *;from bruitages import son as cc0,montee,grave,coeur,frappe
D,OUT=sys.argv[1:];tl=json.load(open(ici+'/tl.json'));L,M=tl['L'],tl['M'];m=Mix(tl['dur']);Z=lambda n,**k:lire(os.path.expanduser(f'~/snd/{n}.wav'),**k)
for i in range(10):m.dire(lire(f'{D}/l{i}.wav'),L[i]['s'])
def pop(f=520,d=.09):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*38)
def bip(f,d=.09):t=np.arange(int(d*SR))/SR;return np.sign(np.sin(2*np.pi*f*t))*.5+np.sin(2*np.pi*f*t)
def impact(d=.9):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*28))))*np.exp(-t*5)+.35*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*45)
def ding(f=1318,d=.9):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*5)
def jingle():  # generique d'info original, 4 notes
    o=np.zeros(int(1.3*SR));
    for k,(f,a) in enumerate([(392,0),(392,.12),(523,.24),(784,.4)]):
        t=np.arange(int(.75*SR))/SR;x=sum(np.sin(2*np.pi*f*h*t)/h for h in(1,2,3,4,5))*np.exp(-t*(5 if k==3 else 14));i=int(a*SR);o[i:i+len(x)]+=x[:len(o)-i]
    return o
def flap(d):t=np.arange(int(d*SR))/SR;return np.random.default_rng(3).standard_normal(len(t))*np.clip(np.sin(2*np.pi*9*t),0,1)**3
W=lambda t,db=-3:m.add(Z('whoosh'),t-.12,db)
# ambiances
m.add(Z('rue',d=M['trois']),0,-13,a=.01,r=.1);m.add(cc0('oiseaux_1'),.2,-15,.4);m.add(cc0('oiseaux_1'),8,-15,-.4)
m.add(Z('cockpit',ss=5,d=M['fusee']-M['la']),M['la'],-9);m.add(Z('cockpit',ss=9,d=M['feu']-M['radio']),M['radio'],-9)
# A question
m.add(lire(D+'/flou0.wav',d=.46),0,-1,.3);m.add(lire(D+'/flou0.wav',ss=.46),.46,-13,.3);m.add(pop(420),.0,-3,.3)
m.add(lire(D+'/flou2.wav'),.95,-11,.4);m.add(cc0('pas_1'),.5,-14,-.5,d=1.1)
# B points d'interrogation puis oui oui
W(M['gros'])
for i in range(4):m.add(pop([500,640,430,760][i]),M['gros']+.12*i+.02,-4,[-.4,.4,-.5,.5][i])
m.add(cc0('mouches_1'),M['gros']+.6,-13,d=.9)
m.add(ding(1046,.5),M['oui'],-5);m.add(ding(1318,.6),M['oui']+.16,-5);m.add(pop(700),M['oui'],-4)
for k in range(3):m.add(Z('whoosh'),M['oui']+.25+.45*k,-12)
# C erreur
m.add(Z('scratch'),M['err']-.2,-1);m.add(impact(),M['err']+.02,2);m.add(Z('boing'),M['err']+.55,-6,d=1.6);m.add(coeur(1.4,130),M['err']+.7,-6)
# D trop content
W(M['un']);m.add(Z('confetti'),M['un']+.02,0);m.add(Z('foule',d=2.0),M['un']+.1,-10);
for k in range(6):m.add(frappe(1),M['un']+.35+.39*k,-8,.3)
m.add(ding(1568,.4),M['un']+.9,-8);m.add(Z('wahwah'),M['un']+1.3,-9,d=1.0)
# E casque
W(M['deux']);m.add(montee(.5)[::1],M['casque']-.55,-8);t=np.arange(int(.4*SR))/SR;m.add(np.sin(2*np.pi*(1700*t-1500*t*t)),M['casque']-.42,-8,r=.03);m.add(Z('clang'),M['casque']-.01,5);m.add(impact(.5),M['casque'],0);m.add(ding(880,1.0),M['casque']+.03,-6)
m.add(frappe(2),M['deux']+.55,-9,.3);m.add(pop(500),M['deux']+.95,-8)
# F applaudissements
f=M['casque']+.62;W(f);m.add(Z('foule',ss=.6,d=M['trois']-f+.1),f-.15,0,r=.12);m.add(Z('confetti'),f,0);m.add(flap(1.2),f+.3,-14)
# G tele
m.add(Z('radio',d=.18),M['trois']-.04,-6);m.add(jingle(),M['trois']+.02,-2);m.add(Z('pleurs'),M['trois']+.75,-2,d=2.3)
for k in range(5):m.add(pop(1200,.05),M['trois']+1.1+.4*k,-12,[-.3,.3][k%2])
# H/I fusee
m.add(cc0('souffle_1'),M['la']+.02,-3,d=1.2);m.add(coeur(1.4,100),M['la']+.05,-5)
m.add(impact(1.0),M['fusee'],3);m.add(grave(1.2),M['fusee'],-6);m.add(Z('fusee',ss=0,d=.85),M['fusee'],-12);
m.add(cc0('porte_1'),M['la']+.7,-13,d=.6)
# J radio
W(M['radio'],-6)
for k in range(5):m.add(bip([880,1174][k%2],.07),M['radio']+.15+.36*k,-14,.4)
q=M['flou'];m.add(Z('radio',d=M['flouD']+.15),q-.08,-8);m.add(lire(D+'/flou1.wav'),q,1,.15);m.add(bip(1800,.08),q-.1,-7);m.add(bip(1300,.1),q+M['flouD']+.04,-7)
m.add(cc0('horloge_1'),q+M['flouD']+.16,-7,d=.42)
# K oui oui
m.add(pop(600),M['oui2']+.25,-5);m.add(cc0('souffle_2'),M['oui2']-.1,-10,d=.5);m.add(ding(1318,.5),M['oui2']+1.0,-9);m.add(cc0('frappe_2'),L[8]['e']-.05,-3,d=.3)
m.add(Z('bip'),M['feu']-.25,-4,d=.6)
# L decollage, M cri
r=Z('fusee',ss=8,d=M['fin']-M['feu']);n=int((M['cri']-M['feu'])*SR);g=np.ones((len(r),1));g[n:]=.38;m.add(r*g,M['feu'],4,r=.05);m.add(impact(1.2),M['feu'],5);m.add(cc0('explosion_1'),M['feu']+.05,-3,d=1.2)
for k in range(5):m.add(bip([988,740][k%2],.17),M['cri']+.02+.36*k,-11,[-.4,.4][k%2])
m.add(frappe(6),M['cri']+.1,-9)
# N fin
m.add(Z('scratch'),M['fin']-.08,-3);m.add(lire(D+'/flou2.wav'),M['fin']+.04,0,d=.68);m.add(pop(420),M['fin']+.02,-3);m.add(cc0('oiseaux_1'),M['fin'],-12,d=.7)
m.musique(Z('musique'),[(0,M['err']-.2),(M['un'],M['casque']-.45),(M['casque']+.6,M['trois']),(M['radio']+.05,M['flou']-.05)],-9)
m.finir(OUT)
