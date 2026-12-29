import json
# id, src (N Hugo, K Hugo grave, H hajja), debut, fin dans le mp3, sous-titres [(debut dans mp3, texte)], pause apres
L=[
('hook','N',.08,3.44,[(.08,"Cette |hajja| part"),(1.0,"dans |l'espace…"),(1.92,"pour récupérer"),(2.72,"son |Tupperware !")],.10),
('hookH','H',.069,1.40,[(.069,"Elle est où, |ma boîte| ?!")],.28),
('cook','N',3.92,6.72,[(3.92,"|Hier soir,"),(4.64,"elle prépare |un couscous"),(5.72,"pour |tout l'immeuble.")],.12),
('beam','N',6.79,8.2,[(6.79,"Et là…"),(7.36,"une |lumière verte !")],.10),
('steal','N',8.56,11.1,[(8.56,"Des |aliens"),(9.24,"volent |son couscous…"),(10.36,"avec |LA BOÎTE !")],.15),
('ramene','H',1.747,4.82,[(1.747,"Le couscous, |c'est cadeau !"),(3.333,"Mais |la boîte,"),(4.04,"tu la |RAMÈNES !")],.18),
('babouche','N',11.35,12.42,[(11.35,"Elle met |ses babouches.")],.05),
('sac','N',12.453,13.45,[(12.453,"Elle prend |son sac.")],.08),
('fly','N',13.48,15.7,[(13.48,"Et elle |décolle…"),(14.48,"sur sa |cocotte-minute !")],.75),
('galaxy','N',15.92,17.53,[(15.92,"|Deux cents| galaxies"),(16.8,"plus loin…")],.08),
('palace','N',17.56,19.14,[(17.56,"le palais du |roi Blorg.")],.35),
('quiose','K',19.496,20.9,[(19.496,"Qui ose entrer"),(20.24,"|CHEZ MOI| ?!")],.35),
('bonsoir','H',5.36,6.42,[(5.36,"Bonsoir |mon fils.")],.18),
('shoes','H',6.773,8.0,[(6.773,"On enlève |LES CHAUSSURES !")],.35),
('socks','N',21.64,23.4,[(21.64,"|Mille aliens…"),(22.48,"en |chaussettes !")],.40),
('mine','K',23.52,24.85,[(23.52,"Cette boîte"),(24.16,"est |À MOI !")],.10),
('attrap','K',25.04,25.8,[(25.04,"|ATTRAPEZ-LA !")],.15),
('laser','N',26.0,29.1,[(26.0,"|Cent lasers !"),(26.92,"Elle les |bloque tous…"),(28.04,"avec un |plateau à thé !")],.45),
('petits','H',8.68,10.5,[(8.68,"Oh…"),(9.12,"Ils ont |mangé,| ces petits ?")],.25),
('bag','N',29.271,32.8,[(29.271,"Et là…"),(29.92,"elle ouvre |son sac."),(31.04,"Y a un |buffet entier"),(32.4,"|dedans !")],.25),
('mange','H',10.8,11.95,[(10.8,"Allez, |mange.")],.25),
('plusfaim','K',32.96,35.1,[(32.96,"Euh… non merci."),(34.4,"J'ai |plus faim.")],.9),
('ohnon','N',35.28,37.62,[(35.28,"|Oh non."),(35.96,"Il a dit :"),(36.613,"« J'ai |plus faim.| »")],.3),
('tasplus','H',12.15,13.5,[(12.15,"T'as plus…"),(13.08,"|FAIM| ?")],.3),
('quake','N',37.733,38.82,[(37.733,"Les planètes |tremblent.")],.1),
('glow','N',38.84,39.93,[(38.84,"Ses lunettes |s'allument.")],.3),
('tech','H',13.76,15.25,[(13.76,"Technique"),(14.32,"de la |hajja…")],.35),
('ressers','H',15.44,17.05,[(15.44,"|JE TE RESSEEEERS !!!")],.45),
('louche','N',40.057,42.4,[(40.057,"|Une| louche !"),(40.773,"|Dix| louches !"),(41.573,"|MILLE| louches !")],.35),
('pitie','K',42.554,45.8,[(42.554,"|Pitié !"),(43.36,"C'est |trop bon !"),(44.293,"C'est |meilleur"),(44.88,"que chez |ma mère !")],.2),
('rend','N',46.0,48.08,[(46.0,"Le roi |pleure."),(47.08,"Et il |rend la boîte.")],.45),
('couv','H',17.27,18.3,[(17.27,"Et |le couvercle| ?")],.45),
('quel','K',48.233,49.6,[(48.233,"Quel…"),(48.92,"|couvercle| ?")],.6),
('search','N',49.84,52.9,[(49.84,"Depuis |ce jour,"),(50.88,"|toute la galaxie"),(51.76,"cherche |le couvercle.")],.3),
('placard','N',52.96,55.45,[(52.96,"Sauf que |le couvercle…"),(54.16,"il était dans"),(54.72,"|SON PLACARD !")],.35),
('chut','H',18.848,20.56,[(18.848,"Chut…"),(19.24,"On dit rien |au hajj.")],.55),
]
pos=.05;S=[];C=[];P=[]
for i,(n,src,a,b,cs,gap) in enumerate(L):
    s0=round(max(0,pos-.05),3) if i else 0
    S.append([n,s0]);P.append([src,a,b,round(pos,3)])
    for k,(t,x) in enumerate(cs):
        e=cs[k+1][0] if k+1<len(cs) else b
        C.append([round(t-a+pos,3),round(e-a+pos+(min(gap,.35) if k+1==len(cs) else 0),3),x,src])
    pos+=b-a+gap
T=round(pos,2)
for i in range(len(S)): S[i].append(S[i+1][1] if i+1<len(S) else T)
json.dump(dict(T=T,scenes=S,caps=C,clips=P),open('tl.json','w'),ensure_ascii=False)
print(T);[print(s) for s in S]
