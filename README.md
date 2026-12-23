# Philo — Base de connaissances philosophique (`philo.page`)

[![Porte de qualité](https://github.com/auxtempspossibles/philo.page/actions/workflows/quality.yml/badge.svg)](https://github.com/auxtempspossibles/philo.page/actions/workflows/quality.yml)

**Philo** est un coffre open-source de fiches philosophiques en Markdown (compatible Obsidian et publié sur **[philo.page](https://philo.page)**) : reliées entre elles par wikilinks `[[...]]`, sourcées, et vérifiées en continu par une porte de qualité automatisée.

- **Table des matières complète** : [`INDEX.md`](./INDEX.md) *(générée automatiquement par [`scripts/build_index.py`](./scripts/build_index.py))*
- **Périmètre actuel** : **7 périodes** · **8 traditions** · **11 disciplines** · **154 fiches de penseur** (`145` dans `C_Philosophes/` + `9` dans `F_Auteurs_Contemporains/`) · **99 œuvres** · **105 concepts**
- **Contribuer (humains & agents IA)** : [`CONTRIBUTING.md`](./CONTRIBUTING.md) · [`AGENTS.md`](./AGENTS.md) · [`VERIFICATION.md`](./VERIFICATION.md)
- **Initiateur & direction** : **Jean Chri** ([auxtempspossibles](https://github.com/auxtempspossibles))
- **Licences** : [`LICENSE`](./LICENSE) — **CC BY-SA 4.0** pour le contenu philosophique · **MIT** pour `scripts/` et `site/`

---

## Structure du dépôt

### Chronologie (axe historique)
| Dossier | Période |
|---|---|
| [`01_Antiquite/`](./01_Antiquite/periode.md) | Pré-socratiques, Socrate/Platon/Aristote, Écoles hellénistiques, Néoplatonisme |
| [`02_Moyen_Age/`](./02_Moyen_Age/periode.md) | Patristique, Scolastique |
| [`03_Renaissance/`](./03_Renaissance/periode.md) | Humanisme, Philosophie politique, Science |
| [`04_Modernite/`](./04_Modernite/periode.md) | Rationalisme, Empirisme, Lumières |
| [`05_XIXe_Siecle/`](./05_XIXe_Siecle/periode.md) | Idéalisme, Marxisme, Positivisme, Spiritualisme, Existentialisme |
| [`06_Xxe_Siecle/`](./06_Xxe_Siecle/periode.md) | Phénoménologie, Existentialisme, Analytique, Langage, Cybernétique… |
| [`07_Contemporain/`](./07_Contemporain/periode.md) | Écologie politique, Genre & critique, IA & transhumanisme, Postmodernisme |

### Traditions
| Dossier | Contenu |
|---|---|
| [`A_Grege_Traditions/Africaine/`](./A_Grege_Traditions/Africaine/periode.md) | Philosophie africaine, Ubuntu |
| [`A_Grege_Traditions/Chinoise/`](./A_Grege_Traditions/Chinoise/periode.md) | Confucianisme, Daoïsme, Légisme |
| [`A_Grege_Traditions/Hebraique/`](./A_Grege_Traditions/Hebraique/periode.md) | Philon d'Alexandrie, Maïmonide |
| [`A_Grege_Traditions/Indienne/`](./A_Grege_Traditions/Indienne/periode.md) | Bouddhisme, Hindouisme, Jaïnisme |
| [`A_Grege_Traditions/Islamique/`](./A_Grege_Traditions/Islamique/periode.md) | Ibn Khaldoun |
| [`A_Grege_Traditions/Japonaise/`](./A_Grege_Traditions/Japonaise/periode.md) | Dōgen, Watsuji |
| [`A_Grege_Traditions/Moyen_Orientale/`](./A_Grege_Traditions/Moyen_Orientale/periode.md) | Al-Ghazali, Averroès, Avicenne |
| [`A_Grege_Traditions/Prescolombienne/`](./A_Grege_Traditions/Prescolombienne/periode.md) | Nezahualcoyotl, pensée mésoaméricaine |

### Disciplines
| Dossier | Contenu |
|---|---|
| [`B_Disciplines/Epistemologie/`](./B_Disciplines/Epistemologie/Epistemologie.md) | Connaissance, vérité, méthode, science |
| [`B_Disciplines/Esthetique/`](./B_Disciplines/Esthetique/Esthetique.md) | Beauté, art, jugement |
| [`B_Disciplines/Ethique/`](./B_Disciplines/Ethique/Ethique.md) | Morale, bien, vertu, devoir |
| [`B_Disciplines/Existentialisme/`](./B_Disciplines/Existentialisme/Existentialisme.md) | Existence, liberté, sens |
| [`B_Disciplines/Litterature/`](./B_Disciplines/Litterature/Litterature.md) | Philosophie et littérature |
| [`B_Disciplines/Logique/`](./B_Disciplines/Logique/Logique.md) | Raisonnement, validité |
| [`B_Disciplines/Metaphysique/`](./B_Disciplines/Metaphysique/Metaphysique.md) | Être, réalité, causalité |
| [`B_Disciplines/Ontologie/`](./B_Disciplines/Ontologie/Ontologie.md) | Être, essence, existence, universaux |
| [`B_Disciplines/Phenomenologie/`](./B_Disciplines/Phenomenologie/Phenomenologie.md) | Conscience, perception, intentionnalité |
| [`B_Disciplines/Philosophie_Politique/`](./B_Disciplines/Philosophie_Politique/Philosophie_Politique.md) | Justice, pouvoir, État |
| [`B_Disciplines/Philosophie_de_lEsprit/`](./B_Disciplines/Philosophie_de_lEsprit/Philosophie_de_lEsprit.md) | Conscience, mental, corps |

### Fiches et outillage
- `C_Philosophes/` — Une fiche `.md` par penseur (modèle : [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md))
- `D_Oeuvres/` — Un sous-dossier par œuvre majeure (modèle : [`D_Oeuvres/_TEMPLATE.md`](./D_Oeuvres/_TEMPLATE.md))
- `E_Concepts/` — Un sous-dossier par concept philosophique (modèle : [`E_Concepts/_TEMPLATE.md`](./E_Concepts/_TEMPLATE.md))
- `F_Auteurs_Contemporains/` — Penseurs contemporains
- `.collation/` — Textes primaires versionnés et manifeste [`SOURCES.json`](./.collation/SOURCES.json) permettant de prouver les citations collationnées hors ligne
- `scripts/` — Porte de qualité, vérification des liens, citations, schéma, sources, collation et index
- `site/` — Site web statique Astro générant [philo.page](https://philo.page) : les préfixes de dossiers (`01_`–`07_`, `A_`–`F_`) servent au tri dans Obsidian, tandis que le site publie automatiquement des URLs propres (`/penseurs/…`, `/oeuvres/…`, `/concepts/…`, `/disciplines/…`, `/traditions/…`, `/periodes/…`, `/contemporains/…`) avec redirection des anciens chemins.

---

## Contribuer (humains & agents IA)

Toute contribution passe par **Fork → branche dédiée → Pull Request** et doit passer la porte de qualité CI :

1. Lire [`CONTRIBUTING.md`](./CONTRIBUTING.md) (humains) et [`AGENTS.md`](./AGENTS.md) (standard unifié pour tout agent IA).
2. Consulter [`VERIFICATION.md`](./VERIFICATION.md) pour la hiérarchie des sources et les règles de citation.
3. Suivre le modèle correspondant : [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md), [`D_Oeuvres/_TEMPLATE.md`](./D_Oeuvres/_TEMPLATE.md) ou [`E_Concepts/_TEMPLATE.md`](./E_Concepts/_TEMPLATE.md).
4. Exécuter les garde-fous en local avant d'ouvrir la PR :

```bash
python3 scripts/build_index.py                         # uniquement si une fiche a été créée
python3 scripts/source_check.py <fiche-modifiee>       # vérifie le contenu HTTP des sources primaires
python3 scripts/quality_gate.py                        # porte globale (tout le coffre)
python3 scripts/quality_gate.py --changed --check-urls # porte stricte sur les fiches modifiées
```

---

## Porte de qualité & scripts

La CI (`.github/workflows/quality.yml`) exécute une **porte à deux étages** à chaque push sur `main` et à chaque Pull Request :

- **Étage 1 — Porte globale (sur tout le coffre)** :
  1. Liens wikilinks `[[...]]` valides et zéro fuite `wiki/` ([`scripts/verify_links.py`](./scripts/verify_links.py))
  2. Bidirectionnalité obligatoire des hubs vers `C_Philosophes/` (`verify_links.py --bidirectional`)
  3. Profondeur minimale pilotée par la centralité ([`scripts/depth_metrics.py`](./scripts/depth_metrics.py))
  4. Discipline des citations et URLs ([`scripts/citation_check.py`](./scripts/citation_check.py))
  5. Zéro artefact de génération ou faute de formatage ([`scripts/artifact_check.py`](./scripts/artifact_check.py))
  6. `INDEX.md` synchronisé ([`scripts/build_index.py`](./scripts/build_index.py))
  7. Casse exacte des liens (compatibilité macOS / Linux)
  8. Collation mot à mot et pagination prouvée ([`scripts/collation.py`](./scripts/collation.py))
  9. Hygiène du dépôt : liens Markdown des docs racine, nommage sans accents/espaces, anti-fuites personnelles/secrets, cohérence des mentions « collationné » ([`scripts/hygiene_check.py`](./scripts/hygiene_check.py))
  10. Unicité des titres : deux fiches classées du même type ne peuvent porter le même titre H1 — doublon bloqué, homonyme (Huxley) accepté ([`scripts/duplicate_check.py`](./scripts/duplicate_check.py))
- **Étage 2 — Porte stricte sur les fiches créées ou modifiées en PR** ([`scripts/pr_check.py`](./scripts/pr_check.py)) :
  - Schéma obligatoire par type de fiche (sections requises, `## Sources`, pied `*Fact-check :*`, `Auteur : [[...]]` pour les œuvres)
  - Au moins **2 URLs HTTPS** vérifiables dont **≥ 1 source autoritaire** (SEP, IEP, Perseus, Internet Archive, Gallica, Wikisource, Remacle, Britannica, Persée, Cairn, BnF, Wikidata, DOI, PhilPapers) — Wikipedia seule refusée
  - Vivacité HTTP des URLs ajoutées (`--check-urls` : bloque les liens inventés en 404/DNS)
  - Maillage interne minimal (`≥ 3` liens `[[...]]` dont `≥ 1` hub)
  - Statut ou locus explicite sur chaque bloc de citation `>`

### Autres utilitaires
| Script | Rôle |
|---|---|
| [`scripts/suggest_links.py`](./scripts/suggest_links.py) | Détection et application contrôlée des mentions non liées en prose (1ʳᵉ occurrence, `--diff`, `-i`, `--target`) |
| [`scripts/coverage_report.py`](./scripts/coverage_report.py) | Couverture structurelle du graphe, orphelins, forces faibles |
| [`scripts/coverage_authors.py`](./scripts/coverage_authors.py) | Couverture œuvre ↔ penseur au sens strict (auteur déclaré vs simple mention) |
| [`scripts/rank_philosophes.py`](./scripts/rank_philosophes.py) | Classement des fiches courtes prioritaires à creuser |
| [`scripts/source_check.py`](./scripts/source_check.py) | Vérification du contenu réel (`<title>`) des URLs de sources primaires (détecte les faux HTTP 200) |
| [`scripts/ia_page.py`](./scripts/ia_page.py) | Extraction d'une page d'imprimé sur Internet Archive sans télécharger tout le volume |
| [`scripts/empreinte.py`](./scripts/empreinte.py) | Calcul CLI du score d'empreinte philosophique sur 100 |
| [`scripts/context_pack.py`](./scripts/context_pack.py) | Dossier de contexte ciblé pour une fiche (gabarit, graphe, collation, métriques, porte stricte, issue liée) — avertit si la fiche a un doublon de titre |
| [`scripts/next_task.py`](./scripts/next_task.py) | File de tâches agrégée : croise centralité, couverture, baseline, erreurs `pr_check` et issues `agent-ready` |
| [`scripts/duplicate_check.py`](./scripts/duplicate_check.py) | Contrôle d'unicité des titres H1 : signale les doublons entre fiches du même type (porte globale nº 10) |

### Maillage inline et rétro-maillage (`scripts/suggest_links.py`)

Pour relier la première occurrence pertinente d'un penseur, d'une œuvre, d'une discipline ou d'un concept dans la prose courante (sans toucher aux citations, titres ni sources) :

```bash
python3 scripts/suggest_links.py                                   # synthèse globale du coffre
python3 scripts/suggest_links.py C_Philosophes/Platon.md           # détail ligne par ligne
python3 scripts/suggest_links.py C_Philosophes/Platon.md --diff    # prévisualisation (lecture seule)
python3 scripts/suggest_links.py C_Philosophes/Platon.md -i        # validation interactive lien par lien
python3 scripts/suggest_links.py C_Philosophes/Platon.md --apply   # application des liens sûrs
python3 scripts/suggest_links.py --target C_Philosophes/Plotin.md --only-new  # rétro-maillage vers une cible
python3 scripts/suggest_links.py --collisions                      # lister les homonymies écartées
```

Le script écarte automatiquement les liens `hub → penseur` dépourvus de retour (pour ne pas casser `verify_links.py --bidirectional`) et les éditions de **maillage inline pur** sur des fiches historiques sont exemptées du contrôle rétroactif `pr_check.py --changed`.

---

## Documentation

| Fichier | Rôle |
|---|---|
| [`CONTRIBUTING.md`](./CONTRIBUTING.md) | Guide de contribution (humains & agents IA) |
| [`AGENTS.md`](./AGENTS.md) | Contrat opérationnel unifié pour les agents IA |
| [`VERIFICATION.md`](./VERIFICATION.md) | Protocole de fact-checking, sources et collation |

---

## Site web (`philo.page`)

```bash
npm --prefix site ci
npm --prefix site run dev    # aperçu local
npm --prefix site run build  # build statique de production
```

Le déploiement sur GitHub Pages est géré par [`.github/workflows/deploy-site.yml`](./.github/workflows/deploy-site.yml).
