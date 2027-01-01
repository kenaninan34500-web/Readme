"""~/q/v/bin/python prep.py dossier_prises sortie : choisit les prises, raccourcit les silences, voix du juge plus grave, temps des mots."""
import sys,json,os,re,subprocess,numpy as np,librosa,soundfile as sf
from faster_whisper import WhisperModel
A,B=sys.argv[1:3];os.makedirs(B,exist_ok=True);ici=os.path.dirname(os.path.abspath(__file__));X=json.load(open(ici+'/lignes.json'));PR=json.load(open(ici+'/prises.json'));SR=24000;V=float(sys.argv[3]) if len(sys.argv)>3 else 1.06
m=WhisperModel('small',device='cpu',compute_type='int8');M={};TEL=set()
for i,x in enumerate(X):
    y=librosa.load(f'{A}/{i}_{PR.get(str(i),21)}.wav',sr=SR)[0]
    iv=librosa.effects.split(y,top_db=34,frame_length=1024,hop_length=256);o=[]
    for k,(a,b) in enumerate(iv):
        if k:g=a-iv[k-1][1];o.append(y[iv[k-1][1]:iv[k-1][1]+min(g,int(.22*SR))])
        o.append(y[a:b])
    y=np.concatenate(o+[y[iv[-1][1]:iv[-1][1]+1200]]);y=y/np.abs(y).max()*.9;y[:120]*=np.linspace(0,1,120);y[-900:]*=np.linspace(1,0,900);t=f'{B}/t.wav';sf.write(t,y,SR)
    f=(f'asetrate={SR*.92:.0f},aresample={SR},atempo={V/.92:.4f}' if i in (2,13,14,17) else f'atempo={V}')+(',highpass=f=420,lowpass=f=3300,acompressor=threshold=.1:ratio=4,aecho=.8:.5:40:.2,volume=1.6' if i in TEL else '')
    subprocess.run(['ffmpeg','-v','error','-y','-i',t,'-af',f,'-ar',str(SR),'-ac','1',f'{B}/l{i}.wav'],check=True)
    s,_=m.transcribe(librosa.load(f'{B}/l{i}.wav',sr=16000)[0],language='fr',beam_size=3,word_timestamps=True,initial_prompt=x);w=[];
    for g in s:
        for q in g.words:
            if re.search(r'\w',q.word):
                if w and not q.word.startswith(' '):w[-1][1]=q.end
                else:w.append([round(float(q.start),3),round(float(q.end),3)])
    n=len(re.sub(r' ([!?:]+)',r'\1',x).split());M[str(i)]=w;y=librosa.load(f'{B}/l{i}.wav',sr=16000)[0];h,v,_=librosa.pyin(y,fmin=60,fmax=600,sr=16000);print(i,round(len(y)/16000,2),'s',round(float(np.median(h[v]))),'Hz mots',len(w),'/',n,flush=True)
json.dump(M,open(B+'/mots.json','w'))
