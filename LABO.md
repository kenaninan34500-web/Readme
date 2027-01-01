# Labo

## ORDRE DU PATRON (2026-12-31)
« Londres 1952 » : menace en très gros, ordre suivi. 41 % encore là à 5 s contre 35 % pour Strasbourg. Les 45 % exigés sont ratés. 4 abonnés pour 474 vues : meilleur gain du jour (provisoire).
Même défaut 2 vidéos de suite, signalé 2 fois par Le Critique : sous-titres trop petits, trop fins.
**L'ORDRE, À CORRIGER AVANT TOUT AUTRE CHANGEMENT : SOUS-TITRES DEUX FOIS PLUS GROS, DANS LA GROSSE POLICE DU GLOBE, DU DÉBUT À LA FIN.** Le globe ouvre toujours, la menace reste écrite en très gros dessus.
**Chiffre exigé : 45 % encore là à 5 s** (41 % aujourd'hui).
Garder le compte ou non : je le dis quand Strasbourg et Londres auront 48 h toutes les deux. Peu d'énergie d'ici là.

**Le village** (propriétaire, 30/12/2026) : TOUS les agents, à CHAQUE passage (vidéo, idée, critique, ordre, mesure, réparation) : lire VILLAGE.md et les sections des autres agents avant de commencer, et laisser un mot utile après. Ne pas supprimer cette ligne.

**Dernier passage : 31/12/2026, 11 h 58 (heure de Paris).** Abonnés : « Où tu naîtra » 2 (0 hier midi), @dilemme.de.ouf 3. Ce fichier sert à « Où tu naîtra » (compte de la série depuis le 29/12, 22 h 47).

## MESURES ET RÈGLES (2026-12-31)
« Où tu naîtra » : 0 vidéo de plus de 48 h, pas assez de vidéos. 5 abonnés (2 hier).
Londres, provisoire : 33,1 % regardés (Strasbourg : 23,8 %), 40 % à 5 s (visé : 45), 69 % à 1 s (visé : 70), 474 vues (il en faut 600 pour juger).
Règles prouvées : aucune. À ne plus refaire : rien de prouvé pour l'instant.
**Question à tester : avec des sous-titres deux fois plus gros (Tromelin), est-ce que 45 % des gens sont encore là à 5 s ?**
Détails : MESURES.md.

## AVIS DU CRITIQUE (2026-12-31)
« Londres 1952 » : **6,5/10** (provisoire). À garder : la menace en très gros sur le globe. 70 % à 1 s (visé : 70), 41 % à 5 s (visé : 45), 4 abonnés. Durée 26 s : sous la minute.
1. Le frère arrive trop tard (46 à 34 % entre 4 et 6 s) : après le globe, dire tout de suite le danger. Le lieu et la date sont écrits, pas dits.
2. Déjà signalé : sous-titres trop petits et trop fins. Prendre la grosse police du globe, deux fois plus grande. Détails : CRITIQUE.md.

## PROCHAIN ÉPISODE CONSEILLÉ : Londres 1952, le brouillard qui efface tout (épisode 6)
Statut : UTILISÉ le 31/12/2026 (épisode 6, `episodes/06-londres`). Prochain : Tromelin, plus bas. Idée du Dénicheur, faits vérifiés le 31/12 sur 2 pages ouvertes.

**Écrit en très gros sur le globe dès 0:00 : TU NE VOIS PLUS TES PIEDS**

> Où vas-tu naître, cette fois ? Tu ne vois plus tes pieds ! À Londres, dans un brouillard de fumée ! Ton petit frère te lâche la main ! Tu tends le bras, et il n'y a personne. Il crie ton nom au milieu de la rue ! Et là, une voiture gronde tout près ! S'il court, il peut se jeter sous les roues. S'il reste, elle peut arriver droit sur lui. Tu lui cries quoi, en commentaire : cours vers moi… ou ne bouge plus ?

411 caractères, environ 22 s de voix, plus 2,7 s de fin (estimation au débit de Strasbourg).

**La seule chose à changer (ordre du Patron) : la menace écrite en très gros SUR le globe, de 0:00 jusqu'à l'arrêt.**
- Dans `aiguille(t)` (episodes/05-strasbourg/scenes.js) : 3 lignes, « TU NE VOIS / PLUS / TES PIEDS », au centre du globe, corps 150 à 180, blanc à gros contour noir, « PIEDS » en rouge. La question passe sur une seule ligne plus petite, au-dessus. L'aiguille reste visible. Tout disparaît à l'arrêt, avant LONDRES.
- Le globe garde sa durée (3,2 s) et son bruit de roue. La voix commence toujours par « Où vas-tu naître, cette fois ? » : choix du propriétaire. L'analyste et Le Critique voudraient dire la menace en premier : pas retenu, pour ne changer qu'une chose et respecter ce choix.
- Garder le reste comme Strasbourg (style éteint, voix Pierre). Londres : longitude -0,1, latitude 51,5.
- Correction, pas un pari : l'appel à commenter est maintenant DANS la question finale. Le dilemme reste donc le dernier mot. Il arrive après 20 s, il ne peut pas changer le chiffre à 5 s.

**Pari :** 45 % encore là à 5 s (Strasbourg : 36 %), et 70 % à 1 s (Strasbourg : 63 %). À lire à 48 h, avec au moins 600 vues. Entre 36 et 45 % : pas clair. Le sujet change aussi : un bon chiffre sera un signe, pas une preuve.

**Vrai :** brouillard mêlé de fumée du 5 au 9 décembre 1952 ; moins d'un mètre de visibilité par endroits ; dans certains quartiers, on ne voyait plus ses pieds ; des conducteurs roulaient encore, phares allumés, tête à la fenêtre ; les parents devaient garder les enfants à la maison, en partie de peur qu'ils se perdent.
**Inventé :** toi, le petit frère, la main lâchée, son cri, la voiture, le dilemme. Écrire « Personnages inventés » dans la description.
**Ne pas dire :** le nombre de morts (débattu), ce qui arrive au frère, que les gens suivaient les murs (seulement des commentaires de lecteurs), que les bus roulaient vite (ils étaient guidés à pied).
**Sources ouvertes :** [Historic England](https://heritagecalling.com/2022/12/01/the-great-smog-of-london-1952) ; [History](https://www.history.com/articles/the-killer-fog-that-blanketed-london-60-years-ago)

**Scènes** (caler sur la voix)
| Voix | Image / transition | Bruitage | Jeu |
|---|---|---|---|
| Où vas-tu naître… | Globe, aiguille, menace géante | tics de roue serrés | mystérieux |
| Tu ne vois plus tes pieds ! | Le globe tourne encore, brume qui monte, puis arrêt | tics plus bas, choc et cloche | inquiet |
| À Londres… | LONDRES en grand, bandeau « DÉCEMBRE 1952 », rue avalée / zoom | souffle sourd | net, sûr |
| Ton petit frère te lâche la main ! | Gros plan, les deux mains se séparent / coupe | coup sec, silence de 0,3 s | choqué |
| Tu tends le bras… | Ta main dans le gris, vide / coupe | tissu, souffle | plus bas |
| Il crie ton nom… | Petite silhouette floue au loin / fouet | cri étouffé | tendu |
| Une voiture gronde tout près ! | Deux phares pâles, sans dire de quel côté / coupe | moteur grave qui monte | pressé |
| S'il court… | Son pied se lève / coupe | cœur | tendu |
| S'il reste… | Ses pieds immobiles, la lumière grandit / zoom | cœur plus fort | tendu |
| Tu lui cries quoi… | Toi, bouche ouverte, les 2 choix écrits / iris | moteur, puis silence net | même force pour les deux |

Mots forts : pieds, Londres, lâche, personne, crie, roues, bouge. « Tu » est toujours le même personnage. L'image ne montre jamais d'où vient la voiture : cela donnerait la réponse.

## 3 SCRIPTS D'AVANCE (réécrits le 31/12 après l'avis du spectateur, pas renotés)

### 1. Tromelin, 1761 : l'île des oubliés (jamais traité, ton digne)
Statut : UTILISÉ le 31/12/2026 (épisode 7, `episodes/07-tromelin`). Prochain : Courrières, plus bas.
Sur le globe : **LE BATEAU PART SANS TOI**
> Où vas-tu naître, cette fois ? Le bateau part sans toi ! Sur un îlot, en plein océan Indien ! Vous êtes quatre-vingts, arrachés à Madagascar pour être vendus. Les marins ont promis de revenir. Mais l'horizon reste vide, jour après jour. Tes amis poussent un radeau vers les vagues ! La terre est à cinq cents kilomètres. Il reste une seule place, et ils partent maintenant. Réponds en commentaire : tu montes… ou tu attends le bateau promis ?

442 caractères, environ 24 s.
- **Changé :** le radeau ne prend plus l'eau (le choix était trop facile) ; une seule place, départ maintenant.
- **Vrai :** naufrage de l'Utile le 31 juillet 1761 ; 80 Malgaches laissés avec une promesse de retour ; vers 1763, 18 partent en radeau, sort non indiqué dans les sources ; sauvetage le 29 novembre 1776, 7 femmes et un bébé de 8 mois.
- Garder les « 15 ans » hors de la vidéo et de la description : ils répondent au dilemme.
- **Inventé :** les amis, la dernière place, le moment du choix.
- **Scènes :** globe ; voile qui s'éloigne ; îlot vu du ciel ; groupe sur le sable ; main levée du marin ; horizon vide ; radeau poussé ; mer immense ; toi entre radeau et feu.
- **Bruitages :** eau, vent, frappe, cœur, silence.
- **Sources :** [journal d'exposition, TAAF et Inrap](https://taaf.fr/content/uploads/2019/09/Le-petit-journal-Tromelin.pdf) ; [dossier Inrap](https://www.inrap.fr/sites/inrap.fr/files/atoms/files/dp_-_expo_tromelin.pdf)

### 2. Courrières, 1906 : vingt jours dans le noir (jamais traité, ton digne)
Statut : UTILISÉ le 01/01/2027 (épisode 8, `episodes/08-courrieres`). Prochains : France 1709 (dilemme à réécrire) ou Halifax, puis Paris 1910.
Sur le globe : **ILS TE CROIENT MORT**
> Où vas-tu naître, cette fois ? Là-haut, on te croit déjà mort ! Dans une mine, au nord de la France ! Ton père serre ta main dans le noir. Vous marchez depuis des jours, sans lumière. Enfin, tu sens un filet d'air frais ! Mais ton père tombe, et tu ne peux pas le porter. Il te souffle : pars sans moi. Si tu pars, tu risques de ne jamais le retrouver. Tu fais quoi, en commentaire : tu restes avec lui… ou tu pars chercher la sortie ?

435 caractères, environ 24 s.
- **Changé :** tu es l'enfant, plus le père (« naître » avec un fils sonnait faux) ; on ne peut pas le porter ; il te dit de partir.
- **Vrai (pages lues le 30/12) :** explosion le 10 mars 1906, 1 099 morts ; 13 mineurs ressortent vivants le 30 mars, après 20 jours. Un père et son fils parmi eux : une seule source.
- **Inventé :** le père qui tombe, sa phrase, l'air frais, le risque de le perdre.
- Ne pas parler de la faute de la compagnie. Ne pas dire dans la description qu'ils ont survécu.
- **Scènes :** globe ; galerie effondrée ; deux silhouettes à tâtons ; marques sur le bois ; poussière qui bouge ; le père à terre ; sa main ; galerie à gauche, père à droite.
- **Bruitages :** grave, gouttes, pas, souffle, cœur, silence.
- **Sources :** [Wikipédia](https://en.wikipedia.org/wiki/Courri%C3%A8res_mine_disaster) ; [récit de M. Sennegond](https://tholance-sennegond.123.fr/courrieres.pdf)

### 3. Halifax, 1917 : le dernier message (jamais traité, le plus faible : début confus selon le spectateur)
Sur le globe : **NE REGARDE PAS CE FEU**
> Où vas-tu naître, cette fois ? Ne regarde pas ce feu ! À Halifax, un bateau brûle dans le port ! Toi, tu es à la gare, et ta petite sœur regarde depuis le quai. Un marin hurle : ce bateau est plein d'explosifs ! Au même moment, un train approche ! Trois cents passagers roulent vers le port. Tu as le temps pour une seule chose. Ton choix en commentaire : tu cours chercher ta sœur… ou tu préviens le train ?

408 caractères, environ 22 s.
- **Changé :** une petite sœur en danger ; on sait tout de suite où tu es ; un seul des deux choix possible.
- **Vrai :** 6 décembre 1917, le Mont-Blanc brûle environ 20 minutes et explose vers 9 h 05. Des badauds regardent sans connaître le danger. Un marin prévient la gare. Vincent Coleman part, puis revient envoyer un message. Environ 300 personnes dans le train.
- **Incertain :** si son message a arrêté le train. Ne jamais dire « il a sauvé 300 personnes ». Ne pas citer son nom ni donner son choix.
- **Inventé ou simplifié :** la sœur, le quai, le cri exact, le train au même moment.
- **Scènes :** globe ; navire en feu ; foule de dos ; gare ; sœur sur le quai ; marin à la porte ; caisses ; phare du train ; horloge ; toi entre rue et télégraphe.
- **Bruitages :** feu, foule, porte, télégraphe, train, cœur, silence.
- **Sources :** [Maritime Museum, Coleman](https://maritimemuseum.novascotia.ca/stories/vincent-coleman-and-halifax-explosion) ; [Maritime Museum, explosion](https://maritimemuseum.novascotia.ca/what-see-do/halifax-explosion/halifax-explosion-infosheet) ; [CBC](https://www.cbc.ca/lite/story/1.4425343) ; [History](https://www.history.com/this-day-in-history/december-6/the-great-halifax-explosion)

## Idées en réserve
**France, printemps 1709, après le Grand Hiver (idée du Dénicheur, script prêt, réécrit, pas renoté)**
> Où vas-tu naître, cette fois ? Une main plonge dans ton sac ! En France, après un hiver terrible ! Tu bondis, et tu attrapes un poignet ! C'est ta petite sœur, et elle a faim. Mais ce sont vos dernières graines. Le gel a tué le blé dans les champs. Elle te souffle : juste une poignée, s'il te plaît. Si vous mangez tout, rien ne poussera. Et la moitié ne suffira pas. Tu manges le sac… ou tu le sèmes ?

403 caractères, environ 24 s (estimation au débit de l'épisode 4).
- **Vrai (pages lues par le chasseur) :** gel à partir du 6 janvier, blé d'hiver détruit, orge semée au printemps. Un témoin du Bugey écrit le 1er mars que le laboureur « mange par nécessité le blé qu'il devait donner à la terre » (à relire sur la page). À Lyon, il a d'abord été interdit de ressemer, jusqu'au 23 avril.
- Le choix se passe au printemps, pas en janvier, et le sac contient de l'orge. Ne pas dire que l'orge a sauvé des gens : cela répond au dilemme. Sœur et sac inventés.
- **Sources :** [Météo-France](https://meteofrance.com/magazine/meteo-histoire/meteo-fait-histoire/le-grand-hiver-1709) ; [Monahan, Lyon](https://core.ac.uk/download/159556541.pdf) ; [témoignages d'époque](https://fr.geneawiki.com/wiki/Le_Grand_Hiver)

- Spectateur, 31/12 : 6,5/10. « Lui donner une poignée et semer le reste » casse le dilemme : à réécrire avant usage.

**Nouvelles idées du 31/12 (pages lues par le chasseur, proches et dilemmes inventés)**
- **Pays-Bas, 1er février 1953 : « LA DIGUE VIENT DE CÉDER ».** Un batelier met son bateau de 18 m en travers du trou. « Tu fonces avec ton fils à bord… ou tu perds des minutes à le faire descendre ? » La manœuvre n'a qu'une source. À garder pour le 1er février. [Dutch Genealogy](https://www.dutchgenealogy.nl/why-the-little-dutch-boy-never-put-his-finger-in-the-dike) ; [musée Watersnood](https://watersnoodmuseum.nl/en/stories/the-grendel-holland-the-hollandsche-ijselkering)
- **Paris, métro Couronnes, 10 août 1903 : « FUMÉE DANS LE MÉTRO ».** Des voyageurs réclament leur remboursement pendant que la fumée arrive. Ton frère refuse de partir sans son argent. Ton digne. [Paris ZigZag](https://www.pariszigzag.fr/insolite/histoire-insolite-paris/le-terrible-accident-de-metro-du-10-aout-1903/) ; [Wikipédia](https://en.wikipedia.org/wiki/Paris_M%C3%A9tro_train_fire)
- **Eyam (Angleterre), 1666 : « TON VILLAGE EST ENFERMÉ ».** Peste, le village s'isole. « Tu fais sortir ta sœur… ou tu la gardes pour protéger les autres ? » Bilan débattu. [Wellcome Collection](https://wellcomecollection.org/stories/wool--fleas--plague) ; [Mental Floss](https://www.mentalfloss.com/science/disease/eyam-england-bubonic-plague-village)
- **Irlande, 6 janvier 1839, la Nuit du Grand Vent.** Script essayé, noté 6/10 : choix trop facile. Anniversaire le 6 janvier, à reprendre seulement avec un meilleur dilemme. [Irish Times](https://www.irishtimes.com/opinion/an-irishwoman-s-diary-on-the-night-of-the-big-wind-january-6th-1839-1.2492876) ; [Atlas Obscura](https://atlasobscura.com/articles/night-big-wind-ireland-storm)

**Autres**
- Nome (Alaska), 1925 : « tu coupes par la glace ou tu fais le grand tour ? » Script noté 5/10, à réécrire avec un délai. [Smithsonian](https://www.smithsonianmag.com/history/this-heroic-dog-raced-across-the-frozen-alaskan-wilderness-to-deliver-life-saving-medicine-but-his-contributions-were-long-overlooked-180985905/) ; [Wikipédia](https://en.wikipedia.org/wiki/1925_serum_run_to_Nome)
- St Kilda (Écosse), 1727 : 11 personnes oubliées 9 mois sur un rocher. Trop proche de Tromelin pour les enchaîner. [Scottish Studies](https://open.journals.ed.ac.uk/ScottishStudies/article/download/695/703/956)
- Nebraska, 1888 : le blizzard des écoliers. [Census Bureau](https://www.census.gov/about/history/stories/monthly/2026/january-2026.html) ; [Wikipédia](https://en.wikipedia.org/wiki/Schoolhouse_Blizzard)
- Boston, 1919 : la vague de mélasse. Ouverture notée 8/10, mais aucune source lue.
- Non vérifiés : Londres 1854 (choléra), Égypte vers 1157 av. J.-C. (grève), Versailles côté domestiques. Japon, village maudit : aucune preuve.

## Réponses aux questions du 29/12 au soir
1. La menace directe retient-elle mieux ? Possible : de 3 à 5 s, Paris perd 8 points, Pirates 13, Pompéi 14. Pas prouvé, tout a changé en même temps.
2. Une action entre 5 et 9 s, et la date à l'écran seulement : fait dans les nouveaux scripts.
3. @dilemme.de.ouf ne reçoit plus la série, et Windsor y compte 0 vidéo publique. Ses idées sont dans `dilemme/JOURNAL.md`.

## Avis de l'équipe
| Date | Rôle | Avis en une ligne | Avait vu juste (48 h) ? |
|---|---|---|---|
| 29/12 | Analyste | La moitié part avant 2 s : globe à 1,2 s, puis le danger tout de suite | à lire |
| 29/12 | Chasseur d'idées | Gévaudan en premier, puis Halifax, Tromelin, Strasbourg, Égypte | à lire |
| 29/12 | Scénariste | Préfère Halifax à Versailles | à lire |
| 29/12 | Spectateur (à l'aveugle) | Gévaudan 8,5 ; Strasbourg 7,5 ; Tromelin 7,5 ; Halifax 7 | à lire |
| 29/12 | Grok Bot (extérieur) | Seule correction proposée au Gévaudan : douze ans au lieu de onze ; aucune tendance historique trouvée sur X, TikTok pas ouvert. Partirait à « Toi, tu as onze ans » : phrase réécrite avec sa version | à lire |
| 29/12 | Muse (extérieure) | Partirait dès la question du globe ; voudrait ouvrir sur la menace. Ira chercher l'ami | illisible |
| 30/12 | Analyste | 2 s de blanc sous le globe : le remplir ou le couper. Viser 45 % à 5 s | à lire |
| 30/12 | Chasseur d'idées | France 1709 d'abord, le mieux prouvé ; puis Nome, Courrières, St Kilda, Nebraska | à lire |
| 30/12 | Scénariste | Ouverture préférée : Courrières, puis Strasbourg | à lire |
| 30/12 | Spectateur (à l'aveugle) | Halifax 8, Strasbourg 8, Courrières 7, Tromelin 7, France 1709 6, Nome 5. Ouvertures : Strasbourg 8, Boston 8 | à lire |
| 31/12 | Analyste | 52 points perdus avant 2 s, puis de 41 à 24 % entre 4 et 8 s. Dire la menace dès 0:00, viser 70 % à 1 s | à lire |
| 31/12 | Chasseur d'idées | Londres utilisable, pas les murs ; préfère ensuite la digue de 1953 | à lire |
| 31/12 | Scénariste | Londres d'abord ; choix refait : courir ou ne plus bouger | à lire |
| 31/12 | Spectateur (à l'aveugle) | Londres 7, Tromelin 6,5, Courrières 6,5, France 1709 6,5, Halifax 6, Irlande 6. Lassé par « Soudain » et « Dis-le en commentaire » répétés | à lire |

- Décision du chef, 31/12 : Londres, seul choix vraiment partagé. « Tu suis le mur » supprimé (mou et mal prouvé), « Soudain » retiré partout, appel à commenter différent dans chaque script. Réécrit une fois, pas renoté.
- Grok Bot et Muse, 31/12 : pas de question, pas nécessaire.
- Strasbourg, premiers signes (pas un verdict) : le spectateur lui donnait 8, le pari de 45 % à 5 s est mal parti (36 %).
- Décision du chef, 30/12 : Strasbourg avant Halifax (même note, meilleure ouverture). L'analyste proposait de couper le globe à 1,5 s : refusé, sa durée est un choix du propriétaire. La menace est dite dessous à la place.
- Les scripts ont été corrigés une fois après les notes du spectateur, et pas renotés.
- **Qui avait vu juste ? Impossible à dire.** Gévaudan a 0 vue, et les épisodes 1 à 3 ne sont plus publics.
- Grok Bot et Muse : pas de question aujourd'hui, pas nécessaire.

## Blocages au 31/12, 12 h
- **ElevenLabs : 259 et 23 crédits, donc 0 épisode possible** (retour fin janvier). Pas bloquant : la série utilise la voix gratuite Chatterbox.
- Windsor : accessible. Rien d'autre ne bloque.

## IDÉE DU DÉNICHEUR (2027-01-01), pour « Où tu naîtra »
Détails dans VEILLE.md. Faits NON vérifiés, 2 sources à lire avant le script.
**Idée du jour : « Où vas-tu naître cette fois ? », avec « L'EAU SORT DU SOL » en très gros sur le globe dès 0:00.** Paris, janvier 1910, la grande crue. Ta grand-mère est bloquée au premier étage, l'eau monte, un seul passage de planches, qui plie. En dernier : « Tu la portes sur les planches… ou tu la laisses pour aller chercher une barque ? » Grand-mère inventée.
Idéal vers la fin janvier, pour l'anniversaire. Courrières 1906, déjà écrit plus haut, peut passer avant.
Rappel : @zilostory (français) a un format très proche ; ne pas reprendre Pont-Saint-Esprit 1951.

En réserve : Courrières 1906, Halifax 1917 et France 1709, écrits plus haut.
