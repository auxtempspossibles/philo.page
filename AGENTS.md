# AGENTS.md — vault Philo : point d'entrée

> À lire **avant** d'écrire dans le coffre. Ce fichier ne garde que ce qui est **stable** : ce
> qu'est le dépôt, où lire, comment vérifier, les règles. **L'état et la file se lisent dans
> [`NOW.md`](./NOW.md)** (60 secondes) puis [`PLAN.md`](./PLAN.md) ; le détail d'une session est
> dans `PLAN/NN_*.md` (une § = un fichier, jamais dans `PLAN.md`) ; le **journal** des sessions
> dans [`JOURNAL.md`](./JOURNAL.md) ; le **registre** dans [`TODO.md`](./TODO.md) ; les pièges et
> la méthode de vérification dans [`VERIFICATION.md`](./VERIFICATION.md).
>
> Dernière révision : **2026-11-25** — un **piège nouveau** est ajouté (« un avis de faisabilité
> n'est pas un fait » : vérifier l'accessibilité du primaire avant de retenir des sources
> secondaires), et l'état de la série S1 est **retiré** de ce fichier (il ne doit jamais porter un
> décompte : c'est `NOW.md`). Les 24-11 : sortie du journal vers `JOURNAL.md`, passage à la
> **lecture par section** (`NOW.md` + `PLAN/`, 32 § déplacées inchangées). **Aucun fait de fond
> modifié.**

## Ce qu'est ce dépôt

Un **vault de connaissance philosophique** (Obsidian, liens inter-fiches `[[ ]]`) : **152 fiches de
penseur** (143 dans `C_Philosophes/` + 9 dans `F_Auteurs_Contemporains/`), des **fiches d'œuvre**
une par dossier de `D_Oeuvres/`, des **concepts** un par dossier de `E_Concepts/`, des fiches de
période, de courant et de discipline. **Cette phrase ne porte volontairement aucun compteur** :
les chiffres exacts se mesurent (`ls -d D_Oeuvres/*/ | wc -l`, `quality_gate.py`) et se lisent dans
[`NOW.md`](./NOW.md). Ce n'est pas un projet
logiciel : les livrables sont des fiches Markdown **reliées entre elles** et **sourcées**.

`INDEX.md` est la table des matières **générée** (`build_index.py`) : ne pas l'éditer à la main.

## Ordre de lecture au démarrage

| # | Fichier | Rôle | À lire quand |
|---|---|---|---|
| 1 | [`NOW.md`](./NOW.md) | **État mesuré du jour** : porte, chiffres, file immédiate, dernier lot (~4 Ko) | **toujours, d'abord** |
| 2 | `AGENTS.md` (ce fichier) | Règles stables, commandes, conventions, pièges | toujours, une fois |
| 3 | [`PLAN.md`](./PLAN.md) | **File vivante** seule : quoi faire, dans quel ordre, critères de sortie | quand on choisit un lot |
| 4 | [`PLAN/`](./PLAN/README.md) | Les **34 fichiers de section** (§0 → §33) du plan, un par fichier (blockers clos, sessions, dettes) | **uniquement sur demande nominative** (« relis PLAN/18 ») |
| 5 | [`JOURNAL.md`](./JOURNAL.md) | Récit des sessions, en tête = la plus récente (chiffres **datés**) | quand on raconte une session |
| 6 | [`TODO.md`](./TODO.md) | Registre d'avancement, historique détaillé, hashes de commit | pour retrouver un hash |
| 7 | [`VERIFICATION.md`](./VERIFICATION.md) | Sourcer, chercher en ligne, accessibilité réelle, pièges détaillés | avant d'écrire du factuel |
| 8 | [`README.md`](./README.md) | Arborescence, conventions de nommage, badges | en cas de doute de structure |
| — | [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) | Gabarit + taxonomie des quatre relations | à chaque fiche neuve |
| — | [`C_Philosophes/Platon.md`](./C_Philosophes/Platon.md), [`Aristote.md`](./C_Philosophes/Aristote.md) | Modèles d'une fiche **creusée** | en référence de fait |

