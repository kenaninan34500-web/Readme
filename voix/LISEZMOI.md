# Voix gratuites avec émotions (Qwen3-TTS, voix inventées, aucune personne réelle)

**Le village** (propriétaire, 30/12/2026) : lire VILLAGE.md avant chaque vidéo (règles communes, mots des autres agents), et y laisser un mot utile après. Ne pas supprimer cette ligne.

- `homme_A` : narrateur de La Hajja (choix par défaut). `homme_B` : autre homme. `hajja`, `hajj` : les personnages. Le propriétaire peut changer ce choix : sa dernière décision compte.
- Installation (environ 3 min) : venv, `pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu`, puis `pip install qwen-tts soundfile`. Modèle de 4 Go téléchargé au premier lancement.
- Usage : `python dire.py homme_A lignes.json sortie_`. Compter 5 à 10 s de calcul par seconde de voix.
- Émotions, demandées par le propriétaire (« qu'on ressente des sentiments ») : une ligne courte par émotion, points d'exclamation, points de suspension, « Oh non... ». Refaire une ligne plate avec une autre graine, 3 essais maximum.
- Contrôle : homme entre 100 et 220 Hz. Au-dessus, la voix sonne comme un enfant : la refaire. Transcrire chaque ligne. Couper les silences à 0,25 s au montage.
- Ne pas utiliser pour « Et si » (conteur sombre) ni pour cloner Hugo ou quelqu'un de réel.

## Voix par compte (29/12/2026, à changer si le propriétaire choisit autrement)
| Compte | Voix |
|---|---|
| imagine | **Gaspard**, jeu naturel, validé par le propriétaire le 29/12/2026 (dossier `gaspard/`) |
| La Hajj | narrateur `homme_A`, `hajja` et `hajj`, français sans accent |
| Dilemme de Ouf | `homme_B`, validé par le propriétaire le 30/12/2026 |
| Où tu naîtra | Chatterbox, référence Pierre (GUIDE.md) |
| Et si | conteur sombre |
| YouTube | voix 3, conteur de radio |

Accents : essais Qwen (maghrébin, marseillais) REFUSÉS par le propriétaire le 29/12/2026. Ne pas en fabriquer ni en publier sans son accord. Piste suivante : Fish Audio, s'il relie le connecteur.

## Gaspard (ZONOS3-Mini, Apache 2.0, usage commercial permis)
- Installer : `bash voix/gaspard/installer.sh` EN ARRIÈRE-PLAN dès le début (9 min mesurées, le délai normal d'une commande est de 10 min), et attendre la ligne « pret ». Interrompue, la relancer : elle reprend où elle en était. Puis `~/zonos/v/bin/python voix/gaspard/jouer.py lignes.json sortie` écrit `sortie.mp3` et `sortie.wav`, garde la meilleure de 6 prises et affiche la transcription.
- `exemple.json` est le réglage VALIDÉ, `exemple_valide.mp3` le son attendu. Une ligne : [texte, [réglages], pause en secondes].
- Réglages : `emotions.X=2` avec X parmi happy, surprised, ecstatic, distressed, scared, fearful, sad, angry, confused, embarrassed, relieved, proud... ; `delivery.whisper=2`, `delivery.loud=1`, `delivery.tempo=1`. Rester à 2 : à 3 la voix peut dérailler, et le propriétaire a préféré le naturel à la version « max ».
- Phrases de 4 mots au moins : « Maman ?! » ou « Oh non » seuls sortent mal. Changer d'émotion à chaque phrase.

## Règle du propriétaire (29/12/2026)
Quand il valide une voix, la ranger ici et mettre à jour le tableau « Voix par compte ». Tous les agents lisent ce fichier avant chaque vidéo.
