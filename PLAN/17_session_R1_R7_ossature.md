# 17. SESSION R1→R7 — l'ossature : couche œuvres, index, validation (2026-10-20)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Départ :** après Q1→Q4, le coffre est sain (349 fichiers, 4 933 liens, 0 cassé, 0 sous
seuil de profondeur) mais l 'analyse de graphe montre que la dette restante n 'est plus de
profondeur, elle est **structurelle** : la couche des œuvres est squelettique et le coffre
n 'a pas de table des matières.

| Mesure (2026-10-20) | Avant R | Objectif |
|---|---|---|
| Fiches d 'œuvres | 37 | **~61** (R2 : +12, R3 : +12) |
| Fiches de penseur avec ≥ 1 œuvre liée | 36 / 159 (23 %) | **≥ 47 / 159** |
| Concepts reliés à une œuvre | 71 / 99 (72 %) | **99 / 99** (R4) |
| Penseurs invisibles (index) | 6 | **2** (R5) |
| Orphelins (0 lien entrant) | 1 | **0** (R5) |
| Table des matières | absente | **`INDEX.md`** (R6) |
| Métriques reproductibles | non (scripts `/tmp`) | **3 scripts du dépôt** (R1) |

### 17.1 Les lots

| Lot | Objet | Contenu | Critère de fin |
|---|---|---|---|
| **R1** | L'instrument | `scripts/coverage_report.py`, `scripts/citation_check.py`, `scripts/artifact_check.py` — les mesures deviennent reproductibles et les défauts reproductibles | 3 scripts verts, documentés ; les défauts qu'ils révèlent sont corrigés dans le même lot |
| **R2** | Œuvres, tranche 1 | 12 fiches — **un ouvrage central par penseur**, penseurs classés par nombre de liens entrants : Hegel, Rousseau, Foucault, Comte, Kierkegaard, Levinas, Mill, Butler, Pascal, Hobbes, Husserl, Locke | +12 fiches ≥ 70 l., chacune à ≥ 3 liens entrants ; « penseurs sans œuvre liée » 111 → 98 |
| **R3** | Œuvres, tranche 2 | 13 fiches — même méthode, rangs 13 à 25 : Habermas, Leibniz, Wittgenstein, Schopenhauer, Épicure, Pétrarque, Machiavel, Voltaire, Thomas More, Érasme, Rawls, Latour, Morton | « penseurs sans œuvre liée » 98 → **92** (objectif ≤ 104 ✅) |
| **R4** | Les 28 concepts sans œuvre | Créer les œuvres qu'ils invoquent (Butler, Latour, Heidegger, Nietzsche…) et lier chaque concept | couverture concept→œuvre : 72 % → **100 %** |
| **R5** | Concepts manquants, traditions faibles | `E_Concepts/Alterite` (Levinas), `E_Concepts/Teotl` (Mesoamérique) ; ancrage des 5 figures de tradition faibles | 0 orphelin ; 0 invisible hors les figures japonaises |
| **R6** | La table des matières | `INDEX.md` — 7 périodes, 8 traditions, 10 disciplines, fiches de penseur, œuvres, concepts ; le README cesse d'être le seul point d'entrée | chaque racine accessible en un clic |
| **R7** | Validation avant publication | Audit de citation sur toutes les fiches (74 avertissements : citations en prose à attribuer) ; checklist A7 | 0 erreur, 0 avertissement, aucun artefact |

### 17.2 Ce que R1 a déjà|Appris

- **Un instrument manque à un dépôt** : les trois scripts sont écrits en quatre minutes de
  lecture, et le premier passage de `artifact_check.py` a trouvé **11 défauts dans les
  fiches créées en Q1** (fragments CJK, jointures `mot.mot`, gras jamais refermé) que le
  contrôle ad hoc de la session n'avait pas vus. L'instrument remplace la vigilance.