**La règle de contexte** : la reprise d'une session coûte **NOW.md + ce fichier + PLAN.md**
(mesuré 2026-11-25 : **25 Ko**, dont 15 Ko pour ce fichier — s'il grossit, sortir l'état vers
`NOW.md` au lieu d'ajouter ici). Tout le reste se demande : une section `PLAN/NN_*.md`, une fiche, un `git log`. Ne
jamais charger le coffre entier ; cibler par `NOW.md`, `INDEX.md` et des mesures ponctuelles.

## Commandes utiles

```bash
python3 scripts/quality_gate.py                      # PORTE UNIQUE — les 8 garde-fous, code 0/1
python3 scripts/collation.py check --fiche C_Philosophes/X.md   # citations mot à mot + page
python3 scripts/verify_links.py                      # liens cassés + fuites wiki/
python3 scripts/verify_links.py --bidirectional      # retours manquants côté hubs
python3 scripts/verify_links.py --bidirectional D_Oeuvres   # périmètre restreint
python3 scripts/build_index.py [--check]             # régénère / vérifie INDEX.md
python3 scripts/rank_philosophes.py --max-lines 100  # file d'attente (à recouper avec PLAN.md)
python3 scripts/coverage_authors.py                  # couverture AU SENS STRICT (auteur déclaré)
python3 scripts/ia_page.py <identIA> <N°fichier> out.png   # une page d'un imprimé, sans télécharger
wc -l <fiche>                                        # taille d'une fiche
```

> **La porte de qualité est le point d'entrée unique depuis le 2026-11-06.** Elle enchaîne
> `verify_links`, `--bidirectional`, `depth_metrics`, `citation_check`, `artifact_check`,
> `build_index --check` et un **contrôle de casse des liens**, et sort en code ≠ 0 dès que l'un
> échoue. Elle est rejouée à **chaque push sur `main` et à chaque PR** par
> `.github/workflows/quality.yml`. La lancer **avant** de committer, ne pas se contenter des
> scripts pris isolément.
>
> ⚠️ **La casse n'est pas décorative** : macOS ne distingue pas la casse des noms de fichiers, donc
> un lien à la mauvaise casse passe tous les garde-fous locaux et casse le coffre sur Linux (3 cas
> trouvés par la CI le 2026-11-06, vers `Zenon_de_Kition`).
>
> ⚠️ **La porte ne vérifie pas la véracité des faits** : un garde-fou mécanique voit un lien cassé,
> pas une formule inventée ni une localisation fausse. Le contrôle humain reste nécessaire.

## État actuel

> **Ne pas dupliquer l'état ici** : depuis le 2026-11-24, l'état mesuré du jour vit dans
> [`NOW.md`](./NOW.md) (porte, chiffres, file, dernier lot) et la file dans
> [`PLAN.md`](./PLAN.md). Cette section ne garde que ce qui **ne change pas d'une session à
> l'autre** — les décisions et les trous assumés. **Un chiffre d'état lu ici est un risque de
> péremption** (cf. piège « la tête d'un fichier n'est pas un compteur ») : le remesurer.

- **Décisions acquises** : l'audit des 37 fiches de la fusion `5ce4129` est clos (24 corrigées,
  13 conformes, [`PLAN/18_dette_de_fusion.md`](./PLAN/18_dette_de_fusion.md) §18.4) ; le
  « 39 retours manquants » est périmé (0 depuis `6932b84`) ; les fiches sans `## Postérité` sont
  un **choix assumé** (les mesurer : `grep -L "## Postérité" C_Philosophes/*.md | wc -l`), pas une
  dette de profondeur ([`PLAN/24`](./PLAN/24_oeuvre_Pragmatism_James.md),
  règle dans [`PLAN/18_dette_de_fusion.md`](./PLAN/18_dette_de_fusion.md) §18.5.4).
