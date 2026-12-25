# AGENTS.md — Contrat unifié pour tout agent IA

> **À lire avant toute modification du dépôt.** Ce fichier définit le standard unique que **tout
> agent IA** (Claude, Gemini, Codex, Cursor, OpenCode ou autre) doit appliquer sur ce dépôt public.
> Pour le protocole détaillé de recherche et de collation : [`VERIFICATION.md`](./VERIFICATION.md).
> Pour le guide de contribution GitHub : [`CONTRIBUTING.md`](./CONTRIBUTING.md).

## 1. Nature du dépôt, mode de contribution et périmètre d'un lot

**Philo** est un coffre de fiches philosophiques en Markdown (Obsidian + site statique
[philo.page](https://philo.page)). Les livrables sont des fiches **reliées entre elles**,
**sourcées** et **vérifiables**.

**Mode de contribution :**
- **Contributeurs externes** : Fork → branche dédiée → Pull Request sur `main` (voir [`CONTRIBUTING.md`](./CONTRIBUTING.md)).
- **Maintenance directe** (agent mandaté par le mainteneur) : commit puis push direct sur `main` (`git push origin <branche>:main`, fast-forward vérifié avec `git merge-base --is-ancestor`, jamais `--force`).

**Périmètre strict d'un lot (1 lot = 1 sujet = 1 commit) :**
- **Autorisé** :
  - La fiche cible (penseur, œuvre ou concept)
  - Les liens retour obligatoires dans les fiches liées (bidirectionnalité hub → penseur)
  - Les sources de collation versionnées dans `.collation/` + [`.collation/SOURCES.json`](./.collation/SOURCES.json) si des citations sont collationnées
  - [`INDEX.md`](./INDEX.md), **uniquement** régénéré par `python3 scripts/build_index.py` si une fiche est créée (ne jamais l'éditer à la main)
- **Interdit dans un lot** :
  - Ne jamais committer de fichiers d'outils locaux (`.agents/`, `.claude/`, `.cursor/`, `.obsidian/`), de chemins machine (`/Users/...`, `/home/...`) ni de clés/tokens

## 2. Ordre de lecture au démarrage (contexte minimal)

1. `AGENTS.md` (ce fichier)
2. Le gabarit du type de fiche visé :
   - Penseur : [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) (modèles : [`Platon.md`](./C_Philosophes/Platon.md), [`Aristote.md`](./C_Philosophes/Aristote.md))
   - Œuvre : [`D_Oeuvres/_TEMPLATE.md`](./D_Oeuvres/_TEMPLATE.md) (modèle : [`Parmenide.md`](./D_Oeuvres/Parmenide/Parmenide.md))
   - Concept : [`E_Concepts/_TEMPLATE.md`](./E_Concepts/_TEMPLATE.md)
   - Discipline : [`B_Disciplines/_TEMPLATE.md`](./B_Disciplines/_TEMPLATE.md) (modèle : [`Ethique.md`](./B_Disciplines/Ethique/Ethique.md))
   - Tradition : [`A_Grege_Traditions/_TEMPLATE.md`](./A_Grege_Traditions/_TEMPLATE.md) (modèle : [`Shankara.md`](./A_Grege_Traditions/Indienne/Shankara.md))
3. [`VERIFICATION.md`](./VERIFICATION.md) avant d'écrire dates, citations ou attributions doctrinales
4. Pour choisir une cible ou vérifier l'absence de doublon / homonyme : les Issues GitHub (`gh issue list --repo auxtempspossibles/philo.page --label agent-ready`), [`INDEX.md`](./INDEX.md), `python3 scripts/rank_philosophes.py --max-lines 100`, ou `https://philo.page/api/needs.json`

## 3. Les 8 règles non négociables

1. **Ne jamais lier une fiche absente** — vérifier avec `ls` avant d'écrire un lien `[[Dossier/Fiche|Libellé]]`, en respectant la **casse exacte** (sensible sur Linux/CI).
2. **Bidirectionnalité obligatoire des hubs** — tout lien depuis un hub (`D_Oeuvres/`, `E_Concepts/`, `B_Disciplines/`, périodes `01_..07_/periode.md`) vers une fiche de `C_Philosophes/` exige le lien retour dans la fiche penseur. L'asymétrie **entre penseurs** est voulue.
3. **Nommage strict** — aucun accent ni espace dans les noms de fichiers et dossiers (`PascalCase` ou `_`). Pour `D_Oeuvres/`, la convention est `<Titre_Court>_<Auteur>/<Titre_Court>_<Auteur>.md` (exceptions consacrées conservées, ex. `Parmenide/`).
4. **Sourcer ou se taire** — toute fiche créée ou modifiée comporte une section `## Sources` avec au moins **2 URLs HTTPS** vérifiables dont **≥ 1 source autoritaire** (Perseus, SEP, IEP, Internet Archive, Gallica, Wikisource, Remacle, Britannica, Persée, Cairn, BnF, Wikidata, DOI, PhilPapers). **Wikipedia seule est refusée.**

   **Cible éditoriale de profondeur** (attendue pour toute nouvelle fiche ou refonte, mesurée par `python3 scripts/depth_check.py <fiche>`) : le plancher de 2 URLs est un minimum de porte, **pas un objectif**. Viser **5 à 7 sources distinctes réellement ouvertes** : ≥ 1 source primaire (Perseus, Wikisource, Gallica, Internet Archive, Remacle, ToposText, Loeb…), ≥ 2 sources autoritaires dont ≥ 1 étude ou encyclopédie savante (SEP, IEP, Britannica, Persée, Cairn, DOI, PhilPapers…), ≥ 3 citations avec locus ou statut vérifié, ≥ 5 liens internes distincts (dont ≥ 1 hub et ≥ 1 lien inter-catégories), longueur au moins égale au seuil `depth_metrics.py` du type de fiche. Une fiche livrée avec 2 sources est incomplète : continuer à chercher, ou documenter dans le pied `*Fact-check*` les sources restées inaccessibles.
5. **Statut explicite de chaque citation** — tout bloc `>` dans `## Citations marquantes` porte :
   - soit un **locus précis** (`Bekker`, `Stephanus`, `livre/chapitre/§/p./fr.`) et un statut (`attesté` ou `collationné`),
   - soit une mention d'attribution de seconde main `(attribué, <source>)`,
   - soit `(paraphrase)`.
   **Interdits absolus** : inventer une citation, citer une page non ouverte, ou écrire « collationné(e) » sans entrée vérifiée dans `.collation/SOURCES.json`.
6. **Signaler les divergences sans trancher** — dates disputées, éditions divergentes, formules virales apocryphes (toujours vérifier dans le texte source).
7. **Zéro fuite personnelle ni secret** — aucun chemin système absolu, aucun token, aucune référence d'infrastructure privée.
8. **Le disque est la seule preuve** — exécuter la porte de qualité complète avant tout commit ; ne jamais annoncer un chiffre sans l'avoir mesuré.

## 4. Structure obligatoire des fiches (contrôlée en CI sur `main`)

| Type | Dossier | Sections & éléments obligatoires |
|---|---|---|
| **Penseur** | `C_Philosophes/` ou `F_Auteurs_Contemporains/` | `# Nom`, `## Biographie`, `## Œuvres majeures`, `## Idées clés`, `## Citations marquantes`, `## Liens avec d'autres philosophes`, `## Sources`, pied `*Fact-check : AAAA-MM-JJ — vérifié : … ; reste à vérifier : …*` |
| **Œuvre** | `D_Oeuvres/<Dossier>/` | `# Titre`, ligne `Auteur : [[C_Philosophes/...]]`, `## Contexte et question`, `## Thèse et idées clés`, `## Citations marquantes`, `## Postérité`, `## Sources`, `## Voir aussi`, pied `*Fact-check : AAAA-MM-JJ — …*` |
| **Concept** | `E_Concepts/<Dossier>/` | `# Titre`, développement structuré, `## Sources`, `## Voir aussi`, pied `*Fact-check : AAAA-MM-JJ — …*` |
| **Discipline** | `B_Disciplines/<Dossier>/` | `# Titre (discipline)`, développement par périodes à partir de `## La question`, `## Sources`, `## Voir aussi`, pied `*Fact-check : AAAA-MM-JJ — …*` |
| **Tradition** | `A_Grege_Traditions/<Tradition>/` | `# Nom`, développement structuré (biographie, œuvres, idées, citations), `## Sources`, section de maillage (`## Voir aussi`, `## Liens avec d'autres philosophes` ou `## Concepts associés`), pied `*Fact-check : AAAA-MM-JJ — …*` |

- **Les hubs de période (`periode.md`) ne sont pas des fiches** : ce sont les synthèses d'agrégation d'un dossier (contexte, courants, figures fichées, `## Voir aussi`), sans `## Sources` ni pied daté par construction. `scripts/pr_check.py` les écarte explicitement, comme les gabarits `_TEMPLATE.md` et les `README.md`.

- **Format canonique de `## Sources`** (recommandé, rétrocompatible avec les fiches historiques) : le type de source en tête, le lien au plus près de la citation, la note d'usage en fin de ligne. Le site extrait cette section pour l'afficher en cartes avec boutons d'action ; `scripts/pr_check.py` reste tolérant aux anciens formats.

  ```markdown
  ## Sources
  - **Source primaire collationnée** — [Auteur, *Titre*, édition](https://...) — folios/pages collationnés
  - **Source primaire** — [Auteur, *Titre* (édition / archive)](https://...) — texte ou fac-similé consulté
  - **Encyclopédie** — [Stanford Encyclopedia of Philosophy — Entrée](https://plato.stanford.edu/entries/...) — notice doctrinale et bibliographie
  - **Étude** — [Auteur, « Titre », revue/éditeur](https://...) — point vérifié
  - **Édition imprimée** — Auteur, *Titre*, trad. X, Éditeur, année — référence papier complémentaire
  ```

- **Maillage minimal et maillage inline** sur toute fiche créée/modifiée : au moins **3 liens internes** `[[...]]` dont au moins **1 hub** (période, discipline, concept ou tradition). Lier la **première occurrence pertinente dans la prose** (jamais dans les citations `>` ni les titres). Utiliser [`scripts/suggest_links.py`](./scripts/suggest_links.py) pour repérer les mentions non liées (`--diff` en lecture seule, `-i` en interactif, `--apply` sur des fiches explicites, `--target <fiche>` pour le rétro-maillage après création, `--collisions` pour les homonymies) ; le script écarte par défaut les liens `hub → penseur` sans retour. En mode `--changed`, `scripts/pr_check.py` exempte les diffs de **maillage inline pur** (texte visible rigoureusement identique avant/après, zéro modification de prose ou citation).
- **Date de dernière modification affichée** : en bas de chaque page de fiche (hors hubs `periode.md`, gabarits et documentation), le site affiche « Dernière modification : 17 décembre 2026 » (date française longue). La date est calculée automatiquement à partir du dernier commit git du fichier Markdown (le build de déploiement récupère l'historique complet, `fetch-depth: 0`), avec repli sur la date la plus récente du pied de fiche (`Fact-check`, `Mise à jour`, `Dernière mise à jour`, `Créée`/`Enrichie`…) si git est indisponible ; la même date ISO alimente `article:modified_time`, JSON-LD `dateModified` et le sitemap. Aucune ligne de pied supplémentaire n'est requise dans les fiches.
- **Rédaction destinée au lecteur public (zéro « cuisine interne »)** : ne jamais insérer d'encarts internes de gestion du coffre dans le corps d'une fiche (`> **Note d'œuvre** — …`, `> **Note de concept** — …`, « Les fiches vivent dans `C_Philosophes/`… pas de duplication », checklists `## À compléter`, remarques « À relier à `E_Concepts/…` ») ni de libellés de liens bruts exposant les dossiers (`[../C_Philosophes/Platon.md]`, `[C_Philosophes/]`). Toujours écrire des wikilinks avec libellé humain : `[[C_Philosophes/Platon|Platon]]`.
- **Découplage coffre ↔ URLs publiques (`site/src/lib/vault.ts`)** : les préfixes de dossiers (`01_`–`07_`, `A_`–`F_`) restent dans le dépôt pour le tri Obsidian, mais le site publie automatiquement des URLs propres sans préfixes ni doublons (`/penseurs/platon/`, `/oeuvres/republique-platon/`, `/concepts/etre/`, `/disciplines/epistemologie/`, `/traditions/japonaise/dogen/`, `/periodes/antiquite/`) avec redirection automatique depuis les anciens chemins et filtrage de compatibilité des notes internes historiques.
- **Profondeur** : pilotée par `scripts/depth_metrics.py` selon la centralité. Si un lien ajouté fait franchir un seuil à la fiche cible, la compléter dans le même lot. Avant d'ouvrir une PR, mesurer la cible éditoriale avec `python3 scripts/depth_check.py <fiche>` (hors CI, non bloquant) : viser `CIBLE ATTEINTE`.
- **Collation** : si vous revendiquez une citation « collationnée », versionnez le texte source dans `.collation/` (via `scripts/collation.py dump` ou texte primaire vérifié), déclarez la fiche dans `.collation/SOURCES.json` et vérifiez `python3 scripts/collation.py check --fiche <chemin>`.

## 5. Boucle de validation obligatoire

Avant de committer et de pousser sur `main`, exécuter dans l'ordre :

```bash
python3 scripts/build_index.py                         # si une fiche a été créée ou renommée
python3 scripts/quality_gate.py                        # porte globale (10 contrôles sur tout le coffre)
python3 scripts/pr_check.py <fiche modifiée> --check-urls  # porte stricte sur les fiches touchées
python3 scripts/depth_check.py <fiche modifiée>           # cible éditoriale de profondeur (recommandé, hors CI)
python3 scripts/quality_gate.py --changed --check-urls # variante : porte stricte sur tout le diff
python3 scripts/pr_check.py --all                      # mode corpus : toutes les fiches classées vs baseline versionnée
```

- **Mode corpus et baseline (`scripts/baseline_fiches.txt`)** : `python3 scripts/pr_check.py --all`
  contrôle d'un coup **toutes** les fiches classées des cinq types, avec le même
  `check_fiche_full()` que `--changed` (aucune logique dupliquée), et compare le résultat à la
  baseline versionnée — une ligne par fiche connue non conforme, chemin trié, sans compteur
  (les erreurs sont recalculées à chaque exécution). Trois sorties : **nouvelles erreurs** (fiche
  absente de la baseline → code de sortie 1, garde-fou contre la dérive), **erreurs connues**
  (fiche en baseline → signalées, non bloquantes), **fiches à retirer** (devenues conformes :
  c'est le drainage). En CI ce mode n'est qu'une ligne **INFO** de `quality_gate.py` : il ne
  bloque aucune PR, `--changed` reste la porte stricte des contributions. **La baseline ne doit
  que rétrécir** : on retire la ligne d'une fiche corrigée (lot d'issue dédié), on n'ajoute
  jamais une ligne pour faire taire une erreur ; `--all --write-baseline` est réservé à la
  maintenance et son diff se relit en revue.

Pour tester une fiche précise sans diff git :

```bash
python3 scripts/pr_check.py C_Philosophes/Ma_Fiche.md --check-urls
```

Si `site/` a été modifié, exécuter aussi :

```bash
npm --prefix site run build
```

Ne jamais pousser sur `main` tant que la porte est fermée (`code ≠ 0`).

**La porte juge le contenu, pas les liens.** Elle valide un code HTTP ; quatre URLs Perseus
`text=Apol` / `text=Phaed` / `text=Prot` / `text=Lach` ont passé `--check-urls` en répondant
`200` sur une page « No document found » (2026-12-02). Pour toute URL de source primaire,
lancer `python3 scripts/source_check.py <fiche>` : il lit le `<title>`, distingue `MORT`,
`FAUSSE` (200 sur une page d'erreur), `BLOQUÉ` (anti-bot) et `INJOIGNABLE` (TLS), et sort en
code 1 sur les deux premiers.

**Protocole de recherche** (le détail et les pièges mesurés : `VERIFICATION.md`, section
« Recherche : le protocole fixe ») : texte grec par les **TEI de Perseus sur GitHub**, édition
par `__cts__.xml`, texte français par `scripts/collation.py dump`, imprimé numérisé par
`scripts/ia_page.py`. Les hôtes injoignables depuis cette machine sont listés là — ne pas les
confondre avec des pages mortes.

**Lancer la porte dans un `git worktree` échoue sur l'hygiène** : le fichier `.git` du worktree
contient `gitdir: /Users/...`, que `hygiene_check.py` lit comme une fuite de chemin. Ce n'est
pas une erreur de contenu. Pour un verdict propre, cloner la branche
(`git clone -b <branche> . /tmp/verif`) et lancer la porte là.

## 6. Pièges fréquents à éviter (détail : [`VERIFICATION.md`](./VERIFICATION.md))

- **Casse des liens (macOS ≠ Linux)** : un lien mal cassé passe localement sur macOS mais échoue sur Linux/CI ; la porte vérifie la casse exacte.
- **Homonymes** : toujours vérifier l'identité (`Melvil Dewey` ≠ `John Dewey`, Lord Spencer ≠ Herbert Spencer).
- **Citations virales apocryphes** : vérifier le texte primaire avant de citer (« Tout est permis » chez Dostoïevski, le marteau absent de Maslow 1943, etc.).
- **Wikisource transclus** : `insource:` renvoie 0 sur un chapitre transclus (`<pages …/>`) ; utiliser `srnamespace=104` ou `scripts/collation.py dump` (`action=parse&prop=text`). Un « 0 résultat » n'est jamais une preuve d'absence.
- **Accès au primaire** : ne jamais supposer qu'un texte primaire est indisponible sans vérifier Internet Archive (`scripts/ia_page.py`), Gallica, Perseus et Wikisource (y compris en langue originale).
- **S'arrêter au plancher de sources** : 2 URLs suffisent à `pr_check.py` mais pas à une fiche profonde ; viser 5 à 7 sources (règle 4) et mesurer avec `scripts/depth_check.py`.
- **Couverture œuvre ↔ penseur** : `coverage_report.py` compte le maillage (incluant les simples mentions) ; `scripts/coverage_authors.py` mesure la couverture au sens strict (auteur déclaré).

---

## Note de maintenance (réservée aux mainteneurs du dépôt)

Après fusion d'un lot sur `main`, le mainteneur suit les chantiers ouverts via les GitHub Issues (`agent-ready`) et garde un historique linéaire propre (`--force` interdit sans décision explicite).
