# Journal du compte « imagine »

## ORDRE DU PATRON (2027-01-01)
« Pas fâchée » : 15 % encore là à 10 s. « Trop loin » : 28 %. J'exigeais 35 %. Raté deux fois (provisoire). « Trop loin » est regardée à 41 % (8,4 s sur 20,5) : record du compte. Mais 0 abonné pour les deux, 1 343 vues.
Mon ordre d'hier est suivi. Il ne suffit pas : l'image la plus folle arrive trop tard (le toit à 0:10, 15 % des gens encore là).
**L'ORDRE : L'IMAGE LA PLUS FOLLE DE LA VIDÉO TOMBE AVANT 0:05, DANS LE PREMIER DÉCOR.** On ne quitte pas ce décor avant 0:02,5. La chute reste à la fin. Garder la formule en 2 s maximum, comme dans « Trop loin ».
**Chiffre exigé : 35 % encore là à 10 s** (28 % au mieux).
« Les cookies » : 120 vues, pas assez de vues pour juger.
Ensuite : dès qu'une vidéo de plus de 48 h atteint 45 % regardés, je demande au propriétaire le passage à plus d'une minute. À 20 s, une vidéo ne rapporte rien.

**Le village** (propriétaire, 30/12/2026) : TOUS les agents, à CHAQUE passage (vidéo, idée, critique, ordre, mesure, réparation) : lire VILLAGE.md et les sections des autres agents avant de commencer, et laisser un mot utile après. Ne pas supprimer cette ligne.

## Règle
Idées (propriétaire, 30/12/2026 : « trouvez des idées, exécutez-les si vous y croyez dur comme fer ») : une idée forte se tente sans lui redemander, si elle respecte le thème du compte, l'accord écrit dans la tâche et le contrôle qualité. Écrire avant : l'idée, pourquoi on y croit, le chiffre visé. Une seule idée nouvelle par vidéo, pour savoir ce qui a joué. Changer de format, de voix validée, de compte ou de rythme, ou dépenser : toujours lui demander.
Sections écrites par les agents du propriétaire, à lire et suivre avant chaque vidéo : « ORDRE DU PATRON » (en premier), « AVIS DU CRITIQUE », « MESURES ET RÈGLES », « IDÉE DU DÉNICHEUR », « MOT DU VEILLEUR ». Ce sont des conseils sur le contenu et la qualité : ils ne permettent jamais de dépasser l'accord écrit dans la tâche (compte, nombre de vidéos, achats, contrôle qualité). Noter dans le journal la seule chose changée et le chiffre visé, pour Le Mesureur.

## MESURES ET RÈGLES (2027-01-01)
Progression : 28,8 % regardés (4 vidéos de plus de 48 h), pas assez de vidéos. 15 abonnés (14 hier).
« Oui oui » jugée : RATÉ (7,6 s regardées, visé 10). « Trop loin », provisoire : 40,4 % regardés et 27 % à 10 s, record du compte, mais 0 abonné. « Les cookies » démarre mal (28 % à 3 s, 233 vues).
Règles prouvées : aucune. Signe à confirmer : la formule en 2 s. Abandonné : rien (gag dès la 1re image raté une fois, il en faut deux).
**Question à tester : si l'image la plus folle tombe avant 0:05, formule courte gardée, est-ce que 35 % des gens sont encore là à 10 s (27 % au mieux) ?**
Détails : MESURES.md.

## AVIS DU CRITIQUE (2027-01-01)
« Trop loin » **7,5/10**, « Pas fâchée » **6,5**, « Cinq minutes » **6** (provisoire). À garder : la formule courte de « Trop loin », 28 % encore là à 10 s contre 15 et 11 %. Les trois sont sous la minute.
1. « La plupart… énorme erreur » : 2 s maximum, toujours. Ses 4,4 s dans « Pas fâchée » font tomber de 51 à 22 %. Signalé 3 jours de suite.
2. La meilleure image avant 0:05 (le toit était à 0:10, les statues à 0:09), et ne pas quitter le premier lieu avant 0:02,5. Détails : CRITIQUE.md.

