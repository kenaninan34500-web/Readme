import json,os,re
# n, src, fichier voix, sous-titres, pause ; fichier None = plan muet de la duree donnee
EST=not os.path.exists('mots.json')
L=[
('coince','N','n0',["Ce renard","est |coincé| ici…","|DEPUIS TROIS HEURES !"],.55),
('dit','N','n1',["Et tout ça,","parce que |la hajja| a dit…"],.12),
('onyva','H','h0',["|ALLEZ, ON Y VA| maintenant !"],.25),
('leve','N','n2',["C'est |un piège !","Étape un :","|elle se lève…","et elle |se rassoit."],.18),
('attends','H','h1',["Attends…","|une dernière chose !"],.20),
('couloir','N','n3',["Étape deux :","|le couloir.","Elle raconte |toute sa vie…","|depuis 1950 !"],.25),
('dehors','N','n4',["Pendant ce temps,","|le hajj| a démarré","la voiture.","|Depuis longtemps !"],.15),
('klaxon','J','h6',["Ça fait |deux heures","que je |KLAXONNE !"],.25),
('boites','N','n5',["Étape trois : |les boîtes !","Une |pour toi,","une |pour ta sœur,","une |pour le voisin !"],.12),
('ramenes','H','h2',["Et |ma boîte,","il faut me |LA RAMENER !"],.25),
('porte','N','n6',["Étape quatre :","la porte est |ouverte.","C'est le moment","|le plus dangereux."],.35),
('mere','H','h3',["Et |ta mère,","elle va bien ?"],.30),
('oui','R','n12',["Euh… |oui oui,","elle va très bien."],.40),
('erreur','N','n7',["|Catastrophe…","|IL A RÉPONDU !"],.70),
('miracle','N','n8',["Trois heures plus tard…","|miracle !","Elle est |DEHORS !"],.15),
('vite','J','h7',["|Vite,| monte","dans la voiture !"],.20),
('danse','N','n9',["Renardo |ferme à clé.","Il pleure de joie…","|IL DANSE !"],.9),
('ding',None,1.25,[],0),
('non','N','n10',["Oh non…","|PAS ÇA !"],.20),
('lunettes','H','h4',["|MES LUNETTES !","J'ai oublié","|mes lunettes !"],.12),
('nez',None,1.5,[],0),
('the','H','h5',["Ah bon.","Puisqu'on est là…","tu nous fais","|un petit thé ?"],.25),
('sucres','J','h8',["Pour moi,","|trois sucres","s'il te plaît !"],.30),
('fin','N','n11',["|ABONNE-TOI| vite !","Elle vient |encore| de dire :","|ON Y VA !"],.35),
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
