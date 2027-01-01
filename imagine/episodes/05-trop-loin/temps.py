"""Cale tout sur la voix : python3 temps.py dossier_voix -> tl.json"""
import json,sys,os,re,numpy as np,subprocess
D=sys.argv[1];ici=os.path.dirname(os.path.abspath(__file__));V=json.load(open(D+'/voix.json')) if os.path.exists(D+'/voix.json') else [dict(texte=t.replace('*',''),duree=len(t)*.055+.3,mots=[]) for t,_,_ in json.load(open(ici+'/voix.json'))['lignes']]
FORTS={'trop','loin','erreur','seul','canards','quarante','passent','retraite','lâche'}
t=.2;L=[];pause=[.04,.06,.1,.14,.32,.38,.24,.1]
for i,v in enumerate(V):L.append(dict(s=round(t,3),e=round(t+v['duree'],3)));t+=v['duree']+pause[i]
mots=[]
for i,v in enumerate(V):
    tx=[x for x in re.split(r'\s+',v['texte'].replace(' :',',').replace(' !','!').replace(' ?','?')) if x]
    W=v['mots'];n=[len(re.sub(r'\W','',x))+1.2 for x in tx];c=np.cumsum([0]+n)/sum(n)*(v['duree']-.08);ok=len(W)==len(tx)
    for k,x in enumerate(tx):
        a,b=(W[k][1],W[k][2]) if ok else (c[k],c[k+1])
        mots.append(dict(t=x.replace('!',' !').replace('?',' ?').strip(),s=round(L[i]['s']+a,3),e=round(L[i]['s']+b,3),l=i,**({'p':1} if re.sub(r"[^\w\-'éèêàçîôûâ]",'',x.lower().replace('’',"'")) in FORTS else {})))
q=lambda i,m,d=0:float(next((x['s'] for x in mots if x['l']==i and m in x['t'].lower()),L[i]['s'])+d)
S=lambda i:L[i]['s']-.1
M=dict(zoom=q(0,'porte',.1),err=S(1),un=S(2),canards=S(3),quarante=S(4),pousse=q(4,'quarante',-.1),la=S(5),fete=q(5,'retraite',-.15),non=S(6),jarrive=q(6,'porte',0),cta=S(7),lache=q(7,'lâche',-.1),fin=L[7]["e"]+.4)
M['coupes']=[M[k] for k in('err','un','canards','quarante','la','non','jarrive','cta')]
dur=round(M['fin'],2)
def env(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32);k=800;return [float(np.sqrt((x[i:i+k]**2).mean())) for i in range(0,len(x)-k,k)]
E=[0]*int(dur*30+5)
for i in(6,7):
    f=f'{D}/l{i}.wav'
    if os.path.exists(f):
        e=env(f);m=max(e)
        for k,v in enumerate(e):
            j=int(L[i]['s']*30)+k
            if j<len(E):E[j]=round(v/m,2)
json.dump(dict(L=L,M=M,mots=mots,dur=dur,env=E),open(ici+'/tl.json','w'),ensure_ascii=False)
print('duree',dur);print({k:round(v,2) for k,v in M.items() if k!='coupes'})
