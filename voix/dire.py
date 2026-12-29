# python dire.py homme_A lignes.json sortie_   -> sortie_0.wav, sortie_1.wav... (une ligne = un fichier)
import torch,json,sys,os,numpy as np,soundfile as sf,librosa
from qwen_tts import Qwen3TTSModel
D=os.path.dirname(os.path.abspath(__file__));T=json.load(open(D+'/textes.json'));v,l,s=sys.argv[1:4]
torch.set_num_threads(os.cpu_count());m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.bfloat16)
p=m.create_voice_clone_prompt(ref_audio=f'{D}/{v}.wav',ref_text=T[v])
for i,x in enumerate(json.load(open(l))):
    torch.manual_seed(21);w,sr=m.generate_voice_clone(text=x,language='French',voice_clone_prompt=p,max_new_tokens=300);a=np.asarray(w[0],dtype='f4');sf.write(f'{s}{i}.wav',a,sr)
    q,k,_=librosa.pyin(librosa.resample(a,orig_sr=sr,target_sr=16000),fmin=60,fmax=700,sr=16000);print(i,round(len(a)/sr,1),'s, hauteur',round(float(np.median(q[k]))) if k.any() else '?','Hz',flush=True)
