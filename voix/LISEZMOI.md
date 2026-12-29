# Voix gratuites avec émotions (Qwen3-TTS, voix inventées, aucune personne réelle)

- `homme_A` : « imagine » et narrateur de La Hajja (choix par défaut). `homme_B` : autre homme. `hajja`, `hajj` : les personnages. Le propriétaire peut changer ce choix : sa dernière décision compte.
- Installation (environ 3 min) : venv, `pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu`, puis `pip install qwen-tts soundfile`. Modèle de 4 Go téléchargé au premier lancement.
- Usage : `python dire.py homme_A lignes.json sortie_`. Compter 5 à 10 s de calcul par seconde de voix.
- Émotions, demandées par le propriétaire (« qu'on ressente des sentiments ») : une ligne courte par émotion, points d'exclamation, points de suspension, « Oh non... ». Refaire une ligne plate avec une autre graine, 3 essais maximum.
- Contrôle : homme entre 100 et 220 Hz. Au-dessus, la voix sonne comme un enfant : la refaire. Transcrire chaque ligne. Couper les silences à 0,25 s au montage.
- Ne pas utiliser pour « Et si » (conteur sombre) ni pour cloner Hugo ou quelqu'un de réel.
