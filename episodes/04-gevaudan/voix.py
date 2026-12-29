"""Assemble les phrases Chatterbox (une par fichier) en voice.wav et calcule words.json.
python3 voix.py dossier 00_1 01_2 ...   (un nom de fichier par phrase de texte.json)"""
import sys,json,re,os,numpy as np,soundfile as sf,librosa
H=os.path.dirname(os.path.abspath(__file__));d=sys.argv[1];F=sys.argv[2:];P=json.load(open(H+'/texte.json'));SR=24000;assert len(F)==len(P)
FORT={(0,'x'),(0,'gévaudan'),(1,'bête'),(2,'tué'),(3,'onze'),(6,'lame'),(8,'bondit'),(9,'revient'),(11,"l'emporte"),(13,"s'enfuit"),(15,'trois'),(16,'chercher')}
FINS={9:2.32,10:1.98,12:1.12}# coupe a la main : l'outil ajoute parfois un bruit apres la phrase
PAUSES={0:[(1.2,1.42)],9:[(.8,.9),(1.55,1.65)],10:[(1.25,1.4)]}# pauses relevees a la main
AV={8:.32,16:.3,12:.14};out=[np.zeros(int(.06*SR))];n=len(out[0]);W=[]
for i,(f,p) in enumerate(zip(F,P)):
    x,s=sf.read(f'{d}/{f}.wav');assert s==SR;x=x[:int(FINS.get(i,99)*SR)];h=240;e=np.array([np.sqrt((x[k:k+h]**2).mean()) for k in range(0,len(x)-h,h)]);e=np.convolve(e,np.ones(3)/3,'same');on=e>max(.02,.14*e.max())
    # coupe apres le premier vrai silence long final (bruits parasites)
    a=np.where(on)[0];st=max(0,a[0]-3);en=min(len(e),a[-1]+11);x=x[st*h:en*h];e=e[st:en];on=on[st:en]
    # pauses internes ramenees a 0,22 s
    keep=np.ones(len(e),bool);r=0
    for k in range(len(e)):
        r=0 if on[k] else r+1
        if r>22:keep[k]=False
    x=np.concatenate([x[k*h:(k+1)*h] for k in range(len(e)) if keep[k]]);e=e[keep];on=on[keep];y=np.sqrt((x**2).mean());x=x*min(.09/y,.95/np.abs(x).max());x[-600:]*=np.linspace(1,0,600);x[:120]*=np.linspace(0,1,120)
    g=np.zeros(int(AV.get(i,.09)*SR)) if i else np.zeros(0);out+=[g,x];n+=len(g);t0=n/SR;T=len(e)*h/SR
    ws=p.replace(' :','').replace(' !','!').replace(' ?','?').split();parts=[[]]
    for w in ws:
        parts[-1].append(w)
        if re.search('[,!?]$',w) and w is not ws[-1]:parts.append([])
    # silences internes, du plus long au plus court
    si=[];k=0
    while k<len(on):
        if not on[k]:
            q=k
            while q<len(on) and not on[q]:q+=1
            if k>8 and q<len(on)-8:si.append((q-k,k,q))
            k=q
        else:k+=1
    si=sorted(sorted(si,reverse=True)[:len(parts)-1],key=lambda z:z[1])if len(si)>=len(parts)-1 else []
    if i in PAUSES:si=[(0,(u-st*.01)*100,(v-st*.01)*100) for u,v in PAUSES[i]]
    L=lambda w:len(re.sub(r"\W",'',w))+1.2
    seg=[(0.03,)]if not si else None
    if si:
        b=[.03]+[z[2]*.01 for z in si];z_=[z[1]*.01 for z in si]+[T-.11]
    else:parts=[ws];b=[.03];z_=[T-.11]
    for q,a0,z0 in zip(parts,b,z_):
        tot=sum(map(L,q));u=a0
        for w in q:
            c=re.sub(r"[^\wÀ-ÿ']",'',w).lower();m=re.match(r'(.*?)([!?])$',w);o=dict(t=m[1] if m else w,s=round(t0+u,3),ph=i)
            if (i,c) in FORT:o['p']=1
            W.append(o);u+=(z0-a0)*L(w)/tot
            if m:W.append(dict(t=m[2],s=round(t0+u-.02,3),ph=i))
    n+=len(x);print(i,round(t0,2),round(T,2),p)
sf.write(H+'/voice.wav',np.concatenate(out),SR);json.dump(W,open(H+'/words.json','w'),ensure_ascii=False);print('total',n/SR)
