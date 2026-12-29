"""Mixage. Exemple dans episodes/00-modele/son.py. Les transitions recoivent leur bruitage automatiquement."""
import json,os,subprocess,sys,wave,numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bruitages as b
SR=b.SR
def whoosh(d=.35):return b.nrm(b.flt(b.nz(d),300,3500)*np.sin(np.pi*b.tt(d)/d)**2)
def boom(d=2.5,f=44):t=b.tt(d);return b.nrm(np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*9))/9*2))*np.exp(-t*2)+.5*b.flt(b.nz(d),40,400)*np.exp(-t*3))
def dechire(d=.32):return b.fades(b.nrm(b.flt(b.nz(d),1500,8000)*(b.rng.random(int(d*SR))>.55)),.01,.12)
def brule(d=.5):return b.fades(b.nrm(b.flt(b.nz(d),250,2500)),.05,.25)
def grosse_caisse():t=b.tt(.32);return b.nrm(np.sin(2*np.pi*(46*t+95*(1-np.exp(-t*38))/38))*np.exp(-t*9)+.25*b.nz(.32)*np.exp(-t*260))
def caisse_claire():t=b.tt(.22);return b.nrm(.55*np.sin(2*np.pi*190*t)*np.exp(-t*24)+b.nrm(b.flt(b.nz(.22),900,7500))*np.exp(-t*20))
def charley(d=.05):return b.nrm(b.flt(b.nz(d),6500,14000))*np.exp(-b.tt(d)*75)
def impact():return b.nrm(np.concatenate([grosse_caisse(),np.zeros(int(.35*SR))])+.55*np.pad(caisse_claire(),(0,int(.67*SR)))[:int(.32*SR)+int(.35*SR)]+.6*b.nrm(np.sin(2*np.pi*38*b.tt(.67+1e-6))[:int(.32*SR)+int(.35*SR)]*np.exp(-np.arange(int(.32*SR)+int(.35*SR))/SR*5)))
def declic():t=b.tt(.07);return b.nrm(np.sin(2*np.pi*(900-5000*t)*t)*np.exp(-t*70)+.5*b.nrm(b.flt(b.nz(.07),1500,9000))*np.exp(-t*140))
def bulle(f=620):t=b.tt(.06);return np.sin(2*np.pi*(f+3500*t)*t)*np.exp(-t*55)
def pop():t=b.tt(.12);return np.sin(2*np.pi*(320+2600*t)*t)*np.exp(-t*28)
TR=dict(zoom=(whoosh,.3),fouet=(whoosh,.34),fouetv=(whoosh,.34),rideau=(dechire,.22),iris=(pop,.2),cendre=(brule,.25),flash=(lambda:boom(1.2,50),.5),secousse=(lambda:boom(.8,55),.4))
class Mix:
    def __init__(s,dossier):
        s.dir=os.path.abspath(dossier);r=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rendu.js')
        s.info=json.loads(subprocess.run(['node',r,s.dir,'infos'],capture_output=True,text=True,check=True).stdout);s.N=int(s.info['DUR']*SR);s.fx=np.zeros((s.N,2));s.amb=np.zeros((s.N,2));s.words=json.load(open(s.dir+'/words.json'));s.prot=[];s.t=[];s.compte=False
        for w in s.words:
            if w.get('p'):s.put(impact(),w['s']-.02,.55)
        for c in s.info['coupes'][1:]:
            if c['tr'] in TR:f,v=TR[c['tr']];x=f();s.put(x,c['t']-(len(x)/SR/2 if f is whoosh else 0),v,b.rng.uniform(-.3,.3))
        for t in s.info.get('sauts',[]):s.put(whoosh(.16),t-.08,.26,b.rng.uniform(-.6,.6));s.put(declic(),t,.2)
        s.compte=True
    def scene(s,nom):
        c=s.info['coupes'];i=[k['nom'] for k in c].index(nom);return c[i]['t'],(c[i+1]['t'] if i+1<len(c) else s.info['DUR'])
    def _add(s,B,x,t,v,p):
        i=max(0,int(t*SR));x=x[:max(0,s.N-i)];B[i:i+len(x),0]+=x*v*(1-max(0,p));B[i:i+len(x),1]+=x*v*(1+min(0,p))
    def put(s,x,t,v=.4,p=0):
        if s.compte:s.t.append(t)
        s._add(s.fx,x,t,v,p)
    def ambiance(s,x,a,z,v=.12):
        """boucle un son d'ambiance de a a z (s), avec fondus"""
        n=int((z-a)*SR);k=int(.25*SR);x=x[k//4:-k//4] if len(x)>3*k else x;o=np.zeros(n+len(x));i=0;f=np.ones(len(x));f[:k]=np.linspace(0,1,k);f[-k:]=np.linspace(1,0,k)
        while i<n:o[i:i+len(x)]+=x*f;i+=len(x)-k
        s._add(s.amb,b.fades(o[:n],.2,.3),a,v,0)
    def rythme(s,a,z,bpm=140,v=.3,notes=(55,55,65.4,49)):
        """batterie + basse originale de a a z ; couper 0,3 a 0,6 s avant le moment fort pour creer un vide"""
        p=60/bpm/2;k=0;t=a;c0=s.compte;s.compte=False
        while t<z-.05:
            i=k%8
            if i in(0,3,6):s.put(grosse_caisse(),t,v)
            if i==4:s.put(caisse_claire(),t,v*.75)
            s.put(charley(),t,v*(.32 if k%2 else .2),.35)
            if i in(0,3,6):
                d=p*1.8;q=b.tt(d);f=notes[(k//8)%len(notes)];s.put(b.fades(b.nrm(np.tanh(2.2*np.sin(2*np.pi*f*q)+.5*np.sin(4*np.pi*f*q))),.005,.05),t,v*.5)
            k+=1;t=a+k*p
        s.compte=c0
    def proteger(s,*mots):
        """baisse tous les bruitages sur ces mots (lieu, chiffres, chute)"""
        for m in mots:
            q=[i for i,w in enumerate(s.words) if m.lower() in w['t'].lower()];assert q,'mot absent : '+m
            for i in q:s.prot.append((s.words[i]['s'],s.words[i+1]['s'] if i+1<len(s.words) else s.words[i]['s']+.8))
    def sous_titres(s,v=.07):
        """petit son a chaque nouveau sous-titre, hauteur variee"""
        c0=s.compte;s.compte=False
        for i,t in enumerate(s.info.get('titres',[])):s.put(bulle(520+90*(i*3%5)),t-.02,v,(i%3-1)*.3)
        s.compte=c0
    def bilan(s):
        """densite des bruitages choisis a la main (hors transitions, mots forts et batterie)"""
        t=sorted(set(round(x,1) for x in s.t));D=s.info['DUR'];g=[(a,z) for a,z in zip([0]+t,t+[D]) if z-a>1.2]
        print(f'bruitages : {len(t)} moments, {len(t)/D:.1f} par seconde ; trous de plus de 1,2 s :',g or 'aucun')
    def finir(s,voix,sortie,present=1.0):
        """present : 1 = normal, 1.3 = bruitages en avant, 1.6 = tres en avant, 2.0 = maximum utile (niveau choisi par le proprietaire)"""
        s.bilan()
        ir=b.rng.standard_normal((int(.8*SR),2))*np.exp(-np.arange(int(.8*SR))/SR*7)[:,None];ir/=np.sqrt((ir**2).sum(0));B=s.fx+s.amb;B=B+.15*np.stack([fftconvolve(B[:,c],ir[:,c])[:s.N] for c in(0,1)],1)
        v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',voix,'-af','highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)[:s.N]
        V=np.zeros(s.N);V[:len(v)]=v/np.abs(v).max()*.92;e=np.convolve(np.abs(V),np.ones(4000)/4000,'same');g=present*(1-(.5 if present<=1 else .3 if present<1.5 else .2 if present<1.9 else .1)*np.clip(e/.06,0,1));p=np.ones(s.N)
        for a,z in s.prot:p[max(0,int((a-.06)*SR)):int(z*SR)]=.3
        g*=np.convolve(p,np.ones(2600)/2600,'same');B=np.tanh(B*g[:,None]*.8)*.62
        w=int(.3*SR)# garde-fou : bruitages au moins 4 dB (ou 2,4 dB si present>1) sous la voix quand elle parle
        c=np.ones(s.N)
        for i in range(0,s.N-w,w):
            a,z=np.sqrt((V[i:i+w]**2).mean()),np.sqrt((B[i:i+w]**2).mean())
            m=.63 if present<=1 else .76 if present<1.5 else .88 if present<1.9 else 1.0 if present<3 else 1.3
            if a>.03 and z>a*m:c[i:i+w]=a*m/z
        B*=np.convolve(np.pad(c,1500,mode='edge'),np.ones(3001)/3001,'valid')[:s.N,None]
        o=np.tanh((B+V[:,None])*1.05);o/=np.abs(o).max()/.95;o[-900:]*=np.linspace(1,0,900)[:,None]
        h=wave.open(sortie,'wb');h.setnchannels(2);h.setsampwidth(2);h.setframerate(SR);h.writeframes((o*32767).astype('<i2').tobytes())
