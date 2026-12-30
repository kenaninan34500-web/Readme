"""Cale tout sur la voix : python3 temps.py dossier_voix -> tl.json (phrases L, moments M, mots, enveloppes)."""
import json,sys,os,re,numpy as np,subprocess
D=sys.argv[1];ici=os.path.dirname(os.path.abspath(__file__));V=json.load(open(D+'/voix.json')) if os.path.exists(D+'/voix.json') else [dict(texte=t.replace('*',''),duree=len(t)*.058+.3,mots=[]) for t,_,_ in json.load(open(ici+'/voix.json'))['lignes']]
FORTS={'énorme','erreur','casque','pleure','télé','fusée','quoi','content'}
FLOUD=1.1
t=.4;L=[]
pause={0:.05,1:.1,2:.22,3:.12,4:.17,5:.18,6:.18,7:.1+FLOUD+.55,8:.12+1.2,9:.1}
for i,v in enumerate(V):L.append(dict(s=round(t,3),e=round(t+v['duree'],3)));t+=v['duree']+pause[i]
mots=[]
for i,v in enumerate(V):
    tx=[x for x in re.split(r'\s+',v['texte'].replace('« ','«').replace(' »','»').replace(' !','!').replace(' ?','?').replace('?!','?!')) if x]
    # alignement : bornes par lettres, recalees sur les mots entendus si le compte est le meme
    W=v['mots'];n=[len(re.sub(r'\W','',x))+1.2 for x in tx];c=np.cumsum([0]+n)/sum(n)*(v['duree']-.08)
    ok=len(W)==len(tx)
    for k,x in enumerate(tx):
        a,b=(W[k][1],W[k][2]) if ok else (c[k],c[k+1])
        mots.append(dict(t=x.replace('!',' !').replace('?',' ?').replace('« ','«').replace('? !','?!').strip(),s=round(L[i]['s']+a,3),e=round(L[i]['s']+b,3),l=i,**({'p':1} if re.sub(r'[^\wéèêàçîôû]','',x.lower()) in FORTS else {})))
q=lambda i,m,d=0:float(next((x['s'] for x in mots if x['l']==i and m in x['t'].lower()),L[i]['s'])+d)
S=lambda i:L[i]['s']-.1
M=dict(gros=q(0,'sans',-.05),oui=S(1)+.15,err=S(2)+.05,un=S(3),deux=S(4),trois=S(5),la=S(6),fusee=q(6,'fusée',-.08),radio=S(7),oui2=S(8),feu=L[8]['e']+.15,cri=S(9),fin=L[9]['e']+.15,cheer=11.3)
M['casque']=q(4,'casque',.05);M['flou']=L[7]['e']+.1;M['flouD']=FLOUD
M['coupes']=[M[k] for k in('err','un','deux','trois','fusee','radio','feu','cri')]
dur=round(M['fin']+.75,2)
def env(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32);k=800;return [float(np.sqrt((x[i:i+k]**2).mean())) for i in range(0,len(x)-k,k)]
E=[0]*int(dur*30+5);A=[0]*len(E)
def met(T,f,t0):
    if not os.path.exists(f):return
    e=env(f);m=max(e)
    for i,v in enumerate(e):
        j=int(t0*30)+i
        if j<len(T):T[j]=max(T[j],round(v/m,2))
for i in(8,9):met(E,f'{D}/l{i}.wav',L[i]['s'])
met(A,D+'/flou0.wav',0);met(A,D+'/flou2.wav',M['fin'])
json.dump(dict(L=L,M=M,mots=mots,dur=dur,env=E,envA=A),open(ici+'/tl.json','w'),ensure_ascii=False)
print('duree',dur);print({k:round(v,2) for k,v in M.items() if k!='coupes'})
