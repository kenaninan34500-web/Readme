# Vidéo 3D avec humains réalistes (atelier imagine, 30/12/2026)
**Temps mesuré la première fois :** 55 min, dont construction du moteur. **Objectif maintenant :** 35 min (estimation).

## Ordre qui fait gagner du temps
1. Dès la première minute, en arrière-plan : `bash voix/gaspard/installer.sh` (9 à 10 min). En même temps : `cd imagine/moteur && npm i && bash recuperer.sh` (moins de 1 min).
2. Pendant l'installation : écrire l'histoire, copier `imagine/episodes/01-oui-oui`, dessiner les plans. Sans voix, `temps.py` invente des durées : les images de contrôle marchent déjà.
3. Compter les secondes AVANT de fabriquer la voix : viser 22 s de paroles pour une vidéo de 28 s. La première version faisait 40 s, il a fallu tout refaire.
4. Voix, puis `prep.py`, `temps.py`, planche de contrôle, corrections, et seulement après le rendu complet (13 min).
5. Écrire `mix.py` et le journal pendant le rendu.
6. Retouche : effacer seulement les images concernées et relancer `rendu.mjs` (1 à 2 min au lieu de 13).

## Pièges
- Deux rendus à la fois, ou une transcription pendant le rendu : mémoire pleine, le rendu s'arrête.
- Regarder au moins 3 images par plan : un défaut qui grandit ne se voit pas sur une seule.
- Bulle de BD : la pointe va à côté du visage, pas dessus. Sous-titres sous le menton.
- Ne pas mélanger un `os` tourné à la main et une pose figée : passer par `tete()`, qui remet la pose à zéro.

## Déjà prêt
Place de village, foule, confettis, banderole, casque, fusée, cabine, télé avec bandeau d'info, voiture, arbres. Un décor nouveau se range dans `decors.js`.
