import sys,os,json,numpy as np
ici=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ici+'/../../moteur')
from son import *;from bruitages import son as cc0,montee,grave,porte
D,OUT=sys.argv[1:];tl=json.load(open(ici+'/tl.json'));L,M=tl['L'],tl['M'];m=Mix(tl['dur']);Z=lambda n,**k:lire(os.path.expanduser(f'~/snd/{n}.wav'),**k)
for i in range(8):m.dire(lire(f'{D}/l{i}.wav'),L[i]['s'])
def pop(f=520,d=.09):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*38)
def impact(d=.9):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*28))))*np.exp(-t*5)+.35*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*45)
def ding(f=1318,d=.9):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*5)
W=lambda t,db=-3:m.add(Z('whoosh'),t-.12,db)
fin=tl['dur']
# A la porte grince, il court au loin, zoom
m.add(Z('grince',d=.7),0,-3);m.add(cc0('oiseaux_1',2.4),.05,-13,.4);m.add(pop(600),.06,-5,.4);m.add(Z('court'),.3,-8,.4,d=.9)
W(M['zoom'],1);m.add(Z('boing'),M['zoom']+.1,-6,d=1.2);m.add(Z('court'),M['zoom']+.1,-3,d=M['err']-M['zoom'])
# B toute la rue arrive
m.add(Z('scratch'),M['err']-.05,-3);m.add(impact(),M['err']+.05,2);m.add(Z('ruee'),M['err']+.1,-5,d=M['un']-M['err'],a=.3);m.add(pop(430),M['err']+.15,-5,-.4);m.add(pop(560),M['err']+.6,-5,.4);m.add(montee(.7),M['un']-.7,-7)
# C le flot
W(M['un'],1);r=Z('ruee',ss=1.2);m.add(r,M['un'],-1,d=M['canards']-M['un']);m.add(Z('foule',ss=.5),M['un']+.1,-9,d=M['canards']-M['un']-.1)
for k in range(5):m.add(pop(480+70*k),M['un']+.25+.42*k,-5,[-.5,.5][k%2]);m.add(Z('whoosh'),M['un']+.2+.38*k,-7,[.5,-.3][k%2])
# D les canards
m.add(Z('scratch'),M['canards']-.2,-9);c=Z('canards');m.add(c,M['canards']+.75,-3,.2,d=.6);m.add(c[::1][int(.4*SR):],M['canards']+1.35,-2,-.2,d=M['quarante']-M['canards']-1.3)
for k in range(7):m.add(pop(300+40*(k%3),.12),M['canards']+.3+.3*k,-9,[-.3,.4][k%2])
# E quarante ans
W(M['quarante']);m.add(Z('temps'),M['quarante']+.1,-4,d=M['la']-M['quarante']-.1)
for k in range(8):m.add(pop(900 if k%2 else 700,.05),M['pousse']+.16*k,-7)
m.add(cc0('corbeau_1',.8),M['pousse']+.95,-8,-.3)
# F la retraite
m.add(Z('boing'),M['la']+.02,-7,d=1.1);m.add(Z('foule'),M['la']+.05,-7,d=M['non']-M['la']-.15,r=.15);m.add(Z('confetti'),M['fete'],2);m.add(Z('confetti'),M['fete']+.45,-2,.4)
for k,f in enumerate((784,988,1175,1568)):m.add(ding(f,.6),M['fete']+.05+.09*k,-7)
# G oh non
m.add(Z('scratch'),M['non']-.3,-3,d=.3);m.add(grave(1.1),M['non']+.6,-3);W(M['non']+.5,-5);m.add(pop(650),M['non']+.38,-4);m.add(ding(1318,.5),M['non']+.45,-8)
m.add(impact(.7),M['jarrive'],0);m.add(Z('court'),M['jarrive'],0,d=M['cta']-M['jarrive']);m.add(pop(480),M['jarrive']+.06,-5)
# H appel, la porte se referme
W(M['cta']);m.add(ding(1046,.5),M['cta']+.1,-5);m.add(ding(1568,.7),M['cta']+.23,-5);m.add(Z('court'),M['cta']+.3,-10,.4,d=1.0);m.add(Z('grince',d=1.3),M['lache'],0);m.add(porte(),fin-.42,-1);m.add(pop(600),fin-.1,-8)
m.musique(Z('musique'),[(0,M['err']-.05),(M['un'],M['la']-.3),(M['la'],M['non']-.3),(M['cta'],fin)],-11)
m.finir(OUT)
