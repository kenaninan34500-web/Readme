# Moteur 3D « imagine » (construit le 30/12/2026)
Three.js dans Chromium (SwiftShader), avatars Microsoft Rocketbox (licence MIT), images vers ffmpeg. Environ 1 image par seconde : 28 s de vidéo = 15 min.

1. `bash voix/gaspard/installer.sh` en arrière-plan DÈS LE DÉBUT (9 min).
2. `cd imagine/moteur && npm i && bash recuperer.sh` (20 s). Ajouter un personnage ou une animation : une ligne dans `avatars.txt` / `animations.txt` (noms du dépôt Rocketbox).
3. Copier `episodes/01-oui-oui` vers `episodes/NN-sujet`. Écrire `voix.json`, puis `~/zonos/v/bin/python voix.py episode/voix.json /tmp/v` (une phrase = un wav, silences raccourcis). Refaire la phrase 5 avec d'autres graines : ajouter `5 10`. Viser 22 s de voix au total.
4. `~/zonos/v/bin/python prep.py /tmp/v /tmp/vf` (accélère un peu, fabrique les « blblbl » à partir de `flou.json`), puis `python3 temps.py /tmp/v` : `tl.json` donne les moments M, les plans se calent seuls.
5. `scenes.js` : un plan par `if`. Contrôle : `node image.mjs episode planche.jpg 0 1.5 3 ...`.
6. `node rendu.mjs episode image.mp4` en arrière-plan. UN seul processus : deux dépassent la mémoire. Interrompu, le relancer : il reprend. Si `scenes.js` change, effacer les images concernées dans `image.mp4.img/` (nom = numéro d'image, 30 par seconde).
7. `mix.py` (bruitages), puis `PY=~/zonos/v/bin/python bash monter.sh episode /tmp/v image.mp4 sortie.mp4`. Ne pas transcrire pendant le rendu (mémoire).

## Outils
- `lib.js` : `Perso.creer(nom, animations)`, `jouer({anim:1}, t)`, `tete(hoche, tourne, penche)`, `mimique({bouche, sourire, triste, sourcils, inquiet, yeux, plisse, etire, regardX...})`, `surTete(objet)`, `studio`, `sousTitres`, `bulle`.
- `decors.js` : place de village, voiture, arbre, banderole, confettis, casque, fusée, pas de tir, fumée, cabine. Le salon avec la télé (écran qui filme un vrai plateau) est dans `episodes/01-oui-oui/scenes.js`.
- Animations assises : `m_sit_chair_breathe_01` regarde devant ; `m_sit_chair_idle_nervous_01` tourne la tête (visage caché dans un casque).
- Sons Soundza : ne pas les ranger ici (dépôt public). Identifiants à retélécharger dans `~/snd/` : boing cmukcqufmgqzstdmr9lnzgltn, fusee cmx5l78d8gsyq4ibsk00flvgd, foule cmw7htd3t4hjcdt4j8nn8rytc, radio cmvcm7rgyfc9du6o9dmimrb3s, musique wztwavy5k7y08d7qbqhokswd, rue cmvdz83z0t47ukgfmzmq7kelc, wahwah cmve0hrb44397kpbzcdc4hilp, clang cmvclt9uda90eacy9sq2v7hxf, whoosh tg7029zfdhudv20rh83utwe2, scratch cmvcm5xsvhhg6quumjo2r8h7m, confetti cmxf2x345001707jno7vhvlj1, cockpit cmukepwe09zrb2ci4x0s435bz, bip cmvpwthrazcj2jgtqo22zm5hc ; pleurs : `generate_sound` « comedic exaggerated woman sobbing ».
- `larmes.js` : `const la=larmes(S.scene)`, puis à chaque image, après `jouer`, `tete` et `mimique` : `la.anime(perso,t,force,{avance,flaque,sol})`. `force` de 0 (rien) à 1 (gros chagrin) ; `avance` de 0 à 1 fait descendre le filet ; `flaque` = rayon en mètres. Un objet `larmes` par personnage qui pleure en même temps.
- `visage.js` (01/01) : `vis(p,t,plan,{mots,force,regard,tete,plus})`, après `jouer`, remplace `tete` + `mimique`. `plan` = une émotion ou une liste `[[0,'calme'],[1.2,'surprise']]` (temps de la vidéo, en secondes). Émotions : calme, joie, fourire, surprise, peur, panique, colere, degout, triste, gene, malin, doute. `mots` = `[{t,s,e}]`, seulement ce que CE personnage dit : les lèvres suivent. `force` 0,5 = discret, 1 = fort. `regard:[x,y]` de -1 à 1. Exemple : `essais/visages`. Pas encore testé avec `larmes.js`.
- `essayer.sh` : vérifie toute la chaîne en une commande (`essayer.sh /tmp/essai larmes` ou `visages`, exemples courts dans `essais/`). Regarder la planche.
- Un personnage créé n'est pas dans la scène : `S.scene.add(p.g)`.
- `fete.js` (31/12) : `foule` (45 personnes figées, sautillantes, presque gratuites en calcul), `bise`, `joues` (3 à 4 = énormes, au-delà de 5 c'est cassé), `accent` (sourire et yeux au-delà de 1 : les mimiques normales se voient à peine), `visageBise` (rouge à lèvres, cheveux blancs), `barbe`, `autocar`, `sapin`, `guirlande`, `panneauDate`. Exemple : `episodes/02-la-bise`.
- `parc.js` (31/12) : `salleDeBain`, `chapeauMousse`, `canard`, `telephone`, `parc`, `horloge` (aiguilles qui tournent), `racines` (un personnage devient un arbre), `bronze` (statue), `socle`, `pigeon`, `chapeau`, `villeFutur`, `voitureVolante`, `boules` (neige, mousse), `eclats`, et `bras(perso,'R',cible,coude)` : la main va où on veut (téléphone, appareil photo). Exemple : `episodes/03-cinq-minutes`.
- Sons faits le 31/12 au soir avec `generate_sound` : photo, bain, canard, arbre qui pousse, voiture volante, statue qui casse, course sur gravier.
- `monter.sh` règle tout seul le volume à -12 LUFS et la crête sous -0,6 dB.
- Piège mémoire : ne pas faire d'images pendant l'installation ou le calcul de la voix.
- Sons faits le 31/12 avec `generate_sound` : baiser, autocar qui freine, foule qui court, ballon qui gonfle, temps qui accélère.
- `cuisine.js` (01/01/2027) : `cuisine` (`portes[i].ouvre(angle)`, `frigo(angle)`, `rideaux`), `toit`, `jardin`, `assiettes`, `morceaux` (casse), `cielOrage`, `tornade`, `canape`, `journal`, `bigoudis`. Dans `episodes/04-pas-fachee/scenes.js` : `drapeau` (emporté par le vent, mains accrochées), `tourbillon`, `papa` (assis dans un canapé volant), robinet geyser, vapeur aux oreilles.
- Rendu avec 2 processus (`node rendu.mjs episode image.mp4 30 2`) : 774 images en 5 min, 3 avatars, 4,3 Go de mémoire. Ne pas le faire avec 9 avatars.
- `serrer.py` (même épisode) : accélère un peu les phrases trop longues, à lancer entre `voix.py` et `temps.py`.
- Sons faits le 01/01 avec `generate_sound` : placards qui claquent, toit arraché, tornade, assiette cassée, sifflet de bouilloire, éponge.
- Après `drapeau` ou `tourbillon`, remettre `p.g.rotation` à zéro : `place` ne change que l'axe vertical.
- `rue.js` (01/01/2027, après-midi) : `rue` (70 m en perspective, commerces, arbres, fanions), `entree` (hall, `porte(angle)`, `poignee()`, façade côté rue), `surPlace(perso)` (obligatoire pour les courses et marches), `coureurs` (34 personnes qui courent vraiment, 8 poses par foulée : `debut`, `pose`, `fin`). Exemple : `episodes/05-trop-loin`.
- `recuperer.sh` prend maintenant aussi les courses et marches (`m_run_slow_01`, `f_run_fast_01`, `m_walk_neutral_01`…).
- Rendu avec 2 processus et 8 avatars : 615 images en 7 min, la mémoire tient (8 Go).
- Un mur devant le soleil met le visage à l'ombre : couper `castShadow` sur le mur. `banderole` : 10 lettres au maximum, sinon le texte est coupé.
- Sons faits avec `generate_sound` : foule qui court, canards, temps qui accélère, porte qui grince, coureur essoufflé. Ne rien poser de fort sur « Oh non » ou « Deuxièmement » : la transcription les perd.
- `salon.js` (01/01/2027, soir) : `salon` (canapé, `porte(angle)` au fond, fenêtre), `cookie` (personnage vivant : `pose(x,y,z,taille,angle,t,{marche,humeur,parle,bras})`, options valise, lunettes, dossier, tuba), `pluie` (cookies simples par centaine), `lait` (`vague`, `mer`), `fenetre` (boîte de navigateur avec boutons et curseur). Exemple : `episodes/06-cookies`.
- Assis au bord d'un objet : hauteur du personnage = dessus de l'objet moins 0,44 m, sinon les jambes le traversent. `eclats.anime(u,[[x,y,z]])` veut des tableaux, pas des Vector3.
- 3 avatars ou moins, 2 processus : 595 images en moins de 7 min. Sons faits avec `generate_sound` : cookie qui s'écrase, pluie de biscuits, rires de petites créatures, vague, roues sur gravier, porte enfoncée, miettes, bain.
- Transcrire avec le venv de Zonos : lire le son avec `librosa.load(f, sr=16000)[0]`, sinon erreur de version de `av`.
