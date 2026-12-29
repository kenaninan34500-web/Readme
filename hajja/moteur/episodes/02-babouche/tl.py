import json
L=[
('hook1','N',.08,1.78,[(.08,"Cette |babouche"),(.68,"vole depuis"),(1.16,"|TROIS JOURS.")],.06),
('hook2','N',1.92,3.42,[(1.92,"Et elle |cherche…"),(2.8,"|CE TYPE !")],.05),
('jamais','R',3.593,4.85,[(3.593,"Mais elle |s'arrête"),(4.16,"|JAMAIS| ?!")],.22),
('avant','N',5.177,6.2,[(5.177,"|Trois jours"),(5.52,"plus tôt.")],.10),
('renardo','N',6.24,8.46,[(6.24,"|Renardo,"),(6.96,"le plus grand"),(7.6,"|voleur du monde…")],.05),
('entre','N',8.48,9.7,[(8.48,"entre chez"),(8.96,"une |hajja.")],.12),
('bijoux','N',9.91,11.55,[(9.91,"|Les bijoux| ?"),(10.667,"Il s'en fiche.")],.03),
('argent','N',11.573,13.2,[(11.573,"|L'argent| ?"),(12.24,"Il s'en fiche.")],.05),
('ca','N',13.307,14.95,[(13.307,"Ce qu'il veut…"),(14.16,"|C'EST ÇA.")],.25),
('boite','R',15.12,16.6,[(15.12,"La |boîte à gâteaux…")],.45),
('cherches','H',.08,2.95,[(.08,"Tu cherches"),(.76,"|quelque chose…"),(2.0,"mon fils ?")],.30),
('saute','N',16.72,17.95,[(16.72,"Il saute par |la fenêtre !")],.08),
('courtpas','N',18.04,18.95,[(18.04,"Elle ne |court pas.")],.08),
('enleve','N',18.96,20.5,[(18.96,"Elle enlève…"),(19.707,"|sa babouche.")],.30),
('un','H',3.2,4.0,[(3.2,"|Un…")],.12),
('deux','H',4.16,4.9,[(4.16,"|Deux…")],.12),
('cours','N',20.64,21.27,[(20.64,"|Cours.")],.25),
('trois','H',5.1,5.84,[(5.1,"|TROIS !!!")],1.0),
('moto','N',21.36,22.3,[(21.36,"Il prend |une moto…")],.04),
('double','N',22.32,23.6,[(22.32,"elle |double"),(22.88,"|tout le monde !")],.22),
('train','N',23.68,24.62,[(23.68,"Il prend |le train…")],.25),
('aussi','N',24.64,25.36,[(24.64,"|elle aussi.")],.75),
('avion','N',25.5,26.34,[(25.5,"Il prend |l'avion…")],.15),
('hublot','N',26.4,27.4,[(26.4,"elle |toque"),(26.8,"|au hublot !")],.65),
('pole','N',27.58,28.78,[(27.58,"Il se cache"),(28.04,"|au pôle Nord.")],.30),
('bonnet','N',28.8,29.84,[(28.8,"Elle a mis |un bonnet.")],.65),
('bon','R',29.92,32.1,[(29.92,"Bon…"),(30.48,"au moins, je mange"),(31.32,"|un gâteau.")],.75),
('fil','R',32.376,33.15,[(32.376,"|Du fil| ?")],.15),
('boutons','R',33.227,33.94,[(33.227,"|Des boutons| ?!")],.25),
('ou','R',34.0,35.78,[(34.0,"ILS SONT OÙ,"),(34.773,"|LES GÂTEAUX| ?!")],.35),
('derriere','N',35.908,37.36,[(35.908,"Et là…"),(36.48,"|derrière lui…")],1.55),
('ramene','N',37.44,38.95,[(37.44,"Elle le |ramène"),(38.16,"|à la maison.")],.35),
('couture','H',6.0,10.0,[(6.0,"Mais non, |mon fils."),(7.6,"|Les gâteaux…"),(8.32,"ils sont dans"),(8.8,"|la boîte à couture !")],.30),
('tropbon','R',39.067,40.17,[(39.067,"C'est |trop bon…")],.30),
('attends','N',40.235,42.75,[(40.235,"|Mais attends…"),(40.96,"une babouche,"),(41.84,"ça va |par deux.")],.05),
('ouautre','N',42.773,43.5,[(42.773,"Elle est où, |l'autre| ?")],.30),
('autre','H',10.16,10.8,[(10.16,"|L'autre| ?")],.12),
('hajj','H',10.853,12.1,[(10.853,"Elle cherche"),(11.36,"|LE HAJJ.")],.75),
]
pos=.04;S=[];C=[];P=[]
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
if __name__=='__main__': print(T,' '.join(f'{s[0]}:{s[1]:.1f}' for s in S))
