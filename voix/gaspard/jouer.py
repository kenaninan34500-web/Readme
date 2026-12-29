import subprocess,sys,json,re,unicodedata,difflib,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
import os
D=os.path.dirname(os.path.abspath(__file__));S=os.path.expanduser(os.environ.get('ZONOS','~/zonos'))+'/s/servers/ggml';w=WhisperModel('small',device='cpu',compute_type='int8')
n=lambda s:re.sub(r'[^a-z ]','',unicodedata.normalize('NFD',s.lower().replace('’',"'").replace("'",' ').replace('-',' ')).encode('ascii','ignore').decode()).split()
def appui(t):
    # *mot* = mot accentue : renvoie le texte sans etoiles et les options d'accentuation
    o=[];r=''
    for k,x in enumerate(t.split('*')):
        if k%2: o+=['--control-span',f'{len(r)}:{len(r)+len(x)}:emphasis_nv_nodur.emphasis=4,mood.arousal=1']
        r+=x
    return r,o
def prise(t,c,seed,emb,f):
    t,o=appui(t)
    if os.path.exists(f): os.remove(f)
    subprocess.run([S+'/build/zonos3-cli',S+'/gguf/backbone-ptq.gguf','--tts',t,f,'--speaker-embedding',emb,'--seed',str(seed)]+sum([['--control',x] for x in c],[])+o,cwd=S,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=90)
    a,sr=librosa.load(f,sr=None);b=librosa.resample(a,orig_sr=sr,target_sr=16000);s,_=w.transcribe(b,language='fr');h=' '.join(x.text for x in s)
    return a,sr,h.strip(),difflib.SequenceMatcher(None,n(t),n(h)).ratio()
L=json.load(open(sys.argv[1]));out=[]
for i,(t,c,g) in enumerate(L['lignes']):
    B=None
    for seed in range(1,7):
        a,sr,h,r=prise(t,c,seed,D+'/'+L.get('voix','gaspard')+'.npy','/tmp/p.wav')
        if B is None or r>B[3]:B=(a,sr,h,r,seed)
        if r>.97:break
    a,sr,h,r,seed=B;iv=librosa.effects.split(a,top_db=35);a=a[max(0,iv[0][0]-int(.03*sr)):iv[-1][1]+int(.08*sr)]
    print(i,'graine',seed,round(r,2),round(len(a)/sr,1),'s',h,flush=True);out+=[a,np.zeros(int(g*sr),'f4')]
x=np.concatenate(out);sf.write(sys.argv[2]+'.wav',x,sr);print('total',round(len(x)/sr,1),'s')
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[2]+'.wav','-af','highpass=f=60,acompressor=threshold=0.12:ratio=2.5:attack=5:release=90,loudnorm=I=-15:TP=-1.5','-ar','44100','-b:a','192k',sys.argv[2]+'.mp3'])
