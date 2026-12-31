import json,os,re
# n, src, fichier voix, sous-titres, pause ; fichier None = plan muet de la duree donnee
EST=not os.path.exists('mots.json')
L=[
('personne','H','h0',["|PERSONNE| ne touche","à cette |ADDITION !"],0.19),
('moi','J','j0',["|Lâche ça !","C'est moi |qui paye !"],0.19),
('invite','R','r0',["Jamais ! Ce soir,","c'est moi |qui invite !"],0.25),
('voleur','N','n0',["Quoi ? Renardo,","|LE VOLEUR,","veut |payer ?!"],0.29),
('poche','N','n1',["Le hajj sort","|l'arme secrète…","le billet |dans la poche !"],0.19),
('enfants','J','j1',["Tiens, c'est pour","|tes enfants !"],0.22),
('pasdenf','R','r1',["Mais j'ai |pas","|d'enfants,| moi !"],0.32),
('casquette','N','n2',["Renardo |contre-attaque !","Il rend le billet…","|dans la casquette !"],0.39),
('leve','N','n3',["Alors le hajj |se lève…","tout |innocent."],0.22),
('wc','J','j2',["Je vais juste","|aux toilettes."],0.39),
('menteur','N','n4',["|MENTEUR !","Les toilettes, c'est","|de l'autre côté !"],0.19),
('fonce','N','n10',["Il court tout droit","|vers la caisse !"],0.19),
('reviens','R','r2',["Reviens ici,","|je t'ai vu !"],0.32),
('chantage','N','n11',["Alors, le hajj passe","|au chantage !"],0.27),
('plus','J','j5',["Si tu payes,","|je ne te parle plus !"],0.27),
('mange','R','r5',["Et moi, je ne viens","|plus manger !"],0.34),
('froid','H','h4',["Mangez,","|ça va refroidir !"],0.54),
('tirent','N','n5',["Ils |tirent…","ils tirent |encore…","et là…"],0.17),
('crac',None,1.35,[],0),
('morte','N','n6',["L'addition","|est morte."],0.49),
('portef','R','r3',["C'est pas grave,","j'ai |mon portefeuille !"],0.34),
('monport','J','j3',["Attends, mais c'est","|MON PORTEFEUILLE !"],0.39),
('fourch','N','n7',["La Hajja |pose","|sa fourchette…","|Oh non…"],0.34),
('assis','H','h2',["Asseyez-vous,","|tous les deux."],0.17),
('sages',None,.95,[],0),
('paye','H','h1',["J'ai payé","|avant d'entrer."],0.64),
('argent','J','j4',["Mais avec","|quel argent ?"],0.44),
('renard','H','h3',["Avec le |portefeuille","|du renard !"],0.39),
('vole','N','n8',["Elle a volé…","|LE VOLEUR !"],0.59),
('gratuit','R','r4',["|Abonnez-vous…","ça, au moins,","|c'est gratuit !"],0.39),
('dessert','N','n9',["Attends… il reste","|les desserts !"],0.59),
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
T=round(pos,2)
for i in range(len(S)): S[i].append(S[i+1][1] if i+1<len(S) else T)
json.dump(dict(T=T,scenes=S,caps=C,clips=P),open('tl.json','w'),ensure_ascii=False)
if EST: json.dump({k:[.3]*int(T*30) for k in 'NHJR'},open('env.json','w'))
print(T,' '.join(f'{s[0]}:{s[1]:.1f}' for s in S))
