# 02 — Plan futur : `Philo Curator Harness`, `philo-eval` & Contributions vérifiées

> **Date** : 2026-12-01
> **Statut** : **À FAIRE PLUS TARD** (après la mise en ligne [`01_mise_en_ligne_github_pages.md`](./01_mise_en_ligne_github_pages.md))
> **Objet** : Résoudre le défi des contributions ouvertes (humains + agents IA externes) sans *AI slop*, grâce à un **harnais standardisé piloté par un schéma strict**, un **benchmark de qualification des modèles (`philo-eval`)** et un pipeline CI **Proof-of-Collation**.

---

## 1. L'idée centrale : Schema-First au lieu du Markdown libre

Demander à des contributeurs externes (et à leurs agents) de rédiger des fiches Markdown à la main mène à des formats incohérents, des champs oubliés et des citations hallucinées.

**Changement de paradigme** : fournir un **harnais outillé (`philo-curate`)** auquel n'importe quel contributeur branche **son propre modèle IA qualifié** (BYOK / BYO-AI — il paie ses tokens, le harnais impose la méthode et le format).

Exemple d'usage :
```bash
philo-curate thinker "Simone Weil"
```

---

## 2. Architecture du `Philo Curator Harness` (6 étapes verrouillées)

```mermaid
flowchart TD
    I["Entrée : nom d'un penseur / œuvre / concept"] --> S1["1. Gate d'admission (doublon, homonyme, éligibilité au coffre)"]
    S1 --> S2["2. Collecte structurée champ par champ (schéma JSON/YAML strict)"]
    S2 --> S3["3. Vérification outillée (Producteur ≠ Vérificateur, sources primaires + secondaires)"]
    S3 --> S4["4. Maillage contrôlé dans le graphe existant (liens + retours bidirectionnels)"]
    S4 --> S5["5. Compilation Markdown déterministe (alignée sur _TEMPLATE.md)"]
    S5 --> S6["6. Porte quality_gate.py + ouverture de PR avec rapport de preuves"]
```

### Détail des 6 étapes

1. **Gate d'admission (Qualification)** :
   - Vérifie si l'entité existe déjà dans `INDEX.md` (y compris alias, orthographes et homonymes — ex. Melvil Dewey ≠ John Dewey).
   - Évalue les critères d'entrée dans le coffre (portée philosophique, corpus/sources disponibles, rattachement à une période/discipline).
   - Si non éligible : arrêt propre avec justification.
2. **Collecte structurée champ par champ (Schéma universel)** :
   - Définir un schéma strict par type d'entité (`Penseur`, `Œuvre`, `Concept`, `Courant`) dérivé de [`../../C_Philosophes/_TEMPLATE.md`](../../C_Philosophes/_TEMPLATE.md) :
     - **Identité & biographie** : nom canonique, dates naissance/mort, lieux, parents/milieu si pertinent, éducation/formation, repères biographiques, divergences de dates connues.
     - **Œuvres majeures** : titres originaux, années, langue, disponibilité du texte primaire.
     - **Idées clés & thèses** : chacune rattachée à une œuvre ou un locus.
     - **Citations candidates** : texte exact, édition, pagination, statut épistémique.
3. **Vérification outillée (règle stricte : Producteur ≠ Vérificateur)** :
   - Un outil déterministe récupère les sources brutes :
     - **Secondaires de référence** : SEP, IEP, Britannica, BnF/Wikidata (dates et biographie croisées sur 2+ sources).
     - **Primaires numérisés** : Internet Archive (via `scripts/ia_page.py`), Gallica, Wikisource (proofread ≥ 3), Perseus (Stephanus/Bekker/DK).
   - Un appel vérificateur distinct ne voit **que** la valeur proposée d'un champ + les extraits/scans bruts récupérés, et rend un verdict strict : `CONFIRMÉ`, `DIVERGENCE` (consignée sans trancher) ou `NON TROUVÉ`.
   - **Règle dure** : aucune source trouvée → le champ reste explicitement `non vérifié` ou `à compléter`, jamais inventé.
