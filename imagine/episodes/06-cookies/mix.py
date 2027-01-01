import sys,os,json,numpy as np
ici=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ici+'/../../moteur')
from son import *;from bruitages import son as cc0,montee,grave
D,OUT=sys.argv[1:];tl=json.load(open(ici+'/tl.json'));L,M=tl['L'],tl['M'];m=Mix(tl['dur']);Z=lambda n,**k:lire(os.path.expanduser(f'~/snd/{n}.wav'),**k)
for i in range(8):m.dire(lire(f'{D}/l{i}.wav'),L[i]['s'])
def pop(f=520,d=.09):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*38)
def impact(d=.9):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*28))))*np.exp(-t*5)+.35*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*45)
def ding(f=1318,d=.9):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*5)
def clic():t=np.arange(int(.05*SR))/SR;return np.sin(2*np.pi*2100*t)*np.exp(-t*160)+.6*np.random.default_rng(2).standard_normal(len(t))*np.exp(-t*300)
W=lambda t,db=-3:m.add(Z('whoosh'),t-.12,db)
fin=tl['dur'];cr=Z('crac')
# A clic, puis 4 cookies s'ecrasent
m.add(ding(1568,.5),0,-5);m.add(clic(),.15,2);m.add(ding(1046,.4),.19,-5)
for k,t in enumerate((.42,.82,1.22,1.62)):
    if t<M['err']:m.add(Z('whoosh'),t-.25,-5,[.4,-.4,0,.2][k]);m.add(cr,t-.02,[1,0,1,-5][k],[.3,-.3,0,.2][k],d=.7);m.add(impact(.5),t,[-1,-2,0,-7][k]);m.add(Z('boing'),t+.06,-9,d=.5)
m.add(Z('rires'),.55,-10,d=M['err']-.6)
# B deluge
m.add(Z('scratch'),M['err']-.05,-10);m.add(Z('pluie'),M['err'],-5,d=M['un']-M['err']);m.add(impact(),M['err']+.05,-6)
for k in range(6):m.add(cr,M['err']+.25+.24*k,-10,[-.5,.5,.1][k%3],d=.3)
m.add(montee(.6),M['un']-.6,-8)
# C la porte
m.add(Z('porte'),M['un']-.02,3);m.add(Z('rires'),M['un']+.35,-4,d=M['deux']-M['un']-.35,a=.1)
for k in range(8):m.add(pop(260+50*(k%3),.1),M['un']+.35+.21*k,-6,[-.3,.4][k%2])
# D ils savent tout
W(M['deux'],1);m.add(pop(700),M['deux']+.15,-3,.4);m.add(ding(880,.4),M['deux']+.2,-7,.4);m.add(pop(480),M['deux']+1.1,-3,-.4);m.add(Z('rires',ss=.8),M['deux']+1.2,-4,d=M['trois']-M['deux']-1.2)
# E bain puis parc
W(M['trois'],1);m.add(Z('bain'),M['trois'],-1,d=M['parc']-M['trois']);m.add(pop(560),M['trois']+.25,-4,.3);m.add(Z('boing'),M['trois']+.1,-9,d=.8)
W(M['parc'],1);m.add(Z('roule'),M['parc'],0,d=M['la']-M['parc']);m.add(Z('rires'),M['parc']+.1,-5,d=M['la']-M['parc']-.1);m.add(pop(430),M['parc']+.1,-4)
for k in range(5):m.add(impact(.15),M['parc']+.08+.21*k,-6,[-.3,.3][k%2])
# F tout refuser
m.add(Z('scratch'),M['la']-.1,-6);m.add(ding(1318,.5),M['la']+.1,-7);m.add(grave(.8),M['refus']-.75,-8);m.add(clic(),M['refus'],3);m.add(Z('miettes'),M['refus']+.1,2)
for k in range(5):m.add(cr,M['refus']+.12+.07*k,-1,[.4,-.4,0,.5,-.5][k],d=.5)
m.add(impact(.6),M['refus']+.15,0);m.add(cc0('oiseaux_1',.9),M['refus']+.55,-7,.3)
# G le lait
m.add(ding(1568,.5),M['non']-.02,-4);m.add(clic(),M['lait']-.1,2);m.add(Z('porte'),M['lait']-.02,1);v=Z('vague');m.add(v,M['lait']+.02,1,d=M['cta']-M['lait']+.25,r=.3);m.add(impact(),M['lait']+.05,0)
# H le radeau
W(M['cta'],-2);m.add(Z('bain'),M['cta']+.1,-6);m.add(Z('foule'),M['cta']+.1,-11,d=fin-M['cta']-.2,r=.3);m.add(ding(1046,.5),M['cta']+.1,-6);m.add(ding(1568,.7),M['cta']+.23,-6);m.add(Z('rires'),L[7]['e']-.2,-7,d=.6);m.add(ding(1568,.3),fin-.3,-4)
m.musique(Z('musique'),[(0,M['err']-.05),(M['un'],M['la']-.15),(M['refus']+.5,M['non']-.25),(M['cta'],fin)],-11)
m.finir(OUT)
