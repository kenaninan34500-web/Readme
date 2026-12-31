# Le Veilleur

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
