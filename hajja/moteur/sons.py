"""Instruments, bruitages et mixage de La Hajja : tout est synthetise, aucun fichier son.
A lancer depuis le dossier de l'episode (lit tl.json et out/voice.wav, ecrit out/mix.wav)."""
import numpy as np,soundfile as sf,json,scipy.signal as ss
S=44100;d=json.load(open('tl.json'));T=d['T'];N=int(T*S);sc={s[0]:s for s in d['scenes']};caps=d['caps']
o=lambda n:sc[n][1]
def ck(x): return next(c[0] for c in caps if x in c[2])
R=np.random.default_rng(3);mus=np.zeros((N+S*4,2));sfx=np.zeros((N+S*4,2))
def put(b,x,t,g=1,pan=0):
    n=int(t*S)
    if n<0:x=x[-n:];n=0
    x=x[:len(b)-n];b[n:n+len(x),0]+=x*g*min(1,1-pan);b[n:n+len(x),1]+=x*g*min(1,1+pan)
tt=lambda L:np.arange(int(L*S))/S
def bp(x,a,b,k=2):return ss.sosfilt(ss.butter(k,[a,min(b,20000)],'band',fs=S,output='sos'),x)
def lp(x,a,k=2):return ss.sosfilt(ss.butter(k,a,'low',fs=S,output='sos'),x)
def hp(x,a,k=2):return ss.sosfilt(ss.butter(k,a,'high',fs=S,output='sos'),x)
nz=lambda L:R.normal(0,1,int(L*S))
def fade(x,a=.005,b=.03):
    x=x.copy();i=int(a*S);j=int(b*S);x[:i]*=np.linspace(0,1,i);x[-j:]*=np.linspace(1,0,j);return x
# ---- instruments
def dum():t=tt(.4);return np.sin(2*np.pi*(62*t+38*(1-np.exp(-t*28))/28*2))*np.exp(-t*9)+.12*bp(nz(.4),200,900)*np.exp(-t*60)
def tek():t=tt(.12);return (bp(nz(.12),1800,6000)*.8+np.sin(2*np.pi*820*t)*.5)*np.exp(-t*48)
def ka():t=tt(.08);return bp(nz(.08),3000,9000)*np.exp(-t*70)*.6
def clap():t=tt(.2);e=np.exp(-t*30)+.7*np.exp(-np.maximum(0,t-.012)*30)*(t>.012);return bp(nz(.2),900,4200)*e*.7
def rq():t=tt(.09);return hp(nz(.09),6500)*np.exp(-t*45)*.5
def oud(f,L=.5):# Karplus-Strong
    n=int(S/f);b=lp(R.uniform(-1,1,n),4200);x=np.zeros(int(L*S)+n)
    a=np.r_[1,np.zeros(n-1),-.4975,-.4975];e=np.zeros(int(L*S));e[:n]=b;y=ss.lfilter([1],a,e);return fade(y/abs(y).max(),.002,.06)
