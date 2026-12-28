"""Bruitages reutilisables (numpy, gratuits). Chaque fonction renvoie un son mono, crete a 1. SR=44100."""
import numpy as np
from scipy.signal import butter,sosfilt
SR=44100;rng=np.random.default_rng(7)
tt=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:rng.standard_normal(int(d*SR))
nrm=lambda x:x/(np.abs(x).max()+1e-9)
flt=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def fades(x,a=.02,r=.08):
    x=x.copy();i,j=int(a*SR),int(r*SR);x[:i]*=np.linspace(0,1,i);x[-j:]*=np.linspace(1,0,j);return x
def seq(d,items):
    o=np.zeros(int(d*SR))
    for t,x,v in items:
        i=int(t*SR);x=x[:max(0,len(o)-i)];o[i:i+len(x)]+=x*v
    return nrm(o)
def vent(d=3):
    t=tt(d);a=nrm(flt(nz(d),180,520));b=nrm(flt(nz(d),600,1100));return fades(nrm(a*(.6+.4*np.sin(2*np.pi*.35*t))+b*.4*np.clip(np.sin(2*np.pi*.5*t+1),0,1)),.4,.6)
def coeur(d=3,bpm=80):
    def b(f):t=tt(.22);return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*30))/30))*np.exp(-t*20)
    p=60/bpm;return seq(d,[(i*p+o,b(f),v) for i in range(int(d/p)) for o,f,v in((0,55,1),(.17,48,.7))])
def cloche(d=4,f=196):
    t=tt(d);return nrm(sum(np.sin(2*np.pi*f*r*t+i)*np.exp(-t*k)*a for i,(r,k,a) in enumerate(((.5,.6,.6),(1,.9,1),(1.19,1.2,.7),(1.5,1.6,.4),(2,2,.5),(2.74,3,.3),(3.76,4.5,.2))))*np.minimum(1,t/.002))
def tonnerre(d=3.5):
    t=tt(d);return fades(nrm(nrm(flt(nz(d),800,6000))*np.exp(-t*14)+1.3*nrm(flt(nz(d),35,180))*np.exp(-t*1.1)*(1+.5*np.sin(2*np.pi*3.1*t))),.002,.4)
def porte(d=1.3):
    t=tt(d);f=70+55*np.sin(2*np.pi*.7*t)+12*np.sin(2*np.pi*5*t);p=np.cumsum(f)/SR;return fades(nrm(flt((np.mod(p,1)<.06).astype(float)*(1+.4*nz(d)),500,2800)),.05,.15)
def frappe(n=3):
    def k():t=tt(.25);return np.sin(2*np.pi*105*t)*np.exp(-t*28)+.5*nrm(flt(nz(.25),300,1800))*np.exp(-t*60)
    return seq(.3*n+.3,[(i*.3,k(),1) for i in range(n)])
def sabots(d=2):
    def k(f):t=tt(.09);return np.sin(2*np.pi*f*t)*np.exp(-t*55)+.3*nrm(flt(nz(.09),900,4000))*np.exp(-t*80)
    return seq(d,[(i*.44+o,k(f),v) for i in range(int(d/.44)) for o,f,v in((0,520,1),(.11,610,.7),(.22,560,.9))])
def epee(d=1.2):
    t=tt(d);return nrm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((2130,5),(3370,7),(4910,9),(6240,12)))+1.5*nrm(flt(nz(d),2500,9000))*np.exp(-t*30))
def rat(n=4):
    def s():
        d=rng.uniform(.05,.1);t=tt(d);f=rng.uniform(2600,3600);return np.sin(2*np.pi*(f*t+3500*t*t))*np.sin(np.pi*t/d)
    return seq(n*.16+.2,[(i*.16+rng.uniform(0,.05),s(),rng.uniform(.5,1)) for i in range(n)])
def foule(d=3):
    o=np.zeros(int(d*SR));t=tt(d)
    for _ in range(16):
        f=rng.uniform(95,230);x=np.sign(np.sin(2*np.pi*f*t+.8*np.sin(2*np.pi*rng.uniform(3,6)*t)));c=rng.uniform(400,1500);o+=flt(x,c*.8,c*1.25)*np.clip(np.sin(2*np.pi*rng.uniform(1.5,4)*t+rng.uniform(0,6)),0,1)
    return fades(nrm(o),.3,.5)
def eau(d=1.1):
    b=[]
    for _ in range(22):
        u=rng.uniform(.03,.09);t=tt(u);f=rng.uniform(350,1100);b.append((rng.uniform(.05,d-.15),np.sin(2*np.pi*(f*t+4000*t*t))*np.exp(-t*35),rng.uniform(.2,.7)))
    return seq(d,[(0,nrm(flt(nz(.6),300,4500))*np.exp(-tt(.6)*7),1)]+b)
def pluie(d=3):return fades(nrm(nrm(flt(nz(d),1200,7000))*.5+(rng.random(int(d*SR))>.9993)*nz(d)),.3,.4)
def montee(d=1.5):
    t=tt(d);return fades(nrm((np.sin(2*np.pi*(120*t+260*t*t/d))+.6*nrm(flt(nz(d),500,5000)))*(t/d)**2.5),.01,.015)
def grave(d=2.5):t=tt(d);return nrm(np.tanh(2.5*np.sin(2*np.pi*(90*t-14*t*t/d)))*np.exp(-t*1.4))
TOUS=dict(vent=vent,coeur=coeur,cloche=cloche,tonnerre=tonnerre,porte=porte,frappe=frappe,sabots=sabots,epee=epee,rat=rat,foule=foule,eau=eau,pluie=pluie,montee=montee,grave=grave)
def son(nom,d=None):
    """Vrai son enregistre : son('cloche_1'), son('rire_2',1.5). Liste dans sons/."""
    import subprocess,os
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'sons',nom+'.ogg')
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    if d:x=fades(x[:int(d*SR)],.003,min(.15,d/3))
    return nrm(x)