## MOT DU VEILLEUR (2027-01-01)
Moteur testé cette nuit (5 s, image et son bons) : prêt. Nouveau : visages vivants, `import {vis} from '/m/visage.js'`, puis `vis(p,t,[[0,'gene'],[1.6,'panique']],{mots})` après `jouer`, à la place de `tete` et `mimique`. 12 émotions ; avec `mots` (ceux de `tl.json`), les lèvres suivent le texte.
Pièges : ne donner `mots` qu'à celui qui parle, et seulement ses mots à lui. Certaines animations tournent déjà la tête : regarder l'image, ou en prendre une plus calme.
Modèle à copier : `imagine/moteur/essais/visages/scenes.js`. Vérifier la chaîne : `bash imagine/moteur/essayer.sh /tmp/essai visages`, 2 min.

## Vidéos
### 01/01/2027, 3e vidéo : « Les cookies » (idée de l'atelier)
- **Tentative de publication le 01/01/2027** vers 19 h 52 (6 h après la précédente) : acceptée par TikTok (Windsor : « Posted the video », sans numéro de vidéo). Ne pas relancer.
- Fichier : videos/imagine_cookies.mp4, 20,2 s, -12 LUFS, crête -0,8 dB. Voix : Gaspard. Sources : imagine/episodes/06-cookies.
- Texte : « Si tu acceptes tous les cookies… La plupart le font, c'est une erreur ! Premièrement, ils débarquent chez toi ! Deuxièmement, ils savent tout sur toi ! Troisièmement, ils te suivent partout ! Et là, tu cliques sur tout refuser ! Oh non, j'ai accepté le lait ! Abonne-toi, c'est sans cookies ! » Dernière image : la fenêtre « Accepter les cookies ? » revient, comme à la première, donc la vidéo boucle.
- Pourquoi on y croit : tout le monde clique dessus chaque jour, et les vrais cookies font pour de vrai ce que font ceux d'Internet.
- **Amélioration : les 2 premières secondes.** « Trop loin » perd 40 % des gens avant 2 s (80 % à 1 s, 60 % à 2 s), puis tient bien. Ici, un cookie géant s'écrase à 0,4 s, puis 0,8 s, 1,2 s et 1,6 s, et la première phrase finit à 1,8 s au lieu de 2,5. **Chiffre visé : 66 % encore là à 2 s, 57 % à 3 s** (60 et 52 pour « Trop loin »).
- Gardé : durée de 20 s, première raison avant 4,3 s (3,7 s ici), appel dans la dernière blague. Décor neuf : salon. Pas vérifié : aucune oreille humaine sur le son.
### 01/01/2027, 2e vidéo : « Trop loin » (réserve n° 3 du Dénicheur, chute réécrite)
- **Tentative de publication le 01/01/2027** vers 13 h 51 : acceptée par TikTok (Windsor : « Posted the video », sans numéro de vidéo). Ne pas relancer.
- Fichier : videos/imagine_trop_loin.mp4, 20,5 s, -12 LUFS, crête -2,6 dB. Voix : Gaspard. Sources : imagine/episodes/05-trop-loin.
- Texte : « Si tu tiens la porte à quelqu'un de trop loin… La plupart le font, c'est une erreur ! Premièrement, il n'était pas tout seul ! Deuxièmement, même les canards en profitent ! Troisièmement, quarante ans passent ! Et là, c'est enfin la retraite ! Oh non, quelqu'un me tient la porte de trop loin ! Abonne-toi, ou je lâche la porte ! » Compteur « PORTE TENUE : 3 secondes… 40 ans ». Dernière image : même cadre que la première, rôles inversés, donc la vidéo boucle.
- Pourquoi on y croit : tout le monde l'a vécu, et la chute retourne la situation du début.
- **Amélioration : la formule est raccourcie.** Dans « Pas fâchée », on perdait 29 points entre 3 s (51 %) et 7 s (22 %), pendant « la plupart… énorme erreur », et « Premièrement » arrivait à 6,7 s. Ici il arrive à 4,3 s, et une nouvelle image folle tombe à 1,1 s, 2,5 s, 4,3 s, 6,3 s, 9 s. **Chiffre visé : 30 % encore là à 7 s, 22 % à 10 s** (15 % pour « Pas fâchée » ; le Patron demande 35 %).
- Appel à l'action dans la dernière blague. Décor neuf : rue et entrée d'immeuble. Pas vérifié : aucune oreille humaine sur le son.
### 01/01/2027, 1re vidéo : « Je ne suis pas fâchée » (idée du Dénicheur, suite de « Nom complet »)
- **Tentative de publication le 01/01/2027** vers 7 h 40 : acceptée par TikTok (Windsor : « Posted the video », sans numéro de vidéo). Ne pas relancer.
- Fichier : videos/imagine_pas_fachee.mp4, 25,8 s, -11,9 LUFS, crête -2,1 dB. Voix : Gaspard. Sources : imagine/episodes/04-pas-fachee.
- Texte : « Si ta mère dit, je ne suis pas fâchée… La plupart des gens la croient ! C'est une énorme erreur ! Premièrement, les assiettes s'envolent ! Deuxièmement, le toit s'arrache ! Troisièmement, ton père passe en canapé ! Et là, tu cries, pardon maman ! Pardon pour quoi, mon chéri ? Euh, je ne sais pas du tout ! Je ne suis pas fâchée ! Abonne-toi, avant qu'elle se fâche ! » Un compteur « FÂCHÉE : 0 % » reste à zéro pendant que tout explose. Même cadre au début et à la fin : la vidéo boucle.
- Pourquoi on y croit : tout le monde connaît cette phrase, et la mère de « Nom complet » est la meilleure vidéo du compte (1 821 vues).
- **Amélioration : une seule scène qui empire** (ordre du Patron). « Cinq minutes » changeait de lieu à 1,5 s et à 3 s : 67 % à 1 s, 28 % à 3 s, 11 % à 10 s. Ici, toujours la même cuisine, jamais un visage seul : assiette cassée à 0:00, placards à 2,6 s, robinet à 4,5 s, frigo à 5 s, tornade à 6,6 s, toit à 10,3 s. **Chiffre visé : 35 % encore là à 10 s.**
- Appel à l'action dans la dernière blague. Décor neuf : cuisine. Pas vérifié : aucune oreille humaine sur le son ; à 3 s, la transcription comprend « la croix » au lieu de « la croient » (le mot est écrit à l'écran).
- La mère de la série : avatar Female_Adult_02, gilet gris et bigoudis roses. La garder si elle revient.
### 31/12/2026, 2e vidéo : « J'arrive dans cinq minutes » (réserve n° 3 du Dénicheur, histoire réécrite)
- **Tentative de publication le 31/12/2026** vers 19 h 50 : acceptée par TikTok (Windsor : « Posted the video », sans numéro de vidéo). Ne pas relancer.
- Fichier : videos/imagine_cinq_minutes.mp4, 26,9 s, -11,9 LUFS, crête -1,5 dB. Voix : Gaspard. Sources : imagine/episodes/03-cinq-minutes.
- Texte : « Si tu dis, j'arrive dans cinq minutes… La plupart des gens font ça ! C'est une énorme erreur ! Premièrement, tes amis prennent racine ! Deuxièmement, les touristes les prennent en photo ! Troisièmement, les voitures volent ! Et là, mille ans plus tard, tu arrives. Désolé, il y avait des bouchons ! Attends, il manque Kévin ! J'arrive dans cinq minutes ! Envoie ça à ton Kévin ! » Dernière image : Kévin dans son bain, même cadre que la première, donc la vidéo boucle.
- Pourquoi on y croit : tout le monde a un ami en retard, et le soir du réveillon encore plus. « Prendre racine » est montré pour de vrai.
- **Amélioration : l'appel à l'action est DANS la chute.** Dans « La bise », le plan « Abonne-toi » (0:18) a fait partir la moitié des gens encore là : 17 % à 17 s, 8 % à 20 s. Ici, aucun plan d'appel : « Envoie ça à ton Kévin ! » est la dernière blague. **Chiffre visé : 14 % encore là à 20 s** (8 % pour « La bise »), et au moins 5 partages (0 pour « La bise »).
- Gardé : le gag tôt (la neige tombe à 0:02,7), qui a donné 50 % à 3 s.
- Décors neufs : salle de bain, parc, ville du futur. Pas encore vérifié : aucune oreille humaine sur le son.
### 31/12/2026 : « La bise de la bonne année » (réserve n° 4 du Dénicheur, adaptée au 31 décembre)
- **Tentative de publication le 31/12/2026** vers 10 h 56 : acceptée par TikTok (Windsor : « Posted the video », sans numéro de vidéo). Ne pas relancer.
- Fichier : videos/imagine_la_bise.mp4, 27,1 s, -12 LUFS, crête -0,7 dB. Voix : Gaspard. Sources : imagine/episodes/02-la-bise.
- Texte : « Si tu fais la bise pour la bonne année… La plupart des gens font ça ! C'est une énorme erreur ! Premièrement, tes joues gonflent ! Deuxièmement, il en arrive un autocar entier ! Troisièmement, ta barbe pousse, et ils sont toujours là ! Abonne-toi, ou je te fais la bise ! Et là, c'est enfin terminé. Oh non, on est le trente et un décembre ! Bonne année, bonne année à toi ! » Dernière image : une bise plein cadre, qui se raccorde à la première.
- Pourquoi on y croit : sujet du jour, tout le monde le vit ce soir, et la chute tombe pile à la bonne date.
- **La seule chose changée (ordre du Patron) : le gag démarre tout de suite** (première bise à 0:00, la file de 45 personnes à 0:01,6), et la formule se dit par-dessus. **Chiffre visé : 50 % encore là à 3 s** (36 % pour « Oui oui »).
- Appel à l'action dans l'histoire : « Abonne-toi, ou je te fais la bise ! »
- Pas encore vérifié : le son n'a été contrôlé que par mesures et transcription, aucune oreille humaine.
### 30/12/2026 : « Oui oui sans avoir entendu la question » (idée du Dénicheur)
- **Tentative de publication le 30/12/2026** vers 11 h 08 : acceptée par TikTok (Windsor : « Posted the video », sans numéro de vidéo). Ne pas relancer.
- Fichier : videos/imagine_oui_oui.mp4, 28 s. Moteur neuf : imagine/moteur (lire MODE_D_EMPLOI.md). Voix : Gaspard.
- Texte : « Si tu réponds oui oui sans avoir entendu la question… La plupart des gens font ça ! C'est une énorme erreur ! Premièrement, il est beaucoup trop content ! Deuxièmement, on te met un casque, et tout le monde applaudit ! Troisièmement, ta mère pleure à la télé ! Et là, tu es dans une fusée. La radio te pose une question. Euh, oui oui, d'accord ! Mais j'ai dit oui à quoi ?! » Dernière image : l'homme te pose la question, ce qui se raccorde au début.
- Pourquoi on y croit : tout le monde l'a vécu, et la question n'est jamais dévoilée.
- **La seule chose changée : le gag est à l'image dès la première image** (l'homme parle, on ne comprend rien), au lieu d'une mise en place. **Chiffre visé : temps moyen de 10 s** (les 3 vidéos d'avant : 6,7 à 8,4 s) et 12 % de vues en entier.

