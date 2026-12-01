# 00 — Vision long terme : Open-Source vérifié, Proof-of-Collation & Harnais Dialectique

> **Date** : 2026-12-01
> **Statut** : Synthèse stratégique parente — déclinée en **3 plans sérieux séparés** dans ce dossier (`PLAN/roadmap/`) :
> - **Priorité immédiate** : [`01_mise_en_ligne_github_pages.md`](./01_mise_en_ligne_github_pages.md) (mettre `philo.page` live sur GitHub Pages)
> - **Pour plus tard — étape 2** : [`02_harnais_curateur_contributions.md`](./02_harnais_curateur_contributions.md) (`Philo Curator Harness`, `philo-eval` & Proof-of-Collation)
> - **Pour plus tard — étape 3** : [`03_graphe_mcp_harnais_dialectique.md`](./03_graphe_mcp_harnais_dialectique.md) (compilateur LLM-ready, MCP & Harnais Dialectique)
> - **Architecture site V1** : [`../34_site_philo_page.md`](../34_site_philo_page.md)
> **Objet** : Articuler en un système cohérent (1) l'ouverture du coffre `Philo` aux contributions
> humaines et agentiques, (2) une méthode de fact-checking automatisée résistante aux
> hallucinations, et (3) un produit monétisable *on the side* (modèle Open-Core) qui transforme le
> graphe philosophique vérifié en moteur de pensée critique et de débat pour les LLMs.

---

## 1. La thèse : l'antidote au consensus mou des LLMs

Les modèles de langage généralistes souffrent de deux défauts structurels lorsqu'on réfléchit avec
eux :

1. **Sycophantie & lissage** : ils tendent vers la moyenne statistique polie d'Internet et donnent
   raison à l'utilisateur au lieu de mettre ses présupposés sous pression.
2. **Déficit épistémique** : ils mélangent citations apocryphes, résumés Wikipédia approximatifs et
   attributions floues, sans mémoire structurée des lignes de fracture entre traditions.

Le coffre `Philo` (voir [`../../NOW.md`](../../NOW.md) pour les compteurs mesurés à jour) possède déjà
l'actif le plus difficile à copier : une **discipline épistémique stricte** — porte de qualité
automatisée (`scripts/quality_gate.py`), liens bidirectionnels, citations collationnées sur
l'imprimé (`scripts/ia_page.py`), distinction explicite entre *attesté*, *rapporté* et *non
vérifié*, et site public déjà posé sur `philo.page` ([`PLAN/34`](../34_site_philo_page.md)).

**L'ambition** : ne pas bâtir un simple « Wikipédia de la philosophie », mais un **exocortex
dialectique** — un graphe ouvert des idées vérifiées qui alimente un **harnais d'argumentation et
de contradiction rigoureuse**, utilisable pour la stratégie business, la gouvernance IA,
l'éducation, le bien-être mental et la recherche.

---

## 2. Vue d'ensemble : la *flywheel* Open-Core

```mermaid
flowchart TD
    A["Coffre Philo Open-Source (Markdown + GitHub)"] --> B["CI Proof-of-Collation (anti-slop humains & agents)"]
    B --> C["Compilateur de graphe LLM-ready (JSON-LD / SQLite / Context Packs)"]
    C --> D["Vitrine publique gratuite (philo.page + MCP lecture + CLI de base)"]
    C --> E["Produit payant Open-Core : Harnais Dialectique (Pro / B2B / Coaching)"]
    D --> F["Communauté & agents découvrent des manques"]
    E --> F
    F -->|"PRs via skill philo-contribute"| B
```

- **Ce qui reste gratuit et ouvert (le *moat* de crédibilité)** : le corpus Markdown (`CC-BY-SA
  4.0`), les scripts de validation (`MIT` / `Apache-2.0`), le site `philo.page`, le skill de
  contribution et un CLI/MCP local de lecture.
- **Ce qui finance le projet (le produit *on the side*)** : le **moteur dialectique** qui exploite
  ce graphe — orchestration multi-agents ancrée, MCP cloud toujours à jour, *Private Vaults*
  d'entreprise, workflows métiers (décision stratégique, audit éthique, coaching socratique) et
  licences commerciales / datasets d'évaluation.

---

## 3. Pilier 1 — Socle Open-Source & Compilateur de graphe « LLM-ready »

