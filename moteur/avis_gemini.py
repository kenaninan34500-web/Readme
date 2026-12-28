"""Avis exterieur de Gemini : python3 moteur/avis_gemini.py video.mp4
La cle n'est jamais ici : elle est ajoutee par le coffre « Network secrets » (hote generativelanguage.googleapis.com, en-tete x-goog-api-key).
Sorties : 0 avis affiche ; 3 cle absente ou refusee ; 4 autre probleme. Dans les deux derniers cas, continuer sans Gemini."""
import sys,json,base64,subprocess,tempfile,os,re
B='https://generativelanguage.googleapis.com/v1beta/'
Q="""Tu es un directeur TikTok tres exigeant. Regarde et ecoute cette video comme quelqu'un qui scrolle.
1. A quelle seconde tu partirais, et pourquoi ?
2. Note sur 10 : accroche, voix, bruitages, dessin, rythme, fin.
3. Quels bruitages sonnent faux ou couvrent la voix ? Donne les secondes.
4. Un mot est-il difficile a comprendre ? Lequel, a quelle seconde ?
5. Donne 3 corrections precises, la plus importante en premier.
Pas de compliments. 200 mots maximum, en francais."""
def call(p,body=None):
    a=['curl','-sS','-m','240','-w','\n%{http_code}',B+p]
    if body:
        f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False);json.dump(body,f);f.close();a+=['-H','Content-Type: application/json','--data-binary','@'+f.name]
    r=subprocess.run(a,capture_output=True,text=True)
    if body:os.unlink(f.name)
    t,_,c=r.stdout.rpartition('\n');return int(c or 0),t
c,t=call('models?pageSize=200')
if c in(400,401,403):print('Gemini : cle absente ou refusee');sys.exit(3)
if c!=200:print('Gemini indisponible, code',c);sys.exit(4)
M=[m['name'] for m in json.loads(t)['models'] if 'generateContent' in m.get('supportedGenerationMethods',[]) and re.fullmatch(r'models/gemini-[\d.]+-flash',m['name'])]
M.sort(key=lambda n:[int(x) for x in re.findall(r'\d+',n)],reverse=True)
v=tempfile.mktemp(suffix='.mp4');subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-vf','scale=480:-2','-c:v','libx264','-crf','28','-c:a','aac','-b:a','128k',v],check=True)
d=base64.b64encode(open(v,'rb').read()).decode();os.unlink(v)
if len(d)>18e6:print('video trop lourde');sys.exit(4)
for m in M[:3]:
    c,t=call(m+':generateContent',{'contents':[{'parts':[{'inline_data':{'mime_type':'video/mp4','data':d}},{'text':Q}]}]})
    if c==200:
        try:print('['+m+']\n'+''.join(p.get('text','') for p in json.loads(t)['candidates'][0]['content']['parts']));sys.exit(0)
        except (KeyError,IndexError):pass
    else:print(m,'code',c,file=sys.stderr)
print('Gemini : aucun avis obtenu');sys.exit(4)
