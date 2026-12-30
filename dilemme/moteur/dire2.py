import torch,json,sys,os,numpy as np,soundfile as sf,librosa,time
from qwen_tts import Qwen3TTSModel
D='/home/claude/readme/voix';T=json.load(open(D+'/textes.json'));seed=int(sys.argv[1]);idx=[int(x) for x in sys.argv[2:]]
torch.set_num_threads(2);m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.bfloat16)
p=m.create_voice_clone_prompt(ref_audio=D+'/homme_B.wav',ref_text=T['homme_B']);X=json.load(open('lignes.json'))
for i in idx:
    t=time.time();torch.manual_seed(seed);w,sr=m.generate_voice_clone(text=X[i],language='French',voice_clone_prompt=p,max_new_tokens=int(12*(len(X[i])*.085+2.5)));a=np.asarray(w[0],dtype='f4');sf.write(f'v/{i}_{seed}.wav',a,sr)
    q,k,_=librosa.pyin(librosa.resample(a,orig_sr=sr,target_sr=16000),fmin=60,fmax=600,sr=16000);print(i,seed,round(len(a)/sr,1),'s',round(float(np.median(q[k]))) if k.any() else '?','Hz',round(time.time()-t),'s calcul',flush=True)
