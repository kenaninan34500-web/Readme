"""Prises Chatterbox (reference Pierre, Piper). python prises.py DOSSIER_MODELES SORTIE [phrase:graine ...]"""
import sys,os,json,torch,wave,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));V,O=sys.argv[1:3];os.makedirs(O,exist_ok=True);P=json.load(open(H+'/texte.json'))
ref=V+'/pierre.wav'
if not os.path.exists(ref):
    from piper import PiperVoice,SynthesisConfig
    v=PiperVoice.load(V+'/p/fr/fr_FR/upmc/medium/fr_FR-upmc-medium.onnx')
    with wave.open(ref,'wb') as w:v.synthesize_wav("Attention, ne bouge plus ! Le navire penche, et tout le monde court vers la sortie ! Écoute-moi bien, il ne reste presque plus de temps ! Alors décide-toi, maintenant, avant qu'il ne soit trop tard !",w,syn_config=SynthesisConfig(speaker_id=1,length_scale=.92))
torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
m=C.from_local(V+'/m','cpu');m.prepare_conditionals(ref,exaggeration=.9)
L=[tuple(map(int,a.split(':'))) for a in sys.argv[3:]] or [(i,g) for g in (1,2) for i in range(len(P))]
for i,g in L:
    torch.manual_seed(100*g+i);x=m.generate(P[i],language_id='fr',exaggeration=.9,cfg_weight=.35,temperature=.75);sf.write(f'{O}/{i:02d}_{g}_r.wav',x.squeeze().numpy(),m.sr);print(i,g,round(x.shape[-1]/m.sr,2),flush=True)
