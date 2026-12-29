import json,sys
# n, src, debut, fin, sous-titres, pause   (temps provisoires : est=True)
EST=not __import__('os').path.exists('times.py')
L=[
('marie','N',2.6,["Cet homme est |marié","depuis |CINQUANTE ANS."],.10),
('erreur','N',2.7,["Et il vient de faire","|la pire erreur","|de sa vie."],.15),
('jete','N',2.0,["Il a jeté…","|LE SAC DES SACS !"],.55),
('poubelle','J',2.2,["J'ai cru que c'était","|une poubelle,| moi !"],.30),
('sac1','N',.7,["|Un sac."],.12),
('sac2','N',.9,["Plein |de sacs."],.12),
('sac3','N',.9,["Dans |un sac."],.35),
('rentre','N',3.2,["Et |la hajja","rentre |du marché…","dans |DIX MINUTES."],.30),
('court','N',.7,["|Il court !"],.12),
('camion','N',1.8,["Trop tard,","|le camion| est parti !"],.25),
('velo','N',1.6,["Il prend","son |vieux vélo…"],.08),
('police','N',1.4,["et il |double","|LA POLICE !"],.55),
('decharge','N',.9,["|La décharge."],.15),
('million','N',1.3,["Un |million| de sacs."],.25),
('lequel','J',1.6,["Mais…","|lequel| c'est ?"],.6),
('cinq','N',1.0,["|CINQ MINUTES."],.10),
('negocie','N',1.8,["Au marché,","elle |négocie| encore."],.15),
('euros','H',3.4,["Deux euros ? |Non.","|Un euro…","et tu me donnes","|LE SAC !"],.35),
('deux','N',.9,["|DEUX MINUTES."],.08),
('plonge','N',.8,["Il |plonge !"],1.2),
('jelai','J',1.1,["|JE L'AI !!!"],.85),
('monte','N',1.3,["Elle |monte","l'escalier."],.06),
('fenetre','N',1.4,["Il passe par","|la fenêtre !"],.6),
('bouge','H',1.3,["T'as |bougé,| toi ?"],.45),
('moi','J',1.3,["Moi ? |Non…"],.45),
('ouvre','N',1.4,["Elle ouvre","|le placard."],.3),
('compte','N',.9,["Elle |compte."],.20),
('q412','H',1.5,["Quatre cent |douze…"],.12),
('q413','H',1.5,["quatre cent |treize…"],.30),
('manque','H',1.5,["Il en manque |UN."],.70),
('casquette','N',2.8,["|Le dernier sac…","il est collé","|sur sa casquette."],.55),
('taime','J',1.6,["Je t'aime…","|tu sais ?"],.60),
('cours','H',.7,["|Cours."],.35),
('partie','N',2.8,["Et c'est |comme ça…","que |la babouche","est |partie."],1.15),
]
if EST:
    T0={l[0]:None for l in L}
else:
    from times import W   # W[n]=[debut de chaque sous-titre..., fin]
pos=.04;S=[];C=[];P=[]
for i,(n,src,dur,cs,gap) in enumerate(L):
    if EST:
        tot=sum(len(c) for c in cs);w=[0];[w.append(w[-1]+dur*len(c)/tot) for c in cs]
    else: w=W[n]
    assert len(w)==len(cs)+1,n
    a,b=w[0],w[-1];s0=round(max(0,pos-.05),3) if i else 0
    S.append([n,s0]);P.append([src,a,b,round(pos,3)])
    for k,x in enumerate(cs): C.append([round(w[k]-a+pos,3),round(w[k+1]-a+pos+(min(gap,.35) if k+1==len(cs) else 0),3),x,src])
    pos+=b-a+gap
T=round(pos,2)
for i in range(len(S)): S[i].append(S[i+1][1] if i+1<len(S) else T)
json.dump(dict(T=T,scenes=S,caps=C,clips=P),open('tl.json','w'),ensure_ascii=False)
import math,re
env={k:[0]*int(T*30) for k in 'NHJ'}
for a,b,x,s in C:
    n=max(1,len(re.findall(r'[aeiouyéèêàâôîûAEIOUYÉÔÂÎÙ]+',x.replace('|','')))-1);e=min(b,a+n*.21+.12) if n>1 else min(b,a+.5)
    for f in range(int(a*30),min(len(env[s]),int(e*30)+1)):
        p=(f/30-a)/(e-a)*n;env[s][f]=round((.95 if x.isupper() or '!!!' in x else .78)*(.18+.75*abs(math.sin(math.pi*min(max(p,0),n)))**.7)*(1-max(0,(f/30-e+.05)/.05) if f/30>e-.05 else 1),2)
json.dump(env,open('env.json','w'))
print(T,' '.join(f'{s[0]}:{s[1]:.1f}' for s in S))