def bass(f,L=.3):t=tt(L);return fade(np.tanh(1.8*(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)))*np.exp(-t*3.5),.004,.04)
def ney(f,L):t=tt(L);v=f*(1+.012*np.sin(2*np.pi*5.4*t)*np.minimum(1,t*3));p=2*np.pi*np.cumsum(v)/S;return fade((np.sin(p)+.3*np.sin(2*p)+.12*np.sin(3*p))*.5+bp(nz(L),f*.9,f*3)*.10,.06,.12)
def ding0(f):t=tt(1.0);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*5)
def pad(fs,L):t=tt(L);x=sum(ss.sawtooth(2*np.pi*f*(1+k*.003)*t+k) for f in fs for k in(-1,0,1));return fade(lp(x,900)/len(fs)/3,.4,.5)
def brass(f,L):t=tt(L);x=sum(ss.sawtooth(2*np.pi*f*r*t) for r in(1,1.005,.5,1.5));return fade(lp(np.tanh(x),2200)*np.exp(-t*1.6),.015,.1)
m=lambda n:440*2**((n-69)/12)
BPM=112;b=60/BPM;D=50 # hijaz de re
H=[0,1,4,5,7,8,10,12]
mel1=[0,1,4,5,4,1,0,-2, 0,1,4,5,7,5,4,1, 8,7,5,4,5,4,1,0, 4,5,4,1,0,1,0,None]
mel2=[7,7,8,7,5,4,5,7, 8,7,5,4,1,4,5,4, 10,8,7,8,7,5,4,5, 4,1,0,1,4,1,0,None]
bank={k:f() for k,f in dict(d=dum,t=tek,k=ka,c=clap,r=rq).items()}
def groove(t0,t1,style='comic',tr=0,g=1):
    st=b/2;n=0;t=t0
    while t<t1-.02:
        i=n%8;bar=n//8
        P=dict(comic='D.tkD.t.',epic='DkTkDDT.',light='D...t.k.')[style]
        if P[i]=='D':put(mus,bank['d'],t,.62*g)
        if P[i] in 'tT':put(mus,bank['t'],t,.34*g,.25)
        if P[i]=='k':put(mus,bank['k'],t,.25*g,-.3)
        put(mus,bank['r'],t+(.0 if i%2==0 else .02),.10*g,.4)
        if style!='light' and i in(2,6):put(mus,bank['c'],t,.30*g,-.15)
        if style=='epic':
            put(mus,bank['r'],t+st/2,.09*g,-.4)
            if i in(0,3,6):put(mus,brass(m(D+tr+[0,0,1,-2][bar%4]),.42),t,.20*g)
        if i in(0,3,4,6):put(mus,bass(m(D-12+tr+[0,0,5,1][bar%4]),.28),t,.38*g)
        q=(mel1 if (bar//4)%2==0 else mel2)[n%32]
        if q is not None and style!='light' or (q is not None and i%2==0):
            put(mus,oud(m(D+12+tr+q),.45),t,.34*g,.12)
            if style!='light' and R.random()<.4:put(mus,oud(m(D+12+tr+q),.25),t+st/2,.17*g,-.2)
        t+=st;n+=1

def heist(t0,t1,g=1,tr=0):
    st=b/2;t=t0;n=0;W=[0,None,3,None,5,None,6,5, 3,None,0,None,-2,None,0,None]
    while t<t1-.02:
        q=W[n%16]
        if q is not None:put(mus,bass(m(D-12+q+tr),.3),t,.5*g);put(mus,oud(m(D+12+q+tr),.18),t,.20*g,.2)
        put(mus,bank['r'],t,.12*g,.3)
        if n%4==2:put(mus,bank['k'],t,.35*g,-.2)
        t+=st;n+=1
# ---- bruitages
def whoosh(L=.4,a=400,bb=5000,up=1):
    x=nz(L);t=tt(L);e=np.sin(np.pi*t/L)**2;y=np.zeros_like(x);k=8;q=len(x)//k
    for i in range(k):
        f=a*(bb/a)**((i if up else k-1-i)/k);y+=bp(x,f*.7,f*1.5)*np.exp(-((np.arange(len(x))/q-i-.5)/1.0)**2)
    return y*e
def boom(L=1.2):t=tt(L);return np.sin(2*np.pi*(38*t+55*(1-np.exp(-t*12))/12))*np.exp(-t*3.8)+lp(nz(L),300)*np.exp(-t*7)*.6
def pop(f=500):t=tt(.1);return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*35)
def laser():t=tt(.22);return ss.sawtooth(2*np.pi*(2400*t-4200*t*t))*np.exp(-t*14)
def ding(f=1800,L=1.0):t=tt(L);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)+.25*np.sin(2*np.pi*f*5.4*t))*np.exp(-t*5.5)
def clang():t=tt(.6);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(7+i*2)) for i,f in enumerate([620,1390,2230,3310]))*.4
def boing():t=tt(.4);return np.sin(2*np.pi*np.cumsum(180+170*np.exp(-t*6)*np.sin(2*np.pi*13*t))/S)*np.exp(-t*6)
def whistle(L):t=tt(L);f=2100+500*np.minimum(1,t*2)+60*np.sin(2*np.pi*22*t);return fade((np.sin(2*np.pi*np.cumsum(f)/S)*.6+bp(nz(L),2000,7000)*.35),.12,.2)
def rumble(L):return fade(lp(nz(L),140)*3,.1,.25)
def rocket(L):x=lp(nz(L),900)+.4*bp(nz(L),900,4000);return fade(x*(1+.3*np.sin(2*np.pi*19*tt(L))),.08,.3)
def bubble(L):
    x=np.zeros(int(L*S)+S)
    for i in range(int(L*13)):
        y=pop(R.uniform(180,420))*R.uniform(.2,.6);n=int(R.uniform(0,L)*S);x[n:n+len(y)]+=y
    return x
def wob(L):t=tt(L);return fade(np.sin(2*np.pi*np.cumsum(420+160*np.sin(2*np.pi*7*t))/S)*.5+np.sin(2*np.pi*np.cumsum(633+220*np.sin(2*np.pi*7*t))/S)*.25,.1,.2)
def alien(f):t=tt(.16);return np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(2*np.pi*R.uniform(8,16)*t)))/S)*np.sin(np.pi*t/.16)
def chatter(t0,t1,n,g=.1):
    for _ in range(n):put(sfx,alien(R.uniform(500,1300)),R.uniform(t0,t1),g*R.uniform(.5,1),R.uniform(-.6,.6))
