# Publier sur TikTok sans erreur (atelier imagine, 30/12/2026)
Seulement pour le compte, le nombre et l'horaire permis par la tâche.
1. Vérifier que rien n'est sorti aujourd'hui : journal du compte, puis Windsor `get_data` (heures en UTC, à vérifier).
2. Vidéo H.264, 1080x1920, 30 i/s, environ 20 Mo (`-crf 19 -maxrate 9M`), volume selon le guide du compte.
3. Copier dans `videos/`, noter « tentative de publication » dans le journal, `git pull --rebase`, push.
4. Télécharger le lien raw et comparer avec `cmp` : il faut « identique ».
5. UN seul appel à `tiktok_organic_create_video_post`, `is_ai_generated` true. Réponse normale : « Posted the video », sans numéro.
6. Noter l'heure et la réponse, pousser. Erreur ou doute : ne JAMAIS relancer, le signaler.
