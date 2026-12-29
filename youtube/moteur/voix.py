# Fabrique vo/NNN.wav avec la voix de la chaine. Au plus 7 phrases par lancement (la memoire ralentit ensuite) : voir voix.sh
import signal,torch,time,os,re,sys,json,difflib,unicodedata,numpy as np,soundfile as sf,librosa
from num2words import num2words
ICI=os.path.dirname(os.path.abspath(__file__)); L=[l.rstrip('\n').split('|',1) for l in open('lines.txt') if l.strip()]; os.makedirs('vo',exist_ok=True)
P=json.load(open('prononciation.json')) if os.path.exists('prononciation.json') else {}
def spoken(s):
    s=re.sub(r'(\d)[ \u202f\xa0](?=\d{3}\b)',r'\1',s)
    for a,b in sorted(P.items(),key=lambda q:-len(q[0])): s=s.replace(a,b)
    return re.sub(r'\d+',lambda m:num2words(int(m[0]),lang='fr'),s)
def norm(s):
    s=re.sub(r'(\d)[ \u202f\xa0](?=\d{3}\b)',r'\1',s); s=re.sub(r'\d+',lambda m:num2words(int(m[0]),lang='fr') if len(m[0])<10 else m[0],s)
    return re.sub(r'[^a-z]','',unicodedata.normalize('NFD',s.lower()))
if __name__=='__main__':
    from faster_whisper import WhisperModel
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count()); todo=[i for i in range(len(L)) if not os.path.exists(f'vo/{i:03d}.wav')]
    if not todo: print('FIN',flush=True); raise SystemExit
    m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.bfloat16)
    p=m.create_voice_clone_prompt(ref_audio=ICI+'/../voix/conteur_radio.wav',ref_text=open(ICI+'/../voix/conteur_radio.txt').read().strip())
    def al(*_): raise TimeoutError
    signal.signal(signal.SIGALRM,al); w=WhisperModel('small',device='cpu',compute_type='int8')
    for i in todo[:7]:
        sp=spoken(L[i][1]); best=None; t0=time.time()
        for k in range(4):
            torch.manual_seed(int(time.time())%9999); signal.alarm(int(60+len(sp)*.9))
            try: a,sr=m.generate_voice_clone(text=sp,language='French',voice_clone_prompt=p,max_new_tokens=int(25+len(sp)*1.25))
            except TimeoutError: print('DEPASSE',i,k,flush=True); continue
            finally: signal.alarm(0)
            a,_=librosa.effects.trim(np.asarray(a[0],dtype='float32'),top_db=38,frame_length=1024,hop_length=256)
            h=' '.join(s.text for s in w.transcribe(librosa.resample(a,orig_sr=sr,target_sr=16000),language='fr',beam_size=3)[0])
            r=difflib.SequenceMatcher(None,norm(sp),norm(h),autojunk=False).ratio(); cps=len(sp)/(len(a)/sr); sc=r-(.1 if cps<9 or cps>23 else 0)
            if best is None or sc>best[0]: best=(sc,a,h)
            if sc>.95: break
        if best is None: print('ECHEC',i,flush=True); continue
        sf.write(f'vo/{i:03d}.wav',best[1],sr); print('L',i,'/',len(L)-1,round(best[0],3),round(time.time()-t0),'s',best[2] if best[0]<.95 else '',flush=True)
        json.dump({**(json.load(open('vo/notes.json')) if os.path.exists('vo/notes.json') else {}),str(i):round(best[0],3)},open('vo/notes.json','w'))
