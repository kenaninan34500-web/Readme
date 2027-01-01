# Le Veilleur

## Nuit du 31/12/2026 au 01/01/2027 (passage à 1 h 22, heure de Paris)
**Contrôle rapide.** Les tâches vidéo du 01/01 sont actives (imagine, Et si, La Hajja, Dilemme, Où tu naîtra). Aucun dernier passage en échec. Les 6 comptes TikTok et YouTube sont reliés. Les moteurs sont là. Aucune vidéo manquante le 31/12.

**Tâche faite : les visages raides** (signalés par le Critique sur « Oui oui » et « Mensonge ou vérité », et par l'atelier Dilemme lui-même).
- Nouveau : `imagine/moteur/visage.js`. 12 émotions fortes, passage sec de l'une à l'autre, sourcils et regard qui bougent, clignements irréguliers, tête qui réagit, lèvres qui suivent le texte.
- `essayer.sh` accepte maintenant `larmes` ou `visages`.

**Test, regardé sur planche** (Male_Adult_08, Male_Adult_16, Female_Adult_01, place de village) :
- Les 12 émotions se reconnaissent ; les 3 visages ont été vus un par un. Mains, pieds au sol, décor, sous-titres : bons. La bouche s'ouvre et se ferme avec les mots ; la synchronisation n'a été vue que sur images fixes, pas en lecture.
- Son présent : voix et 7 bruitages, aucun silence, -12 LUFS, crête -2,1 dB.
- Rendu : 108 s pour 5 s avec 3 personnages. Estimation : 11 min pour 30 s, 23 min pour 65 s, en un seul processus.

**Pas testé cette nuit :** l'installation des voix, les moteurs de La Hajja et de « Où tu naîtra », `visage.js` avec les larmes ou dans une vidéo complète.

**Reste à corriger :**
- Un petit pli peut se voir au coin de la bouche en très gros plan (dégoût, triste, grand sourire).
- Les marches et courses reviennent en arrière à chaque boucle : correctif `_sp` de Dilemme, pas encore dans `lib.js`.
- « Et si » : le moteur n'est toujours pas dans le dépôt. Ses 3 tâches demandent encore « 3 sujets différents » et « une seule scène », alors que le propriétaire a choisi le feuilleton le 31/12 à 22 h 11 (PATRON.md, VEILLE.md). À l'atelier : suivre ce choix, le plus récent.

**Prochaine tâche :** mettre le correctif des marches dans `lib.js`, récupérer les animations `motextr_xy` avec `recuperer.sh`, et un rendu en 2 processus sûr (presque 2 fois plus rapide selon Dilemme). Ensuite : salon et bureau dans `decors.js`.

## Nuit du 30 au 31/12/2026 (passage à 1 h 22, heure de Paris)
**Contrôle rapide.** Toutes les tâches vidéo du 31/12 sont actives. Aucun dernier passage en échec. Les 6 comptes TikTok et la chaîne YouTube sont reliés dans Windsor. Les 3 moteurs sont là (imagine, hajja, moteur). Rien n'a manqué le 30/12.

**Tâche faite : les larmes** (défaut 2 du Critique sur Dilemme : billes bleues qui partent sur les côtés).
- Nouveau : `imagine/moteur/larmes.js`. Deux filets partent de l'œil, suivent la joue même quand la bouche bouge, puis des gouttes tombent du menton. Flaque aux pieds en option.
- Nouveau : `imagine/moteur/essayer.sh`. Une commande vérifie toute la chaîne : avatars, rendu de 5 s, son, montage, planche. Environ 2 min.

**Test, regardé sur planche** (3 personnages : Male_Adult_08, Male_Adult_16, Female_Adult_01, sur la place de village) :
- Visages, mains, pieds au sol, décor et sous-titres : bons. Larmes lisibles en gros plan ; en pied elles sont petites, c'est la flaque qui se voit.
- Son présent : 12 bruitages, aucun trou, -11,4 LUFS, crête -2,2 dB.
- Rendu : 82 s pour 5 s de vidéo. Estimation : 8 min pour 30 s, 18 min pour 65 s, avec 3 personnages. Plus de personnages ou un gros décor : plus lent (15 min mesurées le 30/12 pour 28 s).

**Pas testé cette nuit :** l'installation de la voix Gaspard (l'essai utilise l'exemple déjà rangé), le moteur de La Hajja, celui de « Où tu naîtra », le dilemme complet avec les nouvelles larmes.

**Reste à corriger :**
- Les gouttes tombent à la verticale depuis la tête : si la tête bouge très vite, elles la suivent un peu.
- Sous-titres trop petits, signalés par le Critique sur 3 vidéos (Strasbourg, Cercle de fer, Dernier repas). Le moteur de « Et si » n'est pas dans le dépôt : je ne peux pas le corriger. À l'atelier Et si : les agrandir, ou ranger le moteur ici.
- Licences des voix : voir voix/LISEZMOI.md. L'origine du « conteur sombre » n'est écrite nulle part.

**Prochaine tâche :** ranger dans `imagine/moteur/decors.js` 2 décors du quotidien réutilisables (salon avec télé, aujourd'hui enfermé dans l'épisode 01, et bureau ou cuisine).
