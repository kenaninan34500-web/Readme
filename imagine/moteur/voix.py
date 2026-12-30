"""~/zonos/v/bin/python voix.py lignes.json dossier : une phrase = un wav (l0.wav...), meilleure de N prises, + mots minutes dans voix.json. Meme voix et memes reglages que voix/gaspard/jouer.py."""
import subprocess,sys,json,re,unicodedata,difflib,os,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../voix/gaspard');S=os.path.expanduser(os.environ.get('ZONOS','~/zonos'))+'/s/servers/ggml'
w=WhisperModel('small',device='cpu',compute_type='int8')
n=lambda s:re.sub(r'[^a-z ]','',unicodedata.normalize('NFD',s.lower().replace('’',"'").replace("'",' ').replace('-',' ')).encode('ascii','ignore').decode()).split()
def appui(t):
    o=[];r=''
    for k,x in enumerate(t.split('*')):
        if k%2:o+=['--control-span',f'{len(r)}:{len(r)+len(x)}:emphasis_nv_nodur.emphasis=4,mood.arousal=1']
        r+=x
    return r,o
def serre(a,sr,v=1.1):
    # raccourcit les silences internes a 0,1 s, puis accelere sans changer la hauteur
    iv=librosa.effects.split(a,top_db=33,frame_length=1024,hop_length=256);k=int(.05*sr);b=[]
    for i,(x,y) in enumerate(iv):
        p=iv[i-1][1] if i else 0;q=iv[i+1][0] if i+1<len(iv) else len(a)
        b.append(a[max(p,x-min(k,(x-p)//2 if i else k)):min(q,y+min(k,(q-y)//2 if i+1<len(iv) else k*2))])
    a=np.concatenate(b);return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',f'atempo={v}','-f','f32le','-'],input=a.astype('f4').tobytes(),capture_output=True).stdout,'f4')
J=json.load(open(sys.argv[1]));D=sys.argv[2];os.makedirs(D,exist_ok=True);seul=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None;g0=int(sys.argv[4]) if len(sys.argv)>4 else 1
out=json.load(open(D+'/voix.json')) if seul else [None]*len(J['lignes'])
for i,(t,c,_) in enumerate(J['lignes']):
    if seul and i not in seul:continue
    x,o=appui(t);B=None;nb=0
    for seed in range(g0,g0+6):
        f=f'{D}/p.wav'
        if os.path.exists(f):os.remove(f)
        try:subprocess.run([S+'/build/zonos3-cli',S+'/gguf/backbone-ptq.gguf','--tts',x,f,'--speaker-embedding',f"{R}/{J.get('voix','gaspard')}.npy",'--seed',str(seed)]+sum([['--control',q] for q in c],[])+o,cwd=S,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120);a,sr=librosa.load(f,sr=None)
        except Exception as e:print(i,seed,'echec',e);continue
        iv=librosa.effects.split(a,top_db=35);a=serre(a,sr,J.get('vitesse',1.1))
        s,_i=w.transcribe(librosa.resample(a,orig_sr=sr,target_sr=16000),language='fr',word_timestamps=True);s=list(s);h=' '.join(q.text for q in s).strip()
        r=difflib.SequenceMatcher(None,n(x),n(h)).ratio()
        f0=librosa.yin(a,fmin=70,fmax=450,sr=sr);e=librosa.feature.rms(y=a)[0];m=min(len(f0),len(e));f0=f0[:m][e[:m]>e.max()*.2];vie=12*np.log2(np.percentile(f0,90)/np.percentile(f0,10))
        note=min(r,.97)*100+min(vie,14)-6*len(a)/sr-(30 if np.median(f0)>230 else 0);nb+=r>.97
        if B is None or note>B[6]:B=(r,seed,a,sr,h,[[q.word.strip(),round(q.start,2),round(q.end,2)] for z in s for q in z.words],note)
        if nb>=3:break
    r,seed,a,sr,h,W,_n=B;sf.write(f'{D}/l{i}.wav',a,sr);f0=librosa.yin(a,fmin=70,fmax=500,sr=sr);e=librosa.feature.rms(y=a)[0];m=min(len(f0),len(e));f0=f0[:m][e[:m]>e.max()*.2]
    print(i,'graine',seed,round(r,2),round(len(a)/sr,2),'s F0',int(np.median(f0)),'max',int(np.percentile(f0,95)),h,flush=True);out[i]=dict(texte=x,duree=len(a)/sr,mots=W,ratio=r)
    json.dump(out,open(D+'/voix.json','w'),ensure_ascii=False)
