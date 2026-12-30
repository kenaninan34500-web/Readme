"""Boite a outils de mixage « imagine ». Mix(duree).add(son,t,db,...) ; niveaux en dB par rapport a la voix (0 = aussi fort que la voix)."""
import numpy as np,subprocess,os,sys
from scipy.signal import butter,sosfilt
SR=44100;ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI+'/../../moteur')
def lire(f,ss=0,d=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss else [])+['-i',f]+(['-t',str(d)] if d else [])+['-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
rms=lambda x:np.sqrt((x**2).mean()+1e-12)
def fort(x):  # niveau des 100 ms les plus fortes
    m=np.abs(x).mean(1) if x.ndim>1 else np.abs(x);k=int(.1*SR);e=np.convolve(m**2,np.ones(k)/k,'same');return np.sqrt(e.max()+1e-12)
def fondu(x,a=.005,r=.06):
    x=x.copy();L=len(x)//2;i,j=min(L,max(1,int(a*SR))),min(L,max(1,int(r*SR)));x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
bande=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x,axis=0)
class Mix:
    def __init__(s,d):s.n=int(d*SR);s.voix=np.zeros((s.n,2));s.fx=np.zeros((s.n,2));s.mu=np.zeros((s.n,2));s.ev=[]
    def pose(s,b,x,t):
        i=int(t*SR);x=x[max(0,-i):];i=max(0,i);x=x[:s.n-i];b[i:i+len(x)]+=x
    def dire(s,x,t):s.pose(s.voix,x/fort(x)*.28,t)
    def add(s,x,t,db=-4,pan=0,a=.004,r=.06,d=None):
        x=np.asarray(x,float);x=np.stack([x,x],1) if x.ndim==1 else x
        if d:x=x[:int(d*SR)]
        x=fondu(x,a,r)/fort(x)*.28*10**(db/20)*np.array([1-max(0,pan),1+min(0,pan)]);s.pose(s.fx,x,t);s.ev.append(t)
    def musique(s,x,seg,db=-17):
        x=x[:s.n]/rms(x[:s.n])*.2*10**(db/20)
        for a,b in seg:
            i,j=int(a*SR),min(s.n,int(b*SR));s.mu[i:j]+=fondu(x[i:j],.05,.08)
    def finir(s,f,lufs=-13):
        k=int(.05*SR);e=np.convolve((s.voix**2).mean(1),np.ones(k)/k,'same')**.5;g=np.clip(e/.05,0,1);k=int(.08*SR);g=np.convolve(g,np.ones(k)/k,'same')[:,None]
        x=s.voix*1.12+s.fx*(1-.6*g)+s.mu*(1-.6*g);x=np.tanh(x*1.1)/1.1
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'acompressor=threshold=0.2:ratio=2:attack=8:release=120,loudnorm=I={lufs}:TP=-1.5:LRA=9','-ar',str(SR),f],input=x.astype('f4').tobytes(),check=True)
        ev=sorted(s.ev);print(len(ev),'bruitages, trous > 1,2 s :',[(round(a,1),round(b,1)) for a,b in zip([0]+ev,ev+[s.n/SR]) if b-a>1.2])
