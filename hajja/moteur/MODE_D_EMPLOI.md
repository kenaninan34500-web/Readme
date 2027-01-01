# Moteur de La Hajja : mode d'emploi

Tout ce qui fabrique les vidéos 3D cartoon de La Hajja : personnages, décors, effets, musique et bruitages. Rien n'est filmé ni téléchargé, tout est dessiné et synthétisé par le code. Format 1080 × 1920, 30 images/s.

## Ce qu'il y a dedans

| Fichier | Contenu |
|---|---|
| `lib.js` | Base du dessin animé : ombres nettes, contours noirs, bras articulés, formes, textures |
| `chars.js` | **La Hajja**, le roi Blorg, les petits aliens, et : boîte en plastique, sac à main, plateau, théière, louche, cocotte-minute |
| `decors2.js` | **Renardo** (renard voleur), babouche, boîte à gâteaux, boîte à couture, moto |
| `decors3.js` | **Le hajj**, sacs, sac des sacs, caddie, poubelle, vélo, camion-poubelle, voiture de police, journal, explosion |
| `sets.js` | Décors : cuisine, rue, espace, palais alien |
| `decors2.js` | Décors : Paris, salon, train, avion, pôle Nord, globe |
| `decors3.js` | Décors : décharge, marché, escalier |
| `sons.py` | Instruments (darbuka, oud, ney, cuivres), une trentaine de bruitages, mixage |
| `voix.py` | Cale les voix sur les images et fait bouger les lèvres |
| `render.mjs` | Fabrique les images |
| `planche.sh` | Contrôle rapide : quelques instants réunis sur une image |
| `faire.sh` | Fabrique la vidéo finale |

