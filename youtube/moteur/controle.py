# Controle qualite final. Code retour 0 = BON, 1 = REFUSE
import subprocess,json,re,os,sys,difflib,numpy as np
from tl import *; from voix import norm,spoken
E=[]; run=lambda *a:subprocess.run(a,capture_output=True,text=True)
j=json.loads(run('ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_type,width,height','-of','json','video.mp4').stdout); d=float(j['format']['duration']); mo=int(j['format']['size'])/1e6
if not 420<=d<=780: E.append(f'duree {d:.0f} s (attendu 420 a 780)')
if mo>95: E.append(f'{mo:.0f} Mo (maximum 95)')
if len(j['streams'])<2: E.append('image ou son absent')
if abs(d-build()[3])>1.5: E.append('image et son de longueurs differentes')
r=run('ffmpeg','-hide_banner','-i','video.mp4','-af','loudnorm=I=-14:TP=-1.5:print_format=json','-vf','fps=2,blackdetect=d=1.5:pix_th=.05','-f','null','-').stderr
v=float(re.findall(r'"input_i" : "(-?[\d.]+)"',r)[-1]); 
if not -16<=v<=-12.5: E.append(f'volume {v} LUFS')
if 'black_start' in r: E.append('ecran noir prolonge')
nt=json.load(open('vo/notes.json')) if os.path.exists('vo/notes.json') else {}
bas=[k for k,x in nt.items() if x<.93]; 
if len([f for f in os.listdir('vo') if f.endswith('.wav')])!=len(LN): E.append('phrases de voix manquantes')
if bas: E.append(f'phrases mal dites : {bas}')
from faster_whisper import WhisperModel
import librosa
run('ffmpeg','-y','-v','error','-i','video.mp4','-vn','-ac','1','-ar','16000','ctl.wav'); h=' '.join(s.text for s in WhisperModel('small',device='cpu',compute_type='int8').transcribe(librosa.load('ctl.wav',sr=16000)[0],language='fr',beam_size=2)[0])
# mot par mot, a une lettre pres sur les noms : comparaison rapide
mots=lambda x:[m for m in (norm(q) for q in re.split(r"[\s'’.,:;?!«»-]+",spoken(x))) if m]
A=mots(' '.join(l[1] for l in LN)); B_=mots(h); c=sum(b.size for b in difflib.SequenceMatcher(None,A,B_,autojunk=False).get_matching_blocks())/len(A)
if c<.88: E.append(f'voix mal comprise dans le mix ({c:.0%})')
os.remove('ctl.wav'); print(f'duree {d:.0f} s, {mo:.0f} Mo, {v} LUFS, voix comprise {c:.1%}'); print('CONTROLE : '+('REFUSE - '+' ; '.join(E) if E else 'BON (reste a regarder les images)')); sys.exit(bool(E))
