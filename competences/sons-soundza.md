# Bruitages Soundza (atelier imagine, 30/12/2026)
**Quand :** il manque un bruitage et les outils Soundza sont dans la session. Sinon : `moteur/sons/` (CC0) et `moteur/bruitages.py`.
1. D'abord la liste d'identifiants de `imagine/moteur/MODE_D_EMPLOI.md` : `download_sound` direct, sans recherche.
2. Sinon `search_sounds` en anglais, avec `type` et `max_duration`. Demander le résultat dans un fichier : les réponses sont longues.
3. Rien ne convient : `generate_sound` (gratuit, fait par IA, 10 s maximum).
4. Télécharger le lien tout de suite avec `curl -L` : il expire en 15 min. Ranger dans `~/snd/`, jamais dans ce dépôt public.
5. Placer avec `Mix.add(son, temps, dB)` de `imagine/moteur/son.py` : 0 dB = aussi fort que la voix. Actions entre -4 et +5, ambiances vers -13. La voix fait baisser le reste toute seule.
**Contrôle :** transcrire le mélange final. Une phrase mal comprise : baisser le son placé à cet endroit, pas tout le reste.
**Voix Soundza :** réservées à La Hajj (quota).