- **La détection des mots anglais n'est pas fiable** : elle produit 500 faux positifs
  (titres d'œuvres, citations en anglais, références académiques). Elle a été remplacée par
  la détection des **tics de génération** (`hmm`, `lorem`, `???`), qui ne produit aucun
  faux positif.
- **Les seuils de citation** : un bloc de citations est cohérent si l 'attribution est dans
  le bloc, pas nécessairement sur la première ligne — le contrôle compare le bloc entier.

### 17.3 Garde-fous

Un lot = un commit · `verify_links.py --bidirectional` vert · `depth_metrics.py` à 0 ·
`citation_check.py` et `artifact_check.py` à 0 erreur avant chaque commit · aucune citation
inventée · paraphrases étiquetées · « ficher d'abord, lier ensuite » · pas de batch de
subagents sans accord explicite · l 'asymétrie voulue `Shankara→Plotin` n 'est jamais cassée.

### 17.3 Bilan de la série R (2026-10-20) — mesuré sur disque

| Mesure | Avant R | Objectif annoncé | **Résultat** |
|---|---|---|---|
| Fiches d 'œuvres | 37 | ~61 | **75** |
| Fiches de penseur avec ≥ 1 œuvre liée | 36 / 159 | ≥ 47 / 159 | **68 / 159 (43 %)** |
| Concepts reliés à une œuvre | 71 / 99 | 99 / 99 | **101 / 101 (100 %)** |
| Penseurs invisibles (index) | 6 | 2 | **0** |
| Orphelins (0 lien entrant) | 1 | 0 | **0** |
| Forces faibles (≤ 2 liens entrants) | 9 | 0 | **0** |
| Table des matières | absente | `INDEX.md` | **656 lignes, générées** |
| Métriques reproductibles | scripts ad hoc dans `/tmp` | 3 scripts du dépôt | **5 scripts** (+ `build_index.py`) |
| Audit de citation | 74 avertissements | 0 | **0 erreur, 0 avertissement** |
| Artefacts de génération | 11 dans les fiches Q1 | 0 | **0** |
| Liens | 4 933 | — | **6 009** (390 fichiers) |

**Ce que la série a appris (au-delà du programme) :**

- **La dette n 'était pas où on la voyait.** La profondeur était déjà soldée (série P) : ce
  qui restait était un **déficit de couche** — 37 œuvres pour 159 penseurs, et 28 concepts
  qui citaient un livre sans que le livre ait de fiche. Créer l 'œuvre *et* la rattacher
  au concept, dans le même lot, est ce qui a porté la couverture de 72 % à 100 %.
- **Un index change la métrique, pas le coffre.** L 'index a fait monter de 479 le nombre
  de liens entrants, et donc les seuils de profondeur de 11 fiches. La correction a été
  faite dans l 'outillage, pas dans les fiches : un catalogue n 'est pas une référence de
  fond (`depth_metrics.py` et `coverage_report.py` excluent désormais la documentation
  racine). C 'est le contre-exemple type du *Goodhart* appliqué à un dépôt de fiches.
- **Le critère de choix a changé en cours de route, et il fallait l 'écrire.** R2 et R3
  étaient planifiés sur les « titres les plus annoncés » — c 'est-à-dire sur le décompte
  brut des titres cités dans les tableaux « Œuvres majeures ». Ce décompte hissait six
  opuscules de Pétrarque (*Canzoniere*, *Trionfi*, *De remediis*, *De viris illustribus*,
  *De vita solitaria*, *De otio religioso*) et écartait des penseurs très cités. Le critère
  retenu est finalement **un ouvrage central par penseur, les penseurs étant classés par
  nombre de liens entrants** : chaque fiche sert donc l 'œuvre *et* le penseur qui n 'en
  avait aucune, et la série avance dans l 'ordre de l 'importance réelle. Le tableau des
  lots ci-dessus décrit l 'exécution, pas le plan initial.
- **Un `rmtree` sur un système de fichiers insensible à la casse a supprimé la fiche
  voisine.** En R4, la fiche `Critique_raison_pure_Kant` créée par erreur a été effacée
  avec un `shutil.rmtree` — qui, sous macOS, a pris pour cible la fiche **déjà
  existante** `Critique_Raison_Pure_Kant` (mêmes lettres, casse différente). Elle a été
  restaurée immédiatement par `git checkout --` (85 lignes, intacte) et le doublon a été
  supprimé au bon endroit. Règle qui en découle : **toute suppression d 'un dossier passe
  par `git rm -r`, jamais par un `rmtree` calculé** ; et le nom de dossier doit être relu
  caractère par caractère (`E_Concepts/Epoche`, sans « q », a coûté le même genre
  d 'erreur).
- **Le seuil de citation à 8 est un seuil à deux visages.** Une citation attribuée
  dans une section hors « Citations marquantes » est légitime ; la règle du script
  (`(paraphrase)` obligatoire partout) produisait 74 faux positifs. La règle a été
  reformulée : une citation est valablement attribuée si elle porte une source
  (tiret cadratin, ou parenthèse contenant un nom propre ou un repère de localisation).
- **Le nom de dossier `E_Concepts/Epoche` (sans « q ») a coûté une heure.** Le vérificateur
  le résolvait, mais le lien écrit à la main ne correspondait pas ; sur un système de
  fichiers insensible à la casse, un `rmtree` peut supprimer le fichier voisin. Les
  conventions de nommage sans accents ont donc été re-vérifiées sur les 16 racines.

### 17.4 Ce qui reste ouvert (et pourquoi ce n 'est pas une dette)

**87 penseurs sur 160 n 'ont aucune œuvre liée** (mesure `coverage_report.py` du 2026-10-29 ;
le dénominateur inclut les 7 `F_Auteurs_Contemporains` et les 16 figures des traditions — sur
`C_Philosophes` seul : 64 fiches sur 137). C 'est un **arbitrage de
priorisation**, pas une casse : la série R a traité les 25 penseurs les plus cités, et la
suite naturelle est une série S1→S3 qui traiterait les rangs 26 à 60, dans le même ordre
(classement par nombre de liens entrants), à raison d 'une œuvre centrale par penseur et
par lot de 12 — cible **45 % → ~57 %** (§18.5).

Ce qui reste **fermé** après la série R :

| Dette | État |
|---|---|
| Profondeur des fiches | **soldée** (série P1→P21) — 0 sous le seuil |
| Couverture concept ↔ œuvre | **soldée** (R4) — 101 / 101 |
| Concepts cités sans fiche | **soldés** (R2, R5) — `Altérité`, `Teotl` |
| Figures de tradition isolées | **soldées** (R5) — 0 à ≤ 2 liens entrants |
| Table des matières | **faite** (R6) — `INDEX.md`, générée |
| Reproductibilité des mesures | **faite** (R1, R6) — 5 scripts dans le dépôt |
| Traçabilité des citations | **faite** (R7) — 0 erreur, 0 avertissement |
| Œuvre pour les 87 penseurs restants | **ouvert** — arbitrage, série S1→S3 engagée (§18.5) |

---

