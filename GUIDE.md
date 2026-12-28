# Série « Où vas-tu naître cette fois ? » (TikTok @dilemme.de.ouf)

Objectif : 10 000 abonnés. Une bonne vidéo par jour au maximum. Ne rien publier plutôt que publier une vidéo ratée.

## Format
- 28 à 40 s, 1080x1920, 30 i/s, français, dessin animé 2D sombre à gros contours, sous-titres mot à mot.
- Récit en « tu », une chute vraie et surprenante, vocabulaire simple. Un pays ou une époque par épisode.
- Début (règle du 29/12, à garder tant que les chiffres ne la contredisent pas) : le danger ou l'image la plus forte dès la 1re seconde, globe en éclair (1 s max) avec le nom du lieu, histoire lancée avant 2 s. Le globe long de l'épisode 1 (4,6 s) est abandonné. Fin : globe et question au spectateur.
- Pas de gore, pas de personne vivante réelle, pas de sujet politique ou religieux clivant, pas de copie d'une autre vidéo.

## Fabrication
1. Copier le dernier dossier de `episodes/` vers un nouveau (`02-...`). `scenes.js` contient les scènes, à réécrire ; garder `globe`, `man`, `house`, `puffs`, etc. Changer coordonnées et nom du lieu dans `globe`.
2. Vérifier les faits avec au moins 2 sources web. Séparer le vrai de l'inventé.
3. Voix : ElevenLabs, voix `3Tp5mYhT9wrfnry9pzvV` (Hugo), modèle `eleven_v4`, 1 seule prise, texte de 600 caractères max. `creative_get_flow_run_status` donne l'URL du MP3 et le minutage de chaque mot (à recopier dans `words.json` : {t, s}).
4. Dans le dossier : `npm i @napi-rs/canvas d3-geo@2 world-atlas topojson-client`, `mkdir -p st out`, MP3 dans `voice.mp3`.
5. `node render.js still 1 5 9` écrit des images de contrôle dans `st/` : les regarder avant le rendu complet. Adapter DUR (render.js), N et les temps (mix.py).
6. `python3 mix.py`, puis `node render.js DEBUT FIN out/x.mp4` en 2 moitiés, concat, et ajout du son (`-c:v copy`, loudnorm I=-14). Voix au moins 1,5 dB au-dessus des bruitages partout.
7. Copier la vidéo dans `videos/`, commit et push sur la branche `videos`. Lien public : `https://raw.githubusercontent.com/kenaninan34500-web/Readme/videos/videos/NOM.mp4`

## Contrôle avant publication (tout doit être oui)
Accroche claire en 2 s ; faits vérifiés ; aucun dessin cassé ; texte lisible et sans faute ; voix audible ; durée correcte ; lien public qui renvoie le bon fichier.

