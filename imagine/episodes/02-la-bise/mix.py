import sys,os,json,numpy as np
ici=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ici+'/../../moteur')
from son import *;from bruitages import son as cc0,montee,grave,coeur,frappe
D,OUT=sys.argv[1:];tl=json.load(open(ici+'/tl.json'));L,M=tl['L'],tl['M'];m=Mix(tl['dur']);Z=lambda n,**k:lire(os.path.expanduser(f'~/snd/{n}.wav'),**k)
SM=[Z(f'exaggerated-cartoon-wet-kiss-smack-on-{i}') for i in(1,2,3)];BUS='coach-bus-arriving-fast-air-brakes-1';RU='stampede-of-many-people-running-footsteps-1';BAL='rubber-balloon-inflating-with-stretchy-squeaks-1';TL='magical-fast-time-lapse-ticking-clock-1'
for i in range(9):m.dire(lire(f'{D}/l{i}.wav'),L[i]['s'])
def pop(f=520,d=.09):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*38)
def impact(d=.9):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*28))))*np.exp(-t*5)+.35*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*45)
def ding(f=1318,d=.9):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*5)
def klaxon(d=.5):t=np.arange(int(d*SR))/SR;return np.tanh(2*sum(np.sin(2*np.pi*f*h*t)/h for f in(311,392) for h in(1,2,3,4)))
def vite(x,k):n=int(len(x)/k);i=np.arange(n)*k;a=np.arange(len(x));return np.stack([np.interp(i,a,x[:,c]) for c in(0,1)],1)
W=lambda t,db=-3:m.add(Z('whoosh'),t-.12,db)
def bises(t0,t1,u0,P,db,x=1):  # memes instants que rafale() : choc a .32 de chaque aller
    n=0
    for j in(0,1):
        for k in range(200):
            t=t0-u0+(2*(k+.32)+j)*P
            if t0-.02<=t<t1:m.add(vite(SM[(k*2+j)%3],x*(1+.12*((k*5+j*3)%5-2)/2)),t,db,-.45 if j else .45);n+=1
    return n
# ambiances
m.add(Z('rue',d=M['la']),0,-15,a=.01,r=.1);m.add(cc0('oiseaux_1'),.2,-15,.4);m.add(Z('rue',ss=3,d=2.6),M['ruee'],-18)
# A deux bises
print('bises',bises(0,M['file'],.52,.82,2,.92));m.add(ding(1568,.5),.05,-9);m.add(ding(1976,.5),.95,-9);m.add(pop(700),.02,-6)
# B la file
W(M['file'],0);m.add(montee(.5),M['file']-.3,-9);m.add(Z('foule',d=M['err']-M['file']+.1),M['file']+.1,-7,r=.15);m.add(Z('confetti'),M['file']+.55,-3);m.add(pop(420),M['file']+.55,-3)
for k in range(5):m.add(pop(560+90*k),M['file']+.9+.4*k,-12,[-.5,.5][k%2])
# C erreur
m.add(Z('scratch'),M['err']-.2,-1);m.add(impact(),M['err']+.02,2);m.add(Z('boing'),M['err']+.55,-7,d=1.6);m.add(coeur(1.5,130),M['err']+.7,-6)
# D les joues
W(M['un']);bises(M['un'],M['deux'],.2,.3,-3);m.add(Z(BAL),M['gonfle']-.1,-2);m.add(pop(300,.15),M['gonfle']+1.0,-3)
# E autocar
W(M['deux']);m.add(Z(BUS),M['bus']-.15,-2);m.add(klaxon(.28),M['bus']+.75,-3);m.add(klaxon(.55),M['bus']+1.12,-3);m.add(impact(.6),M['bus']+.72,-2);m.add(Z('foule',ss=1,d=max(.4,M['trois']-M['bus']-1.0)),M['bus']+1.1,-6)
for k in range(8):m.add(pop(380+50*(k%4)),M['bus']+1.05+.08*k,-9,[-.4,.4][k%2])
# F la barbe
W(M['trois']);bises(M['trois'],M['abo'],.1,.26,-6,1.1);m.add(Z(TL),M['barbe']-.3,-4)
for k in range(9):m.add(pop(300+45*k,.12),M['barbe']+.17*k,-9)
m.add(ding(1318,.7),M['barbe']+1.7,-6)
# G abonne-toi
W(M['abo']);m.add(ding(1046,.5),M['abo']+.1,-6);m.add(ding(1568,.7),M['abo']+.24,-6);m.add(vite(SM[2],.95),L[6]['e']+.04,2);m.add(pop(620),M['abo']+.05,-4)
# H place vide
m.add(cc0('souffle_1'),L[7]['e']+.02,-6,d=.8);m.add(cc0('oiseaux_1'),M['la']+.6,-12,.3);m.add(cc0('vent_1'),M['la'],-19,d=M['date']-M['la']);m.add(ding(1318,1.1),M['la']+1.0,-9);m.add(cc0('horloge_1'),L[7]['e'],-8,d=.5)
# I le panneau
m.add(Z('scratch'),M['date']-.1,-2);m.add(impact(1.0),M['date']+.06,3);m.add(Z('wahwah'),M['date']+.75,-9,d=1.3)
# J horreur
m.add(coeur(1.4,150),M['horreur'],-4);m.add(grave(1.2),M['horreur'],-8);W(M['horreur'])
m.add(Z(RU,d=.9),M['ruee']-.9,-12,a=.8)
# K la ruee : la foule crie (voix de Gaspard superposee)
v=lire(f'{D}/l9.wav');m.dire(v,L[9]['s'])
for k,(x,dt,p) in enumerate([(1.18,.03,-.6),(.88,.05,.6),(1.32,.02,.3),(1.08,.09,-.3),(1.45,.06,.7),(.95,.1,-.7)]):m.add(vite(v,x),L[9]['s']+dt,-5,p)
m.add(Z(RU),M['ruee']-.05,-2);m.add(Z('confetti'),M['ruee']+.1,-1);m.add(Z('foule',ss=2),M['ruee']+.2,-7);m.add(montee(.7),M['fin']-.75,-6)
m.musique(Z('musique'),[(0,M['err']-.2),(M['un'],M['la']-.12),(M['ruee'],M['fin'])],-9)
m.finir(OUT)
