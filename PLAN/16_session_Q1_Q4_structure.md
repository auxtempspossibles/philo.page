# 16. SESSION Q1→Q4 — la structure du coffre (2026-10-20)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Départ :** la série P1→P21 avait soldé la dette de profondeur (`depth_metrics.py` : 0 sous
seuil), mais l 'analyse de graphe montrait que le coffre avait une **autre** dette, structurelle :
la couche « œuvres » et l 'index étaient squelettiques.

| Mesure (2026-10-20) | Avant Q | Après Q |
|---|---|---|
| Fiches d 'œuvres | 30 | **37** |
| Concepts reliés à au moins une œuvre | 20 / 99 (20 %) | **71 / 99 (72 %)** |
| Penseurs sans lien entrant depuis une page de période | 19 | **2** (Dōgen et Watsuji, désormais dans leur tradition) |
| Penseurs à ≤ 2 liens entrants | 16 | **9** (dont 5 figures de tradition à faible densité) |
| Œuvres canoniques à ≤ 2 liens entrants | 11 | **0** |
| Fiches de penseur (toutes traditions) | 138 | **152** (136 + 16) |
| Liens / fichiers (périmètre du coffre) | 4 675 liens / 339 fichiers | **4 933 liens / 349 fichiers** |

### 16.1 Les quatre lots

| Lot | Objet | Contenu |
|---|---|---|
| **Q1** | Couche œuvres — création | 7 fiches d 'œuvres pour les textes les plus cités du corpus : `Metaphysique_Aristote` (80 l.), `Apologie_Socrate` (78 l.), `Essais_Montaigne` (76 l.), `Cinquieme_Meditation_Descartes` (73 l.), `Criton_Platon` (71 l.), `Encyclopedie_Diderot` (71 l.), `De_Anima_Aristote` (70 l.) — plus le maillage : 7 tableaux « Œuvres majeures » convertis en liens, 5 lignes ajoutées (Socrate, Thomas d 'Aquin, Descartes), 30 liens concept → œuvre, 3 réciproques |
| **Q2** | Couche œuvres — maillage | Les 11 œuvres canoniques à ≤ 2 liens sont ancrées par les fiches qui les citent (30 liens, chacun justifié par une mention réelle dans la fiche cible) ; 4 mentions justifiées ajoutées là où l 'auteur était absent (Beauvoir, Simondon, Debord) ; rééquilibrage de profondeur de 3 œuvres et de la Matière |
| **Q3** | Index | 19 penseurs invisibles → 2 : figures inscrites dans les pages de période (Xénophon, Bruni, Budé, La Ramée, Pomponazzi, Newton, Poe, Lacan, Freud, Jung, Kuhn, Proust, Laplace, Debord, Stiegler, Lefebvre), 3 lignes de tableau complétées, 14 liens d 'ancrage concept → penseur, les 2 micro-dettes soldées (Mystere → Plotin, Libre arbitre → Pomponazzi), 13 réciproques |
| **Q4** | Traditions | 3 fiches créées (Philon d 'Alexandrie, Maïmonide, Ibn Khaldoun) ; Dōgen et Watsuji déplacés vers `A_Grege_Traditions/Japonaise/` (5 liens entrants corrigés) ; pages Hébraïque, Islamique et Japonaise mises à jour ; 10 réciproques |

### 16.2 Ce que la série a appris

- **Le seuil de profondeur est un movable, pas un plancher** : ajouter des liens fait remonter
  la catégorie d 'une fiche (45 l. au-delà de 8 citations, 30 l. en deçà). Six fiches ont dû
  être complétées une seconde fois (Simulacre, Anthropocène, Communs, Matière, De l 'âme,
  Organon, Éthique à Nicomède, Généalogie de la morale, Structure des révolutions
  scientifiques, Modernité liquide).
- **L 'index était un trou plus grave que la profondeur** : une page de période est la porte
  d 'entrée du coffre, et 19 penseurs y étaient invisibles.
- **Les traditions sont une question de classement autant que de contenu** : Dōgen et Watsuji
  étaient des « philosophes occidentaux » du point de vue du dossier. Leur déplacement, avec
  correction de tous les liens entrants, a rendu la page japonaise cohérente.
- **La vérification des liens a un coût réel** : chaque lot a produit des liens cassés
  (noms de fichiers inexistants, cibles absentes) et des réciproques manquantes — d 'où le
  contrôle systématique avant chaque commit.

### 16.3 Reste ouvert

- **116 fiches de penseur sur 152 n 'ont toujours aucune œuvre liée** : c 'est la limite
  structurelle d 'un corpus de 37 œuvres pour 152 penseurs. Le rattrapage suppose des
  fiches d 'œuvres, pas du maillage — c 'est le chantier suivant, s 'il y en a un.
- 5 figures de tradition (Confucius, Han Feizi, Mahavira, Nezahualcoyotl, Mogobe Ramose)
  restent à ≤ 2 liens entrants : elles gagneraient à être liées à leur page de tradition et
  à un concept.
- L 'asymétrie `Shankara→Plotin` reste la seule réciproque manquante — voulue.

