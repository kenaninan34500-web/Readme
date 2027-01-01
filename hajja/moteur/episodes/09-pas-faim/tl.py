import json,os,re
# n, src, fichier voix, sous-titres, pause ; fichier None = plan muet de la duree donnee
EST=not os.path.exists('mots.json')
L=[
('faim','H','h0',["Comment ça ?","|T'AS PAS FAIM ?!"],0.10),
('vite','R','r0',["|Vite !","Tout |dans la plante !"],0.05),
('gloup',None,.95,[],0),
('deja','H','h1',["Tu as |déjà fini ?","|Tiens, ENCORE !"],0.18),
('plein','R','r1',["Non merci, madame,","je suis |PLEIN !"],0.15),
('mange','H','h2',["|MANGE !","Tu es |tout maigre !"],0.15),
('estomac','R','r9',["Madame, j'ai","|un tout petit","|estomac !"],0.1),
('lance',None,1.35,[],0),
('bouge','J','j0',["Renardo…","la plante,","|elle a BOUGÉ !"],0.2),
('vent','R','r2',["Mais non,","c'est juste |le vent !"],0.2),
('fenetre','J','j3',["|Le vent ?","Mais la fenêtre","|est fermée !"],0.3),
('encore','V','v0',["Encore…","|du COUSCOUS !"],0.25),
('quidit','H','h3',["|QUI a dit ENCORE ?!"],0.2),
('moi','R','r3',["|C'est moi, madame !","C'est |trop bon !"],0.2),
('avais','H','h4',["Ah ! Tu |AVAIS FAIM,","mon petit !"],0.15),
('marmite','H','h5',["Allez, je te donne","|TOUTE LA MARMITE !"],0.15),
('explose','R','r7',["|Toute la marmite ?!","Mais je vais","|EXPLOSER !"],0.1),
('verse',None,1.75,[],0),
('casq','J','j1',["|Au secours !","Elle a mangé","|ma CASQUETTE !"],0.15),
('rends','R','r8',["Rends la casquette,","|vilaine plante !"],0.2),
('bruit','H','h6',["Mais c'est quoi,","|ce BRUIT ?"],0.2),
('ventre','R','r4',["|C'est mon ventre,","madame !","Il |chante !"],0.1),
('rot',None,1.35,[],0),
('compl','H','h13',["Ça, |c'est un compliment","pour |la cuisinière !"],0.35),
('plafond','H','h7',["Renardo…","pourquoi ma plante","|touche le PLAFOND ?"],0.3),
('pardon','R','r5',["|Pardon, madame !","C'est elle","|qui a tout mangé !"],0.45),
('tout','H','h8',["C'est elle…","|qui a tout mangé ?"],0.75),
('enfin','H','h9',["|ENFIN quelqu'un","qui finit","|son ASSIETTE !"],0.2),
('merci','V','v2',["Oh…","|Merci, mamie !"],0.2),
('belle','H','h12',["Regarde","|comme elle est belle,","ma fille !"],0.2),
('calin','J','j2',["|Et moi ?","Jamais |un câlin","comme ça !"],0.2),
('cta','R','r6',["|Abonne-toi vite !","Sinon, elle te ressert","|une assiette !"],0.2),
('petite','H','h10',["Allez ma belle,","encore |une petite","|assiette !"],0.25),
('plus','V','v1',["Non merci, madame.","Je n'ai |PLUS FAIM."],0.45),
('fin','H','h11',["Comment ça,","|tu n'as PLUS FAIM ?!"],0.12),
]
MO=None if EST else json.load(open('mots.json'))   # MO[fichier]=[debut de chaque sous-titre..., fin] dans la voix du personnage
pos=.04;S=[];C=[];P=[]
for i,(n,src,f,cs,gap) in enumerate(L):
    s0=round(max(0,pos-.05),3) if i else 0
    S.append([n,s0])
    if src is None: pos+=f;continue
    if EST:
        w=[0];[w.append(w[-1]+.065*len(c)+.1) for c in cs]
    else: w=MO[f]
    assert len(w)==len(cs)+1,n
    a,b=w[0],w[-1];P.append([src,a,b,round(pos,3)])
    for k,x in enumerate(cs): C.append([round(w[k]-a+pos,3),round(w[k+1]-a+pos+(min(gap,.35) if k+1==len(cs) else 0),3),x,src])
    pos+=b-a+gap
C[0][0]=0.0  # titre visible des la premiere image
T=round(pos,2)
for i in range(len(S)): S[i].append(S[i+1][1] if i+1<len(S) else T)
json.dump(dict(T=T,scenes=S,caps=C,clips=P),open('tl.json','w'),ensure_ascii=False)
if EST: json.dump({k:[.3]*int(T*30) for k in 'NHJRCV'},open('env.json','w'))
print(T,' '.join(f'{s[0]}:{s[1]:.1f}' for s in S))