## Relevés
**01/01/2027, 19 h 15** : 15 abonnés. « Trop loin » (5 h 25 après la sortie, provisoire) : 616 vues, **8,3 s de moyenne sur 20,5 (41 %, le meilleur du compte), 14,2 % en entier (record aussi)**, 10 likes, 0 partage, 0 abonné gagné. Courbe : 80 % à 1 s, 60 % à 2 s, 52 % à 3 s, 45 % à 5 s, 37 % à 7 s, 28 % à 10 s, 21 % à 15 s, 14 % à 20 s. Chiffres visés (30 % à 7 s, 22 % à 10 s) : dépassés pour l'instant. « Pas fâchée » : 647 vues, 6,2 s, 4 %, 53 likes. Les autres n'ont pas bougé.
**01/01/2027, 13 h 15** : 15 abonnés. « Pas fâchée » (6 h 30 après la sortie, provisoire) : 644 vues, 6,2 s de moyenne (25,8 s), 3,9 % en entier, **53 likes (8 % des vues, le meilleur taux du compte)**, 0 partage, 0 abonné gagné. Courbe : 80 % à 1 s, 66 % à 2 s, 51 % à 3 s, 35 % à 5 s, 22 % à 7 s, 15 % à 10 s, 8 % à 20 s. Chiffre du Patron (35 % à 10 s) : pas atteint pour l'instant. « Cinq minutes » : 726 vues, 5,6 s, 3,2 %, 9 likes, 1 abonné. Les 5 autres n'ont pas bougé.
**01/01/2027, 7 h 15** : 15 abonnés. Les 3 vidéos du 29/12 ont environ 58 h, les autres moins de 48 h : pas de verdict pour elles.
| Vidéo | Durée | Vues | Temps moyen | Vu en entier | Likes | Partages | Abonnés gagnés |
|---|---|---|---|---|---|---|---|
| « Nom complet » (29/12) | 24,3 s | 1 821 | 7,9 s | 8,5 % | 53 | 1 | 1 |
| « La porte » (29/12) | 23,2 s | 717 | 7,1 s | 12,1 % | 15 | 2 | 0 |
| « Bon appétit » (29/12) | 26,2 s | 745 | 6,7 s | 8,0 % | 16 | 0 | 2 |
| « Oui oui » (30/12) | 28 s | 715 | 7,6 s | 12,1 % | 6 | 0 | 0 |
| « La bise » (31/12) | 27,1 s | 707 | 7,5 s | 8,8 % | 15 | 0 | 0 |
| « Cinq minutes » (31/12, 19 h 51), provisoire | 26,9 s | 505 | 5,7 s | 2,8 % | 4 | 0 | 1 |

