"""python3 prep.py /tmp/v /tmp/vf : accelere un peu 4 phrases, fabrique les paroles incomprehensibles (flou0 debut, flou1 radio, flou2 fin)."""
import sys,json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample
D,F=sys.argv[1:];V=json.load(open(D+'/voix.json'))
for i in range(len(V)):
    k=1.1 if i in(0,2,4,5) else 1.06
    if V[i].get('vite'):continue
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/l{i}.wav','-af',f'atempo={k}',f'{D}/x.wav'],check=True);subprocess.run(['mv',f'{D}/x.wav',f'{D}/l{i}.wav']);V[i]['duree']/=k;V[i]['mots']=[[a,b/k,c/k] for a,b,c in V[i]['mots']];V[i]['vite']=1
json.dump(V,open(D+'/voix.json','w'),ensure_ascii=False)
def flou(a,sr,pas,h,seed,d):
    r=np.random.default_rng(seed);n=int(pas*sr);c=[a[i:i+n][::-1] for i in range(0,len(a)-n,n)];r.shuffle(c);f=int(.012*sr);w=np.ones(n);w[:f]=np.linspace(0,1,f);w[-f:]=np.linspace(1,0,f)
    c=[x*w for x in c if np.sqrt((x**2).mean())>.03];x=np.concatenate(c);x=resample(x,int(len(x)/h))[:int(d*sr)];x[-int(.05*sr):]*=np.linspace(1,0,int(.05*sr));return x
b=lambda x,lo,hi,sr:sosfilt(butter(3,[lo,hi],'band',fs=sr,output='sos'),x)
a,sr=sf.read(F+'/l0.wav');e,_=sf.read(F+'/l1.wav');N=lambda x:x/np.abs(x).max()*.8
sf.write(D+'/flou0.wav',N(b(flou(a,sr,.13,.92,3,1.15),120,1500,sr)),sr);sf.write(D+'/flou2.wav',N(b(flou(a,sr,.13,.92,8,.95),120,1700,sr)),sr)
x=b(flou(e,sr,.11,1.0,5,1.1),450,2600,sr);sf.write(D+'/flou1.wav',N(np.tanh(6*x/np.abs(x).max())),sr)
