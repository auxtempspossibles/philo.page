# Philo — Arborescence

[![Porte de qualité](https://github.com/soloofboom/Philo/actions/workflows/quality.yml/badge.svg)](https://github.com/soloofboom/Philo/actions/workflows/quality.yml)

> **Point d'entrée** : la table des matières complète du coffre est dans
> [`INDEX.md`](./INDEX.md) — 7 périodes, 8 traditions, 11 disciplines,
> 152 fiches de penseur, 94 œuvres et 104 concepts, tous liens vérifiés.
> `INDEX.md` est **généré** par [`scripts/build_index.py`](./scripts/build_index.py) :
> après toute création de fiche, relancer `python3 scripts/build_index.py`.

## Structure des dossiers

### Chronologie (axe historique)
| Dossier | Période |
|---|---|
| `01_Antiquite/` | Pré-socratiques, Socrate/Platon/Aristote, Écoles hellénistiques, Néoplatonisme |
| `02_Moyen_Age/` | Patristique, Scolastique |
| `03_Renaissance/` | Humanisme, Renaissance |
| `04_Modernite/` | Rationalisme, Empirisme, Lumières |
| `05_XIXe_Siecle/` | Idéalisme, Marx, Nietzsche, Kierkegaard… |
| `06_Xxe_Siecle/` | Phénoménologie, Existentialisme, Analytique… |
| `07_Contemporain/` | XXIe siècle |

### Traditions non-occidentales
| Dossier | Contenu |
|---|---|
| `A_Grege_Traditions/Chinoise/` | Confucianisme, Daoisme, Legalisme… |
| `A_Grege_Traditions/Indienne/` | Bouddhisme, Hinduisme, Jainisme… |
| `A_Grege_Traditions/Africaine/` | Philosophie africaine |
| `A_Grege_Traditions/Moyen_Orientale/` | Philosophie du Moyen-Orient |

### Disciplines (par matière)
| Dossier | Contenu |
|---|---|
| `B_Disciplines/Metaphysique/` | Être, réalité, causalité… |
| `B_Disciplines/Ontologie/` | Être, essence, existence, universaux… |
| `B_Disciplines/Epistemologie/` | Connaissance, vérité, croyance… |
| `B_Disciplines/Ethique/` | Morale, bien, vertu… |
| `B_Disciplines/Logique/` | Raisonnement, validité… |
| `B_Disciplines/Esthetique/` | Beauté, art, jugement… |
| `B_Disciplines/Philosophie_Politique/` | Justice, pouvoir, État… |
| `B_Disciplines/Philosophie_de_lEsprit/` | Conscience, mental, corps… |
| `B_Disciplines/Existentialisme/` | Existence, liberté, sens… |
| `B_Disciplines/Phenomenologie/` | Conscience, perception, intentionnalité… |

### Par penseur
- `C_Philosophes/` — Une **fiche .md par philosophe** (ex. `Platon.md`, `Descartes.md`)
  - Convention : les dossiers chronologiques (`01`→`07`) ne dupliquent pas ces fiches ;
    ils contiennent des **fiches de période** (`periode.md`) qui lient vers `C_Philosophes/`.

### Par œuvre
- `D_Oeuvres/` — Un sous-dossier par livre ou texte célèbre (ex. `Republique_Platon/`)

### Par concept
- `E_Concepts/` — Un sous-dossier par concept abstrait (ex. `Liberte/`, `Connaissance/`)

### Auteurs contemporains
- `F_Auteurs_Contemporains/` — Philosophes récents ou vivants

## Usage

Chaque dossier peut contenir :
- `notes/` — Notes de lecture, réflexions personnelles
- `textes/` — Extraits ou textes complets d'œuvres
- `commentaires/` — Analyses, commentaires critiques

## Conventions de nommage
- Dossiers en **camelCase** ou `_` pour les espaces
- Pas d'accents dans les noms de dossiers (sauf README)
- Ordre alphabétique pour les sous-dossiers

## Reprendre le travail — ordre de lecture

> **Depuis le 2026-11-24, la reprise se lit en trois fichiers** : [`NOW.md`](./NOW.md) →
> [`AGENTS.md`](./AGENTS.md) → [`PLAN.md`](./PLAN.md) (~18 Ko). Tout le reste se **demande** :
> une section `PLAN/NN_*.md`, une fiche, un `git log`. Cf. l'ordre de lecture complet en
> [`AGENTS.md`](./AGENTS.md).

| Fichier | Rôle |
|---|---|
| **[NOW](./NOW)** | **Entrée. État mesuré du jour** : porte, chiffres, file immédiate, dernier lot (~4 Ko). |
| [AGENTS](./AGENTS) | **Règles, commandes, conventions, pièges** — ce qui **ne change pas** d'une session à l'autre. **Jamais l'état du jour.** |
| [PLAN](./PLAN) | La **file vivante seule** (quoi faire, dans quel ordre). **Une session n'y ajoute jamais une §** : elle écrit `PLAN/NN_<sujet>.md`. |
| [`PLAN/`](./PLAN/README.md) | Les **34 fichiers de section** (§0 → §33) d'archives, une par fichier — à lire **sur demande nominative** seulement. |
| [TODO](./TODO) | Registre d'avancement : blocs « Dernière mise à jour » datés, métriques, **hashes de commit**. |
| [JOURNAL](./JOURNAL) | Récit des sessions, le plus récent en tête (daté : chiffres **historiques**). |
| [VERIFICATION](./VERIFICATION) | Sourcer, chercher en ligne, **accessibilité réelle mesurée des corpus**, pièges de collation. |
| [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE) | Modèle de fiche penseur + taxonomie des 4 relations (Filiation · Influence · Opposition · Continuité). |
| [D_Oeuvres/_TEMPLATE](./D_Oeuvres/_TEMPLATE) | Modèle de fiche œuvre — à suivre à la lettre. |
| [`scripts/verify_links.py`](./scripts/verify_links.py) | Gate avant tout commit. `--bidirectional <dossier>` vérifie les retours des hubs. |
| [`scripts/depth_metrics.py`](./scripts/depth_metrics.py) | Profondeur : signale les fiches sous le seuil (penseur 50/80 l., œuvre 55/70 l., concept 30/45 l.). |
| [`scripts/coverage_report.py`](./scripts/coverage_report.py) | **Structure** : couverture œuvre↔penseur, concept↔œuvre, invisibilité dans l'index, forces faibles, orphelins, densité. `--json`, `--strict` (garde-fou à budget). |
| [`scripts/coverage_authors.py`](./scripts/coverage_authors.py) | **Couverture au sens strict** : distingue « lié par une fiche d'œuvre » (le compteur de la porte) de « **déclaré auteur** d'une fiche d'œuvre », et liste les penseurs comptés sur simple mention. |
| [`scripts/ia_page.py`](./scripts/ia_page.py) | **Collation** : extrait **une page** d'un imprimé numérisé sur archive.org par requêtes HTTP `Range` (pas de téléchargement du volume), et la convertit en PNG. |
| [`scripts/build_index.py`](./scripts/build_index.py) | **Index** : génère `INDEX.md`, la table des matières du coffre (7 périodes, 8 traditions, 11 disciplines, penseurs, œuvres, concepts) ; `--check` vérifie que l'index est à jour |
| [`scripts/citation_check.py`](./scripts/citation_check.py) | Discipline des citations : bloc sans attribution, source vide, URL non-HTTPS, citation en prose. |
| [`scripts/artifact_check.py`](./scripts/artifact_check.py) | Artefacts de génération : fragments non latins, jointures `mot.mot`, gras impairs, tableaux à colonnes variables, tics de rédaction. |
| [`scripts/quality_gate.py`](./scripts/quality_gate.py) | **Porte de qualité** : enchaîne tous les garde-fous ci-dessus et sort en code ≠ 0 dès qu'un seul échoue. C'est le point d'entrée unique — en local et en CI (`.github/workflows/quality.yml`). |

**Vérification systématique** — une seule commande suffit désormais :

```bash
python3 scripts/quality_gate.py                                     # « PORTE OUVERTE » (code 0) ou « PORTE FERMÉE » (code 1)
```

Elle rejoue dans l'ordre : `verify_links.py`, `verify_links.py --bidirectional`,
`depth_metrics.py`, `citation_check.py`, `artifact_check.py`, `build_index.py --check`,
**un contrôle de casse des liens** (invisible sur macOS, visible sur Linux — voir ci-dessous),
puis `coverage_report.py` en information. Le détail, contrôle par contrôle :

```bash
python3 scripts/verify_links.py                                   # « LIENS CASSÉS : AUCUN ✓ »
python3 scripts/verify_links.py --bidirectional 07_Contemporain   # retours, après création d'une fiche
python3 scripts/depth_metrics.py                                  # « TOTAL sous seuil : 0 »
python3 scripts/citation_check.py                                 # « Erreurs : 0 »
python3 scripts/artifact_check.py                                 # « OK ✓ — aucun artefact détecté »
python3 scripts/coverage_report.py --strict                       # budget de structure respecté ?
```

> **La porte est automatique depuis le 2026-11-06** : `.github/workflows/quality.yml`
> rejoue `scripts/quality_gate.py` à chaque push sur `main` et à chaque PR. Un push
> qui casse un garde-fou est refusé — l'état propre ne dépend plus de la mémoire
> de l'agent qui écrit. Le badge en tête de fichier montre l'état du dernier run.
>
> ⚠️ **Pourquoi la CI tourne sur Linux et pas seulement en local** : macOS ne distingue
> pas la casse dans les noms de fichiers. Un lien vers `C_Philosophes/Zenon_de_kition`
> y résout vers `Zenon_de_Kition.md` sans broncher et passe tous les garde-fous locaux ;
> sur Linux, le même lien est **cassé**. Le premier run de la CI a trouvé 3 liens de ce
> type (`Seneque`, `Epictete`, `Marc_Aurele`) que macOS ne pouvait pas voir. D'où la
> 7ᵉ porte — « casse des liens » — qui rend l'écart visible **aussi** en local.

⚠️ Le script **accepte deux syntaxes de liens** (`[[X|…]]` depuis la racine **et** `[[../../X|…]]`
relatif) : il ne peut donc pas garantir qu'un lien soit vivant dans le graphe Obsidian. Voir [`PLAN/03_conventions_liens.md`](./PLAN/03_conventions_liens.md).

## État de qualité (remesuré le 2026-11-25 sur `eda589f`, porte relancée)

Les compteurs ci-dessous sont **vérifiés sur disque**, en une seule commande :

```bash
python3 scripts/quality_gate.py    # « PORTE OUVERTE » (code 0) — rejoue tous les garde-fous
```

| Critère | État vérifié |
|---|---|
| Porte de qualité | ✅ **ouverte** — `scripts/quality_gate.py`, rejouée à chaque push et à chaque PR par `.github/workflows/quality.yml` |
| `verify_links.py` : 0 lien cassé, 0 fuite `wiki/` | ✅ **426 fichiers**, **7 806 liens**, 0 cassé |
| Bidirectionnalité des hubs | ✅ **0** retour manquant |
| Profondeur : 0 fiche sous le seuil | ✅ **TOTAL sous seuil : 0** (penseurs, œuvres, concepts) |
| `citation_check.py` : 0 erreur, 0 avertissement | ✅ **0 / 0** — chaque citation porte sa source ou la mention « (paraphrase) » |
| `artifact_check.py` : 0 artefact | ✅ **0** (fragments CJK/Cyrillique, jointures `mot.mot`, gras, tables, tics) |
| `build_index.py --check` | ✅ `INDEX.md` à jour — **703 lignes**, **généré** par `scripts/build_index.py` |
| Couverture œuvre ↔ penseur | **97 / 168 (57 %)** — 71 penseurs sans œuvre liée. ⚠️ **Deux sens à ne pas confondre** (`scripts/coverage_authors.py`) : le compteur de la porte compte tout penseur **lié** par une fiche d'œuvre, y compris sur **simple mention** — **12** sont dans ce cas (Ficin, Nicolas de Cues, **Parménide**, Fourier, Proudhon, Owen, Renouvier, Peirce, Rorty, Arendt, Newton, Thalès). **Au sens strict — auteur déclaré — : 85 / 168 (50 %).** ⚠️ Le chiffre de « 3 faux positifs » que portaient les docs n'était que le solde de la fiche Bruno, pas une mesure. |
| Œuvres **dont le penseur n'a aucune fiche d'œuvre à son nom** | **94** fiches d'œuvre pour **85** auteurs déclarés (co-auctorités : Encyclopédie, *Le Capital*, *5ᵉ Méditation*) |
| Couverture concept ↔ œuvre | ✅ **104 / 104 (100 %)** — toutes les notions sont atteintes par une fiche d'œuvre |
| Forces faibles (≤ 2 liens entrants) | ⚠️ **5** œuvres à 1 ou 2 liens entrants, toutes câblées depuis leur auteur : *De l'esprit des lois*, *Ennéades*, *Le Mythe de Sisyphe*, *Novum Organum*, *Somme de logique* |
| Orphelins (0 lien entrant) | ✅ **0** |
| Penseurs invisibles dans l 'index | ✅ **0** |
| Doublons de fiches penseurs | ✅ 0 (doublon Kierkegaard fusionné) |
| Périmètre | ✅ 7 périodes · 8 traditions · 11 disciplines · **152** fiches de penseur (143 + 9 auteurs contemporains) · **94** œuvres · **104** concepts |
| Concept `Angoisse` scindé | ✅ `Angoissee` (catégorie technique) / `Angoisse_existentielle` (grille des 8 troubles) |
| Concepts clés créés cette année | ✅ `Alterite` (Levinas), `Teotl` (Mesoamérique) |
| Citations inventées | ✅ aucune : les citations sont sourcées, les reformulations étiquetées « (paraphrase) » |

> La dette de profondeur est soldée (série P1→P21), la dette de structure l 'est aussi
> (série Q1→Q4 pour la couche œuvres, série R1→R7 pour l 'ossature complète).
> **Reste ouvert** : **71 fiches de penseur sur 168** n'ont aucune œuvre liée — un arbitrage de
> priorisation (la série R a traité les 25 penseurs les plus cités), non une dette bloquante.
> La **série S1** (rangs 26-60) est à **11 œuvres sur 12** : il reste `Parmenide`, à traiter après
> avoir **re-mesuré l'accessibilité du primaire** — le motif « non collationnable » est tombé pour
> Schelling le 2026-11-25. Détail : [`PLAN/18`](./PLAN/18_dette_de_fusion.md) §18.5,
> [`PLAN/33`](./PLAN/33_oeuvre_Schelling_System.md), et [GOAL](./GOAL) (chiffres **datés**).


## ✅ Checklist A7 — Validation publique

> **Objectif** : remonter tous les items en vert avant de déclarer « à jour » le corpus.
> Les seuils en pourcentage sont **remesurés** le 2026-11-06 (les deux lignes sans
> pourcentage sont désormais contrôlées en continu par la porte de qualité).

- [ ] 100 % des penseurs fondamentaux ≥ 85 lignes — ⚠️ **14 fiches de penseur sur 152** sous 85 lignes (et **0** sous le seuil de `depth_metrics`, qui pilot par nombre de citations) ; item non validé, la sélection des « fondamentaux » n'est pas outillée
- [x] 90 % des concepts centraux ≥ 40 lignes — ✅ **93 %** (97 sur 104)
- [x] 90 % des œuvres fondamentales ≥ 70 lignes — ✅ **99 %** (93 sur 94)
- [x] `verify_links.py` : **0 lien cassé**, 0 fuite `wiki/`
- [x] Bidirectionnalité à z dette (hors `Shankara→Plotin`, voulue) — ✅ **0** retour manquant
- [x] `citation_check.py` : **0 erreur, 0 avertissement**
- [x] `artifact_check.py` : **0 artefact**

---
*Créée le : 2026-10-20 (A7)*
