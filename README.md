# Philo — Arborescence

> **Point d'entrée** : la table des matières complète du coffre est dans
> [`INDEX.md`](./INDEX.md) — 7 périodes, 8 traditions, 10 disciplines,
> 143 fiches de penseur, 75 œuvres et 101 concepts, tous liens vérifiés.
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

| Fichier | Rôle |
|---|---|
| [PLAN](./PLAN) | **Entrée. Quoi faire maintenant**, dans quel ordre, critères de sortie, pièges. |
| [TODO](./TODO) | Source de vérité de l'avancement : phases 0→7, métriques, historique des commits. |
| [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE) | Modèle de fiche penseur + taxonomie des 4 relations (Filiation · Influence · Opposition · Continuité). |
| [D_Oeuvres/_TEMPLATE](./D_Oeuvres/_TEMPLATE) | Modèle de fiche œuvre — à suivre à la lettre. |
| [`scripts/verify_links.py`](./scripts/verify_links.py) | Gate avant tout commit. `--bidirectional <dossier>` vérifie les retours des hubs. |
| [`scripts/depth_metrics.py`](./scripts/depth_metrics.py) | Profondeur : signale les fiches sous le seuil (penseur 50/80 l., œuvre 55/70 l., concept 30/45 l.). |
| [`scripts/coverage_report.py`](./scripts/coverage_report.py) | **Structure** : couverture œuvre↔penseur, concept↔œuvre, invisibilité dans l'index, forces faibles, orphelins, densité. `--json`, `--strict` (garde-fou à budget). |
| [`scripts/build_index.py`](./scripts/build_index.py) | **Index** : génère `INDEX.md`, la table des matières du coffre (7 périodes, 8 traditions, 10 disciplines, penseurs, œuvres, concepts) ; `--check` vérifie que l'index est à jour |
| [`scripts/citation_check.py`](./scripts/citation_check.py) | Discipline des citations : bloc sans attribution, source vide, URL non-HTTPS, citation en prose. |
| [`scripts/artifact_check.py`](./scripts/artifact_check.py) | Artefacts de génération : fragments non latins, jointures `mot.mot`, gras impairs, tableaux à colonnes variables, tics de rédaction. |

**Vérification systématique** :

```bash
python3 scripts/verify_links.py                                   # « LIENS CASSÉS : AUCUN ✓ »
python3 scripts/verify_links.py --bidirectional 07_Contemporain   # retours, après création d'une fiche
python3 scripts/depth_metrics.py                                  # « TOTAL sous seuil : 0 »
python3 scripts/citation_check.py                                 # « Erreurs : 0 »
python3 scripts/artifact_check.py                                 # « OK ✓ — aucun artefact détecté »
python3 scripts/coverage_report.py --strict                       # budget de structure respecté ?
```

⚠️ Le script **accepte deux syntaxes de liens** (`[[X|…]]` depuis la racine **et** `[[../../X|…]]`
relatif) : il ne peut donc pas garantir qu'un lien soit vivant dans le graphe Obsidian. Voir `PLAN.md` §3.

## État de qualité (checklist A7 — 2026-10-20)

| Critère | État |
|---|---|
| `verify_links.py` : 0 lien cassé, 0 fuite `wiki/` | ✅ 349 fichiers, 4 932 liens |
| Bidirectionnalité des hubs | ✅ z dette (hors `Shankara→Plotin`, asymétrie voulue) |
| Doublons de fiches penseurs | ✅ 0 (doublon Kierkegaard fusionné) |
| Hubs majeurs (Mill, Arendt) ≥ 85 lignes | ✅ 87 l., 86 l. |
| Œuvres fondamentales ≥ 70 lignes | ✅ 0 œuvre sous seuil (Kuhn 56, seuil 55) |
| 12 concepts noyaux ≥ 45 lignes | ✅ (Liberté, Vérité, Connaissance, Être, Justice, Raison, Dialectique, Bien, Méthode, Progrès, Histoire, Eudaimonia) |
| Penseurs < 50 lignes | ✅ 0 penseur sous seuil |
| Concepts sous seuil | ✅ **0** — la dette de profondeur est soldée (série P1→P21, 2026-10-20) |
| Concept `Angoisse` scindé | ✅ `Angoissee` (catégorie technique) / `Angoisse_existentielle` (grille des 8 troubles, 102 l.) |
| Stoïciens impériaux | ✅ `Epictete` 85 l. · `Seneque` 93 l. · `Marc_Aurele` 87 l. + 4 œuvres (70-73 l.) |
| Citations inventées connues | ✅ aucune sur les fiches de la session L1→L8 (citations vérifiées ou paraphrases étiquetées) |

| `citation_check.py` : 0 erreur | ✅ 0 erreur (74 avertissements : citations en prose à attribuer — série R7) |
| `artifact_check.py` : 0 artefact | ✅ 0 artefact |

> Plus aucun item sous le seuil de profondeur (série P1→P21) ni sous la dette de structure (série Q1→Q4 : couche œuvres, index des périodes, traditions). **Reste ouvert (série R)** : 123 fiches de penseur sur 159 sans œuvre liée, 28 concepts sur 99 sans œuvre liée, pas de table des matières. Détail dans [PLAN](./PLAN) §15-§17 et [GOAL](./GOAL).
