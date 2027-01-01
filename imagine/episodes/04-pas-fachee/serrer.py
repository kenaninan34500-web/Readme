"""python3 serrer.py /tmp/v /tmp/vf : accelere un peu chaque phrase (hauteur gardee) pour rester sous 28 s."""
import json,subprocess,os,sys
A,B=sys.argv[1:];os.makedirs(B,exist_ok=True);V=json.load(open(A+'/voix.json'));K=[1.1,1.06,1.1,1.1,1.1,1.16,1.1,1.1,1.0,1.04,1.06]
for i,(v,k) in enumerate(zip(V,K)):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{A}/l{i}.wav','-af',f'atempo={k}',f'{B}/l{i}.wav'],check=True);v['duree']/=k;v['mots']=[[w,a/k,b/k] for w,a,b in v['mots']]
json.dump(V,open(B+'/voix.json','w'),ensure_ascii=False);print([round(v['duree'],2) for v in V])