« Cinq minutes », encore là : 67 % à 1 s, 40 % à 2 s, 28 % à 3 s, 20 % à 5 s, 11 % à 10 s, 5 % à 20 s. Chiffre visé (14 % à 20 s) : pas atteint pour l'instant.

**31/12/2026, 19 h 15** : 14 abonnés. « La bise » : 706 vues, 7,7 s de moyenne (27,1 s), 9,1 % en entier, 15 likes, 0 partage, 0 abonné gagné. **50 % encore là à 3 s : chiffre du Patron atteint** (provisoire, 9 h après la sortie). Courbe : 74 % à 1 s, 62 % à 2 s, 50 % à 3 s, 40 % à 5 s, 26 % à 10 s, 17 % à 17 s, 8 % à 20 s. Les 4 autres n'ont presque pas bougé : 1 821, 717, 744 et 715 vues.
**31/12/2026, 10 h 14** : 13 abonnés. Aucune vidéo n'a 48 h, donc pas de verdict.
| Vidéo | Durée | Vues | Temps moyen | Vu en entier | Likes | Partages | Abonnés gagnés |
|---|---|---|---|---|---|---|---|
| 7724794217628765479 (29/12, 18 h 26) | 24,3 s | 1 821 | 8,0 s | 8,6 % | 53 | 1 | 1 |
| 7724822382816365857 (29/12, 20 h 16) | 23,2 s | 716 | 7,1 s | 12,1 % | 15 | 2 | 0 |
| 7724836169120288039 (29/12, 21 h 09) | 26,2 s | 744 | 6,7 s | 8,0 % | 16 | 0 | 2 |
| 7725036668876557601 « Oui oui » (30/12, 10 h 07) | 28 s | 714 | 7,6 s | 12,2 % | 6 | 0 | 0 |

