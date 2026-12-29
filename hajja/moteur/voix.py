"""Cale les voix sur le montage et en tire le mouvement des levres.
Depuis le dossier de l'episode : python3 ../../voix.py N=hugo.mp3 H=hajja.mp3 [J=hajj.mp3]
Lettre = personnage dans tl.json. voix.json : voix derivees d'une autre (demi-tons) et volumes."""
import json,subprocess,sys,os,numpy as np,soundfile as sf,librosa
S=44100;os.makedirs('out',exist_ok=True)
cfg=json.load(open('voix.json')) if os.path.exists('voix.json') else {}
der=cfg.get('derivees',{});gains={float(k):v for k,v in cfg.get('volumes',{}).items()}
A={}
for arg in sys.argv[1:]:
    k,p=arg.split('=',1);subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ac','1','-ar',str(S),f'out/{k}.wav'],check=True);A[k]=sf.read(f'out/{k}.wav')[0]
d=json.load(open('tl.json'));T=d['T'];cl=d['clips'];o=np.zeros(int(T*S)+S);src=lambda s:der[s][0] if s in der else s
for s,a,b,p in cl:
    w=A[src(s)];nx=min([c[1] for c in cl if src(c[0])==src(s) and c[1]>=b-.01] or [b+.4]);e=min(b+.18,nx-.005,len(w)/S);st=max(0,a-.02)
    x=w[int(st*S):int(e*S)].copy();x*=min(4,.13/max(1e-6,np.sqrt((x**2).mean())))*next((g for t,g in gains.items() if abs(t-a)<.01),1)
    if s in der:
        x=librosa.effects.pitch_shift(x,sr=S,n_steps=der[s][1])
        if der[s][1]<0: # grosse voix de monstre
            l=np.zeros_like(x);n=int(.011*S);l[n:]=x[:-n];x=np.tanh((x+.35*l)*1.5)/1.35
    g=int(.01*S);x[:g]*=np.linspace(0,1,g);x[-g*2:]*=np.linspace(1,0,g*2);n=int((p-(a-st))*S);o[max(0,n):max(0,n)+len(x)]+=x[max(0,-n):]
v=o[:int(T*S)];sf.write('out/voice.wav',v,S);h=S//30
e=[min(1,float(np.sqrt((v[i*h:(i+1)*h]**2).mean()))/.2) for i in range(int(T*30))];env={k:[0]*len(e) for k in {'N','H','K','R','J'}|{c[0] for c in cl}}
for s,a,b,p in cl:
    for f in range(int(p*30),min(len(e),int((p+b-a+.15)*30))):env[s][f]=round(e[f],2)
json.dump(env,open('env.json','w'));print('voix calees',T,'s')
