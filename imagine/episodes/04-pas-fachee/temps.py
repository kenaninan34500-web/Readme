"""Cale tout sur la voix : python3 temps.py dossier_voix -> tl.json"""
import json,sys,os,re,numpy as np,subprocess
D=sys.argv[1];ici=os.path.dirname(os.path.abspath(__file__));V=json.load(open(D+'/voix.json')) if os.path.exists(D+'/voix.json') else [dict(texte=t.replace('*',''),duree=len(t)*.055+.3,mots=[]) for t,_,_ in json.load(open(ici+'/voix.json'))['lignes']]
FORTS={'fâchée','énorme','erreur','s\'envolent','s\'arrache','canapé','pardon','quoi','pas','fâche'}
t=.28;L=[];pause=[.04,.04,.1,.12,.12,.12,.42,.2,.3,.12,.1]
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
M=dict(placards=S(1),frigo=S(2)+.05,tornade=S(3),toit=S(4),arrache=q(4,'arrache',-.12),papa=S(5),crie=S(6),pardon=q(6,'pardon',-.05),calme=S(7)-.12,quoi=L[7]['s'],euh=S(8),noir=L[8]['e']-.12,pasf=S(9),cta=S(10),abo=L[10]['s'],fin=L[10]['e']+.25)
M['coupes']=[M[k] for k in('placards','frigo','tornade','toit','papa','crie','euh','pasf','cta')]
dur=round(M['fin'],2)
def env(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32);k=800;return [float(np.sqrt((x[i:i+k]**2).mean())) for i in range(0,len(x)-k,k)]
E=[0]*int(dur*30+5)
for i in(6,7,8,9):
    f=f'{D}/l{i}.wav'
    if os.path.exists(f):
        e=env(f);m=max(e)
        for k,v in enumerate(e):
            j=int(L[i]['s']*30)+k
            if j<len(E):E[j]=round(v/m,2)
json.dump(dict(L=L,M=M,mots=mots,dur=dur,env=E),open(ici+'/tl.json','w'),ensure_ascii=False)
print('duree',dur);print({k:round(v,2) for k,v in M.items() if k!='coupes'})
