# Philo — Arborescence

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
| [`PLAN.md`](./PLAN.md) | **Entrée. Quoi faire maintenant**, dans quel ordre, critères de sortie, pièges. |
| [`TODO.md`](./TODO.md) | Source de vérité de l'avancement : phases 0→7, métriques, historique des commits. |
| [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) | Modèle de fiche penseur + taxonomie des 4 relations (Filiation · Influence · Opposition · Continuité). |
| [`D_Oeuvres/_TEMPLATE.md`](./D_Oeuvres/_TEMPLATE.md) | Modèle de fiche œuvre — à suivre à la lettre. |
| [`scripts/verify_links.py`](./scripts/verify_links.py) | Gate avant tout commit. `--bidirectional <dossier>` vérifie les retours des hubs. |

**Vérification systématique** :

```bash
python3 scripts/verify_links.py                                   # « LIENS CASSÉS : AUCUN ✓ »
python3 scripts/verify_links.py --bidirectional 07_Contemporain   # retours, après création d'une fiche
```

⚠️ Le script **accepte deux syntaxes de liens** (`[[X|…]]` depuis la racine **et** `[[../../X|…]]`
relatif) : il ne peut donc pas garantir qu'un lien soit vivant dans le graphe Obsidian. Voir `PLAN.md` §3.
