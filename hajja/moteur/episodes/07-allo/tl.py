import json,os,re
# n, src, fichier voix, sous-titres, pause ; fichier None = plan muet de la duree donnee
EST=not os.path.exists('mots.json')
L=[
('allo','H','h0',["|ALLÔ ?!","Parle |plus fort,","tu es |loin !"],0.2),
('verres','J','j0',["|Doucement !","Tu vas casser","|les verres !"],0.18),
('quoi','H','h1',["|QUELS VERRES ?!","Je n'entends |rien !"],0.12),
('crac',None,1.25,[],0),
('gateau','R','r0',["Moi, je venais juste","|voler un gâteau !"],0.38),
('entend','H','h2',["Attends, |Fatma,","je t'entends |mal !"],0.2),
('hp','H','h3',["Je mets","|le haut-parleur !"],0.25),
('non','J','j1',["|NON !","Pas le |haut-parleur !"],0.14),
('souffle',None,1.7,[],0),
('casque','J','j2',["Tiens, |mon fils.","Mets |le casque !"],0.22),
('oreilles','R','r1',["Et |mes oreilles,","je les |mets où ?!"],0.42),
('secret','H','h4',["Écoute, |Fatma,","c'est |un secret !"],0.25),
('personne','H','h5',["Ne le dis","|à personne !"],0.35),
('marie','H','h6',["|LE FILS DU BOULANGER","|VA SE MARIER !"],0.2),
('felic','V','r6',["|Félicitations,","le boulanger !"],0.45),
('patron','V','r7',["|Quoi ?!","Mon fils |se marie ?!"],0.4),
('qui','H','h7',["Mais |qui leur a dit,","à |eux ?!"],0.3),
('ville','J','j3',["Toute la ville","|t'a entendue !"],0.24),
('chut','H','h8',["|SILENCE !","Je suis |au téléphone !"],0.32),
('eteint','R','r2',["|Madame…","votre téléphone,","il est |éteint."],0.38),
('hier','R','r3',["Plus de |batterie.","Depuis |hier !"],0.25),
('silence',None,1.5,[],0),
('quip','J','j4',["Mais |alors…","tu parles |à qui ?"],0.4),
('fatma','C','c0',["Moi, je t'entends","|très bien !"],0.5),
('face','R','r4',["Quoi ?! Elle habite","|juste en face ?!"],0.35),
('zapette','R','r8',["Et elle téléphone avec","|une télécommande ?!"],0.35),
('laisse','H','h9',["Bon, je te laisse,","ça coûte |cher !"],0.2),
('racc','C','c1',["Raccroche,","|toi d'abord !"],0.14),
('toi','H','h10',["Non, |toi,","raccroche |d'abord !"],0.3),
('matins','J','j5',["Elles font ça","|tous les matins."],0.45),
('cta','R','r5',["Envoie ça |à ta tante…","mais |sans crier !"],0.35),
('fin','H','h11',["|ALLÔ ?!","J'ai oublié","|de te dire !"],0.12),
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
