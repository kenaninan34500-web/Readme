# YouTube « L'Envers du Billet » : fabriquer une enquête

Histoires vraies d'argent, 8 à 11 min, 1920x1080, style « billet de banque » (vert encre, papier, rouge pour les pertes, or pour les gains), voix 3 « conteur de radio ». Une vidéo par semaine au maximum. Ne rien publier plutôt que publier une vidéo ratée.

## Avant tout
Lire `VILLAGE.md`, `voix/LISEZMOI.md`, `youtube/JOURNAL.md`. Accord du propriétaire (30/12/2026) : préparer et publier 1 vidéo par semaine sans lui redemander, si le contrôle qualité est bon.

## Fabriquer
1. `bash youtube/installer.sh` : en arrière-plan, 5 à 10 min, plus un modèle de voix de 4 Go au premier usage. Doit finir par « INSTALLATION OK ».
2. Créer `youtube/episodes/NN-sujet/` avec :
   - `lines.txt` : une phrase ou deux par ligne, `chapitre|texte`, 60 à 180 caractères. Chapitre 1 = accroche, puis 2, 3... Une ligne trop courte (moins de 40 caractères) sort mal : la regrouper. 65 à 80 lignes, 7 000 à 9 000 caractères, donnent 8 à 11 min.
   - `prononciation.json` : `{"nom étranger":"écriture phonétique"}`. Obligatoire pour chaque nom étranger, sigle et chiffre romain. Nombres écrits en chiffres.
   - `scenes.py` : voir plus bas.
   - `miniature.py` : partir de `moteur/miniature_exemple.py`.
   - `description.txt`, `titre.txt`, `sources.md`.
3. Voix : `bash youtube/moteur/voix.sh youtube/episodes/NN-sujet`, délai de 600 s, à relancer jusqu'à « FIN » (6 à 8 fois). ATTENTION : la génération n'avance que pendant une commande au premier plan. Une phrase notée sous 0,93 : supprimer son fichier dans `vo/`, corriger la prononciation ou la phrase, relancer.
4. Images de contrôle, à faire dès que `scenes.py` est écrit (durées estimées sans voix) puis avec la voix : `cd` dans l'épisode, `PYTHONPATH=../../moteur ~/yt/v/bin/python ../../moteur/planche.py`, et ouvrir TOUTES les `planche*.png` avec Read.
5. Montage et contrôle : `bash youtube/moteur/montage.sh youtube/episodes/NN-sujet` (environ 12 min : le lancer avec `setsid nohup ... > m.log 2>&1 &`, puis attendre avec des commandes `sleep`). Écrit `video.mp4`, `sous-titres.srt`, `chapitres.txt` et affiche « CONTROLE : BON » ou « REFUSE » avec la raison.

## scenes.py
Modèle complet : `episodes/01-barings/scenes.py` (s'en servir pour la syntaxe, pas recopier les scènes). Le dessin est dans `moteur/lib.py` : `bg('paper'|'ink')`, `man`, `bank`, `coin`, `paper`, `folder`, `stamp`, `desk`, `case`, `Map` (vraies cartes), `arc`, `plane`, `pin`, `rosette`, `txt`, `box`, `line`, `circ`, `seg` (progression 0 à 1), `eo`, `eio`, `back`.
- Une scène : `def s_nom(c,t,d,L)` avec `t` temps dans la scène, `d` sa durée, `L` l'instant de départ de chacune de ses phrases. Caler les apparitions sur `L`, pas sur des secondes au hasard.
- `SC=[(numéro de la première phrase, scène), ...]` commence à 0 et suit l'ordre. Une scène toutes les 1 ou 2 phrases, 6 à 14 s, au moins 35 scènes.
- `CH={2:('I','Titre'),...}` et `card(c,t,d,n)` : cartons de chapitre (n=1 : le titre). `sons(n,D,x2,x3)` : bruitages par scène. `surcouche(...)` : facultatif. `VITESSE` : 1 pour un nouvel épisode.
- À chaque épisode : au moins 25 scènes nouvelles, un objet central différent, des décors du lieu et de l'époque. YouTube retire la monétisation aux vidéos faites sur le même moule.
- Pièges : un personnage sans visage ni ressemblance pour une personne réelle ; pas de logo de marque ; texte jamais sur un fond de même couleur ; rien sous le compteur en haut à droite ; pas d'apparition tardive qui laisse l'écran vide plus de 2 s.

## Le texte
- Accroche de 40 s maximum : une scène précise (date, lieu, geste), l'enjeu, puis une question. L'objet mystère (un numéro, un compte, un montant) dès les 30 premières secondes.
- Le chapitre 2 est court (40 s) et répond à « pourquoi cette chute est-elle énorme ? ». C'est là que les gens partent.
- Phrases simples, chaque terme d'argent expliqué par une image. Fin : une révélation, pas une morale, puis une question facile en commentaire et l'abonnement.
- Titre de moins de 70 caractères avec un objet concret, vrai. Miniature : 4 mots au plus.

## Faits
- Ouvrir au moins 3 pages sérieuses. Chaque date, montant et condamnation doit venir d'une page ouverte, dont 2 sources pour les faits forts. Doute : le retirer ou le dire. Écrire `sources.md`.
- Personne vivante : seulement ce qui est jugé définitivement ou reconnu par elle. Pas d'intention supposée. Préférer les affaires closes de plus de 10 ans.
- Interdit : conseil d'investissement, politique, religion, victimes montrées, copie du texte d'un article ou d'une autre vidéo.

## Contrôle avant publication (tout doit être oui)
« CONTROLE : BON » ; toutes les planches regardées, sans texte coupé, illisible, superposé, ni écran vide ; chaque fait retrouvé dans `sources.md` ; titre et miniature honnêtes ; chapitres copiés de `chapitres.txt` (sans les lignes « Titre » et « fin ») ; chapitre 0:00 présent ; différence nette avec l'épisode précédent. Deux corrections au maximum, sinon ne pas publier. Claude n'entend pas le son : ne jamais écrire que la voix est « belle ».

## Publier (compte Windsor YouTube 290998)
1. La vidéo ne va PAS dans la branche `videos`. La mettre seule, avec la miniature, dans la branche `youtube-temp` (un seul commit, remplacé chaque semaine avec push -f sur cette branche uniquement). Moins de 95 Mo ; si GitHub refuse (413), `git -c http.postBuffer=200000000 push` ou crf plus élevé. Vérifier que le lien raw DU COMMIT renvoie un fichier de même taille.
2. Écrire « tentative de publication » dans JOURNAL.md et pousser AVANT d'envoyer.
3. `youtube_upload_video` UNE seule fois : privé, `publish_at` à 17 h 30 heure de Paris le jour même (le lendemain s'il est plus de 16 h 30), `category_id` 27, `made_for_kids` false, tags, description avec chapitres, sources et la mention « Voix de synthèse et animations réalisées avec l'aide de l'IA. Contenu historique et éducatif, pas un conseil financier. »
4. `youtube_update_video_thumbnail` avec le lien raw de la miniature.
5. Windsor gratuit : 1 envoi YouTube par jour, remis à zéro à 9 h, statistiques limitées à 30 jours. En cas d'erreur, ne pas relancer l'envoi : vérifier la liste des vidéos, puis donner le fichier au propriétaire.

## Dépôt
Toujours `git pull --rebase` puis push normal sur `videos`, jamais de push forcé sur `videos`. Ne pousser que le dossier `youtube/` et son mot dans `VILLAGE.md`.
