# Montage : place chaque phrase, chaque scene et chaque carton de chapitre. A lancer depuis le dossier d'un episode.
import sys,os; sys.path.insert(0,os.getcwd())
import soundfile as sf
import scenes
from scenes import *
FPS=30; LN=[l.rstrip('\n').split('|',1) for l in open('lines.txt') if l.strip()]; VT=getattr(scenes,'VITESSE',1.)
def build():
    n=len(LN); dur=[]
    for i in range(n):
        f=f'vo/{i:03d}.wav'; dur.append(sf.info(f).duration if os.path.exists(f) else len(LN[i][1])/15.5)
    t=.5; st=[]; cards=[]
    for i in range(n):
        if i and LN[i][0]!=LN[i-1][0]:
            t+=.35
            if int(LN[i][0])==2: cards.append((t,3.,1)); t+=3.
            cards.append((t,2.,int(LN[i][0]))); t+=2.3
        st.append(t); t+=dur[i]+.38
    end=t+3.2; ev=[]; sts=[s for s,_ in SC]
    assert sts[0]==0 and sts==sorted(set(sts)) and sts[-1]<n,'SC : numeros de phrases incorrects'
    for k,(a,fn) in enumerate(SC):
        b=sts[k+1] if k+1<len(SC) else n; s=0 if a==0 else st[a]-.2; e=st[b]-.2 if b<n else end
        for q in cards:
            if s<q[0]<e: e=q[0]
            if abs(q[0]+q[1]+.3-st[a])<.01: s=q[0]+q[1]
        ev.append((s,e,fn,[st[i]-s for i in range(a,b)]))
    for q in cards: ev.append((q[0],q[0]+q[1],card,q[2]))
    ev.sort(key=lambda z:z[0]); return st,dur,ev,end
def kf(fn,dur=None): return 1. if fn is card else VT
def frame(c,T,TL):
    st,dur,ev,end=TL
    for s,e,fn,L in ev:
        if s<=T<e: break
    c.save(); c.rectangle(0,0,W,H); c.clip(); k=kf(fn); fn(c,(T-s)*k,(e-s)*k,L if fn is card else [q*k for q in L]); c.restore()
    if hasattr(scenes,'surcouche') and fn is not card: scenes.surcouche(c,T,s,e,fn,st)
    f=1-min(cl((T-s)/.2),cl((e-T)/.2) if e<end-.01 else cl((e-T)/.8)); f>0 and box(c,0,0,W,H,(.03,.08,.07),f*(.55 if e<end-.5 or T<e-.8 else 1))