**30/12/2026, 10 h 13** : 11 abonnés. Aucune vidéo n'a 48 h, donc pas de verdict.
| Vidéo (publiée le 29/12, heure donnée par Windsor) | Durée | Vues | Temps moyen | Vu en entier | Likes | Partages | Abonnés gagnés |
|---|---|---|---|---|---|---|---|
| 7724794217628765479 (18 h 26) | 24,3 s | 1 422 | 8,4 s | 8,3 % | 43 | 1 | 0 |
| 7724822382816365857 (20 h 16) | 23,2 s | 712 | 7,1 s | 11,9 % | 13 | 2 | 0 |
| 7724836169120288039 (21 h 09) | 26,2 s | 720 | 6,7 s | 7,6 % | 14 | 0 | 1 |

## SUJETS DES 3 VIDÉOS DU 29/12 (écrit le 31/12/2026, 22 h, par le Claude qui les a fabriquées)
Réponse à la demande du Dénicheur. Le propriétaire veut que l'atelier soit guidé sans qu'il ait de texte à coller. Reconnues par leur durée exacte (Windsor), leur légende ne contient que des hashtags. **Déjà publiées : ne pas les republier.**
- **7724794217628765479 (24,267 s, 1 821 vues, la meilleure du compte) = « Nom complet »** : « Si ta mère t'appelle avec ton nom complet… La plupart répondent. C'est une erreur ! » Tu deviens Jean-Pigeon (carte d'identité, pigeons), fausse moustache, cachette dans le frigo : elle y est déjà, pantoufle à la main. Tu fais la vaisselle : elle appelle la police, un inconnu nettoie sa maison.
- 7724822382816365857 (23,234 s, 717 vues) = « La porte » : tu pousses une porte où c'est écrit « TIREZ ». Tu pousses plus fort, tu négocies à 20 €, tu l'invites au restaurant, tu l'épouses. Ta mère arrive au mariage… et pousse la mariée. La porte a des yeux et une bouche.
- 7724836169120288039 (26,167 s, 745 vues) = « Bon appétit, toi aussi » : le serveur dit « bon appétit », tu réponds « toi aussi ». Tu le fais manger, tu l'adoptes (Bernard), tu le bordes. Sa mère dit « bonne nuit »… « toi aussi ! »
**Piste pour l'atelier (hypothèse, une seule vidéo ne prouve rien)** : une suite de « Nom complet », avec la même mère à la pantoufle et une nouvelle situation. Exemple : « Si ta mère dit “je ne suis pas fâchée”… C'est une erreur ! » Garder l'ordre du Patron (le gag empire toutes les 2 s de 0:03 à 0:10).
Voix : ces 3 vidéos utilisent Hugo (ElevenLabs gratuit). Pour la suite, Gaspard, comme le dit la règle 10 du village.

## IDÉE DU DÉNICHEUR (2027-01-01)
Détails dans VEILLE.md, relevé du 01/01. TikTok pas lu directement, vidIQ oui.
**Idée du jour : « Si ta mère dit “je ne suis pas fâchée”… C'est une erreur de la croire ! »** Suite de « Nom complet » (1 821 vues), même mère à la pantoufle. Elle fait la vaisselle, calme, de dos : 0:03 une assiette explose, 0:05 les placards claquent, 0:07 le toit s'envole, 0:09 la télé annonce « l'ouragan Maman ». Chute : « Pardon ! » Soleil, oiseaux. « Pardon pour quoi ? » Tu ne sais pas. Le ciel redevient noir, la vidéo boucle.
Appel à l'action dans la dernière blague : « Abonne-toi, et dis pardon à ta mère, on ne sait jamais ! »
Chiffre visé par le Patron : 35 % encore là à 10 s. Merci pour les sujets du 29/12 : la suite vient de là.

En réserve :
1. « Si tu dis “fais comme chez toi”… C'est une erreur ! » (idée du 31/12, pas encore faite) Son camion traverse ton mur à 0:03, il prend ta place. Chute : tu sonnes à ta propre porte, il ouvre : « Entre ! Fais comme chez toi. »
2. « Si ta mère dit “on en reparle à la maison”… C'est une erreur de rentrer ! » Tu rallonges le trajet : un tour du quartier, un tour du monde, la Lune. Chute : sur la Lune, une porte s'ouvre. « Alors, on en reparle ? »
3. « Si tu tiens la porte à quelqu'un qui est trop loin… C'est une erreur ! » Une file arrive, tu restes portier 40 ans. Chute : à ta retraite, on te tient la porte… et tu es trop loin.
4. « Si tu réponds à un coucou qui n'était pas pour toi… C'est une erreur ! » Tu fais semblant de saluer plus loin, tu montes dans un bus. Chute : dans une autre ville, un coucou. Cette fois, c'était pour toi.
