import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
from tl import *
SR=48000; rg=np.random.default_rng(1); TL=build(); st,dur,ev,end=TL; N=int(end*SR)+SR
mx=np.zeros((N,2)); mus=np.zeros((N,2)); vo=np.zeros(N)
T=lambda d:np.arange(int(d*SR))/SR
def flt(x,k,f): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
nz=lambda d:rg.standard_normal(int(d*SR)); ex=lambda d,k:np.exp(-T(d)*k); hump=lambda d:np.sin(np.pi*T(d)/d)**2
def fx(n,d=0):
    if n=='whoosh': return flt(nz(.5),'band',(400,2600))*hump(.5)*.35
    if n=='boom': x=T(2.2); return np.sin(2*np.pi*(46*x+18*(1-np.exp(-x*9))/9*4))*ex(2.2,2.2)*.8+flt(nz(2.2),'low',300)*ex(2.2,6)*.5
    if n=='stamp': return (np.sin(2*np.pi*85*T(.35))*ex(.35,16)+flt(nz(.35),'band',(200,1800))*ex(.35,38)*.9)*.9
    if n=='coin': x=T(.7); return sum(np.sin(2*np.pi*f*x)*a for f,a in((2350,1),(3720,.6),(5480,.35)))*ex(.7,8)*.14
    if n=='tick': return flt(nz(.05),'band',(1800,6000))*ex(.05,90)*.6
    if n=='paper': return flt(nz(.32),'high',2200)*hump(.32)*(.6+.4*np.sin(T(.32)*160))*.28
    if n=='crack': return sum(np.pad(flt(nz(.12),'band',(500,5000))*ex(.12,45),(int(q*SR),int((1.4-q)*SR)))[:int(1.5*SR)]*g for q,g in((0,1),(.2,.6),(.38,.9),(.7,.5),(.95,.8)))*.8
    if n=='quake': return flt(nz(5),'low',95)*np.minimum(1,T(5)*3)*ex(5,.55)*3.2
    if n=='crumble': return (flt(nz(3.4),'low',420)*ex(3.4,1.1)*1.6+flt(nz(3.4),'band',(600,3000))*(rg.random(int(3.4*SR))>.6)*ex(3.4,1.7)*.35)
    if n=='steps': o=np.zeros(int(d*SR)); [o.__setitem__(slice(i,i+int(.09*SR)),flt(nz(.09),'band',(150,900))*ex(.09,50)*.8) for i in range(0,len(o)-SR//5,int(.604*SR))]; return o
    if n=='crowd': x=flt(nz(d),'band',(280,1500))*(.6+.4*np.sin(T(d)*7+2*np.sin(T(d)*3)))*.25; return x*np.minimum(1,np.minimum(T(d)*3,(d-T(d))*3))
    if n=='sea': return flt(nz(d),'low',700)*(.55+.45*np.sin(T(d)*1.4))*.3*np.minimum(1,np.minimum(T(d)*2,(d-T(d))*2))
    if n=='plane': return flt(nz(d),'band',(90,520))*hump(d)*.6
    if n=='clap': x=np.zeros(int(d*SR)); [x.__setitem__(slice(i,i+960),x[i:i+960]+flt(nz(.02),'band',(900,3500))*ex(.02,140)*rg.uniform(.2,.5)) for i in rg.integers(0,max(1,len(x)-1000),int(d*55))]; return x*np.minimum(1,np.minimum(T(d)*2,(d-T(d))*2))
    if n=='heart': o=np.zeros(int(d*SR)); [o.__setitem__(slice(i+int(q*SR),i+int(q*SR)+int(.2*SR)),np.sin(2*np.pi*55*T(.2))*ex(.2,18)*g) for i in range(0,len(o)-SR,int(.95*SR)) for q,g in((0,.9),(.24,.6))]; return o
    if n=='metal': x=T(1.6); return sum(np.sin(2*np.pi*f*x) for f in(180,412,667,1130))*ex(1.6,4)*.16+flt(nz(1.6),'band',(300,2000))*ex(1.6,14)*.5
    if n=='wood': return flt(nz(.5),'band',(120,700))*hump(.5)*.8
    if n=='rise': x=T(d); return np.sin(2*np.pi*(90*x+45*x*x/d*1.6))*(x/d)**2*.22
def add(n,t,g=1,pan=0,d=0):
    x=fx(n,d)*g; i=int(t*SR); 
    if i<0 or i>=N: return
    x=x[:N-i]; mx[i:i+len(x),0]+=x*(1-max(0,pan)); mx[i:i+len(x),1]+=x*(1+min(0,pan))
for s,e,fn,L in ev:
    k_=kf(fn,dur); D=(e-s)*k_; L=[q*k_ for q in L] if isinstance(L,list) else L; x2=L[1] if isinstance(L,list) and len(L)>1 else 6; x3=L[2] if isinstance(L,list) and len(L)>2 else 9; n=fn.__name__
    if n=='card': add('boom',s,.75); continue
    add('whoosh',s-.2,.5)
    for q in scenes.sons(n,D,x2,x3): add(q[0],s+q[1]/k_,q[2] if len(q)>2 else 1,0,q[3]/k_ if len(q)>3 else 0)
# musique : nappe grave + notes pincees
ch=[(45,52,57,60),(41,48,57,60),(43,50,55,59),(40,47,56,59)]; b=60/76
for k in range(int(end/(8*b))+1):
    q=ch[k%4]; t0=k*8*b; x=T(8*b+1.5); env=np.minimum(1,np.minimum(x/1.6,(x[-1]-x)/1.6)); i=int(t0*SR); y=sum((np.sin(2*np.pi*440*2**((m-69)/12)*x*(1+dt))+.3*np.sin(4*np.pi*440*2**((m-69)/12)*x)) for m in q for dt in(-.0015,.0015))*env*.022
    j=min(N,i+len(y)); 
    if j>i: mus[i:j]+=y[:j-i,None]
    for s8 in range(16):
        if (s8*7+k)%5>2: continue
        m=q[(s8*3+k)%4]+12; x=T(1.4); f=440*2**((m-69)/12); y=(np.sin(2*np.pi*f*x)+.4*np.sin(4*np.pi*f*x)*np.exp(-x*5))*np.exp(-x*4)*.06; i=int((t0+s8*b/2)*SR); j=min(N,i+len(y)); p=.5+.35*np.sin(s8*2.1)
        if j>i: mus[i:j,0]+=y[:j-i]*(1-p*.6); mus[i:j,1]+=y[:j-i]*(.4+p*.6)
for i,t in enumerate(st):
    a,sr=sf.read(f'vo/{i:03d}.wav'); a=resample_poly(a,2,1); rms=np.sqrt(np.mean(a[np.abs(a)>.02]**2)); a=flt(a*.13/rms,'high',75); f=480; a[:f]*=np.linspace(0,1,f); a[-f*3:]*=np.linspace(1,0,f*3); j=int(t*SR); vo[j:j+len(a)]+=a
e=np.convolve(np.abs(vo)[::480],np.ones(30)/30,'same'); duck=np.interp(np.arange(N),np.arange(len(e))*480,np.clip(e/.03,0,1))
out=vo[:,None]+mx*(.34*(1-.45*duck))[:,None]+mus*(1.0-.5*duck)[:,None]
f=np.ones(N); z=int((end-1.5)*SR); f[z:z+int(1.5*SR)]=np.linspace(1,0,int(1.5*SR)); f[z+int(1.5*SR):]=0; out=(out*f[:,None])[:int(end*SR)]
sf.write('mix.wav',np.tanh(out*1.1)*.9,SR); 
def tc(t): return f'{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t%1*1000):03d}'
import re
with open('sous-titres.srt','w') as F:
    n=1
    for i,t in enumerate(st):
        P=[];cur=''
        for w in LN[i][1].split(' '):
            if len(cur)+len(w)>72: P.append(cur);cur=''
            cur=(cur+' '+w).strip()
        P.append(cur); tot=sum(map(len,P)); a=t
        for p in P: z=a+dur[i]*len(p)/tot; F.write(f'{n}\n{tc(a)} --> {tc(z)}\n{p}\n\n'); n+=1; a=z
for s,e,fn,L in ev:
    if fn is card: print(f'{int(s//60)}:{int(s%60):02d}',CH.get(L,('','Titre'))[1])
print('fin',end)
