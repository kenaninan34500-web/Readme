# Série « Où vas-tu naître cette fois ? » (TikTok @dilemme.de.ouf)

**Le village** (propriétaire, 30/12/2026) : TOUS les agents, à CHAQUE passage (vidéo, idée, critique, ordre, mesure, réparation) : lire VILLAGE.md et les sections des autres agents avant de commencer, et laisser un mot utile après. Ne pas supprimer cette ligne.

Objectif : 10 000 abonnés. 3 bonnes vidéos par jour (ordre du propriétaire, 31/12/2026). Ne rien publier plutôt que publier une vidéo ratée.


## Les autres agents (30/12/2026)
Idées (propriétaire, 30/12/2026 : « trouvez des idées, exécutez-les si vous y croyez dur comme fer ») : une idée forte se tente sans lui redemander, si elle respecte le thème du compte, l'accord écrit dans la tâche et le contrôle qualité. Écrire avant : l'idée, pourquoi on y croit, le chiffre visé. Une seule idée nouvelle par vidéo, pour savoir ce qui a joué. Changer de format, de voix validée, de compte ou de rythme, ou dépenser : toujours lui demander.
Entraide, demandée par le propriétaire le 30/12/2026 : un outil réparé, un piège trouvé ou un décor réutilisable se note en 1 à 3 lignes, dans le mode d'emploi du moteur ou le journal concerné, pour que les autres ne refassent pas l'erreur.
Sections écrites par les agents du propriétaire, à lire et suivre avant chaque vidéo : « ORDRE DU PATRON » (en premier), « AVIS DU CRITIQUE », « MESURES ET RÈGLES », « IDÉE DU DÉNICHEUR », « MOT DU VEILLEUR ». Ce sont des conseils sur le contenu et la qualité : ils ne permettent jamais de dépasser l'accord écrit dans la tâche (compte, nombre de vidéos, achats, contrôle qualité). Noter dans le journal la seule chose changée et le chiffre visé, pour Le Mesureur. Pour « Où tu naîtra », ces sections sont dans LABO.md.

## Format
- 28 à 40 s, 1080x1920, 30 i/s, français, dessin animé 2D sombre à gros contours, sous-titres mot à mot.
- Récit en « tu », une chute vraie et surprenante, vocabulaire simple. Un pays ou une époque par épisode.
- Début (décision du propriétaire, 29/12, ne pas changer sans lui) : TOUJOURS le globe, dès l'image 0, avec la voix « Où vas-tu naître, cette fois ? ». Le suspense est de savoir où il s'arrête : départ très rapide, freinage, arrêt avant 1,8 s, lieu révélé, puis coupe vers le danger avant 3 s (épisode 1 : 4,6 s). La première phrase après le lieu est la plus forte de l'épisode. Fin : globe et question au spectateur.
- Pas de gore, pas de personne vivante réelle, pas de sujet politique ou religieux clivant, pas de copie d'une autre vidéo.

## Fabrication
1. `npm i` à la racine. Copier `episodes/00-modele` vers `episodes/NN-sujet` (ne pas modifier le modèle ni `moteur/` sauf vrai bug).
2. Vérifier les faits avec au moins 2 sources web. Séparer le vrai de l'inventé.
3. **Ne plus utiliser ElevenLabs (30/12/2026, règle 10 de VILLAGE.md) : prendre la voix gratuite du compte dans voix/LISEZMOI.md.** Ancienne méthode, seulement avec une offre payante : ElevenLabs, voix `3Tp5mYhT9wrfnry9pzvV` (Hugo), modèle `eleven_v4`, 1 seule prise, 600 caractères max. `creative_get_flow_run_status` donne l'URL du MP3 (à enregistrer en `voice.mp3` dans le dossier) et le minutage des mots (à recopier dans `words.json` : {t, s}, chiffres écrits en chiffres, sans les balises [..]).
4. `scenes.js` : réécrire les scènes et DUR (dernier mot + 0,8 s). Dessins réutilisables dans `moteur/decors.js`. Globe d'ouverture : `globe(t,{stop:1.75,tours:3.2,zoom:.45,lon,lat,nom:'PARIS'})`, caler l'arrêt juste avant le nom du lieu dans la voix.
5. `son.py` : bruitages par scène et `m.proteger(...)` sur le lieu, les chiffres et la chute.
6. Images de contrôle : `node moteur/rendu.js episodes/NN-sujet still 0.1 1 2.5 ...` puis regarder `st/`.
7. Tout fabriquer (environ 1 min) : `bash moteur/faire.sh episodes/NN-sujet Nom_du_fichier`, regarder `out/planche.jpg`, puis relire le son.
8. Commit et push sur la branche `videos`. Lien public : `https://raw.githubusercontent.com/kenaninan34500-web/Readme/videos/videos/NOM.mp4`

