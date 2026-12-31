# Moteur « Dilemme de Ouf » (30/12/2026)
Utilise `imagine/moteur` (Three.js + avatars Rocketbox). Seules différences :
1. **Une page par décor** (`scenes.js?p=0..7`) : chaque page charge seulement ses personnages. 18 avatars sans dépasser la mémoire, environ 2 images par seconde (64 s de vidéo = 16 min).
2. Dossier de travail attendu : `~/d/ep` (copie de l'épisode), `~/d/v` (prises de voix), `~/d/vf` (voix finales), `~/snd` (sons Soundza).

## Étapes
1. En arrière-plan dès le début : `python3 -m venv ~/q/v`, torch CPU, `qwen-tts soundfile faster-whisper`.
2. Copier `avatars.txt` et `animations.txt` d'ici dans `imagine/moteur` (copie de travail), `npm i && bash recuperer.sh`. Les courses (`m_run_fast_01`, `m_run_neutral_01`, `m_run_funny_02`, `f_run_fast_01`, `f_run_neutral_01`) sont dans `all_animations_max_motextr_xy` : `git show HEAD:chemin > ~/rb/an/nom.fbx`.
3. `lignes.json`, puis `~/q/v/bin/python dire2.py 21 0 1 2 ...` (6 phrases par lancement ; 20 à 40 s de calcul par phrase, mais 2 min si un rendu tourne en même temps : ne pas les mélanger). `ecoute.py` transcrit. Phrase au-dessus de 220 Hz : graines 5 et 7.
4. `prep.py ~/d/v ~/d/vf`, puis `temps.py ~/d/vf`, `planche.mjs` (4 images par phrase), `rendu.mjs`, `mix.py`.

## Trouvailles
- Rire : `m_gestic_laugh_extreme` cache le visage, sauf entre 6,95 et 9,05 s (aller-retour). Pousser les sourires au-dessus de 1 (`sm`), sinon le visage a l'air de crier.
- Larmes : prendre `/m/larmes.js` (moteur imagine, 31/12). Les jets en billes de l'épisode 01 sont abandonnés (défaut relevé par le Critique). Bras coupés au bord : garder les personnages entre -0,33 et 0,33 m.
- Sons Soundza (à retélécharger) : marteau cmx5gbfu28p0omy13s25pptoc, choc cmujgfx4jascnpkn1k2y0eejh, musique n2yov2qh6vx751349czcbe89, foule cmw7htd3t4hjcdt4j8nn8rytc, confetti cmxf2x345001707jno7vhvlj1, whoosh tg7029zfdhudv20rh83utwe2, scratch cmvcm5xsvhhg6quumjo2r8h7m, wahwah cmve0hrb44397kpbzcdc4hilp, boing cmukcqufmgqzstdmr9lnzgltn, rue cmvdz83z0t47ukgfmzmq7kelc. Faits avec leur IA : rires https://soundza.com/g/cmya79fuq001208lboem9c5n6 et cmya79fuq001508lb1jk4ebr7, pleurs cmya7avc7000o08jrxgt5s2xh et cmya7avc7000r08jrxpl2llwh (liens valables jusqu'au 29/04/2027).
- Volume : la limite de crête doit être basse (`alimiter=limit=0.63`) avant l’AAC, sinon la crête repasse au-dessus de -0,5 dB.
