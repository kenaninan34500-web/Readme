"""Cale tout sur la voix : python3 temps.py dossier_voix -> tl.json"""
import json,sys,os,re,numpy as np
D=sys.argv[1];ici=os.path.dirname(os.path.abspath(__file__));V=json.load(open(D+'/voix.json')) if os.path.exists(D+'/voix.json') else [dict(texte=t.replace('*',''),duree=len(t)*.05+.3,mots=[]) for t,_,_ in json.load(open(ici+'/voix.json'))['lignes']]
FORTS={'cookies','erreur','toi','tout','partout','refuser','lait','sans'}
t=.12;L=[];pause=[.04,.06,.1,.12,.14,.75,.2,.1]
for i,v in enumerate(V):L.append(dict(s=round(t,3),e=round(t+v['duree'],3)));t+=v['duree']+pause[i]
mots=[]
for i,v in enumerate(V):
    tx=[x for x in re.split(r'\s+',v['texte'].replace(' !','!')) if x];W=v['mots'];n=[len(re.sub(r'\W','',x))+1.2 for x in tx];c=np.cumsum([0]+n)/sum(n)*(v['duree']-.08);ok=len(W)==len(tx)
    for k,x in enumerate(tx):
        a,b=(W[k][1],W[k][2]) if ok else (c[k],c[k+1]);p=re.sub(r"[^\w\-']",'',x.lower()) in FORTS and not(i==5 and x.lower()=='tout')
        mots.append(dict(t=x.replace('!',' !').strip(),s=round(L[i]['s']+a,3),e=round(L[i]['s']+b,3),l=i,**({'p':1} if p else {})))
q=lambda i,m,d=0:float(next((x['s'] for x in mots if x['l']==i and m in x['t'].lower()),L[i]['s'])+d)
S=lambda i:L[i]['s']-.08
M=dict(err=S(1),un=S(2),deux=S(3),trois=S(4),parc=(L[4]['s']+.05+L[4]['e'])/2+.1,la=S(5),refus=q(5,'refuser',.12),non=S(6),lait=q(6,'lait',-.35),cta=S(7),fin=L[7]['e']+1.0)
M['coupes']=[M[k] for k in('err','un','deux','trois','parc','la','non','cta')]
json.dump(dict(L=L,M=M,mots=mots,dur=round(M['fin'],2)),open(ici+'/tl.json','w'),ensure_ascii=False)
print('duree',M['fin']);print({k:round(v,2) for k,v in M.items() if k!='coupes'})
