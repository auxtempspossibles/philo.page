# 32. SESSION 2026-11-24 (docs) — `AGENTS.md` sous le budget d'injection : journal sorti vers `JOURNAL.md`

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Le constat.** `AGENTS.md` pesait **73 605 octets** alors que le budget d'injection du contexte
est de **65 536 octets** : **8 462 o (11,5 %) étaient tronqués à chaque tour**, en pleine archive
de septembre. La cause était cumulative : depuis le 2026-11-06, chaque session ajoutait son bloc
« ▶ Reprise » en tête du fichier — **13 blocs** et une archive périmée. Le fichier avait cessé
d'être ce qu'un `AGENTS.md` doit être (des règles stables) pour devenir un journal.

**Ce qui a été fait.** Séparation en deux fichiers, **sans perte de contenu** :
- `AGENTS.md` (**73 605 → 10 742 o**, 893 → 162 l.) ne garde que le **stable** : ce qu'est le dépôt,
  l'ordre de lecture, les commandes et la porte de qualité, les **8 règles**, les conventions de
  fiche et de commit, la cadence de batches, les **pièges connus** (une ligne chacun, détail
  renvoyé à `VERIFICATION.md`), et un **état actuel mesuré** avec la file immédiate.
- `JOURNAL.md` (nouveau, **65 455 o**, 789 l.) reprend **mot pour mot** les 13 blocs de reprise,
  l'archive du 28-10 et les quatre sections de septembre (743 lignes vérifiées présentes, 0
  manquante), avec un sommaire daté en tête et un avertissement : les chiffres y sont **datés**.
- Convention inscrite dans `AGENTS.md` : une session se consigne dans `PLAN.md` (§ daté),
  `TODO.md` (registre) et `JOURNAL.md` (récit, en tête) ; `AGENTS.md` ne s'édite que si une
  **règle**, une **convention** ou l'**état actuel** change.

**Vérifications.** Porte de qualité relancée : **PORTE OUVERTE** ; `verify_links` **424 fichiers /
7 725 liens / 0 cassé / 0 fuite** ; `--bidirectional` **OK** ; `depth_metrics` **0** ;
`citation_check` **0/0** ; `artifact_check` **0** ; `build_index --check` à jour (**701 l.**) ;
couverture **95/168 (56 %)**. Les scripts ne lisent que les racines du coffre + `INDEX.md` : ni
`AGENTS.md` ni `JOURNAL.md` n'entrent dans les garde-fous, l'`INDEX` reste inchangé. `README.md`
gagne les deux lignes manquantes de sa table « Reprendre le travail ».

**Reste ouvert (même défaut, non traité ici).** `TODO.md` (87 322 o) empile les mêmes blocs
« Dernière mise à jour » : il n'est **pas injecté**, donc non bloquant, mais la même cure
(registre court + historique vers `JOURNAL.md`) reste à faire quand on voudra l'alléger.

**Note de fusion (2026-11-24).** Cette session docs et la session Bodin (§30) ont travaillé
**en parallèle** le même jour ; en rebasant le commit docs sur `main`, sa section §30 est
**re-numérotée §32** pour ne pas entrer en collision avec le §30 de Bodin ni décaler le §31
(CI self-hosted). Numérotation définitive de la journée : **§30 Bodin, §31 CI, §32 docs**.

## Suite de la session — la « lecture par section » (2026-11-24, 2ᵉ temps)

**Le constat (mesuré).** Sauver `AGENTS.md` ne suffisait pas : la reprise d'une session coûtait
encore la lecture de `PLAN.md` **136 100 o** pour y trouver ~20 Ko de file — `PLAN.md` était
devenu un **journal de 33 sections** empilées depuis le 05-11, sans sommaire ni numérotation
stable (la preuve : le re-numérotage §30→§32 de ce matin, et les deux `## 30` en conflit). Le
coût de démarrage n'était pas l'injection (11 762 o, sous le budget) mais la **navigation**.

**La cure — un quartet + des archives adressables.**
- **`NOW.md`** (nouveau, **3 030 o**) : l'état mesuré du jour — porte, chiffres, file immédiate,
  dernier lot, les trois rituels. C'est le point de reprise, **toujours en tête de lecture**.
- **`PLAN.md`** réduit à la **file vivante seule** : **136 100 → 3 751 o** (×36 plus léger). Il
  porte en tête la règle de rédaction et le sommaire des archives.
- **`PLAN/`** (nouveau dossier) : les **33 sections** (`00`→`32`) **une par fichier, texte
  inchangé**, chacune précédée d'une note pointant vers `NOW.md`. Index dans `PLAN/README.md`.
  À lire **uniquement sur demande nominative** (« relis PLAN/18 »).
- **`AGENTS.md`** : « Ordre de lecture » renuméroté en **1→8** (`NOW.md` d'abord) + règle
  « **une session = un fichier `PLAN/NN_*.md`, jamais une § dans `PLAN.md`** » + état dédupliqué
  (les compteurs du jour vivent dans `NOW.md`, plus ici).

**La reprise coûte désormais** `NOW.md` + `AGENTS.md` + `PLAN.md` = **~20 Ko** contre **~148 Ko**
(`PLAN.md` + `AGENTS.md` à peu près incompréhensibles sans lire les 33 §).

**Effet de bord traité — les scripts de la porte.** `artifact_check.py` et `citation_check.py`
parcourent tout `ROOT` et n'excluaient la doc racine que par une liste `DOCS` de **noms exacts** ;
`PLAN/` (dossier) et `NOW.md`/`JOURNAL.md` (racine) n'y figuraient pas. La porte est donc passée
en **ÉCHEC** sur 3 artefacts + 1 citation — tous des **faux positifs de méta-texte** : `PLAN/17`
*nomme* les tics de génération (`hmm`, `lorem`, `???`) pour expliquer le garde-fou ; `PLAN/20`
cite une phrase de Dewey **dans le récit** d'une session. Correction aux **scripts**, pas aux
archives (le texte des § est la trace du travail, on ne le retranche pas) : ajout de `"PLAN"` à
`SKIP_DIRS` et de `NOW.md`/`JOURNAL.md`/`VERIFICATION.md`/`AGENTS.md` à `DOCS`, dans les deux
scripts — symétrique de `DOCS_ROOT` que `depth_metrics.py` ignorait déjà. **Les compteurs de
référence sont inchangés** (`verify_links` 425 fichiers / 7 762 liens, jamais modifié ;
`coverage_report` 96/168 ; `depth_metrics` 0 sous seuil) : la correction retire du périmètre des
fichiers qui n'y avaient jamais rien ajouté (les archives ne lient pas dans le coffre de fond).

**Garde-fous après la cure** : `quality_gate.py` → **PORTE OUVERTE** (7/7, rejouée et chaque
script isolé). `INDEX.md` 702 l. **inchangé** : ni `NOW.md` ni `PLAN/` n'entrent dans l'index
(les scripts de porte, `build_index.py`, ne lisent que les racines de contenu + `INDEX.md`).

**Reste ouvert** : `TODO.md` (87 Ko, blocs empilés) — non injecté, non bloquant, même cure
possible plus tard.
