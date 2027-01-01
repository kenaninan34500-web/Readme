# python dire06.py lignes.json : modele 0.6B, lignes [["nom","texte"],...], sort out/nom.wav, refait au-dessus de 220 Hz
import torch,json,sys,os,numpy as np,soundfile as sf,librosa,re,unicodedata,difflib
from qwen_tts import Qwen3TTSModel
D=''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'';T=json.load(open(D+'/textes.json'));torch.set_num_threads(2);torch.backends.mkldnn.enabled=True
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-0.6B-Base',device_map='cpu',dtype=torch.bfloat16)
st=m.model.speech_tokenizer.model.float()
dec=m.model.speech_tokenizer.decode
def d2(*a,**k):
    torch.backends.mkldnn.enabled=False
    try:return dec(*a,**k)
    finally:torch.backends.mkldnn.enabled=True
m.model.speech_tokenizer.decode=d2
p=m.create_voice_clone_prompt(ref_audio=D+'/homme_A.wav',ref_text=T['homme_A'])
for n,x in json.load(open(sys.argv[1])):
    best=None
    for s in range(4):
        torch.manual_seed(21+s*13);w,sr=m.generate_voice_clone(text=x,language='French',voice_clone_prompt=p,max_new_tokens=150);a=np.asarray(w[0],dtype='f4')
        q,k,_=librosa.pyin(librosa.resample(a,orig_sr=sr,target_sr=16000),fmin=60,fmax=700,sr=16000);h=float(np.median(q[k])) if k.any() else 999;L=len(a)/sr
        c=abs(h-160)/60+max(0,L-len(x)*.085-.6)*2
        if best is None or c<best[0]:best=(c,a,h,L)
        if h<220 and L<len(x)*.085+.8:break
    sf.write(f'out/{n}.wav',best[1],sr);print(n,round(best[3],1),'s',round(best[2]),'Hz',s+1,flush=True)
print('FINI')
