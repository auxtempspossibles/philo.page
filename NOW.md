# NOW — l'état du coffre en 60 secondes

> **Le point de reprise.** Un agent qui arrive ici lit ce fichier, puis
> [`PLAN.md`](./PLAN.md) pour la file, puis **rien d'autre avant d'écrire**. Les détails se
> demandent nominativement : une archive `PLAN/NN_*.md`, `JOURNAL.md`, `VERIFICATION.md`.
> Règles non négociables et commandes : [`AGENTS.md`](./AGENTS.md).
> Mesuré sur disque : **2026-12-01**, porte relancée sur `31f3262` — **dernier commit de
> *contenu*** (fiche Maslow ; hors lot site `01c4857`). Les commits docs qui le suivent ne changent aucun compteur du coffre : **cette page
> se rapporte à l'état mesuré, pas au sommet de `main`** (sinon chaque commit docs la périmerait).
> Ne dater ce fichier qu'ainsi, avec un `quality_gate.py` frais (règle 6 : ne jamais reprendre un
> chiffre d'un doc).

## Porte de qualité

```
quality_gate.py  →  PORTE OUVERTE (8/8)
  428 fichiers · 7 854 liens · 0 cassé · 0 fuite · bidirectionnalité 0 manquant
  profondeur 0 sous seuil · citations 0/0 · artefacts 0 · INDEX.md 707 l. · casse exacte
  collation 10/10 citations conformes (sources versionnées dans .collation/)
```

## Chiffres du coffre

| | |
|---|---|
| Penseurs | **170** (145 `C_Philosophes/` + 9 `F_Auteurs_Contemporains/` + 16 traditions) |
| Œuvres | **94** fiches d'œuvre |
| Concepts | **104** |
| Couverture œuvre ↔ penseur | **97/170 (57 %)** au compteur de la porte — mais c'est un compteur de **maillage** : **12** penseurs y sont comptés sur simple **mention**. **Au sens strict (auteur déclaré) : 85/170 (50 %)** ; **73** penseurs sans œuvre liée. Maslow (01-12) et Dostoïevski entrent au dénominateur : la fiche d'auteur corrige le sens du chiffre, pas le compteur. Mesure : `python3 scripts/coverage_authors.py` |

## Où on est rendu