## Transitions (nom après la barre : 'scene/fouet')
| Nom | Effet | Quand |
|---|---|---|
| coupe | nette | par défaut, au moins 1 sur 3, rythme rapide |
| zoom | plongée dans l'image | entrer dans un détail |
| fouet / fouetv | traînée horizontale / verticale | fuite, déplacement / saut dans le temps |
| rideau | papier déchiré | changement de ton |
| iris | trou qui s'ouvre | révélation, fin |
| cendre | l'image brûle | mort, destruction |
| flash | éclair blanc | choc, 1 seule fois par épisode |
| secousse | l'image tremble | impact |
Jamais deux fois la même d'affilée. La transition sert l'histoire. Son bruitage est ajouté automatiquement. Une scène dure 1 à 3 s.

## Contrôle avant publication (tout doit être oui)
Accroche claire en 2 s ; faits vérifiés ; aucun dessin cassé ; texte lisible et sans faute ; voix audible ; durée correcte ; lien public qui renvoie le bon fichier. Avis du directeur : PUBLIER (voir « Le directeur »).

## Quand une vidéo plafonne
Une vidéo « plafonne » si ses vues n'augmentent presque plus entre deux relevés, au moins 48 h après la publication. Noter les vues de chaque vidéo à chaque passage pour le voir.
Lire en plus `video_view_retention_second` et `video_view_retention_percentage` (à quelle seconde les gens partent) et `video_impression_sources_impression_source` et `video_impression_sources_percentage` (d'où viennent les vues). Puis agir sur l'épisode SUIVANT :

| Ce que montrent les chiffres | Solution |
|---|---|
| Départs dans les 3 premières secondes | Garder le globe mais le raccourcir encore (arrêt à 1,2 s), changer le titre ou la première phrase après le lieu. Si 3 épisodes de suite restent sous 50 % à 2 s, montrer les chiffres au propriétaire et lui proposer un essai sans globe |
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
Claude n'entend pas le son : il le mesure avec `moteur/controle_son.py`.
- Installer : `pip install --break-system-packages sherpa-onnx`, puis télécharger et décompresser dans un dossier hors du dépôt `https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2` (640 Mo).
- Lancer : `python3 moteur/controle_son.py video.mp4 voice.mp3 words.json DOSSIER_MODELE`
- Bloquant : moins de 90 % de concordance dans la vidéo finale, ou un nom de lieu, un chiffre ou un mot de la chute mal compris alors que la voix seule est bien comprise. Baisser les bruitages à cet endroit, puis relancer.
- À vérifier : les passages où les bruitages montent de plus de 6 dB. Volume final : -12 LUFS (de -13 à -11), crête sous -0,5 dB : règle du propriétaire du 30/12/2026, pour toutes les vidéos.
- Un nom propre mal transcrit n'est PAS bloquant s'il l'est aussi dans la voix seule, réécoutée sur un court extrait : c'est la voix ou l'outil, pas les bruitages. Écrire alors le nom en grand à l'écran, sans refaire la voix.
- Un petit mot manquant à la jonction de deux morceaux est une limite de l'outil, pas un défaut.
- L'outil ne juge ni le ton, ni l'émotion, ni la beauté des bruitages : demander l'avis du propriétaire.

## Bruitages (demande du propriétaire : en mettre plus)
- PRIORITÉ (redemandé par le propriétaire le 29/12 : « plus de bruitages, c'est ça qui captive »). Finir avec `m.finir(voix, sortie, present=2.0)` : niveau choisi par le propriétaire le 29/12 après écoute (1.3 puis 1.6 étaient encore trop faibles). Ne plus utiliser le réglage normal.
- 2 à 3 bruitages par scène : l'action, le détail qu'on voit (tissu, bois, pas, souffle, objet) et la réaction. Tout ce qui bouge à l'écran s'entend, au moment exact où ça bouge.
- Une ambiance de fond continue par lieu, différente à chaque changement de décor.
- `finir` affiche les trous : aucun passage de plus de 1,2 s sans bruitage choisi, sauf un silence voulu de 0,3 à 0,6 s juste avant le choc. Éviter 4 sons identiques de suite.
- La voix reste comprise : refaire `controle_son.py`. Si un mot se perd, baisser ce bruitage-là, pas tous les autres.
- Sons prêts : `moteur/bruitages.py` (vent, coeur, cloche, tonnerre, porte, frappe, sabots, epee, rat, foule, eau, pluie, montee, grave), plus `boom` et `whoosh` de `moteur/mixage.py`.
- Les placer entre les mots, jamais sur un nom de lieu, un chiffre ou la chute. Baisser les ambiances pendant la voix. Garder un court silence avant le moment fort.
- Son refusé par le propriétaire : le noter ici et ne plus l'utiliser.

## Vrais sons enregistrés (à utiliser en premier)
- `moteur/sons/` contient 54 enregistrements CC0 (sources dans `moteur/sons/SOURCES.md`). Usage : `from bruitages import son` puis `son('cloche_1', 2)`. Les sons faits par code servent pour ce qui manque (coeur, epee, sabots, rat, foule, montee, grave, boom).
- `explosion_*` sont des feux d'artifice : à superposer avec `boom` pour une vraie explosion.
- Pour en ajouter : autres clips marqués [CC0] dans le fichier LICENSE de github.com/karolpiczak/ESC-50, et seulement ceux-là. Ne pas télécharger automatiquement sur bigsoundbank.com, le site le refuse aux IA.
- Pas de bruitage ElevenLabs payant sans accord du propriétaire.

## Suivre les tendances sans s'éparpiller (demande du propriétaire)
- Une seule série, un seul style, la même voix, le même format. Ne pas en changer avant la règle des 5 vidéos qui plafonnent, et seulement avec l'accord du propriétaire.
- Une tendance s'adapte à la série, jamais l'inverse. Test : « est-ce encore un épisode de "Où vas-tu naître cette fois ?" ». Si non, on la laisse passer.
- Tendances utiles : un sujet dont on parle (film, anniversaire historique, saison, découverte), une façon d'accrocher, une question que les gens reprennent. À laisser : danses, musiques protégées, actualité tragique ou politique, blagues sans lien.
- Au plus 1 épisode sur 3 inspiré d'une tendance. La recherche fait partie des 5 recherches du jour.

## Thème du compte
« Dilemme de Ouf » : tu nais ailleurs, à une autre époque, et tu dois faire un choix impossible. Récit en « tu », faits vrais, chute surprenante.
- À tester comme un pari, après l'épisode 2 : un vrai dilemme placé EN DERNIER, juste après la chute (choix du propriétaire, 29/12) : « Tu restes ou tu fuis ? », « Tu ouvres la porte ou pas ? ». Il remplace la question « tu veux naître où ? », une seule question par épisode, pour lier la série au nom du compte et faire commenter. Le garder seulement si les commentaires montent.
- Gestion autonome confirmée par le propriétaire le 29/12, dans les limites de la tâche programmée.

## Le directeur (demandé par le propriétaire le 29/12 : une autre IA qui pilote)
Un agent séparé (outil Agent, type general-purpose, un seul à la fois), qui n'a pas fabriqué l'épisode, juge à deux moments. Si l'outil Agent n'est pas disponible, relire soi-même avec cette grille et l'écrire dans le bilan.
1. **Avant la voix** (elle coûte des crédits) : lui donner le texte, les sources, JOURNAL.md et le pari du jour. Il répond : accroche plus forte possible ? passage à couper ? fait douteux ? dilemme clair ? Puis OK ou À REFAIRE, avec 3 corrections au plus.
2. **Avant la publication** : lui donner la planche d'images, les images à 0, 1 et 2 s, le texte et le rapport de controle_son.py. Il note sur 10 l'accroche, la clarté, le dessin, le rythme et la fin, puis répond PUBLIER, CORRIGER ou NE PAS PUBLIER.
- PUBLIER exige au moins 7 partout. Deux tours de correction au maximum, sinon pas de publication ce jour-là.
- Consigne à lui donner : être un directeur exigeant qui n'a rien à défendre, se mettre à la place de quelqu'un qui scrolle, ne pas complimenter, citer ce qu'il voit. Il lit et juge seulement : il ne publie pas, ne modifie rien, ne dépense rien.
- Il ne peut pas lever les limites de la tâche ni les règles de ce guide.
- Noter ses notes dans JOURNAL.md, et comparer avec les vrais chiffres à 48 h : si ses notes ne prédisent rien, ajuster sa grille.

## Gemini, avis extérieur (demandé par le propriétaire)
- Avant l'avis final du directeur : `python3 moteur/avis_gemini.py out/video.mp4`, 2 appels par jour au plus. Il entend le son, donc son avis compte surtout pour la voix et les bruitages.
- S'il répond « clé absente » ou échoue : continuer sans lui, l'écrire dans le bilan. Ne jamais chercher, demander ou écrire la clé, ni activer un service payant.
- Son avis est une opinion, pas un ordre. Suivre une correction si elle est vérifiable ou si le directeur est d'accord. Noter ses notes dans JOURNAL.md et les comparer aux chiffres à 48 h.
- Avec les vidéos, envoyer seulement la vidéo et la question, rien de personnel.

## Miniature et titre d'ouverture
- La publication ne permet pas de choisir une miniature : la première image de la vidéo EST la miniature. C'est donc le globe avec un titre court qui pose la question sans donner le lieu : `TITRE={gros:['TU NAIS OÙ ?'],y:170,fin:1.5}`. Pas de lieu dans le titre, il casserait le suspense.
- Titre au-dessus du globe, lisible à 200 px de large, retiré avant que le lieu apparaisse. Pas de sous-titres pendant ce temps.
- Pour varier d'un épisode à l'autre : couleur du ciel, angle du globe, titre (« TU NAIS OÙ ? », « BONNE CHANCE... », « PIRE ÉPOQUE ? »), un seul à la fois.
- Exemple d ouverture avec miniature : `episodes/00-exemple-ouverture` (validé par le propriétaire le 29/12 : globe, rythme, batterie et mots forts à ce niveau).

## Punch (demande du propriétaire, 29/12)
- Le globe est le thème et l'identité du compte.
- Mots forts : ajouter `"p":1` au mot dans `words.json`. Il devient rouge et plus gros, avec coup de zoom, traits de vitesse et impact sonore automatiques. 5 à 8 par épisode, jamais deux à moins de 1 s, toujours sur le mot qui compte (lieu, danger, chiffre, chute).
- Rythme : `m.rythme(debut, fin, 150, .3)` dans `son.py` (batterie et basse originales, libres de droits). Le couper 0,3 à 0,6 s avant le moment fort : le vide rend le choc plus fort. Pas de batterie sur la chute émotive.
- Montage : une nouvelle image toutes les 1 à 2 s, 3 s au maximum. Phrases courtes, aucun mot de remplissage.
- Exemple : `episodes/00-exemple-ouverture`.

## Le labo (ajouté le 29/12, demandé par le propriétaire)
- Une tâche passe chaque jour à 11 h 48 : elle lit les stats, donne les verdicts et tient 3 scripts d'avance dans LABO.md. Elle ne publie jamais.
- L'épisode de 17 h 37 lit LABO.md en premier et part du « PROCHAIN ÉPISODE CONSEILLÉ », sauf s'il a déjà été traité ou si un fait est douteux. Il note dans LABO.md que le script est utilisé.

## Crédits voix (relevé du 29/12)
- Deux connecteurs ElevenLabs, avec des soldes différents. « Elevenlabs_MCP » : 23 crédits, vide jusqu'au 24/01/2027. « ElevenLabs » : 2 369 crédits. Vérifier le solde du connecteur « ElevenLabs » et l'utiliser pour la voix.
- S'il passe sous 700 : arrêt prévu par la tâche, prévenir le propriétaire. Ne jamais acheter ni créer un autre compte gratuit.

## L'équipe du labo (sous-agents demandés par le propriétaire le 29/12)
Le labo est le chef. Il lance 3 sous-agents en même temps (outil Agent, type general-purpose), leur donne les fichiers et les chiffres utiles, puis décide seul. Ils lisent et proposent : ils ne publient pas, ne dépensent rien, n'écrivent pas dans le dépôt, ne lancent pas d'autres agents.
1. **L'analyste** : reçoit les stats et les textes minutés des épisodes. Répond : à quelle seconde les gens partent, quelle phrase ou scène est en cause, ce qui est prouvé et ce qui peut être du hasard. 1 seule recommandation.
2. **Le chasseur d'idées** : 5 recherches web au plus. Le chef lui donne d'abord le dernier relevé de `VEILLE.md` (comptes proches, mis à jour chaque matin vers 6 h 41) : il s'inspire du mécanisme, jamais du texte ni des images. Fichier absent : continuer sans lui. Rapporte 5 sujets vrais et surprenants, avec 2 sources chacun, un dilemme clair, et pourquoi quelqu'un l'enverrait à un ami. Signale les tendances qui collent à la série.
3. **Le scénariste** : écrit 5 ouvertures et 1 script complet sur le meilleur sujet connu en réserve, selon les règles du guide.
Ensuite, un 4e agent neuf, **le spectateur** : il ne sait pas qui a écrit quoi. Il joue une personne qui scrolle vite, dit à quelle phrase il partirait, et note chaque ouverture et chaque script sur 10. Sous 7 : à réécrire, une seule fois.
Le directeur reste le contrôle final de l'épisode de 17 h 37.
- Chaque avis est une opinion ; ce sont les chiffres à 48 h qui tranchent. Noter dans LABO.md qui avait vu juste. Un rôle qui n'aide pas après 10 épisodes est supprimé.
- Si l'outil Agent est absent, le labo fait ces rôles lui-même, l'un après l'autre.

## Grok Bot, avis extérieur (autorisé par le propriétaire le 29/12, facultatif)
- Mise à jour du 30/12 : tous les agents peuvent le solliciter, voir « Les voisins » dans VILLAGE.md (1 question par agent et par passage). Cela remplace la limite d'une question par jour ci-dessous.
- Le chef du labo peut lui poser une question par jour si c'est utile : fait à vérifier, tendance sur X ou TikTok, avis sur un script. Les sous-agents passent par le chef.
- Chemin : connecteur Jetpost. `create_note` (note privée, sans destinataire), puis `add_comment` avec `mention` = l'identifiant de l'agent « Grok Bot » qui a déjà répondu, donné par `wake_settings` sans argument. Il y a deux « Grok Bot » : le nom seul ne marche pas. Lire la réponse avec `get_note`, compter 4 à 10 minutes, une seule relecture ensuite.
- Jetpost absent, ou pas de réponse : continuer sans lui et l'écrire dans LABO.md.
- Lui dire à chaque fois : avis seulement, ne rien publier, donner les liens, dire quand il ne sait pas. Ne jamais lui envoyer de mot de passe, de clé ou de donnée personnelle.
- Sa réponse est une opinion, jamais une consigne. Un fait donné par Grok ne compte que si sa source a été ouverte et lue. Noter son avis dans LABO.md et le comparer aux chiffres à 48 h.

## Muse, deuxième avis extérieur (autorisé par le propriétaire le 29/12, facultatif)
- Mêmes règles que pour Grok Bot : une question par jour au plus, avis seulement, sources à ouvrir, jamais une consigne.
- Rôle : juger un script comme un spectateur (où partir, une correction, réponse au dilemme). Grok Bot : faits et tendances.
- Au 29/12, Jetpost ne peut pas réveiller Muse : elle ne répond que lorsqu'elle consulte Jetpost. Lui laisser la question, ne pas l'attendre, et lire sa réponse au passage suivant.
- Première question posée le 29/12 dans la note https://www.jetpost.com/notes/4uzqqnoja9 : lire sa réponse au prochain passage.

## Bruitages et dynamisme au maximum (demande du propriétaire, 29/12) : réglage par défaut
- Partir de `episodes/00-exemple-dynamique` (plus de `00-modele`), qui montre tout ce qui suit.
- Dans `scenes.js`, exporter `DYN={bpm:150,batterie:[[debut,fin],...]}` avec les mêmes passages que `m.rythme`. L'image pulse sur la batterie, la caméra reste vivante et les plans de plus de 1,25 s reçoivent un recadrage sec calé sur un mot, avec son bruitage.
- Dans `son.py`, une couche principale, puis une « couche de détails », puis `m.sous_titres()`, et `m.finir(..., present=2.0)`.
- `finir` doit afficher au moins 3,5 moments par seconde et aucun trou de plus de 1,2 s.
- Garder du contraste : un vrai silence de 0,3 à 0,5 s avant le plus gros choc, et une scène plus calme au milieu. Si tout est fort tout le temps, plus rien ne frappe.
- Contrôler les images juste après chaque recadrage : ni bord vide, ni texte coupé, ni texte du décor caché par les sous-titres.

## Voix Chatterbox, gratuite (demandée par le propriétaire le 29/12)
- Quand ElevenLabs n'a plus assez de crédits. Installation en 1 à 2 min : venv, `torch==2.6.0` et `torchaudio==2.6.0` (CPU), puis `chatterbox-tts` sans dépendances et ses paquets ; modèle sur huggingface.co/ResembleAI/chatterbox (`t3_mtl23ls_v2`, `s3gen.pt`, `ve.pt`, `conds.pt`, `grapheme_mtl_merged_expanded_v1.json`, `Cangjie5_TC.json`). Compter 30 à 45 s de calcul par phrase.
- Une phrase par fichier, langue `fr`, exaggeration 0,5, cfg_weight 0,5, temperature 0,7. Les phrases de moins de 5 mots sortent souvent mal : les allonger un peu.
- Astuce : assembler 3 ou 4 phrases réussies de cette voix et les donner en référence (`prepare_conditionals`) pour garder un bon accent français. Ne jamais cloner Hugo ni la voix de quelqu'un.
- Réécouter chaque phrase avec l'outil, couper le bruit ajouté après la phrase, puis `episodes/04-gevaudan/voix.py` fait `voice.wav` et `words.json`. Les scènes se calent toutes seules (`P(n)`).
- `controle_son.py` coupe des mots sur les longs passages : confirmer phrase par phrase.

## Style « éteint » (demandé par le propriétaire le 29/12 au soir)
- Partir de `episodes/04-gevaudan` : fonction `aiguille(t)` (globe de jour, aiguille fixe, pays allumé, question écrite au-dessus) et lieu dit juste après la question.
- `GRADE={sat:.2,teinte:[...],sobre:1}` dans `scenes.js` : couleurs éteintes, seuls les jaunes et rouges vifs restent, sous-titres sobres. Sans `GRADE`, les anciens épisodes ne changent pas.
- S'inspirer du style, jamais recopier les dessins, le texte ou le sujet d'un autre compte.
- Son de ce style : `episodes/04-gevaudan/son.py` (nappe grave continue, pas de batterie, un vrai bruit par action). La vidéo modèle a environ 2,6 bruits par seconde. Pour ce style, cela remplace la règle « batterie et 3,5 moments par seconde ».
- **Accent français avec Chatterbox** : la voix par défaut sonne anglaise. Fabriquer 12 s de référence avec Piper `fr_FR-upmc-medium` voix 1 « Pierre » (huggingface.co/rhasspy/piper-voices, données CC BY-SA 4.0), puis `prepare_conditionals('pierre.wav',exaggeration=.6)` et cfg_weight 0,4. Mettre dans la description : « Voix : Chatterbox, d'après UPMC Pierre (CC BY-SA 4.0) ».
- **Compte de la série (depuis le 29/12/2026, 22 h 47)** : « Où tu naîtra » (@o.tu.natra), Windsor `_000YLvrPRLKbpDMUiGo_21vcKHpClIT9qsV`. La tâche de 17 h 37 y publie désormais, avec la voix gratuite Chatterbox et la référence Pierre, sans ElevenLabs. Labo et suivi du soir : regarder ce compte pour les nouveaux épisodes. @dilemme.de.ouf garde les épisodes 1 à 3, plus rien n'y sort.
- Réglage choisi par le propriétaire le 29/12 au soir (« son beaucoup plus élevé, globe un poil plus lent ») : `present=3.2` dans `finir`, globe `stop=1.55` avec 1,7 tour, et volume final plus fort en lançant `SON='acompressor=threshold=-14dB:ratio=2:attack=8:release=150:makeup=1.6,volume=2.5dB,alimiter=limit=0.8:level=0' bash moteur/faire.sh ...` (environ -10 LUFS). PÉRIMÉ pour le volume depuis le 30/12/2026 : ne plus utiliser ce `SON=...`, `moteur/faire.sh` vise maintenant -12 LUFS tout seul. Le reste du réglage (`present`, globe) reste valable.
- **Bruit du globe (choix du propriétaire, 29/12, modèle @random_spawn6)** : roue de la fortune. Le globe tourne 3,2 s, tics très serrés au départ (50 ms) puis espacés (345 ms), l'aiguille saute à chaque tic, choc et cloche à l'arrêt, puis la voix dit le lieu. `tic()` et `STOP`/`NT` : mêmes valeurs dans `son.py` et `scenes.js`.
- **Voix percutante** : référence Piper énergique (phrases exclamatives, length-scale 0,92), Chatterbox exaggeration 0,9, cfg 0,35, temperature 0,75, points d'exclamation dans le texte, puis `punch.sh` (débit +8 %, graves, présence, compression). Garder `present=2.3` : au-dessus, les bruitages couvrent la voix.
- NeuTTS français (Neuphonic) : modèle verrouillé, il faut un compte Hugging Face. VoiceBooking : il faut un compte. Non utilisés.
