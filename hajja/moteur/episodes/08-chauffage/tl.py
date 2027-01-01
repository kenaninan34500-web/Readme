import json,os,re
# n, src, fichier voix, sous-titres, pause ; fichier None = plan muet de la duree donnee
EST=not os.path.exists('mots.json')
L=[
('qui','H','h0',["|QUI","a touché","|au chauffage ?!"],0.18),
('vingt','H','h1',["Il était |à dix-huit.","Il est |à VINGT !"],0.18),
('pasmoi','J','j0',["|C'est pas moi !","Je te |le jure !"],0.15),
('fourrure','R','r0',["Moi, j'ai |rien fait,","j'ai |de la fourrure !"],0.18),
('sort','H','h2',["|PERSONNE NE SORT !","Ferme |la porte !"],0.1),
('verrou',None,1.15,[],0),
('assis','H','h3',["|Assieds-toi là.","On va |parler."],0.3),
('deux','R','r1',["Madame…","c'est juste","|deux degrés !"],0.15),
('cout','H','h4',["|DEUX DEGRÉS ?!","Tu sais combien","|ça coûte ?!"],0.1),
('facture',None,1.25,[],0),
('finit','R','r2',["Mais elle finit où,","|cette facture ?!"],0.25),
('pulls','J','j1',["Moi, j'ai mis","|trois écharpes,","|regarde !"],0.2),
('voleur','J','j2',["C'est |un voleur !","Il a volé","|deux degrés !"],0.2),
('degres','R','r3',["Mais on peut pas","voler |des degrés !"],0.2),
('emprun','H','h6',["|SILENCE !","Je prends","|les empreintes."],0.15),
('poudre',None,1.1,[],0),
('trace','R','r4',["Il y a une trace…","|de babouche !"],0.2),
('pied',None,1.45,[],0),
('babou','J','j3',["Et ici, |qui porte","|des babouches ?"],0.3),
('sujet','H','h7',["Ne changez pas |de sujet,","vous deux !"],0.25),
('vous','R','r5',["Madame…","le coupable,","|c'est vous !"],0.6),
('froid','H','h8',["Bon, |d'accord !","J'avais froid","|aux pieds !"],0.25),
('bonnet','J','j4',["Et moi, je dors","|avec un bonnet !"],0.3),
('dixneuf','H','h9',["Je suis gentille.","On met |DIX-NEUF !"],0.15),
('fete','R','r6',["|DIX-NEUF DEGRÉS…","Mais c'est","|la fête !"],0.45),
('fatma','C','c0',["Moi, je chauffe","|à VINGT-CINQ !"],0.3),
('vcinq','H','h10',["|VINGT-CINQ DEGRÉS ?!","Mais elle est |folle !"],0.2),
('dormir','J','j5',["Allez, on va dormir","|chez Fatma !"],0.2),
('cta','R','r7',["Chez toi, |c'est qui","|le coupable ?","|Dénonce-le","en commentaire !"],0.25),
('attend','H','h11',["|Attendez-moi !","J'ai froid","|aux pieds !"],0.3),
('fin','H','h12',["Mais |QUI","a laissé |la lumière","|ALLUMÉE ?!"],0.12),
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