## Quand une vidéo plafonne
Une vidéo « plafonne » si ses vues n'augmentent presque plus entre deux relevés, au moins 48 h après la publication. Noter les vues de chaque vidéo à chaque passage pour le voir.
Lire en plus `video_view_retention_second` et `video_view_retention_percentage` (à quelle seconde les gens partent) et `video_impression_sources_impression_source` et `video_impression_sources_percentage` (d'où viennent les vues). Puis agir sur l'épisode SUIVANT :

| Ce que montrent les chiffres | Solution |
|---|---|
| Départs dans les 3 premières secondes | Commencer par le moment le plus fort ou une phrase choc, globe raccourci à 1 s |
| Chute à une seconde précise | Trouver la scène en cause, la couper ou la remplacer |
| Bonne rétention, peu de partages et commentaires | Sujet plus surprenant, question finale plus facile à répondre |
| Presque aucune vue « Pour toi » | Vérifier que la vidéo est publique et la signaler au propriétaire ; changer sujet, description et hashtags |
| Bonnes vues, peu d'abonnés | Annoncer le prochain épisode à la fin |
| 3 vidéos de suite plafonnent au même niveau | Changement plus net : autre style d'accroche, durée ou type d'histoire |
| 5 vidéos de suite plafonnent malgré cela | Ne pas publier, proposer au propriétaire 2 nouveaux formats |

Écrire dans le journal : blocage constaté, cause probable, solution testée, puis résultat. Ne pas répéter une solution qui a échoué 2 fois.
Interdit : acheter des vues ou des abonnés, supprimer puis republier la même vidéo, titres mensongers.

## Auto-évaluation (à chaque passage)
1. **Verdict sur chaque vidéo de plus de 48 h**, une seule fois, dans JOURNAL.md : ÇA VA / MOYEN / ÇA NE VA PAS, avec le chiffre qui le justifie. Comparer à la médiane des épisodes précédents, pas à une impression. Repères de départ, à ajuster avec nos données :
   - part regardée (temps moyen / durée) : moins de 25 % ça ne va pas, 25 à 45 % moyen, plus de 45 % ça va ;
   - abonnés gagnés pour 1 000 vues : moins de 2 ça ne va pas, 2 à 8 moyen, plus de 8 ça va.
   Moins de 200 vues : écrire « pas assez de données », pas de verdict.
2. **Pari avant publication** : écrire ce qui change, le chiffre qui devrait bouger et de combien.
3. **Résultat du pari** à 48 h : gagné, perdu ou pas clair.
4. **Règles** : une leçon devient une règle du guide après 2 paris gagnés dans le même sens. Une règle contredite 2 fois est retirée. Noter la date et la raison.
5. **Sévérité** : dire franchement quand un épisode est raté, y compris si l'erreur vient de l'écriture, du dessin ou du son. Ne jamais embellir un chiffre.
6. L'avis du propriétaire passe avant ces règles pour le style.

## S'inspirer des autres
- Une fois par semaine (le lundi, ou au premier passage si INSPIRATIONS.md n'a aucune veille de moins de 7 jours) : 3 recherches web maximum sur les comptes et formats qui marchent (POV historique, légendes, histoires racontées en « tu », France d'abord). Le fil TikTok n'est pas accessible : se fier aux pages publiques, et noter la source et la date.
- Pour chaque exemple, noter dans INSPIRATIONS.md : compte, vues par rapport aux abonnés, accroche, rythme, type de chute, et ce qu'on peut en tirer. Un exemple qui dépasse largement son nombre d'abonnés vaut plus qu'un gros compte.
- Reprendre un mécanisme à la fois (accroche, structure, rythme), et le tester comme un pari.
- Ne jamais copier un texte, une image, un personnage, une voix ou un montage. Sujet déjà vu ailleurs : autre angle, autre personnage, autre chute.
- Les références envoyées par le propriétaire passent en premier.

## Rentabilité (règles vérifiées le 29/12/2026)
TikTok Creator Rewards : 18 ans, compte personnel, pays éligible (France incluse), 10 000 abonnés, 100 000 vues sur 30 jours, et seules les vidéos originales de PLUS D'UNE MINUTE rapportent. Tarif non publié par TikTok ; ordre de grandeur rapporté : 0,40 à 1 $ pour 1 000 vues qualifiées.
- **Phase 1, trouver ce qui marche** (maintenant) : 25 à 35 s. But : dépasser 45 % de la vidéo regardée.
- **Phase 2, préparer la rémunération** : dès que 3 épisodes de suite dépassent 45 %, ou à 5 000 abonnés, tester 1 épisode sur 3 entre 62 et 75 s. Garder le format long seulement si le temps moyen regardé augmente.
- **Phase 3, rémunération active** : épisodes de 62 à 75 s en priorité, prévenir le propriétaire dès que les seuils sont atteints, c'est à lui de s'inscrire.
- Un épisode long coûte environ 1 200 crédits voix : vérifier le solde avant, et ne pas remplir pour atteindre la minute.
- Le forfait gratuit ElevenLabs n'inclut pas la licence commerciale : signaler au propriétaire de passer au forfait payant AVANT la phase 3.
- Bilan chaque dimanche dans le journal : vues, abonnés, crédits utilisés, coût pour 1 000 vues, abonnés gagnés par épisode.

## Relecture du son (obligatoire avant publication)
Claude n'entend pas le son : il le mesure avec `controle_son.py`.
- Installer : `pip install --break-system-packages sherpa-onnx`, puis télécharger et décompresser dans un dossier hors du dépôt `https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2` (640 Mo).
- Lancer : `python3 controle_son.py video.mp4 voice.mp3 words.json DOSSIER_MODELE`
- Bloquant : moins de 90 % de concordance dans la vidéo finale, ou un nom de lieu, un chiffre ou un mot de la chute mal compris alors que la voix seule est bien comprise. Baisser les bruitages à cet endroit, puis relancer.
- À vérifier : les passages où les bruitages montent de plus de 6 dB. Volume final visé : -14 LUFS (de -15 à -13).
- Un petit mot manquant à la jonction de deux morceaux est une limite de l'outil, pas un défaut.
- L'outil ne juge ni le ton, ni l'émotion, ni la beauté des bruitages : demander l'avis du propriétaire.

## Bruitages (demande du propriétaire : en mettre plus)
- Au moins un bruitage par scène, calé sur ce qu'on voit, plus une ambiance de fond par lieu. Viser 1 bruitage toutes les 1 à 1,5 s.
- Sons prêts : `bruitages.py` (vent, coeur, cloche, tonnerre, porte, frappe, sabots, epee, rat, foule, eau, pluie, montee, grave), plus ceux de `mix.py` (boom, whoosh, crash, fire, step, scrape...).
- Les placer entre les mots, jamais sur un nom de lieu, un chiffre ou la chute. Baisser les ambiances pendant la voix. Garder un court silence avant le moment fort.
- Son refusé par le propriétaire : le noter ici et ne plus l'utiliser.

## Vrais sons enregistrés (à utiliser en premier)
- `sons/` contient 54 enregistrements CC0 (sources dans `sons/SOURCES.md`). Usage : `from bruitages import son` puis `son('cloche_1', 2)`. Les sons faits par code servent pour ce qui manque (coeur, epee, sabots, rat, foule, montee, grave, boom).
- `explosion_*` sont des feux d'artifice : à superposer avec `boom` pour une vraie explosion.
- Pour en ajouter : autres clips marqués [CC0] dans le fichier LICENSE de github.com/karolpiczak/ESC-50, et seulement ceux-là. Ne pas télécharger automatiquement sur bigsoundbank.com, le site le refuse aux IA.
- Pas de bruitage ElevenLabs payant sans accord du propriétaire.