def grains(L):x=hp(nz(L),2500)*np.clip(R.random(int(L*S))*4-3,0,1);t=tt(L);return lp(x,8000)*3*np.sin(np.pi*np.minimum(1,t/L*1.3))
def sparkle(n=7):
    x=np.zeros(int(1.5*S))
    for i in range(n):y=ding(m(86+[0,4,7,12,16,19,24][i%7]),.6)*.4;k=int(i*.06*S);x[k:k+len(y)]+=y
    return x
P=lambda x,t,g,p=0:put(sfx,x/max(1e-6,abs(x).max()),t,g,p)
def jetn(L):x=bp(nz(L),300,3500)+.5*lp(nz(L),300);t=tt(L);return fade(x*(1+.5*np.sin(2*np.pi*27*t)),.04,.12)
def engine(L):t=tt(L);f=95+45*np.minimum(1,t);return fade(np.tanh(2*ss.sawtooth(2*np.pi*np.cumsum(f)/S)+ss.sawtooth(2*np.pi*np.cumsum(f*2.01)/S))*.5,.05,.15)
def click():t=tt(.05);return nz(.05)*np.exp(-t*160)
def knock():t=tt(.12);return np.sin(2*np.pi*230*t)*np.exp(-t*45)+.4*bp(nz(.12),600,2500)*np.exp(-t*90)
def wind(L):x=bp(nz(L),250,1100);t=tt(L);return fade(x*(1+.6*np.sin(2*np.pi*.6*t)),.2,.3)
def crunch():t=tt(.13);return bp(nz(.13),1200,7000)*np.exp(-t*28)*(R.random(len(t))>.45)
def tape(L):t=tt(L);return fade(np.sin(2*np.pi*np.cumsum(500+1600*np.abs(np.sin(2*np.pi*9*t)))/S)*.4+bp(nz(L),1500,6000)*.5,.02,.08)
def riser(L):t=tt(L);return bp(nz(L),300,7000)*(t/L)**2+.5*np.sin(2*np.pi*np.cumsum(120+700*(t/L)**2)/S)*(t/L)**2
def shutter():return np.r_[click(),np.zeros(int(.05*S)),click()]
def whirr(L):t=tt(L);return fade(bp(nz(L),1500,5000)*(np.sin(2*np.pi*11*t)>.3),.03,.1)
def siren(L):t=tt(L);return fade(np.sin(2*np.pi*np.cumsum(np.where(np.sin(2*np.pi*1.7*t)>0,620,820))/S)*.6+.2*ss.sawtooth(2*np.pi*np.cumsum(np.where(np.sin(2*np.pi*1.7*t)>0,620,820))/S),.05,.15)
def alarm(L):t=tt(L);return fade(ss.square(2*np.pi*880*t)*(np.sin(2*np.pi*2.4*t)>0),.01,.05)
def gull():t=tt(.4);return fade(np.sin(2*np.pi*np.cumsum(1500-900*(t/.4)+90*np.sin(2*np.pi*28*t))/S)*np.sin(np.pi*t/.4),.02,.05)
def plastic(L):x=hp(nz(L),2200)*(R.random(int(L*S))>.72);return fade(lp(x,9000)*(1+.7*np.sin(2*np.pi*7*tt(L))),.03,.1)
def bell():return ding(2300,.35)
def beep(f=1500):t=tt(.09);return fade(np.sin(2*np.pi*f*t),.004,.02)
def clock(n,L):
    for i in range(int(L/.25)):P(beep(1300 if i%2 else 1700),o(n)+.05+i*.25,.10)
# ---- mixage
def mixer():
    global v
    v=sf.read('out/voice.wav')[0];v=np.r_[v,np.zeros(N+S*4-len(v))]
    v=hp(v,85);v=np.tanh(v*1.9)/1.25
    e=np.sqrt(ss.sosfiltfilt(ss.butter(1,5,'low',fs=S,output='sos'),v**2).clip(0));du=1-.62*np.clip(e/.11,0,1);ds=1-.38*np.clip(e/.11,0,1)
    def verb(x,w):
        L=int(.9*S);h=np.stack([R.normal(0,1,L)*np.exp(-np.arange(L)/S*6) for _ in(0,1)],1);h/=np.sqrt((h**2).sum(0));return x+w*np.stack([ss.fftconvolve(x[:,c],h[:,c])[:len(x)] for c in(0,1)],1)
    mu=verb(mus,.16);sx=verb(sfx,.14)
    mu*=.30/np.percentile(abs(mu).max(1),99);sx*=.95
    vo=np.stack([v,v],1);k=vo+mu*du[:,None]*.95+sx*ds[:,None]*.62
    sf.write('out/mix.wav',np.tanh(k*.8)[:N],S)
    r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
    act=e[:N]>.05
    print('voix',r(v[:N][act]),'musique sous voix',r((mu*du[:,None])[:N][act]),'bruitages sous voix',r((sx*ds[:,None]*.62)[:N][act]))