Dans `episodes/`, chaque dossier contient : `tl.py` (texte, sous-titres, minutage), `scenes.js` (les plans), `mix.py` (musique et bruitages placés sur l'histoire), `voix.json` (effets de voix, si besoin), et `tl.json` / `env.json` (calculés).

- `01-tupperware` : aliens et couscous, 78 s
- `02-babouche` : Renardo et la babouche, 63 s
- `03-sac-des-sacs` : le hajj et la Hajja, 59 s
- `05-on-y-va` : les au revoir sans fin, 63 s. **Le plus complet, à copier pour un nouvel épisode** : décor de l'entrée avec porte qui s'ouvre (`En`), voiture du hajj, neige, toiles d'araignée, confettis, tour de boîtes, bulles « BLA BLA », badge « ÉTAPE », bouton « S'ABONNER ». Le minutage vient de `mots.json` (mêmes noms de fichiers que dans `tl.py`)
- `06-addition` : la bagarre pour payer, 63 s. Décor du restaurant (`decor.js` : table, caisse, toilettes, lanternes), ticket qui se déchire, billets, portefeuilles. Écrire les plans dans `plans.js`, puis `python3 gen.py` fabrique `scenes.js` à partir de l'épisode 5. `rch()` pose une main sur un point du décor, `fx.notab` laisse la table dans le flou
- `07-allo` : le téléphone, 62 s. Salon avec fenêtre ouverte sur l'immeuble d'en face (`decor.js` : fenêtres qui s'allument, voisins, boulanger, rideaux, verres qui explosent), la cousine Fatma (`cousine.js`), téléphone, casques de chantier, ondes de cri `fx.cri`, bouton `fx.btn`. `lk()` recule la caméra de 22 %. `python3 gen.py` fabrique `scenes.js` à partir de l'épisode 6
- `08-chauffage` : l'enquête, 63 s. Nuit d'hiver (`decor.js` : thermostat géant avec trace de babouche, radiateur, rideau de fer, neige, lampe d'interrogatoire), salon tropical de Fatma (`Fa`), facture qui se déroule, loupe, valises, bonnet, écharpes. `En.etat(T,{n:19,dark:1,shut:1})` règle le nombre, la nuit et le rideau. `python3 gen.py` part de l'épisode 7. Attention : un mot cherché avec `at()` ou `ck()` prend le premier sous-titre de toute la vidéo qui le contient
- `09-pas-faim` : la plante qui mange, 69 s. Patio au soleil avec table ronde (`decor.js` : `Pt`), plante avec visage et mains (`pl.pose(T,{x,z,h,s,eye,mo,lx,ly,sv})` : `h` hauteur, `s` taille), jet de couscous `jet(k,A,B)`, assiette `aT(quantité)`, marmite, louche, casquette séparée `cap2`. `assemble.py` règle aussi la hauteur de Renardo et de la plante. `python3 sh.py NOM plan:.3:.8` : planche de contrôle par nom de plan. `python3 gen.py` part de l'épisode 8

## Installer (une fois)

Il faut Node, Python et ffmpeg.

```
cd hajja/moteur
npm install
npx playwright install chromium      # inutile si Playwright est déjà installé ; dans ce cas, effacer node_modules/playwright* (mauvaise version sinon)
pip install -r requirements.txt
```

## Refaire un épisode

Les voix ne sont **pas** dans le dépôt. Mettre les MP3 dans `episodes/NOM/voix/` (dossier ignoré par git), puis :

```
./faire.sh 03-sac-des-sacs N=voix/hugo.mp3 H=voix/hajja.mp3 J=voix/hajj.mp3
```

La vidéo sort dans `episodes/NOM/out/final.mp4`. Compter environ 20 minutes sur 2 processeurs. Les minutages correspondent aux voix d'origine : avec une nouvelle prise, il faut les refaire.

Lettres : `N` narrateur, `H` Hajja, `J` hajj. `K` (roi) et `R` (Renardo) sont tirées de la voix du narrateur, rendue plus grave ou plus aiguë.

## Voix utilisées (ElevenLabs, modèle `eleven_v4`)

| Rôle | Voix | Identifiant |
|---|---|---|
| Narrateur, roi, Renardo | Hugo – Punchy French Creator | `3Tp5mYhT9wrfnry9pzvV` |
| La Hajja | Grandma Clo – Warm Storyteller | `EMuO6fFLrXKOryHzij6K` |
| Le hajj | Voix grand père (aussi affichée « Peter ») | `t4fHUMAMZxaaV2inHOnb` |

Offre gratuite : écrire « Voix : ElevenLabs (elevenlabs.io) » dans la description, et vérifier leurs conditions avant de monétiser. Générer **une voix à la fois** : lancées ensemble, elles sont souvent refusées (« busy »). Une vidéo coûte environ 1 050 à 1 650 crédits.

## Faire un nouvel épisode

1. **Copier le plus récent** : `cp -r episodes/03-sac-des-sacs episodes/04-nom`. Il contient les effets les plus complets.
2. **Écrire le texte** dans `tl.py`, liste `L` : nom du plan, personnage, durée, sous-titres, pause. Le texte entre barres `|` est en couleur. Sans `times.py`, les durées sont provisoires : on peut dessiner avant d'avoir les voix.
3. **Générer les voix** et relever le début et la fin des mots (la transcription ElevenLabs les donne). Les mettre dans `times.py`, puis lancer `python3 tl.py` depuis le dossier de l'épisode.
4. **Dessiner les plans** dans `scenes.js`, objet `Sc` : une fonction par plan, du même nom que dans `tl.py`. Elle reçoit `t` (temps dans le plan), `d` (durée), `u` (0 à 1), `T` (temps total) et renvoie le décor.
5. **Contrôler** : `./planche.sh 04-nom essai 6 1 5 9.5 14 22 30`, puis regarder l'image. Ne lancer le rendu complet que quand tout est bon.
6. **Placer les sons** dans `mix.py` : `o('plan')` donne le début d'un plan, `ck('mot')` celui d'un sous-titre.
7. **Lancer `faire.sh`.** Miniature : fonction `mini1` en bas de `scenes.js`, puis `node render.mjs 04-nom m` (sort dans `out/mini.png`).

### Les commandes de base d'un plan

```js
bonjour(t,d,u,T){
  use(K,[],[ha.root]);                  // décor, objets du fond, objets nets devant
  day();                                // lumière de jour dans la cuisine
  hx(T,{eye:.6,ba:-.8,sm:.3},[0,0,.6]); // la Hajja : expression puis position
  ha.R.set([-.5,1.1,.8],null,{curl:.2});// main droite
  look([0,1.6,5],[0,1.45,.6],38);       // caméra, point visé, angle
  fx.split='dof';fx.amt=.5;             // fond flou
  return K}
```

- **Décors (épisode 3) :** `K` cuisine, `R` rue, `Pa` Paris, `Sa` salon, `Gl` globe, `Du` décharge, `Ma` marché, `St` escalier, `Bl` explosion
- **Expressions :** `eye` ouverture (ou `'happy'`), `by` sourcils hauts/bas, `ba` colère (−1) ou inquiétude (+1), `sm` sourire, `mo` bouche, `lx`/`ly` regard, `sweat` sueur (hajj)
- **Effets `fx` :** `split` `'dof'` flou ou `'zoom'` vitesse, `speed`, `impact`, `clock` compte à rebours, `num`, `arrow`, `holy` rayons, `hearts`, `toc`, `vig`, `flash`. `sk` fait trembler la caméra

## À garder en tête

- **Personnages originaux.** Ne pas les rapprocher de ceux d'autres comptes. Le hajj a une casquette à carreaux, une moustache et une veste bleue.
- **La Hajja ne change pas :** foulard corail à fleurs, lunettes jaunes, robe turquoise. Humour tendre, jamais moqueur envers la religion ou les origines.
- **Doigt levé :** le regarder sur la planche, il peut passer pour un doigt d'honneur. En cas de doute, main ouverte.
- **Sous-titres** vers le milieu bas : le visage et l'action doivent rester au-dessus.
- **Une image forte dès la première seconde**, et une fin qui ramène au début.
- **À la publication :** activer « contenu généré par IA ».

Police : Poppins (licence libre OFL). 3D : three.js (licence MIT).
