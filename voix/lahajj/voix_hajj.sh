#!/bin/bash
set -e; D=~/voixhajj; mkdir -p $D "$2"; IN=$(realpath "$1"); OUT=$(realpath "$2"); cd $D
if [ ! -f pret ]; then
 (python3.11 -m venv v || python3 -m venv v); P="v/bin/pip install -q"
 $P torch torchaudio --index-url https://download.pytorch.org/whl/cpu; $P --no-deps chatterbox-tts
 $P "numpy<2.4" librosa s3tokenizer transformers==5.2.0 safetensors==0.5.3 diffusers conformer omegaconf resemble-perth pykakasi spacy-pkuseg pyloudnorm soundfile setuptools faster-whisper
 v/bin/pip uninstall -qy kernels || true
 F=$(find v -name mtl_tts.py); sed -i 's/t3_mtl23ls_v2.safetensors/t3_mtl23ls_v3.safetensors/g;s/s3gen.pt/s3gen_v3.pt/g;s/\("s3gen_v3.pt", map_location=map_location, weights_only=True)\)$/\1, strict=False/' $F
 curl -sSfL -o hajj.mp3 https://platform.r2.fish.audio/media_gen_ref/2026-12-30/b47a23cb94434806a093da85db7d164d/3a7de7597961442d9eb728896ed2e556/reference_hajj.mp3; curl -sSfL -o hajja.mp3 https://platform.r2.fish.audio/media_gen_ref/2026-12-30/b47a23cb94434806a093da85db7d164d/19154fe928804c85a348e04bda0df2d4/reference_hajja.mp3; touch pret
fi
cat > g.py <<'P'
import torch,sys,json,re,difflib,unicodedata,numpy as np,soundfile as sf,librosa
_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
from faster_whisper import WhisperModel
nb={'un':'1','deux':'2','trois':'3','quatre':'4','cinq':'5','dix':'10','vingt':'20','trente':'30','cent':'100'}
def n(t):t=unicodedata.normalize('NFD',t.lower());t=''.join(c for c in t if unicodedata.category(c)!='Mn');return [nb.get(w,w) for w in re.findall(r"[a-z0-9]+",t) if w not in('n','ne')]
m=C.from_pretrained(device=torch.device('cpu'));W=WhisperModel('small',device='cpu',compute_type='int8');R=[]
for i,l in enumerate(json.load(open(sys.argv[1]))):
    b=None;E=n(l['texte'])
    for s in range(4):
        torch.manual_seed(11+s*7);w=m.generate(l['texte'],language_id='fr',audio_prompt_path=l['qui']+'.mp3',exaggeration=l.get('jeu',.5),cfg_weight=.5,temperature=.7).squeeze().numpy()
        seg,_=W.transcribe(librosa.resample(w,orig_sr=m.sr,target_sr=16000),language='fr',word_timestamps=True)
        T=[(x,q.end) for g in seg for q in g.words for x in n(q.word)]
        S=difflib.SequenceMatcher(None,''.join(E),''.join(x for x,_ in T),autojunk=False);B=[k for k in S.get_matching_blocks() if k.size>1]
        fin=B[-1].b+B[-1].size if B else 0;c=0;t=len(w)/m.sr;garde=[]
        for x,e in T:
            if c>=fin:break
            c+=len(x);t=e;garde.append(x)
        note=difflib.SequenceMatcher(None,''.join(E),''.join(garde),autojunk=False).ratio()
        z=w[:min(len(w),int((t+.22)*m.sr))].copy();k=int(.04*m.sr);z[-k:]*=np.linspace(1,0,k)
        if b is None or note>b[0]:b=(note,z,' '.join(garde),s)
        if note>=.9:break
    sf.write(f"{sys.argv[2]}/{i:02d}_{l['qui']}.wav",b[1],m.sr);R.append(dict(i=i,qui=l['qui'],texte=l['texte'],entendu=b[2],note=round(b[0],2),essais=s+1,ok=b[0]>=.75));print(R[-1],flush=True)
json.dump(R,open(sys.argv[2]+'/controle.json','w'),ensure_ascii=False,indent=1);print('FIN',sum(r['ok'] for r in R),'/',len(R))
P
v/bin/python g.py "$IN" "$OUT" 2>&1 | grep -a "^{\|^FIN\|Error"
