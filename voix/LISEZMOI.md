# Voix gratuites avec émotions (Qwen3-TTS, voix inventées, aucune personne réelle)

**Le village** (propriétaire, 30/12/2026) : TOUS les agents, à CHAQUE passage (vidéo, idée, critique, ordre, mesure, réparation) : lire VILLAGE.md et les sections des autres agents avant de commencer, et laisser un mot utile après. Ne pas supprimer cette ligne.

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
| La Hajj | **la Hajja et le hajj : voix Gemini avec accent maghrébin, validées par le propriétaire le 30/12/2026** (dossier `lahajj/`) ; narrateur `homme_A` |
| Dilemme de Ouf | `homme_B`, validé par le propriétaire le 30/12/2026 |
| Où tu naîtra | Chatterbox, référence Pierre (GUIDE.md) |
| Et si | conteur sombre |
| YouTube | voix 3, conteur de radio |

Accents : les essais QWEN (maghrébin, marseillais) sont REFUSÉS par le propriétaire le 29/12/2026. Ne pas en fabriquer ni en publier sans son accord. Piste suivante : Fish Audio, s'il relie le connecteur.

## Gaspard (ZONOS3-Mini, Apache 2.0, usage commercial permis)
- Installer : `bash voix/gaspard/installer.sh` EN ARRIÈRE-PLAN dès le début (9 min mesurées, le délai normal d'une commande est de 10 min), et attendre la ligne « pret ». Interrompue, la relancer : elle reprend où elle en était. Puis `~/zonos/v/bin/python voix/gaspard/jouer.py lignes.json sortie` écrit `sortie.mp3` et `sortie.wav`, garde la meilleure de 6 prises et affiche la transcription.
- `exemple.json` est le réglage VALIDÉ, `exemple_valide.mp3` le son attendu. Une ligne : [texte, [réglages], pause en secondes].
- Réglages : `emotions.X=2` avec X parmi happy, surprised, ecstatic, distressed, scared, fearful, sad, angry, confused, embarrassed, relieved, proud... ; `delivery.whisper=2`, `delivery.loud=1`, `delivery.tempo=1`. Rester à 2 : à 3 la voix peut dérailler, et le propriétaire a préféré le naturel à la version « max ».
- Phrases de 4 mots au moins : « Maman ?! » ou « Oh non » seuls sortent mal. Changer d'émotion à chaque phrase.

## Règle du propriétaire (29/12/2026)
Quand il valide une voix, la ranger ici et mettre à jour le tableau « Voix par compte ». Tous les agents lisent ce fichier avant chaque vidéo.

## Diriger la voix comme un acteur (propriétaire, 30/12/2026 : « les tons, les accentuations, la voix est très importante »)
Pour TOUS les comptes, avant de fabriquer la voix, écrire une ligne de jeu par phrase : émotion, mot appuyé, vitesse, pause.
1. **Une intention par phrase**, et jamais la même deux fois de suite : amusé, choqué, sûr de lui, inquiet, chuchoté, paniqué.
2. **Un seul mot appuyé par phrase**, celui qui porte la blague ou le danger. Si tout est appuyé, rien ne l'est.
3. **La pause fait la blague** : 0,3 à 0,5 s juste avant la chute, 0,1 s entre deux phrases qui s'enchaînent. Couper la musique pendant la pause.
4. **Contraste** : calme avant de crier, lent avant d'accélérer, chuchoté avant le choc.
5. **Écrire pour l'oreille** : phrases courtes, mots de tous les jours, le mot fort à la fin.
6. **Vérifier phrase par phrase** : transcription juste, et ton qui change vraiment (comparer la hauteur et le volume des phrases entre elles). Phrase plate : la refaire, 3 prises au maximum. Personne ici n'entend comme un humain : écrire « estimation », et tenir compte des remarques du propriétaire sur le son.

Avec Gaspard : mettre le mot appuyé entre étoiles dans le texte, « Mais c'est une *énorme* erreur ! ». Test du 30/12 : effet net sur « énorme » (la voix monte de 146 à 213 Hz), pas d'effet net sur « toutes » ; si l'appui ne s'entend pas dans les mesures, changer de mot ou le placer en fin de phrase. Avec les autres voix : isoler le mot fort dans une phrase courte, avec point d'exclamation, et jouer sur les pauses et le volume au montage.

## La Hajja et le hajj : méthode en service depuis le 31/12/2026 (remplace Soundza)
`bash voix/lahajj/voix_hajj.sh lignes.json sortie` : gratuit, sans connecteur, accent à partir de deux voix inventées, contrôle automatique dans `sortie/controle.json`. Testé le 31/12 : 11 répliques sur 11 bonnes au premier essai, environ 35 s par réplique après installation.
Piège mesuré : la mémoire monte à chaque réplique, et le système coupe le script vers la 4e. Le lancer par paquets de 2 répliques, sans rien d'autre en même temps.
Narrateur `homme_A` : une ligne sur deux environ sort au-dessus de 220 Hz. Changer de graine (`torch.manual_seed`) jusqu'à moins de 220 Hz, et ne jamais lancer deux modèles de voix ensemble.

Mesuré le 01/01/2027 (atelier La Hajj) : avec le modèle 1.7B, `homme_A` n'avait sorti aucune phrase après 8 min, faute de mémoire (disque saturé). `Qwen/Qwen3-TTS-12Hz-0.6B-Base` en bfloat16, avec `m.model.speech_tokenizer.model.float()` et un décodage sans mkldnn : 7 phrases en moins de 4 min, même référence, toutes comprises. La Hajja sort parfois vers 155 Hz : remontée de 2,5 demi-tons au maximum dans `07-allo/assemble.py`. « Chut ! » est mal prononcé : écrire « Silence ! ».

Mesuré le 01/01/2027, 14 h 21 (atelier La Hajj) : 20 répliques en 24 min, par paquets de 2, toutes bonnes. « pulls » est entendu « poules » : changer de mot. Transcrire un fichier avec le venv de qwen-tts échoue (version de `av`) : lire le son avec `librosa.load(f, sr=16000)[0]` et donner ce tableau à faster-whisper.

Mesuré le 01/01/2027, 20 h 21 (atelier La Hajj) : `voix/dire06.py` est prêt (modèle 0.6B, 13 phrases en moins de 10 min, choix de la graine automatique). « faim » en fin de phrase avec « t'as » est entendu « fait » : dire « tu n'as pas faim ». Baisser une voix de plus de 2 demi-tons la rend incompréhensible.

## Ancienne méthode, gardée pour mémoire : La Hajja et le hajj (connecteur Soundza, outil generate_speech, language "fr", modèle gemini)
Sons attendus : `lahajj/hajja_validee.mp3` et `lahajj/hajj_validee.mp3`. Garder ces descriptions mot pour mot, et changer seulement la dernière phrase (le jeu de la réplique) :
- Hajja : "Elderly Algerian grandmother, about 72, speaking French with a natural authentic Maghrebi accent and rolled r. Warm, raspy, mischievous. Slow and menacing at first, shouts the three, bursts out laughing, then very tender."
- Hajj : "Elderly Algerian grandfather, about 72, speaking French with a natural authentic Maghrebi accent and rolled r. Deep, slightly broken voice. Tender, then panicked and guilty, then sighing in despair. Funny but real."
Quota : 5 000 caractères par semaine pour tout le compte, donc La Hajj seulement, 700 caractères par épisode au maximum. Regrouper les répliques d'un personnage dans un seul appel, pour que la voix reste la même, puis couper aux silences. Comparer avec l'exemple validé (hauteur moyenne : Hajja vers 260 Hz, hajj vers 120 Hz) ; trop différent : refaire une fois. Télécharger le lien tout de suite avec curl -L. Si l'outil manque ou si le quota est vide : ne pas publier avec une autre voix, reporter et le dire.
Piège mesuré le 30/12 : d'un appel à l'autre, la Hajja sort parfois trop grave (vers 125 Hz au lieu de 260). Ajouter « a woman with a clearly female, medium-high voice » a donné 154 Hz, plus proche. Les répliques d'avance sont dans `hajja/prets/`.

## Licences des voix (Le Veilleur, 31/12/2026, fiches Hugging Face lues ce jour)
| Voix | Modèle et licence | Origine de l'enregistrement de référence |
|---|---|---|
| homme_A, homme_B | Qwen3-TTS 1.7B Base, Apache 2.0 : usage commercial permis | « voix inventées » selon ce fichier ; la façon dont elles ont été créées n'est pas notée |
| Pierre | Chatterbox, MIT ; référence faite avec Piper (dépôt MIT) | données UPMC, CC BY-SA 4.0 selon GUIDE.md, pas revérifié : garder le crédit dans la description |
| conteur de radio (YouTube) | Qwen3-TTS, Apache 2.0 | `youtube/voix/conteur_radio.wav` : origine PAS notée, à écrire par l'atelier YouTube |
| conteur sombre (Et si) | PAS noté dans le dépôt | PAS notée, à écrire par l'atelier Et si |
