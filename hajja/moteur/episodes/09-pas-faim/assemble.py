# coupe les blancs, joint les repliques par personnage, releve le debut de chaque sous-titre
import json,re,sys,unicodedata,numpy as np,soundfile as sf,librosa,os
from faster_whisper import WhisperModel
E='/home/claude/readme/hajja/moteur/episodes/09-pas-faim/';os.makedirs(E+'voix',exist_ok=True)
src=open(E+'tl.py').read();L=eval(re.search(r'^L=(\[.*?^\])',src,re.S|re.M).group(1))
def n(t):t=unicodedata.normalize('NFD',t.lower().replace('?!','').replace('œ','oe'));return re.sub('[^a-z0-9]','',''.join(c for c in t if unicodedata.category(c)!='Mn'))
import glob
F={}
for p in range(10):
    for i in(0,1):
        N_=json.load(open('/root/v/noms.json'));k=p*2+i
        q=sorted(glob.glob(f'/root/v/out/p{p:02d}/{i:02d}_*.wav'))
        if k<len(N_) and q:F[N_[k]]=q[0]
for q in glob.glob('/root/v/out/[rhjcv]*.wav'):F[q.split('/')[-1][:-4]]=q
W=WhisperModel('small',device='cpu',compute_type='int8');S=44100;J={};MO={}
for nm,s,f,cs,g in L:
    if s is None:continue
    x,sr=sf.read(F[f]);x=librosa.resample(np.asarray(x,dtype='f4'),orig_sr=sr,target_sr=S)
    h=441;r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);on=r>max(r)*.035;i0=np.argmax(on);i1=len(on)-np.argmax(on[::-1]);keep=[];q=0
    for i in range(max(0,i0-2),min(len(on),i1+15)):
        q=0 if on[i] else q+1
        if q<=(24):keep.append(x[i*h:(i+1)*h])
    x=np.concatenate(keep)
    if s=='H':
        m,v,_=librosa.pyin(librosa.resample(x,orig_sr=S,target_sr=16000),fmin=90,fmax=500,sr=16000);md=float(np.nanmedian(m)) if v.any() else 215
        q=float(np.clip(12*np.log2(215/md),0,2.5)) if md<205 else (-2.5 if md>320 else 0)
        if abs(q)>.3:x=librosa.effects.pitch_shift(x,sr=S,n_steps=q)
        print('  voix',f,round(md),'Hz, remontee',round(q,1))
    if s in 'RV':
        m,v,_=librosa.pyin(librosa.resample(x,orig_sr=S,target_sr=16000),fmin=70,fmax=500,sr=16000);md=float(np.nanmedian(m)) if v.any() else 145
        q=float(np.clip(12*np.log2((118 if s=='V' else 145)/md),-4 if s=='V' else -2,2.5));x=librosa.effects.pitch_shift(x,sr=S,n_steps=q) if abs(q)>1 else x
    seg,_=W.transcribe(librosa.resample(x,orig_sr=S,target_sr=16000),language='fr',word_timestamps=True);ws=[(w.word,w.start,w.end) for q in seg for w in q.words]
    tot=sum(len(n(w[0])) for w in ws);cum=[];c=0
    for w in ws:cum.append((c/tot,w[1]));c+=len(n(w[0]))
    lt=[len(n(q)) for q in cs];b=[0.0]
    for k in range(1,len(cs)):
        p=sum(lt[:k])/sum(lt);b.append(min(cum,key=lambda q:abs(q[0]-p))[1])
    b.append(len(x)/S);b=[round(float(v),3) for v in b]
    k={'R':'N','V':'N','C':'H'}.get(s,s);J.setdefault(k,[np.zeros(S//2)]);o=sum(map(len,J[k]))/S;J[k]+=[x,np.zeros(S//2)];MO[f]=[round(o+v,3) for v in b]
    m,v,_=librosa.pyin(librosa.resample(x,orig_sr=S,target_sr=16000),fmin=60,fmax=600,sr=16000)
    print(nm,f,round(len(x)/S,2),'Hz',round(float(np.nanmedian(m))) if v.any() else '?',b,'|',''.join(w[0] for w in ws),flush=True)
for k in J:sf.write(E+f'voix/{k}.wav',np.concatenate(J[k]),S)
json.dump(MO,open(E+'mots.json','w'))
