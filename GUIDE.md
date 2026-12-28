# Série « Où vas-tu naître cette fois ? » (TikTok @dilemme.de.ouf)

Objectif : 10 000 abonnés. Une bonne vidéo par jour au maximum. Ne rien publier plutôt que publier une vidéo ratée.

## Format
- 28 à 40 s, 1080x1920, 30 i/s, français, dessin animé 2D sombre à gros contours, sous-titres mot à mot.
- Récit en « tu », une chute vraie et surprenante, vocabulaire simple. Un pays ou une époque par épisode.
- Début : globe qui tourne et « Où vas-tu naître, cette fois ? ». Fin : globe et question au spectateur.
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