- **17ᵉ session (2026-11-30 → 2026-12-01)** : fiche `C_Philosophes/Fiodor_Dostoievski.md` —
  **149 l.**, **7 citations collationnées avec leur page** (Mongault, NRF 1935, t. I : p. 77, 78,
  251, 259, 270, 272, 278), biographie 1821-1881 (bagne d'Omsk, Europe 1867-1871), **17 œuvres**,
  **10 idées clés + développement**, §X de la période XIXe, Sartre/Camus/Soloviev, **6 fiches de
  concept** qui portent désormais le lien retour. →
  [`PLAN/35_fiche_Dostoevsky.md`](./PLAN/35_fiche_Dostoevsky.md) · commits `4f518af`, `2d447cb`,
  `9e2c17a`
- **Résultat — et il est négatif sur mon propre travail** : la fiche a d'abord été écrite en
  annonçant « 5 citations collationnées » **sans que je les aie retrouvées**. La vérification a
  trouvé **une citation inventée** (§ Idées clés), **un passage découpé et donné dans l'ordre
  inverse** (p. 259), **une œuvre inexistante** (« Lettres d'un écrivain russe »), **trois titres
  français fautifs** et **trois dates fausses** (verdict, démission, retour de Sibérie).
  Tout est corrigé ; un contrôle automatique vérifie désormais les 6 citations mot à mot et leur
  page (6/6). **Leçon** : une fiche peut être juste et malhonnête — « collationné » sans
  collation est un mensonge de méthode, pas une approximation.
- **Résultat de fond** : la chaîne de « tout est permis » est établie en trois étapes sourcées —
  II, VI, **p. 77** (Mioussov rapporte le raisonnement d'Ivan : « tout sera autorisé, même
  l'anthropophagie »), V, V, **p. 278** (Ivan : « Soit, “tout est permis” du moment qu'on l'a dit.
  Je ne me rétracte pas »), puis Sartre en 1946, qui ajoute la condition « si Dieu n'existe pas ».
  La phrase est dans le roman ; c'est la **clause conditionnelle** qui est sartrienne.
- **16ᵉ session (2026-11-25)** : fiche d'œuvre *Système de l'idéalisme transcendantal* (Schelling,
  **Tübingen, Cotta, 1800**), **378 l.**, **19 citations collationnées sur l'imprimé** — l'édition
  originale, domaine public, sur Internet Archive (`bub_gb_pNcAAAAAcAAJ_2`). →
  [`PLAN/33_oeuvre_Schelling_System.md`](./PLAN/33_oeuvre_Schelling_System.md) · commit `eda589f`
- **Résultat de fond de cette session** : le diagnostic de S1 — « Schelling et Parménide : sources
  secondaires assumées, le primaire n'est pas librement collationnable » — était **faux pour
  Schelling**. Un avis de faisabilité vieux de six semaines dans une file est une hypothèque, pas un
  fait : **le remesurer** (règle 6, appliquée aux diagnostics et pas seulement aux compteurs).
- **Jour précédent (24-11)** : fiche *Les Six Livres de la République* (Bodin, 1576, 12 citations sur
  Gallica) → [`PLAN/30`](./PLAN/30_oeuvre_Six_Livres_Bodin.md) ; docs en **lecture par section**
  (`NOW.md` + `PLAN/`) → [`PLAN/32`](./PLAN/32_docs_AGENTS_injection.md) ; CI sur runner
  self-hosted `zotac-philo-1` → [`PLAN/31`](./PLAN/31_infra_CI_self_hosted.md)

## File immédiate

1. **S1, la dernière œuvre** — `Parmenide` (fragments DK 28 B 1-19, grec), **deux préalables** :
   (a) **reposer la question de l'accès au primaire** — le motif « secondaire assumé » vient de
   tomber pour Schelling, il est peut-être faux ici aussi (éditations en ligne, DK numérisé,
   Wikisource gr.) ; consigner la recherche, positive ou négative. (b) Parménide est **déjà compté**
   comme couvert (simple mention dans la fiche Bruno) : la fiche **ne montera pas** le compteur de
   la porte, elle **corrige le sens** du chiffre — l'écrire au pied de fiche.
2. **Choix de nomenclature à trancher** — S1 écrivait `D_Oeuvres/Schelling/`, la fiche créée porte
   le **titre** ; Bodin (24-11) porte le **nom de l'auteur**. Décider **une** règle pour `Parmenide`
   et la consigner dans `AGENTS.md` (c'est une convention, pas un état).
3. **Creusements** — `Malebranche` 86 l. (git 09-13), `Xenophon` 85 l. (git 09-15) ; *pas*
   `Robert_Owen`/`Nicolas_de_Cues` : faux positifs du filtre, touchés en novembre.
4. **Le compteur de couverture, désormais double** — `coverage_report.py` compte un penseur dès
   qu'une fiche d'œuvre le **lie**, même pour le mentionner : **12** penseurs sont dans ce cas
   (mesuré). Le sens strict se lit avec `scripts/coverage_authors.py` — **85/170 (50 %)**. Arbitrage
   ouvert : faut-il que la **porte** affiche les deux (elle n'affiche pour l'instant que 97/170) ?
5. **Option** — même cure pour `TODO.md` (100 387 o de blocs empilés ; non injecté, donc non bloquant).

## Les trois rituels qui protègent le coffre

- **Un lot = un commit** (chiffres avant/après dans le message, hash dans `TODO.md`), porte lancée
  **avant** de committer, push après chaque lot.
- **Une session = `PLAN/NN_<sujet>.md` + cette page à jour** — plus jamais une § ajoutée à `PLAN.md`.
- **Tout chiffre — et tout *diagnostic* — se remesure** (`wc -l`, `git log -1`,
  `quality_gate.py`, `coverage_authors.py`) : après une journée à
  deux sessions parallèles, tout « État actuel » écrit sur l'une des branches est périmé par
  construction.