Prolonge directement le Chantier 1 de [`PLAN/34`](../34_site_philo_page.md) : GitHub demeure la base
de données unique, mais chaque merge sur `main` produit automatiquement un **artefact compilé**
optimisé pour les LLMs et les agents (sans jamais modifier les fiches Obsidian).

### 3.1 Gouvernance & licences (à trancher avant l'ouverture large)
- **Corpus Markdown** : `CC-BY-SA 4.0` (ou double licence communautaire `CC-BY-SA` + licence
  commerciale dédiée pour réutilisation propriétaire dans des pipelines d'entraînement IA).
- **Scripts, harnais de base et compilateur** : `MIT` ou `Apache-2.0`.
- **Règle d'or de contribution** : un fichier `CONTRIBUTING_AI.md` + un gabarit
  `.github/PULL_REQUEST_TEMPLATE.md` qui imposent aux contributeurs (humains ou agents) de déclarer
  le modèle utilisé, les éditions consultées et le résultat de `quality_gate.py`.

### 3.2 Le compilateur de graphe (`scripts/build_graph.py`)
À chaque release / build sur `main`, générer un paquet léger et déterministe (publié en release
GitHub et exposé en lecture sur `philo.page/api/`):

| Artefact généré | Format | Usage |
|---|---|---|
| `graph.sqlite` (avec FTS5) | SQLite | Recherche plein texte + requêtes rapides pour CLI / MCP local |
| `graph.jsonld` | JSON-LD | Nœuds (penseurs, œuvres, concepts, courants) + arêtes typées (`influence`, `critique`, `opposition`, `filiation`, `oeuvre_de`) |
| `citations.jsonl` | JSON Lines | Chaque citation avec son statut épistémique (`attesté`, `rapporté`, `non vérifié`), son édition et son pointeur de preuve |
| `context_packs/` | Markdown compact | Fiches condensées par nœud (~500–800 tokens) + voisinage d'opposition immédiat, calibrées pour la fenêtre de contexte d'un LLM |
| `needs.json` | JSON | File des chantiers ouverts (penseurs sans œuvre, citations non collationnées, fiches courtes) pour guider les agents contributeurs |

---

## 4. Pilier 2 — Fact-Checking fiable pour PRs humaines et agentiques (« Proof-of-Collation »)

Ouvrir un dépôt aux agents externes sans filet mène inévitablement au *AI slop* (citations
inventées, numéros de page calculés au hasard, contresens doctrinaux). Ce pipeline étend le
Chantier 3 de [`PLAN/34`](../34_site_philo_page.md) et la méthode de
[`../../VERIFICATION.md`](../../VERIFICATION.md) en **4 étages progressifs**.

### Étage 1 — Porte structurelle déterministe (déjà en place)
- `scripts/quality_gate.py` (7 garde-fous : liens cassés, bidirectionnalité, profondeur, format des
  citations, artefacts, `INDEX.md`, casse exacte).
- Coût nul, 100 % reproductible, bloquant dès l'ouverture de la PR.

### Étage 2 — Reçus de preuve vérifiables par machine (*Proof-of-Source*)
Toute citation ou affirmation datée prétendant au statut **attesté** dans une PR doit fournir un
**pointeur canonique résolvable** (dans le corps sourcé ou un sidecar `.proof.json`) :
- Internet Archive : `ia:<identifier>#scan=<N>&page=<p>` (déjà exploité par `scripts/ia_page.py`)
- Gallica : `gallica:<ark>#folio=<f>`
- Perseus / textes classiques : `perseus:<urn>` (Stephanus, Bekker, DK)
- Wikisource (niveau proofread ≥ 3) : `wikisource:<lang>:<page>@rev=<id>`
- Encyclopédies de référence (pour le secondaire explicite) : `sep:<entry>#<section>`

**Vérification automatisée en CI** (runner self-hosted `zotac-philo-1` ou worker dédié) :
1. `scripts/verify_proofs.py` extrait les nouveaux reçus du `git diff`.
2. Le runner **télécharge indépendamment** la page/image primaire à l'adresse déclarée (jamais
   d'image fournie par le contributeur).
3. Un vérificateur (diff texte exact si transcription proofread, ou **OCR + VLM indépendant** sur
   l'image de scan) répond à une vérification binaire stricte : *« Le passage cité figure-t-il
   littéralement sur cette page, avec cette pagination ? »*
4. **Règle de dégradation automatique** : si un passage ne peut être collationné sur primaire, la PR
   peut rester recevable uniquement si le passage est explicitement marqué `(rapporté, <source>)`
   ou `(non vérifié)` — jamais promu *attesté*.

### Étage 3 — Audit adversarial multi-modèles (*Cross-Model Red Team*)
- Un bot CI faisant appel à une **famille de modèle différente** de celle déclarée par le
  contributeur reçoit uniquement : (a) le diff de la PR, (b) les extraits primaires récupérés à
  l'étage 2, et (c) les fiches voisines liées dans le graphe.
- Son mandat unique est **critique** : détecter les anachronismes, les citations détachées de leur
  contexte, les confusions d'homonymes et les conflations conceptuelles.
- Il publie un **rapport structuré en commentaire de PR** avec niveau de risque (`vert` / `ambre` /
  `rouge`).

### Étage 4 — Niveaux de confiance (*Trust Tiers*) & Skill officiel
Chaque fiche affiche un badge de maturité épistémique visible sur GitHub et sur `philo.page` :
- **`L0 — Draft`** : structure valide, sources secondaires ou non encore collationnées.
- **`L1 — Machine-Collated`** : porte structurelle + Proof-of-Source CI + audit cross-model passés.
- **`L2 — Canon / Peer-Reviewed`** : relu et signé par un mainteneur ou un pair reconnu
  (chercheur, enseignant, contributeur réputé).

En parallèle, distribuer un **skill open-source (`philo-contribute`)** compatible Claude Code /
Cursor / Antigravity / agents MCP : l'agent du contributeur connaît le protocole de recherche
primaire, produit les reçus de preuve et passe la porte locale *avant* d'ouvrir sa PR.

---

## 5. Pilier 3 — Le produit monétisable *on the side* : le Harnais Dialectique

> **Principe produit** : ne jamais vendre « un chatbot qui imite Platon » (gadget sans rétention).
> Vendre un **outil de clarté et de décision qui élimine les angles morts** en exploitant le graphe
> vérifié comme mémoire d'objections structurée.

### 5.1 Architecture technique du Harnais Dialectique
Le cœur technique est un moteur réutilisable exposable en **CLI**, en **serveur MCP**, en **Skills**
et en **API/Web UI**. Face à une question, un texte ou une décision soumise par l'utilisateur, il
exécute un pipeline en 5 étapes :

1. **Extraction conceptuelle** : identifie les concepts implicites, les hypothèses cachées et les
   valeurs en tension dans la soumission de l'utilisateur.
2. **Traversée du graphe d'oppositions** : interroge `graph.sqlite` / `graph.jsonld` pour
   sélectionner 3 à 5 traditions ou penseurs **réellement en tension** sur ces concepts (pas un
   casting aléatoire).
3. **Délibération adversariale ancrée** : chaque voix (agent ou rôle orchestré) reçoit le *context
   pack* vérifié de sa tradition et ses citations collationnées ; elle doit **attaquer ou renforcer**
   (*steelman*) la thèse sans inventer de référence hors contexte.
4. **Arbitrage socratique / maïeutique** : identifie les sophismes, les faux dilemmes, les
   incompatibilités réelles et les 3 questions décisives que l'utilisateur n'a pas encore posées.
5. **Livrable structuré** : export en *Carte des tensions* / *Decision Record* (Markdown, Notion,
   Obsidian, Linear) avec renvois cliquables vers `philo.page` et les sources primaires.

### 5.2 Les 4 déclinaisons commerciales possibles

| Piste | Cible | Proposition de valeur | Modèle économique | Effort initial |
|---|---|---|---|---|
| **A. Harnais CLI / MCP / Skills (« Agora »)** | Builders, chercheurs, PMs, utilisateurs d'agents (Claude Code, Cursor, Antigravity, Obsidian) | Brancher un red-team dialectique sourcé directement dans son IDE, son terminal ou son coffre Obsidian | Open-Core : CLI local gratuit ; **Pro (15–29 $/mois)** pour MCP cloud + workflows multi-agents ; **Team (49 $/siège)** pour *Private Vaults* | **Faible** (meilleur premier produit) |
| **B. Decision Red-Team (B2B)** | Dirigeants, fondateurs, VCs, équipes produit & gouvernance IA | Passer un mémo stratégique, un changement de pricing ou un choix produit IA au stress-test éthique, logique et politique | SaaS B2B / licences équipe (199–999 $/mois) + connecteurs Slack / Notion / Linear | **Moyen** (fort potentiel de revenu) |
| **C. Le Gymnase de l'Intellect (B2C & Éducation)** | Grand public exigeant, coachs, universités / cégeps | Compagnon socratique (texte + voix) pour penser mieux, clarifier des choix de vie ou faire argumenter des étudiants sans tricher | Abonnement B2C (15–25 $/mois) ; licences établissements / profs | **Moyen-élevé** (UI + distribution) |
| **D. Infrastructure & Benchmarks épistémiques** | Labs IA, éditeurs d'agents, entreprises IA | Datasets vérifiés de raisonnement dialectique, *benchmarks* anti-sycophantie et API de *grounding* | Double licence commerciale + contrats API / evals | **Long terme** (dépend de la taille du graphe) |

### 5.3 Séquence commerciale recommandée
1. **Démarrer par A (CLI + MCP + Skills)** : public natif d'agents, adoption rapide via GitHub /
   X / Hacker News / communautés Obsidian, coût de développement minimal, feedback immédiat sur la
   qualité réelle du graphe.
2. **Monétiser vite sur B (Decision Red-Team / Private Vaults)** : le même moteur avec une surcouche
   « document de décision → audit dialectique » et la possibilité pour une organisation d'injecter
   ses propres principes / post-mortems par-dessus le graphe `Philo`.
3. **Ouvrir C (Gymnase socratique / Éducation)** une fois le moteur de débat rôdé, puis **D** dès
   que le graphe atteint une masse critique multi-domaines.

---

## 6. Extension long terme : le « GitHub des idées vérifiées »

Une fois la mécanique éprouvée sur la philosophie (graphe typé + Proof-of-Collation + compilateur
LLM-ready + harnais dialectique), l'architecture est **agnostique au domaine**. Elle peut s'étendre
par modules séparés (ou fédérés) vers :
- **Économie & théorie des organisations** (comblant au passage le trou assumé autour de l'école
  autrichienne / théorie économique),
- **Droit, théorie politique & gouvernance IA**,
- **Psychologie, sciences cognitives & théorie des systèmes**.

Chaque domaine hérite du même standard : aucune affirmation non sourcée ne passe pour établie, et
le harnais peut croiser les disciplines lors d'une délibération.

---

## 7. Feuille de route exécutable (4 phases)

### Phase 0 — Validation technique sur le coffre actuel (2 à 4 semaines)
Objectif : prouver la valeur sur des cas réels avant d'ouvrir largement ou de coder une app.
- [ ] **L0.1 — Compilateur v0 (`scripts/build_graph.py`)** : parser les 13 dossiers racines et
  produire `graph.sqlite` + `graph.jsonld` + `context_packs/` (vérifier que `quality_gate.py`
  ignore les artefacts de build).
- [ ] **L0.2 — Prototype du Harnais CLI (`philo-debate` / skill local)** : tester sur 5 décisions
  réelles (business, produit, vie quotidienne) la différence entre un LLM nu et un panel de 3–4
  penseurs opposés tirés du graphe.
- [ ] **L0.3 — POC Proof-of-Collation (`scripts/verify_proofs.py`)** : tester la vérification
  automatique sur 5 à 10 citations déjà collationnées (Internet Archive via `scripts/ia_page.py`,
  Gallica, Wikisource) pour mesurer précision, faux positifs et coût par PR.

> **Critère *go / no-go* Phase 0** : le débat ancré dans le graphe produit des objections
> sensiblement plus fines et mieux sourcées qu'un prompt standard, et le POC Proof-of-Collation
> vérifie correctement ≥ 90 % des citations testées sans intervention manuelle.

### Phase 1 — Ouverture Open-Source & Distribution développeurs (mois 2 à 3)
Objectif : amorcer la communauté et tester la contribution par agents externes.
- [ ] **L1.1 — Cadre légal & gouvernance** : choisir les licences (contenu + code), publier
  `CONTRIBUTING.md`, `CONTRIBUTING_AI.md` et `.github/PULL_REQUEST_TEMPLATE.md`.
- [ ] **L1.2 — Sas CI complet** : brancher `verify_proofs.py` + audit cross-model sur les PRs
  (runner `zotac-philo-1` ou GitHub Actions + Worker Cloudflare), avec badges `L0`/`L1`/`L2`
  affichés sur `philo.page`.
- [ ] **L1.3 — Lancement du MCP Server + Skills open-source** (`philo-lookup`, `philo-debate`,
  `philo-contribute`) publiés sur npm / PyPI / registries de skills, liés depuis `philo.page`.
- [ ] **L1.4 — Endpoints publics sur `philo.page`** : `/api/corpus.json`, `/api/needs.json`,
  `/api/graph.json` et page `/contribuer` (aligné avec [`PLAN/34`](../34_site_philo_page.md)).

> **Critère *go / no-go* Phase 1** : premières PRs externes (humaines et agentiques) passées par le
> sas sans dégradation de qualité ; traction mesurable sur le MCP / CLI (étoiles, installs,
> retours).

### Phase 2 — MVP du produit payant Open-Core (mois 4 à 6)
Objectif : premiers revenus récurrents *on the side* sans alourdir la maintenance du coffre.
- [ ] **L2.1 — Choisir une verticale de lancement** (recommandé : **Decision Red-Team / Agora Pro**
  pour fondateurs, PMs et utilisateurs d'agents).
- [ ] **L2.2 — Produit hébergé minimal** : MCP Cloud + interface légère (dépôt d'un mémo ou d'une
  question → débat structuré + *Decision Record* exportable + historique des délibérations).
- [ ] **L2.3 — Offre « Private Vaults »** : permettre à un utilisateur Pro ou une équipe de monter
  son propre coffre Markdown (principes d'entreprise, journal, notes Obsidian) au-dessus du graphe
  `Philo`.
- [ ] **L2.4 — Monétisation** : abonnement Stripe simple (gratuit limité + Pro + Team) et 10 à 20
  clients payants pilotes.

### Phase 3 — Échelle, Éducation & Écosystème (mois 7 à 12+)
- [ ] **L3.1 — Mode Socratique / Voix (« Gymnase de l'Intellect »)** pour le grand public et
  pilotes avec des enseignants / universités / cégeps.
- [ ] **L3.2 — Programme de revue par les pairs (`L2 Canon`)** : impliquer des professeurs,
  doctorants et passionnés pour certifier les fiches clés.
- [ ] **L3.3 — Benchmarks & API épistémique** : publier un *benchmark* ouvert de résistance à la
  sycophantie et de rigueur citationnelle basé sur le graphe (visibilité maximale auprès de
  l'écosystème IA).

---

## 8. Risques majeurs & parades

| Risque | Symptôme | Parade |
|---|---|---|
| **Inondation de *AI slop* sur GitHub** | Dizaines de PRs générées à la chaîne, mainteneur épuisé | Gate CI strict (Étages 1–3) avant notification humaine ; quota/triage sur les PRs non `L1` ; `L0` jamais promu sans preuve |
| **Syndrome du « wrapper LLM »** | Le harnais semble reproductible en un prompt ChatGPT | Ancrer chaque tour dans le graphe d'oppositions réel + citations collationnées vérifiables + mémoire des thèses de l'utilisateur + *Private Vaults* |
| **Surcharge de maintenance perso** | Trop de chantiers (corpus + site + CI + SaaS) en parallèle | Garder le corpus autonome grâce à la porte unique, et n'ouvrir la Phase 2 qu'après validation chiffrée de la Phase 0 |
| **Flou de licence / appropriation sans retour** | Un acteur aspire le corpus sans créditer ni contribuer | Licence `CC-BY-SA 4.0` (partage à l'identique) + marque/produit hébergé distinct + double licence commerciale claire |
| **Coût de la CI VLM / cross-model** | Facture API si trop de PRs ouvertes | Ne déclencher les étages 2–3 qu'après succès de l'étage 1 gratuit, uniquement sur les lignes de citation modifiées, et avec approbation manuelle pour les premiers contributeurs |

---

## 9. Arbitrages ouverts à trancher par Jean-Christophe

1. **Nom & identité du produit** : garder l'ombrelle `philo.page` pour tout (biblio + harnais), ou
   séparer le bien commun (`philo.page`) de la marque produit du harnais (ex. *Agora*, *Dialectic*,
   *Maïeutique*…) ?
2. **Stratégie de licence du corpus** : `CC-BY-SA 4.0` pur, ou double licence (`CC-BY-SA 4.0`
   communautaire + licence commerciale pour usage IA/datasets) ?
3. **Première verticale payante** : attaquer d'abord **Builders / CLI+MCP + Private Vaults**,
   **Decision Red-Team B2B**, ou **Coaching socratique / Bien-être & Éducation** ?
4. **Premier POC à lancer dès cette semaine** : `build_graph.py` (compilateur de graphe),
   `philo-debate` (prototype de débat sur ton coffre), ou `verify_proofs.py` (POC Proof-of-Collation
   sur `ia_page.py`) ?
