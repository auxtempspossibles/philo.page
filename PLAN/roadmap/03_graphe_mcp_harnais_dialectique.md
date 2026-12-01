# 03 — Plan futur : Compilateur LLM-ready, MCP & Harnais Dialectique (Open-Core)

> **Date** : 2026-12-01
> **Statut** : **À FAIRE PLUS TARD** (après [`01_mise_en_ligne_github_pages.md`](./01_mise_en_ligne_github_pages.md) et [`02_harnais_curateur_contributions.md`](./02_harnais_curateur_contributions.md))
> **Synthèse parente** : [`00_vision_open_core.md`](./00_vision_open_core.md)
> **Objet** : Transformer le coffre vérifié en **infrastructure exploitable par les LLMs** (graphe compilé + MCP) et bâtir le **produit monétisable *on the side*** : un harnais dialectique pour argumenter, débattre et tester des idées (business, stratégie, bien-être, éducation).

---

## 1. Compilateur de graphe « LLM-ready » (`scripts/build_graph.py`)

GitHub reste la source de vérité en Markdown. Un script de build génère automatiquement à chaque release des artefacts compacts pour les agents (sans toucher aux fiches Obsidian) :

| Artefact | Format | Rôle |
|---|---|---|
| `graph.sqlite` (FTS5) | SQLite | Recherche plein texte + traversée rapide locale (CLI / MCP) ou distante (Cloudflare D1) |
| `graph.jsonld` | JSON-LD | Nœuds + arêtes typées (`influence`, `critique`, `opposition`, `filiation`, `oeuvre_de`) |
| `citations.jsonl` | JSONL | Citations + statut épistémique (`attesté`, `rapporté`, `non vérifié`) + pointeur de preuve |
| `context_packs/` | Markdown compact | Résumés calibrés (~500–800 tokens/nœud) + voisinage d'opposition immédiat |

---

## 2. Serveur MCP & Skills (en deux paliers d'infrastructure)

### Palier 1 — MCP local gratuit (zéro serveur, 100 % GitHub)
- Un paquet léger (`npx philo-mcp` / `uvx philo-mcp`) qui télécharge automatiquement `graph.sqlite` + `context_packs/` depuis les GitHub Releases (ou `philo.page/api/`).
- Outils exposés aux agents (Claude Code, Cursor, Antigravity, Codex) :
  - `lookup_thinker`, `lookup_concept`, `get_oppositions`, `get_verified_citations`, `search_graph`.
- **Coût d'hébergement : 0 $.**

### Palier 2 — Remote MCP & API hébergée (bascule Cloudflare Workers)
- Lorsque le besoin d'accès 1-clic sans installation, de comptes ou de facturation arrive :
  - **Cloudflare Workers + Durable Objects** → `https://mcp.philo.page` (Streamable HTTP + OAuth / clés API).
  - **Cloudflare D1 (SQLite) + R2** → graphe à jour en continu + cache des scans/context packs.
  - **Coût** : plan gratuit au démarrage, puis ~5 $/mois.
  - Un VPS / container dédié ne sera envisagé que si des *Private Vaults* nécessitent du Python lourd ou des sandboxes isolées par client.

---

## 3. Le produit monétisable : le Harnais Dialectique

> **Positionnement** : l'antidote à la sycophantie des LLMs. Au lieu de flatter l'utilisateur, le harnais mobilise 2 500 ans d'oppositions philosophiques vérifiées pour exposer les angles morts, les sophismes et les vrais arbitrages d'une idée ou d'une décision.

### Pipeline dialectique (5 étapes)
1. **Extraction conceptuelle** : repère les concepts implicites, hypothèses cachées et tensions de valeurs dans la question ou le mémo soumis.
2. **Traversée du graphe d'oppositions** : sélectionne dans `graph.sqlite` 3 à 5 traditions réellement antagonistes sur ces concepts.
3. **Délibération adversariale ancrée** : chaque voix reçoit le *context pack* vérifié de sa tradition et ses citations collationnées (impossible d'inventer un « faux Kant »).
4. **Arbitrage maïeutique / socratique** : met à nu les faux dilemmes, les sophismes et les 3 questions décisives non posées.
5. **Livrable exportable** : *Carte des tensions* ou *Decision Record* (Markdown, Obsidian, Notion, Linear) avec renvois cliquables vers `philo.page`.

### Les 4 verticales commerciales (par ordre recommandé)

1. **Agora CLI / MCP Pro & Private Vaults (Open-Core, premier revenu rapide)** :
   - CLI / MCP local gratuit ; abonnement Pro (15–29 $/mois) pour Remote MCP + workflows multi-agents optimisés ; Team (49 $/siège) pour superposer un *Private Vault* d'entreprise (chartes, stratégies, post-mortems) au graphe `Philo`.
2. **Decision Red-Team B2B (plus fort potentiel de marge)** :
   - Dirigeants, fondateurs, VCs, PMs, gouvernance IA : dépôt d'un mémo stratégique → audit dialectique des risques logiques, politiques et éthiques.
3. **Le Gymnase de l'Intellect — Bien-être, Clarté & Éducation (grand public)** :
   - Compagnon socratique (texte + voix) pour réfléchir, décider et débattre sans atrophie cognitive ; licences universités / cégeps (faire argumenter les étudiants sans tricher).
4. **Datasets & Benchmarks épistémiques (long terme)** :
   - Double licence commerciale + évaluations anti-sycophantie / rigueur citationnelle pour labs et entreprises IA.

---

## 4. Chantiers de mise en œuvre (quand on l'ouvrira)

- [ ] **D1** — Écrire `scripts/build_graph.py` et publier le premier artefact `graph.sqlite` + `graph.jsonld`.
- [ ] **D2** — Prototyper le CLI local `philo-debate` et le tester sur 5–10 décisions réelles (business & vie perso) face à un LLM nu (*go/no-go* qualitatif).
- [ ] **D3** — Publier le MCP local open-source (`philo-mcp`) + skills (`philo-lookup`, `philo-debate`).
- [ ] **D4** — Migrer la couche dynamique sur Cloudflare Workers (`mcp.philo.page` + Stripe + *Private Vaults*) et lancer la première verticale payante auprès de 10–20 utilisateurs pilotes.