- **Trous assumés** : `Mises` absent (l'école autrichienne reste un trou structurel) ;
  *Manufacturing Consent* non traité (texte non libre, débat à expliciter).
- **Série S1** (œuvres ↔ penseurs) : il **reste une œuvre** à créer — `Parmenide`. Le décompte,
  la couverture (et son **double sens**, voir `scripts/coverage_authors.py`) se lisent dans
  [`NOW.md`](./NOW.md), jamais ici.

## Règles non négociables

1. **Ne jamais créer ni lier une fiche qui n'existe pas** — vérifier avec `ls` avant d'écrire un
   lien ; un lien vers une cible absente casse `verify_links.py`.
2. **Bidirectionnalité des hubs** : tout `hub → penseur` (concept, discipline, période, œuvre) exige
   le retour dans la fiche penseur. L'asymétrie **entre penseurs** est voulue : ne pas inventer de
   réciproque.
3. **Nommage** : pas d'accents dans les noms de dossiers, `camelCase`/`_`, ordre alphabétique.
4. **Sourcer ou se taire** : chaque date, citation et attribution a un statut explicite — attesté
   (référence Bekker/Stephanus/§), rapporté (`(attribué, <source>)`) ou non vérifié. Voir
   [`VERIFICATION.md`](./VERIFICATION.md).
5. **Ne pas inventer d'histoire** : une relation d'influence sans source ne s'écrit pas.
6. **Le disque est la seule preuve** : mesurer (`wc -l`, `verify_links.py`, `[ -e ]`, `git log -1`)
   avant d'annoncer un résultat.
7. **Pas de batch de subagents sans accord explicite de Jean-Christophe.**
8. **Vérifier en ligne quand on ajoute du factuel** : numéros Bekker, chronologies et attributions
   de citations se contrôlent (Perseus, SEP, Britannica, Wikisource) — cf.
   [`VERIFICATION.md`](./VERIFICATION.md).

## Conventions d'une fiche

- Structure cible et checklist de sortie : `PLAN.md` ; gabarit : `_TEMPLATE.md`.
- **Seuil de profondeur piloté par le nombre de citations** : `depth_metrics.py` fait foi. Un lien
  ajouté peut faire franchir un seuil à la fiche **cible** → compléter la cible dans le même lot.
- Une citation n'est **collationnée** que si la page de l'édition réellement consultée est citée ;
  un extrait de recherche n'est pas une preuve, une page non ouverte ne se cite pas.
- **« Collationné » se prouve, il ne s'affirme pas** : la fiche est déclarée dans
  [`.collation/SOURCES.json`](./.collation/SOURCES.json) avec le texte source versionné, et
  `scripts/collation.py check-all` doit passer — c'est la 8ᵉ porte de `quality_gate.py`. Une
  recherche vide n'est **jamais** une preuve d'absence (cf. `VERIFICATION.md`, `insource:` et
  les textes transclus).
- Divergences de sources : **signalées, non tranchées** (édition, date, formulation virale).

## Un lot = un commit

- Un creusement = **un commit**, message en français, avec les chiffres (lignes avant/après,
  citations, liens) et l'état de `verify_links` ; reporter le hash dans `TODO.md` et mettre à jour
  la file de `PLAN.md`.
- Docs : **un seul commit docs** en fin de session, pour éviter les conflits entre tâches
  parallèles.
- Historique **linéaire sur `main`** ; pousser après chaque lot (`git push origin main`) ; **ne pas
  réécrire l'histoire** (pas de `--force`).
- **Où consigner une session (depuis 2026-11-24)** : **une session = un fichier**
  `PLAN/NN_<sujet>.md` (NN = numéro d'ordre, jamais réutilisé) — plus jamais une `## N.` ajoutée
  dans `PLAN.md`, qui ne garde **que la file vivante** (~8 Ko max). Puis : `NOW.md` à jour avec
  les chiffres **remesurés après la fusion**, `TODO.md` pour le registre et le hash,
  `JOURNAL.md` (en tête) pour le récit. `AGENTS.md` ne s'édite que si une **règle**, une
  **convention** ou un **trou assumé** change — jamais pour l'état du jour, jamais pour un bloc
  de reprise.
- **Dater une page d'état par le dernier commit de *contenu*** (précisé 2026-11-25) : si
  `NOW.md` se datait du sommet de `main`, chaque commit docs périmerait la page chargée de le
  consigner — régression sans fin. `NOW.md` indique donc le commit de contenu mesuré et **nomme**
  les commits docs postérieurs qui ne changent aucun compteur.
- **Deux sessions le même jour** : les deux fichiers `PLAN/NN_*.md` coexistent ; au rebasage,
  celui qui arrive second **ne re-numérote pas** l'autre — il prend le numéro suivant. Consigner
  la collision dans la section, pas dans un commit de docs.

## Cadence de batches (depuis 2026-09-20)

L'orchestration tourne en **batches** plutôt qu'en continu : un **worktree jetable**
(branche `feat/auto-YYYYMMDD-<hash>`) + **N workers en parallèle** (typiquement 5), un par fiche.

- **Worker strictement hors périmètre** : ne modifie **que** sa fiche cible ; ne touche **jamais**
  `TODO.md`/`PLAN.md`/les hubs ; ne crée aucune fiche. Il lit sa cible, `_TEMPLATE.md` et le
  protocole de `PLAN.md`, puis passe `verify_links.py` (global et sur sa fiche).
- **L'orchestrateur** fait le commit docs de consolidation, puis ferme le worktree
  (`git worktree remove`) et, une fois la branche fusionnée, la supprime (`git branch -d`) — la
  trace reste dans l'historique. **Ne pas l'avancer sur `main`** (`git branch -f`).
- Le plan de contenu d'un worker peut être corrompu : **rien n'est retenu sans confirmation en
  ligne**, et l'orchestrateur recontrôle lui-même 2-3 loci dans le texte primaire avant de commiter.
- Limite connue : un worker qui rate son commit laisse un trou ; les retours bidirectionnels sont
  parfois posés dans un commit de cleanup ultérieur.

## Pièges connus (détail : [`VERIFICATION.md`](./VERIFICATION.md))

- **Fiche annoncée creusée sur un compteur faux** → remesurer (`wc -l`, `git log -1`).
- Le filtre « déjà creusé ? » (`## Postérité` + ≥ 12 idées) donne des **faux positifs** : des fiches
  creusées puis compactées réapparaissent en tête du classement. Croiser avec `PLAN.md` et git.
- **Faux positifs de couverture** : une fiche d'œuvre qui *mentionne* un penseur impose une
  réciproque (garde-fou `--bidirectional`) **et le fait compter comme « ayant une œuvre »** par
  `coverage_report.py`. Le compteur de la porte est donc un compteur de **maillage**, pas
  d'œuvres fichées : mesuré le 2026-11-25, **97/168 liés** mais seulement **85/168 (50 %)** dont
  l'œuvre est **déclarée auteur** — 12 penseurs sont comptés sur simple mention. **Lancer
  `scripts/coverage_authors.py` avant d'annoncer une couverture**, et ne jamais écrire un chiffre
  de « faux positifs » sans l'avoir mesuré (les docs portaient « 3 », qui n'était que le solde de
  la fiche Bruno).
- **Une fusion peut défaire un fact-check** : réinjecter d'anciennes sections réintroduit des
  affirmations retirées, et le pied `Fact-check` reste en place ; une telle date n'est pas une
  garantie.
- **Transcription non proofread** (Wikisource niveau 1) : collationner sur l'**imprimé** (image) ;
  pagination établie par `pagelist` + `scandata.xml` + folio transcrit, jamais par calcul quand le
  folio manque ; les charnières de page se signalent.
- **Référence virale fausse** : « chapitre » confondu avec « section », citation détachée de son
  contexte et reponctuée (elle change alors de statut). Collationner et consigner la divergence.
- **Artefacts de traduction automatique** non détectés par `artifact_check` : relire les corps
  suspects (`Tabula_Rasa` en portait).
- **Homonymes** : vérifier avant de lier (`Melvil` Dewey ≠ `John` Dewey ; « Spencer » dans Darwin
  désigne Lord Spencer).
- **Un chiffre lu dans un doc n'est pas un fait** : le remesurer (règle 6).
- **Un avis de faisabilité n'est pas un fait non plus** (2026-11-25). La file marquait Schelling et
  Parménide « sources secondaires assumées, primaire non librement collationnable » : pour
  **Schelling c'était faux** — l'originale de 1800 est numérisée page à page, domaine public
  (Internet Archive `bub_gb_pNcAAAAAcAAJ_2`, 516 p., CC-PD-M, pages accessibles par requêtes
  `Range`). **Avant de retenir le secondaire pour une œuvre**, chercher l'**originale** sur
  Internet Archive (`advancedsearch.php` + `metadata`), y compris en langue source ; consigner le
  résultat de la recherche, positif ou négatif.
- **La tête d'un fichier n'est pas un compteur** : la ligne « Dernière révision » d'un doc ne
  garantit pas que le bas du fichier soit à jour. Après une **journée à deux sessions
  concurrentes** (le 24-11 : Bodin sur `origin`, docs en local), tout bloc « État actuel » est
  **périmé par construction** : le remesurer sur l'arbre fusionné (`quality_gate.py`,
  `coverage_report.py`, `wc -l`) et corriger le chiffre **après** la résolution du conflit, pas
  avant. Même piège que le compteur de lignes lu dans un doc, mais sur les compteurs globaux.

## Note d'environnement

`.agents/`, `.claude/`, `.copilot/`, `.obsidian/`, `.opencode/` sont **hors dépôt** (`.gitignore`) :
des outils peuvent y vivre (dont le skill `philo-verify`), mais ils ne sont pas versionnés — les
documents ci-dessus sont autoportants. `copilot/` et `.copilot/` sont hors contenu (ignorés des
scripts).
