# 34 — Architecture & feuille de route de `philo.page`

> **Date** : 2026-11-30
> **Objet** : Transformer le coffre GitHub (`soloofboom/Philo`, 426 fiches, 7 806 liens) en une
> encyclopédie philosophique publique sur **`philo.page`** (Astro + GitHub Pages), avec un plan
> en trois chantiers incluant un futur sas de contributions vérifiables par des IA externes.

## Principes directeurs

1. **GitHub est la base de données unique** : aucune base SQL parallèle, aucune duplication du
   Markdown. Le site lit directement les 13 dossiers racines du coffre (`01_Antiquite` →
   `F_Auteurs_Contemporains`) au moment du build.
2. **Zéro impact sur le coffre Obsidian** : les fiches restent 100 % compatibles Obsidian et
   `scripts/quality_gate.py` reste la porte unique. Le dossier `site/` est explicitement exclu des
   scripts d'audit du coffre.
3. **Vérifiabilité avant publication** : la valeur ajoutée de `philo.page` face à un wiki générique
   est la traçabilité des sources (collationné sur imprimé / attesté / attribué / à vérifier).

---

## Chantier 1 — V1 fonctionnelle de `philo.page` (prioritaire)

- **Stack** : **Astro** dans `site/`, zéro dépendance runtime serveur (site statique ultra-rapide,
  SEO natif, URLs stables).
- **Ingestion directe du coffre** (`site/src/lib/vault.ts`) :
  - Parcourt les 13 dossiers de contenu (`RACINES`), ignore `_TEMPLATE.md` et la documentation
    interne (`PLAN/`, `NOW.md`, `TODO.md`, etc.).
  - Résout les `[[wikilinks|label]]` (racine et relatifs) **et** les liens Markdown relatifs
    `[label](../../...)` vers leurs URLs web canoniques.
  - Calcule automatiquement le **graphe complet des liens sortants et des rétroliens (backlinks)**
    pour chaque fiche.
  - Extrait les métadonnées structurées depuis le Markdown existant sans imposer de frontmatter
    YAML : catégorie, titre, sous-titre, dates (naissance/décès ou période), statut de collation
    / vérification, nombre de citations, table des matières.
- **Fonctionnalités encyclopédiques V1** :
  - **Page d'accueil** : recherche instantanée, compteurs réels du coffre, 3 parcours de départ,
    accès par grandes familles (Penseurs, Œuvres, Concepts, Périodes, Disciplines, Traditions,
    Auteurs contemporains).
  - **Pages d'index par catégorie** : filtres alphabétiques et par mots-clés, nombre de liens et
    indicateurs de richesse.
  - **Pages de fiche (« Wikipédia amélioré »)** :
    - Fil d'Ariane + badge de catégorie + lien « Voir / Proposer une modification sur GitHub ».
    - **Infobox** générée automatiquement (biographie synthétique / auteur / œuvres liées / stats).
    - **Table des matières** flottante à droite.
    - **Rétroliens (backlinks)** groupés par catégorie en bas de fiche (« Ce qui mène ici »).
    - **Graphe de voisinage local** (connexions directes de la fiche).
    - **Recherche plein texte instantanée** (`Ctrl/⌘ + K`) sur les 426 fiches (titres, catégories,
      extraits).
  - **Mode clair / sombre** éditorial soigné (typographie serif pour la lecture longue, sans-serif
    pour l'interface).
- **Déploiement** : GitHub Actions (`.github/workflows/deploy-site.yml`) → **GitHub Pages** avec
  `site/public/CNAME` = `philo.page`.
  *(Note 2026-11-30 : piste retenue pour plus tard — basculer l'hébergement vers **Cloudflare Pages
  + Workers** en gardant GitHub comme base de données, pour ajouter un formulaire de soumission
  anti-troll créant des PR automatiquement, un serveur MCP et du stockage R2 pour les scans.)*

---

## Chantier 2 — Fonctionnalités « Wikipédia amélioré »

1. **Prévisualisation au survol (Hovercards)** : survoler un lien interne affiche un aperçu de la
   fiche cible (résumé, dates, catégorie) sans quitter la lecture.
2. **Graphe interactif global** : visualisation interactive (Canvas/WebGL) des 426 nœuds et
   7 806 arêtes filtrable par époque, discipline, courant ou type de relation (influence, œuvre,
   concept).
3. **Frise chronologique interactive** : placement automatique des 152 penseurs et 94 œuvres sur
   une ligne du temps navigable de l'Antiquité au XXIᵉ siècle.
4. **Badges de transparence épistémique** : affichage clair en tête de fiche du niveau de
   vérification (nombre de citations collationnées sur imprimé, références Stephanus/Bekker,
   date du dernier fact-check, points ouverts).
5. **Comparateur & parcours guidés** : comparer deux penseurs ou deux concepts côte à côte
   (liens communs, oppositions, influences croisées) et créer des parcours thématiques.

---

## Chantier 3 — Portail & sas de contribution pour IA externes (vérifiables avant mise en ligne)

L'objectif est de permettre à des IA externes (ou des utilisateurs aidés par des IA) de proposer
des enrichissements mieux sourcés **sans jamais pouvoir corrompre le coffre ni publier sans
vérification**.

### Architecture du sas de contribution

```
IA externe (MCP / API / GitHub PR)
        │
        ▼  1. Lit les besoins ouverts (file JSON générée au build : /api/needs.json)
        │     + les règles de sourçage (CONTRIBUTING_AI.md / VERIFICATION.md)
        ▼  2. Soumet une Pull Request structurée (fiche .md + bloc Sources vérifiables)
        │
        ▼  3. Sas CI automatique (GitHub Actions)
              ├─ quality_gate.py (0 lien cassé, bidirectionnalité, profondeur, citations, casse)
              ├─ source_verify.py (vérifie que chaque URL primaire répond : Gallica, IA, Perseus, SEP…)
              ├─ Build Astro de prévisualisation (lien preview rendu de la fiche)
              └─ Rapport automatique commenté sur la PR (score de vérifiabilité)
        │
        ▼  4. Validation humaine (ou revue croisée multi-IA) sur GitHub
        │
        ▼  5. Merge sur `main` → rebuild automatique → publication sur `philo.page`
```

### Briques à préparer dès la V1 / V1.5
- **Endpoint statique `/api/corpus.json` et `/api/needs.json`** généré au build Astro : expose en
  lecture seule l'index du corpus et la liste des chantiers ouverts (penseurs sans œuvre, fiches
  courtes, citations à collationner) pour qu'une IA externe sache exactement où aider.
- **Page `/contribuer`** sur `philo.page` : explique le protocole de contribution (humain + IA),
  les exigences de sources primaires et le fonctionnement du sas de validation par Pull Request.
- **Gabarit de PR (`.github/PULL_REQUEST_TEMPLATE.md`)** : impose de déclarer le modèle/agent
  contributeur, les éditions/URLs primaires consultées et le résultat de `quality_gate.py`.
