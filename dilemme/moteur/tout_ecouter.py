import librosa,sys
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
s,_=m.transcribe(librosa.load(sys.argv[1],sr=16000)[0],language='fr',beam_size=5)
for g in s:print(round(g.start,1),round(g.end,1),g.text)
