"""Relecture du son : python3 controle_son.py video.mp4 voice.mp3 words.json dossier_modele
Compare le texte entendu au texte prevu, mesure le volume et les endroits ou les bruitages couvrent la voix."""
import sys,json,re,subprocess,difflib,unicodedata,numpy as np,sherpa_onnx
vid,voc,wj,d=sys.argv[1:5];SR=16000
load=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
w=json.load(open(wj));m=load(vid);v=load(voc);n=d+'/sherpa-onnx-whisper-small/small-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(n+'encoder.int8.onnx',n+'decoder.int8.onnx',n+'tokens.txt',language='fr')
norm=lambda s:[x for x in re.findall(r"[a-z0-9]+",unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())]
def heard(x):
    out=[];a=0;ends=[q['s'] for q in w]+[len(x)/SR]
    while a<len(x)/SR-.3:
        c=[e for e in ends if a+4<e<=a+12];b=max(c) if c else len(x)/SR
        s=r.create_stream();s.accept_waveform(SR,x[int(a*SR):int(b*SR)]);r.decode_stream(s);out.append(s.result.text);a=b
    return ' '.join(out)
exp=norm(' '.join(q['t'] for q in w))
for nom,x in(('voix seule',v),('video finale',m)):
    t=heard(x);h=norm(t);print(f"{nom} : {difflib.SequenceMatcher(None,exp,h).ratio():.0%} de concordance\n  entendu : {t}")
L=min(len(m),len(v));k=int(.4*SR);db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6)
rows=[(i/SR,db(v[i:i+k]),db(m[i:i+k])) for i in range(0,L-k,k)];act=[q for q in rows if q[1]>-35]
med=np.median([b-a for _,a,b in act]);print('passages ou les bruitages montent fort (s) :',[(round(t,1),round(b-a-med,1)) for t,a,b in act if b-a-med>4])
print(subprocess.run(['ffmpeg','-hide_banner','-i',vid,'-af','loudnorm=print_format=summary','-f','null','-'],capture_output=True,text=True).stderr[-620:])
