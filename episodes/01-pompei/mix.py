import numpy as np,subprocess,wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;N=int(34.4*SR);rng=np.random.default_rng(4);fx=np.zeros((N,2));mus=np.zeros((N,2))
tt=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:rng.standard_normal(int(d*SR))
flt=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def put(x,t,v,p=0,b=None):
    b=fx if b is None else b;i=max(0,int(t*SR));x=x[:N-i];b[i:i+len(x),0]+=x*v*(1-max(0,p));b[i:i+len(x),1]+=x*v*(1+min(0,p))
def nrm(x):return x/(np.abs(x).max()+1e-9)
def env(d,a,r):t=tt(d);return np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
def whoosh(d=.35):return nrm(flt(nz(d),300,3500)*np.sin(np.pi*tt(d)/d)**2)
def boom(d=2.5,f=44):t=tt(d);return nrm(np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*9))/9*2))*np.exp(-t*2)+.5*flt(nz(d),40,400)*np.exp(-t*3))
def rum(d,lo=30,hi=160):return nrm(flt(nz(d),lo,hi)*(1+.5*np.sin(2*np.pi*7*tt(d))))*env(d,.15,.4)
def tick():t=tt(.05);return np.sin(2*np.pi*1500*t)*np.exp(-t*110)
def bell(f,d=1.8):t=tt(d);return sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(2+m))/m for m in(1,2.01,3.02))/1.8
def stone():t=tt(.11);f=rng.uniform(180,650);return (np.sin(2*np.pi*f*t)+.7*nrm(flt(nz(.11),400,4000)))*np.exp(-t*50)
def step():t=tt(.12);return np.sin(2*np.pi*120*t)*np.exp(-t*45)+.6*nrm(flt(nz(.12),700,3500))*np.exp(-t*60)
def crash():
    d=.9;x=nrm(flt(nz(d),1500,9000))*np.exp(-tt(d)*9)*.7
    for f in rng.uniform(1200,4200,7):x+=np.sin(2*np.pi*f*tt(d))*np.exp(-tt(d)*rng.uniform(8,20))*.2
    return nrm(x)
def fire(d):
    x=.25*nrm(flt(nz(d),200,1200))
    for _ in range(int(d*16)):
        i=rng.integers(0,len(x)-600);x[i:i+500]+=nz(500/SR)[:500]*np.exp(-np.arange(500)/70)*rng.uniform(.1,.4)
    return x*env(d,.1,.3)
def scrape(d):return nrm(flt(nz(d),120,900)*(.5+.5*np.abs(np.sin(2*np.pi*11*tt(d)))))*env(d,.08,.15)
def pop(f=500):t=tt(.09);return np.sin(2*np.pi*(f+2500*t)*t)*np.exp(-t*35)
for c in[4.6,5.72,8.28,10.7,14.9,19.94,21.22,22.84,24.98,27.14,28.44,29.8,32.12]:put(whoosh(),c-.17,.16,rng.uniform(-.4,.4))
# globe
us=np.linspace(0,1,4000)
for k in range(1,26):
    u=us[np.argmin(np.abs((1-us)**2*(1-us*.15)*2.1-2.1*(1-k/25.2)))];put(tick(),u*2.05,.13+.12*u)
put(boom(),2.05,.6);put(bell(880),2.05,.13);put(boom(1.2,60),3.36,.35)
put(fire(1.1),4.6,.35);put(rum(2.6),5.75,.6);put(rum(1.5),9.3,.4)
for t in(6.72,6.97,7.22):put(crash(),t,.3,rng.uniform(-.6,.6))
put(boom(2,40),13.84,.38);put(rum(1.1,35,300),13.84,.22);put(fire(2.2),14.9,.6)
for i in range(4):put(scrape(.22),15.0+i*.59,.12)
r=tt(.8);put(np.sin(2*np.pi*(180*r+520*r*r))*(r/.8)**2,17.02,.12)
for a,v in((17.1,.35),(17.4,.45),(17.62,.55)):put(boom(.3,55),a,v)
put(boom(3.5,34),17.82,.95);put(nrm(flt(nz(2.5),60,3000)*np.exp(-tt(2.5)*2.2)),17.82,.38);put(rum(7.2,28,220),17.9,.4)
for _ in range(130):t=rng.uniform(19.9,24.9);put(stone(),t,rng.uniform(.05,.2),rng.uniform(-.8,.8))
put(nrm(flt(nz(1.2),80,1500)*np.exp(-tt(1.2)*3.5)),22.05,.3);put(boom(1.4,42),22.05,.36)
for i in range(9):put(step(),22.9+i*np.pi/13,.35)
put(fire(1.4),24.98,.4);put(rum(2,28,90),25,.3)
for i in range(22):put(tick(),27.2+1.1*(i/22)**1.0,.1)
put(boom(1.5,50),28.3,.35);put(scrape(.75),28.62,.45);put(bell(660,2),29.3,.14)
for i in range(16):put(pop(420+i*28),29.82+i*.062,.09,(i%5-2)*.2)
put(boom(1.5,48),30.8,.35);put(bell(880),32.2,.13);put(whoosh(.9),33.5,.18)
# musique
def pad(f,d):t=tt(d);x=sum(np.sin(2*np.pi*f*m*t+rng.uniform(0,6)+.4*np.sin(2*np.pi*.3*m*t))/m for m in(1,1.005,2,3,3.01));return nrm(x)*env(d,.5,.6)
for t,d,fs in[(0,4.8,(73.4,110,146.8)),(4.4,6.4,(73.4,110,174.6)),(10.4,6.7,(69.3,103.8,146.8)),(18,7,(73.4,87.3,146.8)),(24.8,4,(65.4,98,155.6)),(28.4,6,(73.4,110,220))]:
    for j,f in enumerate(fs):put(pad(f,d),t,.07,(j-1)*.4,mus)
for t in np.arange(4.6,17,.56):put(boom(.35,62),t,.1,0,mus)
for t in np.arange(19.9,24.9,.28):put(boom(.25,70),t,.17,0,mus)
ir=rng.standard_normal((int(.9*SR),2))*np.exp(-np.arange(int(.9*SR))/SR*6)[:,None];ir/=np.sqrt((ir**2).sum(0))
b=fx+mus;wet=np.stack([fftconvolve(b[:,c],ir[:,c])[:N] for c in(0,1)],1);b=b+.18*wet
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.mp3','-af','highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)[:N]
v=v/np.abs(v).max()*.92;V=np.zeros(N);V[:len(v)]=v
e=np.convolve(np.abs(V),np.ones(3000)/3000,'same');duck=1-.55*np.clip(e/.06,0,1);b=np.tanh(b*duck[:,None]*.8)*.62
o=b+V[:,None];o=np.tanh(o*1.05);o/=np.abs(o).max()/.95;o[-900:]*=np.linspace(1,0,900)[:,None]
sp=np.abs(V)>.02;print('voix/bruitages dB',20*np.log10(np.sqrt((V[sp]**2).mean())/np.sqrt((b[sp]**2).mean())))
for a,c in((13.9,14.9),(17.84,18.5),(20,21.2),(22.1,22.8),(28.5,29.7)):
    i,j=int(a*SR),int(c*SR);print(a,round(20*np.log10(np.sqrt((V[i:j]**2).mean())/np.sqrt((b[i:j]**2).mean())),1))
w=wave.open('out/mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
