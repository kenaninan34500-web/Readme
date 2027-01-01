"""python3 temps.py dossier_voix_finale : tl.json (phrases L, mots, duree). Sans voix : durees inventees."""
import json,sys,os,re,wave
D=sys.argv[1] if len(sys.argv)>1 else '';ici=os.path.dirname(os.path.abspath(__file__));X=json.load(open(ici+'/lignes.json'));P=json.load(open(ici+'/pauses.json'))
FORTS=set('revivre effacer toujours marques quatre cents seule karaoké hurle banquier pétanque papi minuit oublies honte vitre pouf oublié inconnue consolé femme disparaît photos canapé mémoire craie an pire belle commentaire abonne oublier'.split())
t=.12;L=[];mots=[]
al=json.load(open(D+'/mots.json')) if D and os.path.exists(D+'/mots.json') else {}
for i,x in enumerate(X):
    f=f'{D}/l{i}.wav';d=len(x)*.058+.3
    if D and os.path.exists(f):w=wave.open(f);d=w.getnframes()/w.getframerate()
    L.append(dict(s=round(t,3),e=round(t+d,3)));tx=[y for y in re.sub(r' ([!?:]+)',r'\1',x).split()]
    n=[len(re.sub(r'\W','',y))+1.2+(2.5 if '...' in y and k<len(tx)-1 else 0) for k,y in enumerate(tx)];c=[0]
    for v in n:c.append(c[-1]+v)
    W=al.get(str(i));ok=W and len(W)==len(tx)
    for k,y in enumerate(tx):
        a,b=W[k] if ok else (c[k]/c[-1]*d,c[k+1]/c[-1]*d)
        mots.append(dict(t=re.sub(r'([!?]+)',r' \1',y).replace('...','…'),s=round(t+a,3),e=round(t+b,3),l=i,**({'p':1} if y.strip(',.!?')in('A','B') or re.sub(r'[^\wéèêàçîôû]','',y.lower().split("'")[-1]) in FORTS else {})))
    t+=d+P[i]
json.dump(dict(L=L,mots=mots,dur=round(t,2)),open(ici+'/tl.json','w'),ensure_ascii=False);print('duree',round(t,2))