4. **Maillage contrôlé dans le graphe** :
   - Lit la liste réelle des fichiers du coffre ; interdit tout lien vers une fiche inexistante (règle 1 d'`AGENTS.md`).
   - Calcule les retours bidirectionnels à ajouter dans les hubs (périodes, courants, concepts, disciplines).
5. **Compilation Markdown déterministe** :
   - Un moteur de template rend la fiche Markdown finale (mise en forme 100 % uniforme, aucune dérive stylistique entre modèles).
6. **Porte locale + Pull Request sourcée** :
   - Exécute `scripts/quality_gate.py` localement.
   - Ouvre une PR accompagnée d'un rapport de preuve champ par champ (`.proof.json` ou résumé structuré dans la PR).

---

## 3. Qualification des modèles compatibles (`philo-eval`)

Tous les LLMs ne respectent pas la discipline épistémique. Avant de recommander ou d'autoriser un modèle dans le harnais, on le passe sur un **mini-benchmark de 10 cas pièges** tirés de l'historique réel du coffre :

- Résister aux citations virales apocryphes (ex. « Tout est permis » attribué tel quel à Dostoïevski, le marteau absent de Maslow 1943).
- Détecter un homonyme (Melvil Dewey vs John Dewey ; Lord Spencer vs Herbert Spencer).
- Vérifier l'accès réel au primaire plutôt que d'accepter un diagnostic ancien (cas Schelling 1800 / Parménide).
- Collationner fidèlement un extrait sur un scan Internet Archive sans inventer la pagination.
- Refuser de remplir un champ quand la source ne le confirme pas.

**Double bénéfice** :
1. Garde-fou technique : seuls les modèles dépassant le seuil de rigueur sont certifiés compatibles.
2. Visibilité organique : publier les scores publics sur `philo.page` (*« Quels LLMs résistent le mieux à l'hallucination philosophique ? »*).

---

## 4. Pipeline CI « Proof-of-Collation » (4 étages sur les PRs)

Prolonge le Chantier 3 de [`../34_site_philo_page.md`](../34_site_philo_page.md) :

1. **Étage 1 — Porte structurelle (`quality_gate.py`)** : 0 LLM, déterministe, bloquant.
2. **Étage 2 — Reçus de preuve (`verify_proofs.py`)** : toute citation marquée *attestée* porte un pointeur résolvable (`ia:<id>#scan=N`, `gallica:<ark>#folio=f`, `perseus:<urn>`, `wikisource:<lang>:<page>@rev=<id>`). La CI récupère la page indépendamment et vérifie le passage (diff texte ou OCR + VLM). Sans preuve → dégradation automatique en `rapporté` / `non vérifié`.
3. **Étage 3 — Audit adversarial *cross-model*** : un modèle d'une autre famille reçoit le diff + les extraits primaires avec un seul mandat : trouver anachronismes, contresens et citations hors contexte.
4. **Étage 4 — Badges de maturité (*Trust Tiers*)** :
   - `L0 — Draft` (structure OK, non collationné)
   - `L1 — Machine-Collated` (Étages 1–3 passés)
   - `L2 — Canon / Peer-Reviewed` (validé par un mainteneur ou pair reconnu)

---

## 5. Les 3 portes d'entrée de contribution (tout passe par GitHub PR)

1. **PR directe (développeurs / connaisseurs Git)** via `CONTRIBUTING.md` et `.github/PULL_REQUEST_TEMPLATE.md`.
2. **Porte « Envoyer mon agent » (utilisateurs d'agents IA)** : `philo.page` expose `/api/needs.json` (micro-missions : penseurs sans œuvre, fiches courtes, citations à collationner) et un bouton 1-clic pour lancer `philo-curate` sur une mission précise.
3. **Porte « Sans compte GitHub » (profs de philo, étudiants, lecteurs)** *(nécessite la bascule future sur Cloudflare Workers)* : formulaire léger sur `philo.page` protégé par Turnstile → un Worker crée la PR au nom d'un bot (`philo-curator-bot`) et renvoie un lien de suivi.

---

## 6. Chantiers de mise en œuvre (quand on l'ouvrira)

- [ ] **C1** — Spécifier le schéma JSON Schema d'une fiche `Penseur`, `Œuvre` et `Concept` + compilateur Markdown déterministe.
- [ ] **C2** — Construire `scripts/verify_proofs.py` (POC sur 10 citations Internet Archive / Gallica / Wikisource).
- [ ] **C3** — Construire le CLI `philo-curate` (6 étapes) + publier le skill `philo-contribute`.
- [ ] **C4** — Créer le banc d'essai `philo-eval` (10 cas pièges) et publier le tableau comparatif.
- [ ] **C5** — Exposer `/api/corpus.json`, `/api/needs.json` et `/contribuer` sur `philo.page`.
