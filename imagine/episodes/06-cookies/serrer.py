"""python3 serrer.py voix voix_finale : accelere les phrases trop longues (hauteur gardee)."""
import json,subprocess,os,sys
A,B=sys.argv[1:];os.makedirs(B,exist_ok=True);V=json.load(open(A+'/voix.json'));C=[1.75,1.75,2.2,2.5,2.5,2.6,2.05,2.6]
for i,(v,c) in enumerate(zip(V,C)):
    k=max(1,min(1.22,v['duree']/c));subprocess.run(['ffmpeg','-v','error','-y','-i',f'{A}/l{i}.wav','-af',f'atempo={k}',f'{B}/l{i}.wav'],check=True);v['duree']/=k;v['mots']=[[w,a/k,b/k] for w,a,b in v['mots']]
json.dump(V,open(B+'/voix.json','w'),ensure_ascii=False);print([round(v['duree'],2) for v in V])
