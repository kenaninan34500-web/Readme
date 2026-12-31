import sys,os,json,numpy as np
ici=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ici+'/../../moteur')
from son import *;from bruitages import son as cc0,montee,grave,coeur,frappe
D,OUT=sys.argv[1:];tl=json.load(open(ici+'/tl.json'));L,M=tl['L'],tl['M'];m=Mix(tl['dur']);Z=lambda n,**k:lire(os.path.expanduser(f'~/snd/{n}.wav'),**k)
for i in range(11):m.dire(lire(f'{D}/l{i}.wav'),L[i]['s'])
def pop(f=520,d=.09):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*38)
def impact(d=.9):t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-t*28))))*np.exp(-t*5)+.35*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*45)
def ding(f=1318,d=.9):t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*5)
def tic(f=2100):t=np.arange(int(.03*SR))/SR;return np.sin(2*np.pi*f*t)*np.exp(-t*190)
def flump(d=.7):t=np.arange(int(d*SR))/SR;x=np.random.default_rng(3).standard_normal(len(t));return bande(x[:,None],90,900)[:,0]*np.exp(-t*7)*1.5+np.sin(2*np.pi*55*t)*np.exp(-t*9)
def klaxon(d=.35,f=(440,554)):t=np.arange(int(d*SR))/SR;return np.tanh(2*sum(np.sin(2*np.pi*x*h*t)/h for x in f for h in(1,2,3,4)))
def vite(x,k):n=int(len(x)/k);i=np.arange(n)*k;a=np.arange(len(x));return np.stack([np.interp(i,a,x[:,c]) for c in(0,1)],1)
W=lambda t,db=-3:m.add(Z('whoosh'),t-.12,db)
# A bain
m.add(Z('bain'),0,-4,a=.01);m.add(pop(620),.03,-3);m.add(Z('canard'),.95,-6,.3)
# B les amis, les saisons, la neige
W(M['amis'],0);m.add(ding(1568,.5),M['amis']+.12,-5);m.add(cc0('oiseaux_1',2.6),M['amis'],-14)
for k in range(12):m.add(tic(2100 if k%2 else 1700),M['amis']+.25+.09*k,-7,.4)
m.add(montee(.5),M['neige']-.5,-6);m.add(flump(),M['neige']-.02,5);m.add(impact(.6),M['neige'],1);m.add(Z('boing',d=1.2),M['neige']+.35,-6);m.add(cc0('vent_1',1.6),M['neige']+.2,-9,a=.1)
# C le canard, puis la prise de conscience
W(M['err']);m.add(Z('bain',ss=.4),M['err'],-6)
for k in range(2):m.add(Z('canard'),M['err']+.06+.42*k,1,.3)
m.add(Z('scratch'),M['err']+.72,0);m.add(impact(),M['err']+.8,1);m.add(coeur(1.2,130),M['err']+1.1,-5)
# D racines
W(M['un']);m.add(cc0('souffle_1',.6),M['un']+.35,-7);m.add(Z('arbre'),M['racine']-.1,2);m.add(grave(1.0),M['racine'],-8)
for k in range(8):m.add(pop(340+60*k,.12),M['racine']+.45+.08*k,-7,[-.5,.5][k%2])
m.add(cc0('oiseaux_1',1.0),M['racine']+.9,-7)
# E touristes
W(M['deux']);m.add(ding(1046,.6),M['deux']+.1,-6)
for k in range(3):m.add(frappe() if k==9 else pop(260,.08),M['deux']+.2+.12*k,-8)
for k,d in enumerate([0,.32,.55,.95,1.25,1.5]):m.add(Z('photo',ss=0,d=.3),M['photo']+d-.02,0 if k%2 else 2,[-.6,.1,.6][k%3])
# F ville du futur
W(M['trois']);m.add(impact(1.0),M['trois']+.08,0);m.add(montee(1.0),M['trois']+.05,-5);m.add(ding(1760,.8),M['trois']+1.0,-7)
m.add(Z('volante'),M['vole']-.35,3);m.add(vite(Z('volante'),1.25),M['vole']+.9,-5,.5);m.add(vite(Z('volante'),.85),M['la']+.55,-10,-.5);m.add(cc0('vent_1',2.0),M['la'],-13)
m.add(klaxon(.18),M['vole']+.55,-7,.5)
# G il arrive
m.add(Z('course'),M['arrive']-.75,-1);m.add(Z('scratch'),M['arrive']+.3,-3);m.add(Z('canard'),M['arrive']+.5,0,.3);m.add(klaxon(.16,(520,660)),M['bouchons']+1.0,-8,-.5);m.add(vite(Z('volante'),1.4),M['bouchons']+.5,-11,.5);m.add(Z('canard'),L[7]['e']-.02,-1,.3)
# H les statues
m.add(Z('pierre'),M['manque']+.02,2);m.add(impact(1.0),M['manque']+.1,3)
# I Kevin
W(M['vide'],1);m.add(Z('wahwah'),M['vide']+.25,-7,d=1.0);m.add(pop(300,.15),M['vide']+.12,-1)
# J bain de Kevin
W(M['kevin']);m.add(Z('bain'),M['kevin'],-5);m.add(pop(620),M['kevin']+.05,-3);m.add(Z('canard'),M['kevin']+1.35,-5,.3);m.add(ding(1046,.5),M['envoie']+.05,-6);m.add(ding(1568,.7),M['envoie']+.18,-6);m.add(Z('canard'),L[10]['e']-.05,0,.3);m.add(Z('bain',ss=.8),M['envoie']+.4,-9)
m.musique(Z('musique'),[(0,M['neige']-.05),(M['err'],M['err']+.72),(M['un'],M['arrive']-.05),(M['bouchons'],M['manque']),(M['kevin'],tl['dur'])],-9)
m.finir(OUT)
