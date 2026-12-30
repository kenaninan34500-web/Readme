import librosa,sys,json,glob,re
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8');X=json.load(open('lignes.json'))
for f in sys.argv[1:]:
    s,_=m.transcribe(librosa.load(f,sr=16000)[0],language='fr',beam_size=3);i=int(re.search(r'(\d+)[_.]',f.split('/')[-1]).group(1));print(f,'|',' '.join(a.text.strip() for a in s),'||',X[i],flush=True)
