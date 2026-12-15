# Contribuer à Philo (`philo.page`)

Merci de contribuer à **Philo**, un coffre open-source de connaissances philosophiques reliées entre elles, sourcées et vérifiées automatiquement.

Ce guide s'applique aux **contributeurs humains** comme aux **agents IA**. Si vous faites contribuer un agent IA, donnez-lui directement [`AGENTS.md`](./AGENTS.md) et [`VERIFICATION.md`](./VERIFICATION.md) (ou utilisez le prompt prêt à copier sur [philo.page/contribuer](https://philo.page/contribuer/)).

---

## Ce que vous pouvez apporter

Pour trouver une tâche prête à prendre (pour un humain ou un agent IA), consultez directement les **[GitHub Issues labellisées `agent-ready`](https://github.com/auxtempspossibles/philo.page/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-ready)** (`gh issue list --repo auxtempspossibles/philo.page --label agent-ready`) :

1. **Creuser une fiche penseur courte** — repérez aussi les priorités avec `python3 scripts/rank_philosophes.py --max-lines 100` ou sur `https://philo.page/api/needs.json`.
2. **Créer une fiche d'œuvre** (`D_Oeuvres/<Titre_Court>_<Auteur>/`) — prioriser les penseurs sans œuvre déclarée (`python3 scripts/coverage_authors.py`).
3. **Créer ou approfondir un concept** (`E_Concepts/<Concept>/`).
4. **Corriger un fait, sourcer ou collationner des citations** sur texte primaire (`.collation/` + `scripts/collation.py`).

**Règle d'or : 1 Pull Request = 1 sujet** (un penseur, une œuvre, un concept ou une correction ciblée).

---

## Exigences de qualité (bloquantes en CI)

Chaque PR est vérifiée automatiquement par `.github/workflows/quality.yml` sur deux niveaux :

### 1. Porte globale (tout le coffre)
- **0 lien cassé** (`[[...]]` dans les fiches et `[...](...)` dans les docs racine), casse exacte (Linux)
- **Bidirectionnalité hub → penseur** : tout lien depuis une œuvre, un concept, une discipline ou une période vers `C_Philosophes/` exige le lien retour dans la fiche du penseur
- **Profondeur minimale** respectée (`depth_metrics.py`)
- **0 artefact de texte** (`artifact_check.py`) et **0 fuite personnelle / secret** (`hygiene_check.py`)
- **`INDEX.md` à jour** (`build_index.py --check`)
- **Citations collationnées prouvées** (`collation.py check-all`) : toute mention « collationné(e) » doit correspondre à une source déclarée dans `.collation/SOURCES.json`

### 2. Porte stricte sur les fiches créées ou modifiées (`pr_check.py`)
- **Format conforme au template** (les cinq types du coffre) :
  - [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) (penseur ; même schéma pour
    `F_Auteurs_Contemporains/`, contrôlé comme un penseur)
  - [`D_Oeuvres/_TEMPLATE.md`](./D_Oeuvres/_TEMPLATE.md) (œuvre)
  - [`E_Concepts/_TEMPLATE.md`](./E_Concepts/_TEMPLATE.md) (concept)
  - [`B_Disciplines/_TEMPLATE.md`](./B_Disciplines/_TEMPLATE.md) (discipline)
  - [`A_Grege_Traditions/_TEMPLATE.md`](./A_Grege_Traditions/_TEMPLATE.md) (tradition)
- **Conformité du corpus suivie par baseline** : `python3 scripts/pr_check.py --all` contrôle toutes
  les fiches classées et les compare à [`scripts/baseline_fiches.txt`](./scripts/baseline_fiches.txt)
  (une ligne par fiche connue non conforme). En CI ce mode est une simple ligne **INFO** : les
  erreurs déjà connues sont signalées mais ne bloquent rien ; une fiche **nouvelle** en erreur, ou
  toute contribution qui passe par `--changed`, reste bloquante. Si votre lot corrige une fiche
  listée, retirez sa ligne de la baseline dans le même commit (drainage).
- **Sources obligatoires (format canonique)** : une section `## Sources` avec au moins **2 URLs HTTPS** valides (testées en HTTP en CI), dont **≥ 1 source de référence autoritaire** (Perseus, SEP, IEP, Internet Archive, Gallica, Wikisource, Remacle, Britannica, Persée, Cairn, BnF, Wikidata, DOI, PhilPapers). **Wikipedia seule ne suffit pas.** Pour l'affichage en cartes et boutons d'action sur `philo.page`, suivre le format canonique (type en tête, lien au plus près de la citation, note en fin de ligne) :
  ```markdown
  ## Sources
  - **Source primaire collationnée** — [Auteur, *Titre*, édition](https://...) — folios/pages collationnés
  - **Source primaire** — [Auteur, *Titre* (édition / archive)](https://...) — texte ou fac-similé consulté
  - **Encyclopédie** — [Stanford Encyclopedia of Philosophy — Entrée](https://plato.stanford.edu/entries/...) — notice doctrinale et bibliographie
  - **Étude** — [Auteur, « Titre », revue/éditeur](https://...) — point vérifié
  - **Édition imprimée** — Auteur, *Titre*, trad. X, Éditeur, année — référence papier complémentaire
  ```
- **Maillage minimal** : au moins **3 liens internes** `[[...]]` dont **≥ 1 hub** (période, discipline, concept ou tradition). Privilégier le maillage à la **première occurrence pertinente dans la prose** (hors citations primaires et sources) ; l'utilitaire [`scripts/suggest_links.py`](./scripts/suggest_links.py) aide à repérer et appliquer ces liens proprement (`--diff`, `-i`, `--apply`) ainsi qu'à rétro-mailler les anciennes fiches après une création (`--target <nouvelle_fiche>`). Les éditions qui se limitent strictement à envelopper des mots existants en wikilinks (maillage inline pur, texte visible inchangé) sont exemptées de la mise à niveau rétroactive des sources dans `pr_check.py --changed`.
- **Écriture propre pour le lecteur public** : toujours donner un libellé humain aux liens (`[[C_Philosophes/Platon|Platon]]`, jamais `[../C_Philosophes/Platon.md]`) et ne jamais ajouter de notes de cuisine interne du coffre (« pas de duplication », « vivent dans `C_Philosophes/` », checklists `## À compléter`). Les dossiers préfixés (`C_Philosophes/`, `01_Antiquite/`, etc.) restent internes à Obsidian/GitHub ; [philo.page](https://philo.page) génère automatiquement des URLs propres (`/penseurs/platon/`, `/oeuvres/…`, `/concepts/…`, `/periodes/…`).
- **Discipline des citations** : chaque bloc `>` porte un locus précis (`Bekker`, `Stephanus`, `livre/chapitre/§/p./fr.`) ou un statut explicite (`attesté`, `collationné`, `attribué`, `paraphrase`).
- **Pied de vérification daté** : `*Fact-check : AAAA-MM-JJ — vérifié : … ; reste à vérifier : …*`.

---

## Protocole Git (Fork → Branche → PR)

1. **Forker et cloner le dépôt** :
   ```bash
   gh repo fork auxtempspossibles/philo.page --clone
   cd philo.page
   ```
2. **Créer une branche dédiée** :
   ```bash
   git checkout -b contrib/<nom-du-sujet>
   ```
3. **Éditer uniquement le périmètre du sujet** :
   - La/les fiches cibles + les retours bidirectionnels
   - `.collation/` si vous collationnez des citations
   - Régénérer `INDEX.md` avec `python3 scripts/build_index.py` si vous créez une fiche
4. **Lancer la porte de qualité complète en local** :
   ```bash
   python3 scripts/source_check.py <fiche-modifiee>       # vérifie le contenu des URLs de sources primaires
   python3 scripts/quality_gate.py
   python3 scripts/quality_gate.py --changed --check-urls
   ```
   *(Si vous modifiez le site dans `site/`, vérifiez aussi `npm --prefix site run build`.)*
5. **Committer, pousser et ouvrir la Pull Request** :
   ```bash
   git add <fichiers>
   git commit -m "Creusement : <Nom> (sources vérifiées)"
   git push -u origin contrib/<nom-du-sujet>
   ```
   Remplissez toutes les sections de [`.github/PULL_REQUEST_TEMPLATE.md`](./.github/PULL_REQUEST_TEMPLATE.md) et liez l'issue résolue si applicable (`Closes #<numéro>`).

---

## Licences

En soumettant une Pull Request, vous acceptez que vos contributions soient publiées sous les licences du dépôt ([`LICENSE`](./LICENSE)) :
- **CC BY-SA 4.0** pour les fiches et contenus éditoriaux
- **MIT** pour le code (`scripts/`, `site/`)
